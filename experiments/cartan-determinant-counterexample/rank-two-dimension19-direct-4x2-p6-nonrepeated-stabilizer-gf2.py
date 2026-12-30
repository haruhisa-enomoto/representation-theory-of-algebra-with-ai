#!/usr/bin/env python3
"""Saturate nonrepeated direct-(4,2) P6 residuals by flag stabilizers."""

from __future__ import annotations

import argparse
import json
import resource
import sys
import time
from collections import Counter
from pathlib import Path


ROOT = next(
    candidate
    for candidate in Path(__file__).resolve().parents
    if (candidate / "pyproject.toml").is_file()
    and (candidate / "lib/cartan_rank_two").is_dir()
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    GF2BipartiteCubicLineContext,
    bipartite_words,
    gf2_apply_linear_map,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_canonical_basis,
    gf2_coordinates_in_basis,
    gf2_direct_sum_coordinate_lookup,
    gf2_dual_action_to_primal_columns,
    gf2_image_basis,
    gf2_inverse_columns,
    gf2_minimal_bipartite_relation_layers,
    gf2_primal_representatives_dual_to,
)


ARROWS = (4, 2)
Q_REPRESENTATIVE = 2
Q_STABILIZER_ORDER = 1344
TAIL_DIMENSION = 11
GAUGE_RANK = 5
QUOTIENT_DIMENSION = 6
EXPECTED_INPUT_RESIDUALS = 39
EXPECTED_HOMOGENEOUS_INDICES = (17, 22, 25, 26)
ZERO = ((), ())
CONTEXT = GF2BipartiteCubicLineContext(ARROWS)


def resolve(path: Path) -> Path:
    return (path if path.is_absolute() else ROOT / path).resolve()


def peak_rss_mib() -> float:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


def deserialize_signature(serialized):
    return tuple(
        (tuple(layer[0]), tuple(layer[1]))
        for layer in serialized
    )


def dot(left: int, right: int) -> int:
    return (left & right).bit_count() & 1


def tail_context(screen_row: dict):
    signature = deserialize_signature(screen_row["signature"])
    full_signature = (CONTEXT.h1, *signature, ZERO)
    minimal = gf2_minimal_bipartite_relation_layers(
        full_signature,
        ARROWS,
    )
    slots = gf2_bipartite_tail_slots(
        full_signature,
        minimal,
        ARROWS,
        relation_degrees=(2, 3),
    )
    gauge_basis = gf2_bipartite_arrow_lift_gauge_basis(
        full_signature,
        ARROWS,
        slots,
    )
    quotient_basis = tuple(screen_row["tail_quotient_basis"])
    if len(slots) != TAIL_DIMENSION:
        raise RuntimeError("P6 tail dimension changed")
    if any(
        slot.degree != 2 or slot.target_degree != 4
        for slot in slots
    ):
        raise RuntimeError("P6 tail slots changed")
    if len(gauge_basis) != GAUGE_RANK:
        raise RuntimeError("selected P6 residual has unexpected gauge rank")
    if len(quotient_basis) != QUOTIENT_DIMENSION:
        raise RuntimeError("selected P6 residual has unexpected quotient dimension")
    if list(gauge_basis) != screen_row["arrow_gauge_basis"]:
        raise RuntimeError("reconstructed gauge basis disagrees with tail screen")
    combined = (*gauge_basis, *quotient_basis)
    if len(gf2_canonical_basis(combined)) != TAIL_DIMENSION:
        raise RuntimeError("gauge and quotient bases do not split the tail space")
    return {
        "signature": signature,
        "full_signature": full_signature,
        "minimal": minimal,
        "slots": slots,
        "gauge_basis": gauge_basis,
        "quotient_basis": quotient_basis,
        "coordinate_lookup": gf2_direct_sum_coordinate_lookup(combined),
    }


