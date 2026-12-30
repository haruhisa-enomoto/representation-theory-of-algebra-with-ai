#!/usr/bin/env python3
"""Exact compressed homogeneous-orbit census for direct-(4,2) P3 over GF(2).

The cubic start-one layer is a line ``Q=kq``.  We first classify the 65,535
nonzero cubic tensors under ``GL(4,2) x GL(2,2)``.  For each cubic orbit
representative we enumerate only flags lying over that representative.  A
realized fixed-q slice is then quotiented by its exact stabilizer, so the
11,025 raw flags are never materialized as one full-group universe.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from dataclasses import asdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
AUDIT = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "rank-two-dimension19-profile-audit.json"
)
if str(ROOT) not in sys.path:
    sys.path.append(str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_canonical_basis,
    gf2_complement_basis,
    gf2_filtered_ideal_basis,
    gf2_filtered_quotient_dimension,
    gf2_image_basis,
    gf2_minimal_bipartite_relation_layers,
    gf2_standard_basis,
    gf2_subspaces_inside,
)
from lib.cartan_rank_two.cubic_lines import (  # noqa: E402
    GF2BipartiteCubicLineContext,
    gf2_is_subspace,
)


PROFILE_INDEX = 3
EXPECTED_RAW_FLAG_COUNT = 11_025
CONTEXT = GF2BipartiteCubicLineContext((4, 2))
CANONICAL_H1 = CONTEXT.h1
U_NONZERO = tuple(range(1, 1 << CONTEXT.u_dimension))


def serialize_layer(layer):
    return [list(layer[0]), list(layer[1])]


def serialize_signature(signature):
    return [serialize_layer(layer) for layer in signature]


def fixed_q_flags(q: int):
    """Enumerate every P3 flag whose cubic start-one vector is exactly q."""

    started = time.monotonic()
    flags = set()
    stage = Counter()
    e_q, f_q = CONTEXT.q_supports(q)
    if 2 * len(e_q) > 3:
        return (), {
            "capacity_rejected": True,
            "contraction_rank": len(e_q),
            "elapsed_seconds": time.monotonic() - started,
        }

    for a in U_NONZERO:
        w0, e_w0, p_w0 = CONTEXT.degree4_start0_data(q, a)
        for l_space in gf2_subspaces_inside(CONTEXT.h1[0], 2):
            stage["a_l_choices"] += 1
            w1_space, f_w1, p_w1 = CONTEXT.degree4_start1_data(
                q,
                l_space,
            )
            e_forced = gf2_canonical_basis((*e_q, *e_w0))
            f_forced = gf2_canonical_basis((*f_q, *f_w1))
            p_forced = gf2_canonical_basis((*p_w0, *p_w1))
            if (
                len(e_forced) > 2
                or len(f_forced) > 2
                or len(p_forced) > 3
            ):
                stage["forced_dimension_rejections"] += 1
                continue
            e_choices = CONTEXT.quadratic_subspaces_containing(e_forced, 2)
            f_choices = CONTEXT.quadratic_subspaces_containing(f_forced, 2)
            stage["e_f_pairs"] += len(e_choices) * len(f_choices)
            for e_space in e_choices:
                for f_space in f_choices:
                    universal = CONTEXT.universal_start0_cubic_basis(
                        e_space,
                        f_space,
                    )
                    if not gf2_is_subspace(p_forced, universal):
                        stage["p_capacity_rejections"] += 1
                        continue
                    complement = gf2_complement_basis(
                        universal,
                        p_forced,
                    )
                    for extra in gf2_subspaces_inside(
                        complement,
                        3 - len(p_forced),
                    ):
                        p_space = gf2_canonical_basis(
                            (*p_forced, *extra)
                        )
                        signature = (
                            (e_space, f_space),
                            (p_space, (q,)),
                            ((w0,), w1_space),
                        )
                        if signature in flags:
                            raise RuntimeError("fixed-q enumeration duplicated a flag")
                        flags.add(signature)
                        stage["flags"] += 1
    return tuple(sorted(flags)), {
        "capacity_rejected": False,
        "contraction_rank": len(e_q),
        **dict(stage),
        "elapsed_seconds": time.monotonic() - started,
    }


def exact_q_stabilizer(q: int):
    """Enumerate the exact stabilizer and its degree-two through four actions."""

    started = time.monotonic()
    answer = CONTEXT.q_stabilizer(q, (2, 3, 4))
    return tuple(answer), {
        "full_group_elements_checked": CONTEXT.group_order,
        "stabilizer_elements": len(answer),
        "elapsed_seconds": time.monotonic() - started,
    }


def transform_signature(signature, actions):
    return tuple(
        (
            gf2_image_basis(action0, layer[0]),
            gf2_image_basis(action1, layer[1]),
        )
        for layer, (action0, action1) in zip(
            signature,
            actions,
            strict=True,
        )
    )


def exact_homogeneous_orbits(flags, stabilizer, q_orbit_size: int):
    """Quotient one fixed-q slice by its exact q-stabilizer."""

    started = time.monotonic()
    universe = set(flags)
    remaining = set(universe)
    rows = []
    transformations = 0
    while remaining:
        seed = min(remaining)
        orbit = {
            transform_signature(seed, actions)
            for _gu, _gv, actions in stabilizer
        }
        transformations += len(stabilizer)
        if not orbit <= universe:
            raise RuntimeError("the q-stabilizer moved a flag outside its slice")
        if len(stabilizer) % len(orbit):
            raise RuntimeError("fixed-q orbit size does not divide stabilizer")
        full_orbit_size = q_orbit_size * len(orbit)
        if CONTEXT.group_order % full_orbit_size:
            raise RuntimeError("full homogeneous orbit size is invalid")
        rows.append(
            {
                "signature": seed,
                "fixed_q_orbit_size": len(orbit),
                "full_group_orbit_size": full_orbit_size,
                "homogeneous_stabilizer_order": (
                    len(stabilizer) // len(orbit)
                ),
            }
        )
        remaining.difference_update(orbit)
    if sum(row["fixed_q_orbit_size"] for row in rows) != len(universe):
        raise RuntimeError("fixed-q orbit coverage failed")
    return rows, {
        "fixed_q_flag_count": len(universe),
        "homogeneous_orbit_count": len(rows),
        "stabilizer_transformations": transformations,
        "elapsed_seconds": time.monotonic() - started,
    }


def tail_data(signature):
    """Return the exact higher-tail slots and cubic-arrow gauge quotient."""

    full_signature = (CANONICAL_H1, *signature, ((), ()))
    minimal = gf2_minimal_bipartite_relation_layers(
        full_signature,
        CONTEXT.arrow_counts,
    )
    slots = gf2_bipartite_tail_slots(
        full_signature,
        minimal,
        CONTEXT.arrow_counts,
        relation_degrees=(2, 3),
    )
    gauge_basis = gf2_bipartite_arrow_lift_gauge_basis(
        full_signature,
        CONTEXT.arrow_counts,
        slots,
    )
    raw_basis = gf2_standard_basis(len(slots))
    quotient_basis = gf2_complement_basis(raw_basis, gauge_basis)

    # These checks are not used to infer validity for all assignments.  They
    # are targeted implementation checks for the triangular J^5=0 argument:
    # zero, every coordinate vector, and the all-one vector must all retain
    # the prescribed total dimension.
    checked_tail_bits = (
        0,
        *(1 << index for index in range(len(slots))),
        (1 << len(slots)) - 1,
    )
    quotient_dimensions = Counter()
    for tail_bits in checked_tail_bits:
        ideal = gf2_filtered_ideal_basis(
            minimal,
            slots,
            tail_bits,
            CONTEXT.arrow_counts,
            max_degree=5,
        )
        quotient_dimensions[
            gf2_filtered_quotient_dimension(
                ideal,
                CONTEXT.arrow_counts,
                max_degree=5,
            )
        ] += 1
    if set(quotient_dimensions) != {19}:
        raise RuntimeError("a targeted tail check changed the total dimension")
    if len(slots) != 18:
        raise RuntimeError("P3 should have exactly eighteen raw tail slots")
    return {
        "minimal_relation_dimensions_by_degree": [
            [len(layer[0]), len(layer[1])] for layer in minimal
        ],
        "minimal_relation_bases": [
            serialize_layer(layer) for layer in minimal
        ],
        "raw_tail_dimension": len(slots),
        "raw_tail_assignment_count": 1 << len(slots),
        "tail_slots": [asdict(slot) for slot in slots],
        "admissibility_equation_rank": 0,
        "admissibility_reason": (
            "Only quadratic-to-quartic tails occur. Every overlap correction "
            "lands in degree at least five, and H5=0, so the filtered leading-"
            "term system is block triangular and imposes no tail equation."
        ),
        "cubic_arrow_lift_parameter_count": 14,
        "arrow_gauge_basis": list(gauge_basis),
        "arrow_gauge_rank": len(gauge_basis),
        "tail_quotient_basis": list(quotient_basis),
        "tail_quotient_dimension": len(quotient_basis),
        "tail_gauge_class_count_before_homogeneous_stabilizer": (
            1 << len(quotient_basis)
        ),
        "targeted_filtered_ideal_checks": {
            "tail_vectors_checked": len(checked_tail_bits),
            "quotient_dimension_distribution": {
                str(key): value
                for key, value in sorted(quotient_dimensions.items())
            },
        },
    }


def run_classification():
    started = time.monotonic()
    audit = json.loads(AUDIT.read_text(encoding="utf-8"))
    records = tuple(audit["profiles"]["4,2"])
    profile = next(
        record for record in records if record["profile_index"] == PROFILE_INDEX
    )
    if profile["layers"] != [
        [4, 2],
        [2, 2],
        [3, 1],
        [1, 2],
        [0, 0],
        [0, 0],
        [0, 0],
        [0, 0],
    ]:
        raise RuntimeError("canonical P3 profile changed")

    q_records = CONTEXT.q_orbits
    q_summary = {
        "q_orbit_count": len(q_records),
        "nonzero_q_count": (1 << CONTEXT.q_ambient_dimension) - 1,
        "generator_transformations": (
            ((1 << CONTEXT.q_ambient_dimension) - 1)
            * len(CONTEXT.q_generator_columns)
        ),
    }
    q_rows = []
    realized = []
    weighted_flag_count = 0
    for orbit_index, (q, orbit_size) in enumerate(q_records, start=1):
        e_support, _f_support = CONTEXT.q_supports(q)
        capacity_pass = 2 * len(e_support) <= 3
        flags, stage = fixed_q_flags(q)
        if bool(flags) and not capacity_pass:
            raise RuntimeError("a capacity-rejected cubic slice was realized")
        weighted = orbit_size * len(flags)
        weighted_flag_count += weighted
        row = {
            "q_orbit_index": orbit_index,
            "q_representative": q,
            "q_orbit_size": orbit_size,
            "q_stabilizer_order_by_orbit_stabilizer": (
                CONTEXT.group_order // orbit_size
            ),
            "contraction_rank": len(e_support),
            "cubic_capacity_pass": capacity_pass,
            "fixed_q_flag_count": len(flags),
            "weighted_raw_flag_count": weighted,
            "fixed_q_stage": stage,
        }
        q_rows.append(row)
        if flags:
            realized.append((q, orbit_size, flags, row))
    if weighted_flag_count != EXPECTED_RAW_FLAG_COUNT:
        raise RuntimeError("weighted fixed-q slices do not recover 11,025 flags")
    if len(realized) != 1:
        raise RuntimeError("P3 should have exactly one realized cubic orbit")

    q, q_orbit_size, flags, realized_q_row = realized[0]
    stabilizer, stabilizer_summary = exact_q_stabilizer(q)
    expected_stabilizer_order = CONTEXT.group_order // q_orbit_size
    if len(stabilizer) != expected_stabilizer_order:
        raise RuntimeError("enumerated q-stabilizer has the wrong order")
    orbit_rows, orbit_summary = exact_homogeneous_orbits(
        flags,
        stabilizer,
        q_orbit_size,
    )
    if sum(row["full_group_orbit_size"] for row in orbit_rows) != (
        EXPECTED_RAW_FLAG_COUNT
    ):
        raise RuntimeError("full homogeneous orbits do not cover all raw flags")

    tail_started = time.monotonic()
    tail_dimension_distribution = Counter()
    gauge_rank_distribution = Counter()
    total_tail_boxes = 0
    weighted_raw_flag_tail_boxes = 0
    serialized_orbits = []
    for orbit_index, row in enumerate(orbit_rows, start=1):
        tail = tail_data(row["signature"])
        tail_dimension_distribution[tail["tail_quotient_dimension"]] += 1
        gauge_rank_distribution[tail["arrow_gauge_rank"]] += 1
        class_count = tail[
            "tail_gauge_class_count_before_homogeneous_stabilizer"
        ]
        total_tail_boxes += class_count
        weighted_raw_flag_tail_boxes += row["full_group_orbit_size"] * class_count
        serialized_orbits.append(
            {
                "homogeneous_orbit_index": orbit_index,
                "signature": serialize_signature(row["signature"]),
                "fixed_q_orbit_size": row["fixed_q_orbit_size"],
                "full_group_orbit_size": row["full_group_orbit_size"],
                "homogeneous_stabilizer_order": row[
                    "homogeneous_stabilizer_order"
                ],
                **tail,
            }
        )

    return {
        "artifact": "dimension-19-direct-4x2-p3-homogeneous-orbits-gf2",
        "status": "exact_compressed_homogeneous_orbit_classification",
        "field": "GF(2)",
        "direct_arrows": [4, 2],
        "profile_index": PROFILE_INDEX,
        "layers": profile["layers"],
        "source_profile_audit": str(AUDIT.relative_to(ROOT)),
        "method": (
            "21 cubic tensor orbit representatives; exact fixed-q flag "
            "enumeration; exact action of the realized q-stabilizer"
        ),
        "q_tensor_orbits": q_summary,
        "q_slices": q_rows,
        "realized_q_slice": {
            **{
                key: value
                for key, value in realized_q_row.items()
                if key != "fixed_q_stage"
            },
            "enumerated_q_stabilizer_order": len(stabilizer),
        },
        "stabilizer_construction": stabilizer_summary,
        "homogeneous_orbit_summary": {
            **orbit_summary,
            "raw_homogeneous_flag_count": weighted_flag_count,
            "full_group_orbit_size_sum": sum(
                row["full_group_orbit_size"] for row in orbit_rows
            ),
            "fixed_q_orbit_size_distribution": {
                str(key): value
                for key, value in sorted(
                    Counter(
                        row["fixed_q_orbit_size"] for row in orbit_rows
                    ).items()
                )
            },
            "full_group_orbit_size_distribution": {
                str(key): value
                for key, value in sorted(
                    Counter(
                        row["full_group_orbit_size"] for row in orbit_rows
                    ).items()
                )
            },
            "homogeneous_stabilizer_order_distribution": {
                str(key): value
                for key, value in sorted(
                    Counter(
                        row["homogeneous_stabilizer_order"]
                        for row in orbit_rows
                    ).items()
                )
            },
        },
        "remaining_tail_parameters": {
            "scope": (
                "arrow-gauge quotients on homogeneous orbit representatives; "
                "not yet quotiented by each remaining homogeneous stabilizer"
            ),
            "raw_tail_dimension_per_orbit": 18,
            "raw_tail_assignments_per_orbit": 1 << 18,
            "tail_quotient_dimension_distribution": {
                str(key): value
                for key, value in sorted(tail_dimension_distribution.items())
            },
            "arrow_gauge_rank_distribution": {
                str(key): value
                for key, value in sorted(gauge_rank_distribution.items())
            },
            "tail_gauge_class_count_over_six_representatives": total_tail_boxes,
            "raw_flag_weighted_tail_gauge_box_count": weighted_raw_flag_tail_boxes,
            "tail_analysis_seconds": time.monotonic() - tail_started,
        },
        "coverage_checks": {
            "canonical_q_orbit_count": len(q_records),
            "q_orbit_size_sum": sum(size for _q, size in q_records),
            "capacity_rejected_q_orbit_count": sum(
                not row["cubic_capacity_pass"] for row in q_rows
            ),
            "capacity_pass_q_orbit_count": sum(
                row["cubic_capacity_pass"] for row in q_rows
            ),
            "realized_q_orbit_count": len(realized),
            "fixed_q_flag_count": len(flags),
            "weighted_fixed_q_flag_count": weighted_flag_count,
            "fixed_q_orbit_coverage": sum(
                row["fixed_q_orbit_size"] for row in orbit_rows
            ),
            "full_group_orbit_coverage": sum(
                row["full_group_orbit_size"] for row in orbit_rows
            ),
            "expected_raw_homogeneous_flag_count": EXPECTED_RAW_FLAG_COUNT,
        },
        "homogeneous_orbits": serialized_orbits,
        "elapsed_seconds": time.monotonic() - started,
        "program": str(Path(__file__).relative_to(ROOT)),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        required=True,
    )
    args = parser.parse_args()
    result = run_classification()
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "output": str(args.output),
                "coverage_checks": result["coverage_checks"],
                "homogeneous_orbit_summary": result[
                    "homogeneous_orbit_summary"
                ],
                "elapsed_seconds": result["elapsed_seconds"],
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
