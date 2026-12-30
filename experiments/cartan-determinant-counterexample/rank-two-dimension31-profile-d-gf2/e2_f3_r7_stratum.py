#!/usr/bin/env python3
"""Close the smallest e-rank-two invariant cubic stratum of D31 profile D."""

from __future__ import annotations

import argparse
import collections
import json
import sys
import time
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    GF2BipartiteCubicLineContext,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_canonical_basis,
    gf2_complement_basis,
    gf2_filtered_bipartite_qpa_quotient,
    gf2_filtered_ideal_basis,
    gf2_filtered_quotient_dimension,
    gf2_is_subspace,
    gf2_minimal_bipartite_relation_layers,
    gf2_quadratic_top_test_dimensions,
    gf2_span,
    gf2_standard_basis,
    gf2_subspaces_containing,
    gf2_tensor_subspace,
)


CONTEXT = GF2BipartiteCubicLineContext((2, 4))
ARROWS = (2, 4)
X = gf2_standard_basis(2)
A = (1,)


def signature(q_value: int, e_space, f_space, p_space):
    w0 = gf2_tensor_subspace(A, (q_value,), 32)
    return (
        CONTEXT.h1,
        (e_space, f_space),
        (p_space, (q_value,)),
        (w0, gf2_tensor_subspace((q_value,), X, 2)),
        (gf2_tensor_subspace(w0, X, 2), ()),
    )