def tail_blocks(context: dict):
    blocks = []
    offset = 0
    for start in (0, 1):
        relations = context["minimal"][1][start]
        quotient_dual = context["full_signature"][3][start]
        quotient_primal = gf2_primal_representatives_dual_to(
            quotient_dual,
            len(bipartite_words(ARROWS, start, 4)),
        )
        if not relations or not quotient_primal:
            continue
        blocks.append(
            {
                "start": start,
                "offset": offset,
                "relations": relations,
                "quotient_dual": quotient_dual,
                "quotient_primal": quotient_primal,
                "source_dimension": len(relations),
                "target_dimension": len(quotient_primal),
            }
        )
        offset += len(relations) * len(quotient_primal)
    if offset != TAIL_DIMENSION:
        raise RuntimeError("tail blocks do not cover P6 coordinates")
    if [(row["start"], row["source_dimension"], row["target_dimension"])
        for row in blocks] != [(0, 6, 1), (1, 5, 1)]:
        raise RuntimeError("P6 tail block structure changed")
    return tuple(blocks)


def evaluate_tail_block(
    tail_bits: int,
    block: dict,
    relation_coordinates: int,
) -> int:
    output = 0
    for relation_index in range(block["source_dimension"]):
        if not relation_coordinates >> relation_index & 1:
            continue
        for target_index in range(block["target_dimension"]):
            coordinate = (
                block["offset"]
                + relation_index * block["target_dimension"]
                + target_index
            )
            if tail_bits >> coordinate & 1:
                output ^= 1 << target_index
    return output


def induced_tail_action_columns(gu, gv, blocks):
    """Transport a tail by target action and inverse relation action."""

    primal_u = gf2_dual_action_to_primal_columns(gu)
    primal_v = gf2_dual_action_to_primal_columns(gv)
    action_data = []
    for block in blocks:
        start = block["start"]
        degree2_action = CONTEXT.action_columns(
            primal_u,
            primal_v,
            start,
            2,
        )
        degree4_action = CONTEXT.action_columns(
            primal_u,
            primal_v,
            start,
            4,
        )
        relation_action = tuple(
            gf2_coordinates_in_basis(
                gf2_apply_linear_map(degree2_action, relation),
                block["relations"],
            )
            for relation in block["relations"]
        )
        relation_inverse = gf2_inverse_columns(relation_action)
        target_action = tuple(
            sum(
                dot(
                    covector,
                    gf2_apply_linear_map(degree4_action, representative),
                )
                << index
                for index, covector in enumerate(block["quotient_dual"])
            )
            for representative in block["quotient_primal"]
        )
        if len(gf2_canonical_basis(target_action)) != block[
            "target_dimension"
        ]:
            raise RuntimeError("induced quartic quotient action is singular")
        action_data.append((block, relation_inverse, target_action))

    columns = []
    for coordinate in range(TAIL_DIMENSION):
        source_tail = 1 << coordinate
        transformed_tail = 0
        for block, relation_inverse, target_action in action_data:
            for new_relation_index in range(block["source_dimension"]):
                old_output = evaluate_tail_block(
                    source_tail,
                    block,
                    relation_inverse[new_relation_index],
                )
                new_output = gf2_apply_linear_map(
                    target_action,
                    old_output,
                )
                for target_index in range(block["target_dimension"]):
                    if new_output >> target_index & 1:
                        transformed_tail |= 1 << (
                            block["offset"]
                            + new_relation_index * block["target_dimension"]
                            + target_index
                        )
        columns.append(transformed_tail)
    answer = tuple(columns)
    if len(gf2_canonical_basis(answer)) != TAIL_DIMENSION:
        raise RuntimeError("induced tail action is singular")
    return answer


def quotient_action_data(screen_row: dict, q_stabilizer):
    started = time.monotonic()
    context = tail_context(screen_row)
    blocks = tail_blocks(context)
    flag_stabilizer = tuple(
        (gu, gv, actions)
        for gu, gv, actions in q_stabilizer
        if CONTEXT.transform_signature(
            context["signature"],
            actions,
        ) == context["signature"]
    )
    if len(flag_stabilizer) != screen_row["homogeneous_stabilizer_order"]:
        raise RuntimeError("reconstructed homogeneous stabilizer has wrong order")

    tail_actions = []
    quotient_actions = []
    for gu, gv, _actions in flag_stabilizer:
        tail_action = induced_tail_action_columns(gu, gv, blocks)
        if (
            gf2_image_basis(tail_action, context["gauge_basis"])
            != context["gauge_basis"]
        ):
            raise RuntimeError("homogeneous stabilizer does not normalize gauge")
        quotient_action = tuple(
            context["coordinate_lookup"][
                gf2_apply_linear_map(tail_action, basis_vector)
            ]
            >> GAUGE_RANK
            for basis_vector in context["quotient_basis"]
        )
        if len(gf2_canonical_basis(quotient_action)) != QUOTIENT_DIMENSION:
            raise RuntimeError("induced quotient action is singular")
        tail_actions.append(tail_action)
        quotient_actions.append(quotient_action)
    return {
        **context,
        "flag_stabilizer": flag_stabilizer,
        "tail_actions": tuple(tail_actions),
        "quotient_actions": tuple(quotient_actions),
        "distinct_tail_action_count": len(set(tail_actions)),
        "distinct_quotient_action_count": len(set(quotient_actions)),
        "elapsed_seconds": time.monotonic() - started,
    }


def classify_orbits(screen_row: dict, action_data: dict):
    started = time.monotonic()
    quotient_basis = action_data["quotient_basis"]
    category_by_coset = {
        row["gauge_coset_index"]: row["category"]
        for row in screen_row["tail_gauge_cosets"]
    }
    if set(category_by_coset) != set(range(1 << QUOTIENT_DIMENSION)):
        raise RuntimeError("tail screen does not cover the full quotient box")
    residual = {
        index
        for index, category in category_by_coset.items()
        if category == "residual"
    }
    if len(residual) != len(screen_row["residual_gauge_cosets"]):
        raise RuntimeError("residual rows disagree with full tail screen")

    remaining = set(range(1 << QUOTIENT_DIMENSION))
    all_orbits = []
    full_orbit_count = 0
    while remaining:
        seed = min(remaining)
        orbit = {
            gf2_apply_linear_map(action, seed)
            for action in action_data["quotient_actions"]
        }
        fixing_elements = sum(
            gf2_apply_linear_map(action, seed) == seed
            for action in action_data["quotient_actions"]
        )
        if len(orbit) * fixing_elements != len(
            action_data["flag_stabilizer"]
        ):
            raise RuntimeError("tail orbit-stabilizer check failed")
        full_orbit_count += 1
        category_distribution = Counter(
            category_by_coset[index] for index in orbit
        )
        residual_constituents = orbit & residual
        if residual_constituents:
            screened_constituents = orbit - residual
            wholly_residual = not screened_constituents
            homogeneous_weight = screen_row[
                "full_group_homogeneous_orbit_size"
            ]
            all_orbits.append(
                {
                    "saturation_status": (
                        "wholly_residual_stabilizer_orbit"
                        if wholly_residual
                        else "mixed_orbit_excluded_by_screened_representative"
                    ),
                    "canonical_full_orbit_gauge_coset_index": seed,
                    "canonical_full_orbit_tail_bits": gf2_apply_linear_map(
                        quotient_basis,
                        seed,
                    ),
                    "canonical_residual_gauge_coset_index": min(
                        residual_constituents
                    ),
                    "canonical_residual_tail_bits": gf2_apply_linear_map(
                        quotient_basis,
                        min(residual_constituents),
                    ),
                    "gauge_coset_orbit_size": len(orbit),
                    "tail_coset_stabilizer_order": fixing_elements,
                    "constituent_category_distribution": dict(
                        category_distribution
                    ),
                    "constituent_full_orbit_gauge_coset_indices": sorted(
                        orbit
                    ),
                    "constituent_input_residual_gauge_coset_indices": sorted(
                        residual_constituents
                    ),
                    "constituent_screened_nonresidual_gauge_coset_indices": (
                        sorted(screened_constituents)
                    ),
                    "input_residual_intersection_size": len(
                        residual_constituents
                    ),
                    "screened_nonresidual_constituent_count": len(
                        screened_constituents
                    ),
                    "input_residual_raw_tail_lift_count": (
                        len(residual_constituents) * (1 << GAUGE_RANK)
                    ),
                    "full_semidirect_raw_tail_orbit_size": (
                        len(orbit) * (1 << GAUGE_RANK)
                    ),
                    "full_filtered_gauge_coset_pair_orbit_size": (
                        len(orbit) * homogeneous_weight
                    ),
                    "full_raw_flag_tail_weight": (
                        len(orbit)
                        * (1 << GAUGE_RANK)
                        * homogeneous_weight
                    ),
                }
            )
        remaining.difference_update(orbit)

    if sum(
        row["input_residual_intersection_size"] for row in all_orbits
    ) != len(residual):
        raise RuntimeError("residual orbit coverage failed")
    wholly = [
        row
        for row in all_orbits
        if row["saturation_status"] == "wholly_residual_stabilizer_orbit"
    ]
    mixed = [
        row
        for row in all_orbits
        if row["saturation_status"]
        == "mixed_orbit_excluded_by_screened_representative"
    ]
    return all_orbits, {
        "input_residual_gauge_coset_count": len(residual),
        "full_tail_quotient_orbit_count": full_orbit_count,
        "full_orbits_intersecting_input_residual": len(all_orbits),
        "wholly_residual_stabilizer_orbit_count": len(wholly),
        "mixed_orbit_count_excluded_by_saturation": len(mixed),
        "input_residual_cosets_in_wholly_residual_orbits": sum(
            row["input_residual_intersection_size"] for row in wholly
        ),
        "input_residual_cosets_in_mixed_excluded_orbits": sum(
            row["input_residual_intersection_size"] for row in mixed
        ),
        "screened_nonresidual_cosets_in_mixed_orbits": sum(
            row["screened_nonresidual_constituent_count"] for row in mixed
        ),
        "surviving_full_semidirect_raw_tail_orbit_size_sum": sum(
            row["full_semidirect_raw_tail_orbit_size"] for row in wholly
        ),
        "surviving_full_filtered_gauge_coset_pair_orbit_size_sum": sum(
            row["full_filtered_gauge_coset_pair_orbit_size"] for row in wholly
        ),
        "surviving_full_raw_flag_tail_weight_sum": sum(
            row["full_raw_flag_tail_weight"] for row in wholly
        ),
        "elapsed_seconds": time.monotonic() - started,
    }