def qpa_check(minimal, slots, tail_bits: int) -> dict[str, object]:
    quotient = gf2_filtered_bipartite_qpa_quotient(
        minimal,
        slots,
        tail_bits,
        ARROWS,
    )
    dimension_value = quotient.dimension()
    dimension = (
        int(dimension_value) if dimension_value is not None else None
    )
    admissible = bool(quotient.is_admissible)
    loewy_length = int(quotient.loewy_length) if admissible else None
    raw_cartan = (
        qpa.QuiverAlgebra.from_quotient_algebra(quotient).cartan_matrix()
        if admissible
        else None
    )
    repository_cartan = (
        [list(row) for row in zip(*raw_cartan, strict=True)]
        if raw_cartan is not None
        else None
    )
    if (
        dimension != 31
        or not admissible
        or loewy_length != 6
        or repository_cartan != [[6, 5], [11, 9]]
    ):
        raise RuntimeError("QPA rejected a purported valid class")
    return {
        "dimension": dimension,
        "admissible": admissible,
        "loewy_length": loewy_length,
        "qpa_raw_cartan": raw_cartan,
        "repository_cartan": repository_cartan,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--cubic",
        type=Path,
        required=True,
        help="complete profile-D cubic-orbit census",
    )
    parser.add_argument(
        "--output",
        type=Path,
        required=True,
        help="output path for this invariant-stratum census",
    )
    args = parser.parse_args()

    started = time.perf_counter()
    cubic = json.loads(args.cubic.read_text())
    selected = [
        row
        for row in cubic["representatives"]
        if (
            row["e_rank"],
            row["f_rank"],
            row["e_a_rank"],
            row["intersection_rank"],
            row["forced_p_rank"],
        )
        == (2, 3, 1, 0, 7)
    ]
    if len(selected) != 14:
        raise RuntimeError("the expected fourteen cubic orbits changed")

    rows = []
    totals: collections.Counter[str] = collections.Counter()
    for cubic_row in selected:
        q_value = int(cubic_row["q"])
        e_support, f_support = CONTEXT.q_supports(q_value)
        forced = gf2_canonical_basis(
            (
                *gf2_tensor_subspace(A, f_support, 8),
                *gf2_tensor_subspace(e_support, X, 2),
            )
        )
        if len(forced) != 7:
            raise RuntimeError("forced cubic space is not seven-dimensional")
        e_spaces = gf2_subspaces_containing(
            CONTEXT.full_quadratic,
            e_support,
            4,
        )
        f_spaces = gf2_subspaces_containing(
            CONTEXT.full_quadratic,
            f_support,
            6,
        )
        flags = []
        for e_space in e_spaces:
            for f_space in f_spaces:
                universal = CONTEXT.universal_start0_cubic_basis(
                    e_space,
                    f_space,
                )
                if gf2_is_subspace(forced, universal):
                    flags.append((e_space, f_space, forced))

        flag_rows = []
        for flag_index, (e_space, f_space, p_space) in enumerate(
            flags,
            start=1,
        ):
            sig = signature(q_value, e_space, f_space, p_space)
            minimal = gf2_minimal_bipartite_relation_layers(
                sig[:3],
                ARROWS,
            )
            slots = gf2_bipartite_tail_slots(sig, minimal, ARROWS)
            gauge_basis = gf2_bipartite_arrow_lift_gauge_basis(
                sig,
                ARROWS,
                slots,
            )
            complement = gf2_complement_basis(
                gf2_standard_basis(len(slots)),
                gauge_basis,
            )
            classes = tuple(sorted(gf2_span(complement)))
            gauge = tuple(sorted(gf2_span(gauge_basis)))
            valid = []
            top_classes = []
            valid_top_classes = []
            qpa_rows = []
            for representative in classes:
                ideal = gf2_filtered_ideal_basis(
                    minimal,
                    slots,
                    representative,
                    ARROWS,
                    max_degree=5,
                )
                is_valid = (
                    gf2_filtered_quotient_dimension(
                        ideal,
                        ARROWS,
                        max_degree=5,
                    )
                    == 31
                )
                has_top = any(
                    any(
                        gf2_quadratic_top_test_dimensions(
                            minimal,
                            slots,
                            representative ^ arrow_lift,
                            ARROWS,
                        )
                    )
                    for arrow_lift in gauge
                )
                if has_top:
                    top_classes.append(representative)
                if is_valid:
                    valid.append(representative)
                    qpa_rows.append(
                        {
                            "tail_bits": representative,
                            **qpa_check(minimal, slots, representative),
                        }
                    )
                    if has_top:
                        valid_top_classes.append(representative)
            if len(valid) != len(valid_top_classes):
                raise RuntimeError("a valid class escaped the top-socle test")

            totals["flags"] += 1
            totals["tail_gauge_classes"] += len(classes)
            totals["valid_classes"] += len(valid)
            totals["top_classes"] += len(top_classes)
            totals["valid_top_classes"] += len(valid_top_classes)
            totals["qpa_verified"] += len(qpa_rows)
            flag_rows.append(
                {
                    "flag_index": flag_index,
                    "e_space": list(e_space),
                    "f_space": list(f_space),
                    "p_space": list(p_space),
                    "minimal_relation_counts": [
                        [len(left), len(right)]
                        for left, right in minimal
                    ],
                    "tail_slots": len(slots),
                    "arrow_lift_gauge_rank": len(gauge_basis),
                    "tail_gauge_classes": len(classes),
                    "top_socle_classes": len(top_classes),
                    "valid_classes": len(valid),
                    "valid_top_socle_classes": len(valid_top_classes),
                    "valid_class_representatives": valid,
                    "qpa": qpa_rows,
                }
            )

        totals["raw_quadratic_pairs"] += len(e_spaces) * len(f_spaces)
        totals["capacity_valid_flags"] += len(flags)
        rows.append(
            {
                "q": q_value,
                "cubic_orbit_size": cubic_row["orbit_size"],
                "raw_e_choices": len(e_spaces),
                "raw_f_choices": len(f_spaces),
                "raw_quadratic_pairs": len(e_spaces) * len(f_spaces),
                "capacity_valid_flags": len(flags),
                "flags": flag_rows,
            }
        )
        print(
            json.dumps(
                {
                    "q": q_value,
                    "capacity_valid_flags": len(flags),
                    "valid_classes": sum(
                        flag["valid_classes"] for flag in flag_rows
                    ),
                }
            ),
            flush=True,
        )

    result = {
        "schema": "rank2-d31-profile-d-e2-f3-r7-stratum-v1",
        "status": "verified-computationally",
        "field": "GF(2)",
        "cubic_invariants": {
            "e_rank": 2,
            "f_rank": 3,
            "e_a_rank": 1,
            "intersection_rank": 0,
            "forced_p_rank": 7,
        },
        "engine": {
            "qpa_version": "0.1.0",
            "path_convention": "repository left-to-right alternating paths",
        },
        "counts": {
            "cubic_orbits": len(rows),
            "raw_quadratic_pairs": totals["raw_quadratic_pairs"],
            "capacity_valid_flags_before_stabilizers": totals[
                "capacity_valid_flags"
            ],
            "enumerated_flags": totals["flags"],
            "tail_gauge_classes": totals["tail_gauge_classes"],
            "top_socle_classes": totals["top_classes"],
            "valid_classes": totals["valid_classes"],
            "valid_top_socle_classes": totals["valid_top_classes"],
            "valid_residual_classes": (
                totals["valid_classes"] - totals["valid_top_classes"]
            ),
            "qpa_verified": totals["qpa_verified"],
        },
        "rows": rows,
        "runtime_seconds": time.perf_counter() - started,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result["counts"], indent=2))
    print(json.dumps({"runtime_seconds": result["runtime_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