def process_one(screen_row: dict, q_stabilizer):
    started = time.monotonic()
    action_data = quotient_action_data(screen_row, q_stabilizer)
    orbit_rows, summary = classify_orbits(screen_row, action_data)
    return {
        "homogeneous_orbit_index": screen_row["homogeneous_orbit_index"],
        "q_representative": screen_row["q_representative"],
        "fixed_q_orbit_index": screen_row["fixed_q_orbit_index"],
        "homogeneous_signature": screen_row["signature"],
        "full_group_homogeneous_orbit_size": screen_row[
            "full_group_homogeneous_orbit_size"
        ],
        "homogeneous_stabilizer_order": screen_row[
            "homogeneous_stabilizer_order"
        ],
        "arrow_gauge_basis": list(action_data["gauge_basis"]),
        "tail_quotient_basis": list(action_data["quotient_basis"]),
        "tail_action": {
            "stabilizer_element_count": len(action_data["flag_stabilizer"]),
            "distinct_tail_action_count": action_data[
                "distinct_tail_action_count"
            ],
            "distinct_quotient_action_count": action_data[
                "distinct_quotient_action_count"
            ],
            "construction_seconds": action_data["elapsed_seconds"],
        },
        "residual_summary": summary,
        "residual_orbit_intersections": orbit_rows,
        "elapsed_seconds": time.monotonic() - started,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--screen", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    screen_path = resolve(args.screen)
    output_path = resolve(args.output)
    screen = json.loads(screen_path.read_text(encoding="utf-8"))
    selected = [
        row for row in screen["rows"] if row["residual_gauge_cosets"]
    ]
    if tuple(
        row["homogeneous_orbit_index"] for row in selected
    ) != EXPECTED_HOMOGENEOUS_INDICES:
        raise RuntimeError("P6 residual homogeneous indices changed")
    if sum(
        len(row["residual_gauge_cosets"]) for row in selected
    ) != EXPECTED_INPUT_RESIDUALS:
        raise RuntimeError("P6 residual count changed")
    if any(row["q_representative"] != Q_REPRESENTATIVE for row in selected):
        raise RuntimeError("a P6 residual left the q=2 slice")

    started = time.monotonic()
    q_started = time.monotonic()
    q_stabilizer = CONTEXT.q_stabilizer(
        Q_REPRESENTATIVE,
        (2, 3, 4),
    )
    q_seconds = time.monotonic() - q_started
    if len(q_stabilizer) != Q_STABILIZER_ORDER:
        raise RuntimeError("q=2 stabilizer order changed")
    rows = [process_one(row, q_stabilizer) for row in selected]
    orbit_rows = [
        orbit
        for row in rows
        for orbit in row["residual_orbit_intersections"]
    ]
    wholly = [
        orbit
        for orbit in orbit_rows
        if orbit["saturation_status"] == "wholly_residual_stabilizer_orbit"
    ]
    mixed = [
        orbit
        for orbit in orbit_rows
        if orbit["saturation_status"]
        == "mixed_orbit_excluded_by_screened_representative"
    ]
    aggregate = {
        "selected_homogeneous_orbit_count": len(rows),
        "input_residual_gauge_coset_count_before_stabilizer": sum(
            row["residual_summary"]["input_residual_gauge_coset_count"]
            for row in rows
        ),
        "full_orbits_intersecting_input_residual": len(orbit_rows),
        "wholly_residual_stabilizer_orbit_count": len(wholly),
        "mixed_orbit_count_excluded_by_saturation": len(mixed),
        "input_residual_cosets_in_wholly_residual_orbits": sum(
            orbit["input_residual_intersection_size"] for orbit in wholly
        ),
        "input_residual_cosets_in_mixed_excluded_orbits": sum(
            orbit["input_residual_intersection_size"] for orbit in mixed
        ),
        "screened_nonresidual_cosets_in_mixed_orbits": sum(
            orbit["screened_nonresidual_constituent_count"] for orbit in mixed
        ),
        "surviving_full_semidirect_raw_tail_orbit_size_sum": sum(
            orbit["full_semidirect_raw_tail_orbit_size"] for orbit in wholly
        ),
        "surviving_full_filtered_gauge_coset_pair_orbit_size_sum": sum(
            orbit["full_filtered_gauge_coset_pair_orbit_size"]
            for orbit in wholly
        ),
        "surviving_full_raw_flag_tail_weight_sum": sum(
            orbit["full_raw_flag_tail_weight"] for orbit in wholly
        ),
        "surviving_gauge_coset_orbit_size_distribution": dict(
            sorted(
                Counter(
                    orbit["gauge_coset_orbit_size"] for orbit in wholly
                ).items()
            )
        ),
        "surviving_tail_coset_stabilizer_order_distribution": dict(
            sorted(
                Counter(
                    orbit["tail_coset_stabilizer_order"] for orbit in wholly
                ).items()
            )
        ),
    }
    artifact = {
        "artifact": (
            "dimension19-direct4x2-p6-five-nonrepeated-residual-"
            "stabilizer-orbits-gf2"
        ),
        "status": "exact",
        "field": "GF(2)",
        "direct_arrows": list(ARROWS),
        "profile_index": 6,
        "source_tail_screen": str(screen_path.relative_to(ROOT)),
        "q_representative": Q_REPRESENTATIVE,
        "q_stabilizer_order": len(q_stabilizer),
        "q_stabilizer_construction_seconds": q_seconds,
        "aggregate": aggregate,
        "rows": rows,
        "elapsed_seconds": time.monotonic() - started,
        "peak_rss_mib": peak_rss_mib(),
        "program": str(Path(__file__).resolve().relative_to(ROOT)),
    }
    output_path.write_text(
        json.dumps(artifact, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "aggregate": aggregate,
                "elapsed_seconds": artifact["elapsed_seconds"],
                "peak_rss_mib": artifact["peak_rss_mib"],
            },
            indent=2,
            sort_keys=True,
        )
    )
    print(f"output: {output_path}")


if __name__ == "__main__":
    main()
