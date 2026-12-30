#!/usr/bin/env python3
"""Exact stabilizer quotient of the direct-(4,2) P8 rank-four residuals.

The input tail screen supplies 498 residual arrow-gauge cosets on homogeneous
orbits 41--49.  This program reconstructs each exact homogeneous stabilizer,
derives its linear action on quadratic-to-quartic tails, descends that action
through the five-dimensional cubic-arrow gauge, and classifies the residual
cosets into exact stabilizer orbits.
"""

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
Q_REPRESENTATIVE = 1
Q_STABILIZER_ORDER = 2688
TAIL_DIMENSION = 12
GAUGE_RANK = 5
QUOTIENT_DIMENSION = 7
EXPECTED_RESIDUAL_COSETS = 498
EXPECTED_HOMOGENEOUS_INDICES = tuple(range(41, 50))
ZERO_LAYER = ((), ())
CONTEXT = GF2BipartiteCubicLineContext(ARROWS)

Layer = tuple[tuple[int, ...], tuple[int, ...]]
Signature = tuple[Layer, ...]


def peak_rss_mib() -> float:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


def resolve(path: Path) -> Path:
    return (path if path.is_absolute() else ROOT / path).resolve()


def deserialize_signature(serialized) -> Signature:
    return tuple(
        (tuple(layer[0]), tuple(layer[1]))
        for layer in serialized
    )


def dot(left: int, right: int) -> int:
    return (left & right).bit_count() & 1


def load_inputs(homogeneous_path: Path, screen_path: Path):
    homogeneous = json.loads(homogeneous_path.read_text(encoding="utf-8"))
    screen = json.loads(screen_path.read_text(encoding="utf-8"))
    homogeneous_by_index = {
        row["homogeneous_orbit_index"]: row
        for row in homogeneous["homogeneous_orbits"]
    }
    screen_by_index = {}
    for row in screen["rows"]:
        label = row["label"]
        if not label.startswith("homogeneous_orbit_"):
            continue
        index = int(label.rsplit("_", 1)[1])
        screen_by_index[index] = row

    indices = tuple(sorted(screen_by_index))
    if indices != EXPECTED_HOMOGENEOUS_INDICES:
        raise RuntimeError("rank-four tail screen does not cover orbits 41--49")
    if not set(indices) <= set(homogeneous_by_index):
        raise RuntimeError("tail screen references an unknown homogeneous orbit")
    residual_count = sum(
        len(screen_by_index[index]["residual_gauge_cosets"])
        for index in indices
    )
    if residual_count != EXPECTED_RESIDUAL_COSETS:
        raise RuntimeError("rank-four residual count changed")
    return homogeneous, screen, homogeneous_by_index, screen_by_index


def tail_context(signature: Signature, homogeneous_row: dict, screen_row: dict):
    full_signature = (CONTEXT.h1, *signature, ZERO_LAYER)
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
    quotient_basis = tuple(homogeneous_row["tail"]["tail_quotient_basis"])
    if len(slots) != TAIL_DIMENSION:
        raise RuntimeError("P8 tail dimension changed")
    if any(
        slot.degree != 2
        or slot.start != 1
        or slot.target_degree != 4
        for slot in slots
    ):
        raise RuntimeError("P8 tail slots changed")
    if len(gauge_basis) != GAUGE_RANK:
        raise RuntimeError("P8 arrow-gauge rank changed")
    if len(quotient_basis) != QUOTIENT_DIMENSION:
        raise RuntimeError("P8 tail quotient dimension changed")
    if list(gauge_basis) != screen_row["arrow_gauge_basis"]:
        raise RuntimeError("reconstructed gauge basis disagrees with tail screen")
    if list(quotient_basis) != screen_row["tail_quotient_basis"]:
        raise RuntimeError("homogeneous and tail-screen quotient bases disagree")
    if list(gauge_basis) != homogeneous_row["tail"]["arrow_gauge_basis"]:
        raise RuntimeError("homogeneous and tail-screen gauge bases disagree")
    combined = (*gauge_basis, *quotient_basis)
    if len(gf2_canonical_basis(combined)) != TAIL_DIMENSION:
        raise RuntimeError("gauge and quotient bases do not split tail space")
    return {
        "full_signature": full_signature,
        "minimal": minimal,
        "slots": slots,
        "gauge_basis": gauge_basis,
        "quotient_basis": quotient_basis,
        "coordinate_lookup": gf2_direct_sum_coordinate_lookup(combined),
    }


def tail_blocks(context: dict):
    """Recover the deterministic relation-to-quartic blocks of the tail box."""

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
        raise RuntimeError("tail blocks do not cover the P8 tail coordinates")
    if len(blocks) != 1 or blocks[0]["start"] != 1:
        raise RuntimeError("P8 should have one start-one tail block")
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


def induced_tail_action_columns(gu, gv, blocks) -> tuple[int, ...]:
    """Transport a tail as target-action times tail times relation-inverse."""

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


def quotient_action_data(
    signature: Signature,
    homogeneous_row: dict,
    screen_row: dict,
    q_stabilizer,
) -> dict:
    started = time.monotonic()
    context = tail_context(signature, homogeneous_row, screen_row)
    blocks = tail_blocks(context)
    flag_stabilizer = tuple(
        (gu, gv, actions)
        for gu, gv, actions in q_stabilizer
        if CONTEXT.transform_signature(signature, actions) == signature
    )
    if len(flag_stabilizer) != homogeneous_row["homogeneous_stabilizer_order"]:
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
            raise RuntimeError("induced tail-quotient action is singular")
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


def classify_residual_orbits(
    homogeneous_row: dict,
    screen_row: dict,
    action_data: dict,
) -> tuple[list[dict], dict]:
    started = time.monotonic()
    quotient_basis = action_data["quotient_basis"]
    residual_records = {
        row["gauge_coset_index"]: row
        for row in screen_row["residual_gauge_cosets"]
    }
    residual = set(residual_records)
    if len(residual) != len(screen_row["residual_gauge_cosets"]):
        raise RuntimeError("tail screen duplicated a residual gauge coset")
    for coordinates, row in residual_records.items():
        if row["canonical_tail_bits"] != gf2_apply_linear_map(
            quotient_basis,
            coordinates,
        ):
            raise RuntimeError("tail screen has inconsistent canonical tail bits")
        if row["top_side_mask"] != 0:
            raise RuntimeError("rank-four residual has a nonzero top-side mask")

    # The positive-arrow-weight screen is basis-dependent, so its residual
    # subset need not be invariant under the homogeneous stabilizer.  Compute
    # the genuine orbits on all quotient cosets, then intersect them with the
    # supplied residual records.  A mixed orbit is excluded because one of its
    # isomorphic representatives already passed a sufficient screen.
    remaining = set(range(1 << QUOTIENT_DIMENSION))
    rows = []
    full_quotient_orbit_count = 0
    while remaining:
        seed = min(remaining)
        orbit = {
            gf2_apply_linear_map(action, seed)
            for action in action_data["quotient_actions"]
        }
        if not orbit <= set(range(1 << QUOTIENT_DIMENSION)):
            raise RuntimeError("tail quotient action left its ambient space")
        fixing_elements = sum(
            gf2_apply_linear_map(action, seed) == seed
            for action in action_data["quotient_actions"]
        )
        stabilizer_order = len(action_data["flag_stabilizer"])
        if len(orbit) * fixing_elements != stabilizer_order:
            raise RuntimeError("residual tail orbit-stabilizer check failed")
        full_quotient_orbit_count += 1
        residual_constituents = orbit & residual
        screened_constituents = orbit - residual
        if not residual_constituents:
            remaining.difference_update(orbit)
            continue
        homogeneous_weight = homogeneous_row["full_group_orbit_size"]
        wholly_residual = not screened_constituents
        canonical_residual = min(residual_constituents)
        rows.append(
            {
                "residual_orbit_intersection_index_within_homogeneous_orbit": (
                    len(rows) + 1
                ),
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
                "canonical_residual_gauge_coset_index": canonical_residual,
                "canonical_residual_tail_bits": gf2_apply_linear_map(
                    quotient_basis,
                    canonical_residual,
                ),
                "gauge_coset_orbit_size": len(orbit),
                "input_residual_intersection_size": len(
                    residual_constituents
                ),
                "screened_nonresidual_constituent_count": len(
                    screened_constituents
                ),
                "tail_coset_stabilizer_order": fixing_elements,
                "constituent_full_orbit_gauge_coset_indices": sorted(orbit),
                "constituent_input_residual_gauge_coset_indices": sorted(
                    residual_constituents
                ),
                "constituent_screened_nonresidual_gauge_coset_indices": sorted(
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
        row["input_residual_intersection_size"] for row in rows
    ) != len(residual):
        raise RuntimeError("residual orbit coverage failed")
    wholly_residual_rows = [
        row
        for row in rows
        if row["saturation_status"] == "wholly_residual_stabilizer_orbit"
    ]
    mixed_rows = [
        row
        for row in rows
        if row["saturation_status"]
        == "mixed_orbit_excluded_by_screened_representative"
    ]
    return rows, {
        "input_residual_gauge_coset_count": len(residual),
        "full_tail_quotient_orbit_count": full_quotient_orbit_count,
        "full_orbits_intersecting_input_residual": len(rows),
        "wholly_residual_stabilizer_orbit_count": len(wholly_residual_rows),
        "mixed_orbit_count_excluded_by_saturation": len(mixed_rows),
        "input_residual_cosets_in_wholly_residual_orbits": sum(
            row["input_residual_intersection_size"]
            for row in wholly_residual_rows
        ),
        "input_residual_cosets_in_mixed_excluded_orbits": sum(
            row["input_residual_intersection_size"] for row in mixed_rows
        ),
        "screened_nonresidual_cosets_in_mixed_orbits": sum(
            row["screened_nonresidual_constituent_count"] for row in mixed_rows
        ),
        "intersecting_full_orbit_size_distribution": dict(
            sorted(
                Counter(
                    row["gauge_coset_orbit_size"] for row in rows
                ).items()
            )
        ),
        "residual_intersection_size_distribution": dict(
            sorted(
                Counter(
                    row["input_residual_intersection_size"] for row in rows
                ).items()
            )
        ),
        "tail_coset_stabilizer_order_distribution": dict(
            sorted(
                Counter(
                    row["tail_coset_stabilizer_order"] for row in rows
                ).items()
            )
        ),
        "input_residual_raw_tail_lift_count": sum(
            row["input_residual_raw_tail_lift_count"] for row in rows
        ),
        "full_semidirect_raw_tail_orbit_size_sum": sum(
            row["full_semidirect_raw_tail_orbit_size"] for row in rows
        ),
        "full_filtered_gauge_coset_pair_orbit_size_sum": sum(
            row["full_filtered_gauge_coset_pair_orbit_size"] for row in rows
        ),
        "full_raw_flag_tail_weight_sum": sum(
            row["full_raw_flag_tail_weight"] for row in rows
        ),
        "elapsed_seconds": time.monotonic() - started,
    }


def construct_q_stabilizer():
    started = time.monotonic()
    stabilizer = CONTEXT.q_stabilizer(
        Q_REPRESENTATIVE,
        (2, 3, 4),
    )
    if len(stabilizer) != Q_STABILIZER_ORDER:
        raise RuntimeError("realized P8 cubic stabilizer order changed")
    return stabilizer, time.monotonic() - started


def process_one(
    index: int,
    homogeneous_row: dict,
    screen_row: dict,
    q_stabilizer,
) -> dict:
    started = time.monotonic()
    signature = deserialize_signature(homogeneous_row["signature"])
    action_data = quotient_action_data(
        signature,
        homogeneous_row,
        screen_row,
        q_stabilizer,
    )
    orbit_rows, summary = classify_residual_orbits(
        homogeneous_row,
        screen_row,
        action_data,
    )
    return {
        "homogeneous_orbit_index": index,
        "homogeneous_signature": homogeneous_row["signature"],
        "full_group_homogeneous_orbit_size": homogeneous_row[
            "full_group_orbit_size"
        ],
        "homogeneous_stabilizer_order": homogeneous_row[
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


def header(
    homogeneous_path: Path,
    screen_path: Path,
    q_stabilizer_seconds: float,
) -> dict:
    return {
        "artifact": (
            "dimension19-direct4x2-p8-rank4-residual-stabilizer-orbits-gf2"
        ),
        "field": "GF(2)",
        "direct_arrows": list(ARROWS),
        "profile_index": 8,
        "source_homogeneous_artifact": str(homogeneous_path.relative_to(ROOT)),
        "source_rank4_tail_screen": str(screen_path.relative_to(ROOT)),
        "selected_homogeneous_orbit_indices": list(
            EXPECTED_HOMOGENEOUS_INDICES
        ),
        "q_representative": Q_REPRESENTATIVE,
        "q_stabilizer_order": Q_STABILIZER_ORDER,
        "q_stabilizer_construction_seconds": q_stabilizer_seconds,
    }


def run_pilot(
    homogeneous_path: Path,
    screen_path: Path,
    gate_seconds: float,
) -> dict:
    started = time.monotonic()
    (
        _homogeneous,
        _screen,
        homogeneous_by_index,
        screen_by_index,
    ) = load_inputs(homogeneous_path, screen_path)
    q_stabilizer, q_seconds = construct_q_stabilizer()
    pilot_index = EXPECTED_HOMOGENEOUS_INDICES[0]
    row = process_one(
        pilot_index,
        homogeneous_by_index[pilot_index],
        screen_by_index[pilot_index],
        q_stabilizer,
    )
    projected_seconds = q_seconds + row["elapsed_seconds"] * len(
        EXPECTED_HOMOGENEOUS_INDICES
    )
    result = header(homogeneous_path, screen_path, q_seconds)
    result.update(
        {
            "status": "bounded_rank4_residual_stabilizer_pilot",
            "pilot_homogeneous_orbit_index": pilot_index,
            "pilot_row": row,
            "projection": {
                "gate_seconds": gate_seconds,
                "projected_full_elapsed_seconds": projected_seconds,
                "passes_gate": projected_seconds <= gate_seconds,
            },
            "elapsed_seconds": time.monotonic() - started,
            "peak_rss_mib": peak_rss_mib(),
        }
    )
    return result


def run_full(
    homogeneous_path: Path,
    screen_path: Path,
    pilot_path: Path,
    gate_seconds: float,
) -> dict:
    pilot = json.loads(pilot_path.read_text(encoding="utf-8"))
    projection = pilot["projection"]["projected_full_elapsed_seconds"]
    if projection > gate_seconds:
        raise RuntimeError(
            f"pilot projection {projection:.3f}s exceeds {gate_seconds:.3f}s gate"
        )

    started = time.monotonic()
    (
        _homogeneous,
        _screen,
        homogeneous_by_index,
        screen_by_index,
    ) = load_inputs(homogeneous_path, screen_path)
    q_stabilizer, q_seconds = construct_q_stabilizer()
    rows = [
        process_one(
            index,
            homogeneous_by_index[index],
            screen_by_index[index],
            q_stabilizer,
        )
        for index in EXPECTED_HOMOGENEOUS_INDICES
    ]

    residual_count = sum(
        row["residual_summary"]["input_residual_gauge_coset_count"]
        for row in rows
    )
    if residual_count != EXPECTED_RESIDUAL_COSETS:
        raise RuntimeError("full residual stabilizer coverage changed")
    all_orbits = [
        orbit
        for row in rows
        for orbit in row["residual_orbit_intersections"]
    ]
    wholly_residual_orbits = [
        orbit
        for orbit in all_orbits
        if orbit["saturation_status"] == "wholly_residual_stabilizer_orbit"
    ]
    mixed_orbits = [
        orbit
        for orbit in all_orbits
        if orbit["saturation_status"]
        == "mixed_orbit_excluded_by_screened_representative"
    ]
    aggregate = {
        "selected_homogeneous_orbit_count": len(rows),
        "input_residual_gauge_coset_count_before_stabilizer": residual_count,
        "full_orbits_intersecting_input_residual": len(all_orbits),
        "wholly_residual_stabilizer_orbit_count": len(
            wholly_residual_orbits
        ),
        "mixed_orbit_count_excluded_by_saturation": len(mixed_orbits),
        "input_residual_cosets_in_wholly_residual_orbits": sum(
            orbit["input_residual_intersection_size"]
            for orbit in wholly_residual_orbits
        ),
        "input_residual_cosets_in_mixed_excluded_orbits": sum(
            orbit["input_residual_intersection_size"]
            for orbit in mixed_orbits
        ),
        "screened_nonresidual_cosets_in_mixed_orbits": sum(
            orbit["screened_nonresidual_constituent_count"]
            for orbit in mixed_orbits
        ),
        "surviving_full_semidirect_raw_tail_orbit_size_sum": sum(
            orbit["full_semidirect_raw_tail_orbit_size"]
            for orbit in wholly_residual_orbits
        ),
        "surviving_full_filtered_gauge_coset_pair_orbit_size_sum": sum(
            orbit["full_filtered_gauge_coset_pair_orbit_size"]
            for orbit in wholly_residual_orbits
        ),
        "surviving_full_raw_flag_tail_weight_sum": sum(
            orbit["full_raw_flag_tail_weight"]
            for orbit in wholly_residual_orbits
        ),
        "surviving_full_pair_orbit_size_distribution": dict(
            sorted(
                Counter(
                    orbit["full_filtered_gauge_coset_pair_orbit_size"]
                    for orbit in wholly_residual_orbits
                ).items()
            )
        ),
        "surviving_full_raw_flag_tail_weight_distribution": dict(
            sorted(
                Counter(
                    orbit["full_raw_flag_tail_weight"]
                    for orbit in wholly_residual_orbits
                ).items()
            )
        ),
        "surviving_tail_coset_stabilizer_order_distribution": dict(
            sorted(
                Counter(
                    orbit["tail_coset_stabilizer_order"]
                    for orbit in wholly_residual_orbits
                ).items()
            )
        ),
        "intersecting_full_orbit_size_distribution": dict(
            sorted(
                Counter(
                    orbit["gauge_coset_orbit_size"] for orbit in all_orbits
                ).items()
            )
        ),
        "residual_intersection_size_distribution": dict(
            sorted(
                Counter(
                    orbit["input_residual_intersection_size"]
                    for orbit in all_orbits
                ).items()
            )
        ),
        "tail_coset_stabilizer_order_distribution": dict(
            sorted(
                Counter(
                    orbit["tail_coset_stabilizer_order"]
                    for orbit in all_orbits
                ).items()
            )
        ),
        "input_residual_raw_tail_lift_count_on_homogeneous_representatives": sum(
            orbit["input_residual_raw_tail_lift_count"]
            for orbit in all_orbits
        ),
        "full_semidirect_raw_tail_orbit_size_sum_over_intersecting_orbits": sum(
            orbit["full_semidirect_raw_tail_orbit_size"]
            for orbit in all_orbits
        ),
        "full_filtered_gauge_coset_pair_orbit_size_sum": sum(
            orbit["full_filtered_gauge_coset_pair_orbit_size"]
            for orbit in all_orbits
        ),
        "full_raw_flag_tail_weight_sum": sum(
            orbit["full_raw_flag_tail_weight"] for orbit in all_orbits
        ),
        "coverage_by_homogeneous_orbit": {
            str(row["homogeneous_orbit_index"]): {
                "input_residual_gauge_cosets": row["residual_summary"][
                    "input_residual_gauge_coset_count"
                ],
                "full_orbits_intersecting_input_residual": row[
                    "residual_summary"
                ]["full_orbits_intersecting_input_residual"],
                "wholly_residual_stabilizer_orbits": row["residual_summary"][
                    "wholly_residual_stabilizer_orbit_count"
                ],
                "input_residual_cosets_in_wholly_residual_orbits": row[
                    "residual_summary"
                ]["input_residual_cosets_in_wholly_residual_orbits"],
                "mixed_orbits_excluded_by_saturation": row[
                    "residual_summary"
                ][
                    "mixed_orbit_count_excluded_by_saturation"
                ],
                "input_residual_cosets_in_mixed_excluded_orbits": row[
                    "residual_summary"
                ]["input_residual_cosets_in_mixed_excluded_orbits"],
            }
            for row in rows
        },
    }
    if (
        aggregate[
            "input_residual_raw_tail_lift_count_on_homogeneous_representatives"
        ]
        != EXPECTED_RESIDUAL_COSETS * (1 << GAUGE_RANK)
    ):
        raise RuntimeError("raw-tail lift of residual gauge cosets does not close")

    result = header(homogeneous_path, screen_path, q_seconds)
    result.update(
        {
            "status": "exact_rank4_residual_stabilizer_classification",
            "pilot_input": str(pilot_path.relative_to(ROOT)),
            "pilot_projected_full_elapsed_seconds": projection,
            "aggregate": aggregate,
            "rows": rows,
            "elapsed_seconds": time.monotonic() - started,
            "peak_rss_mib": peak_rss_mib(),
        }
    )
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("pilot", "full"), required=True)
    parser.add_argument("--homogeneous", type=Path, required=True)
    parser.add_argument("--tail-screen", type=Path, required=True)
    parser.add_argument("--pilot-input", type=Path)
    parser.add_argument("--gate-seconds", type=float, default=600.0)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.mode == "full" and args.pilot_input is None:
        parser.error("--pilot-input is required in full mode")

    homogeneous_path = resolve(args.homogeneous)
    screen_path = resolve(args.tail_screen)
    output_path = resolve(args.output)
    if args.mode == "pilot":
        result = run_pilot(
            homogeneous_path,
            screen_path,
            args.gate_seconds,
        )
    else:
        result = run_full(
            homogeneous_path,
            screen_path,
            resolve(args.pilot_input),
            args.gate_seconds,
        )
    output_path.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "output": str(output_path.relative_to(ROOT)),
                "status": result["status"],
                "projection": result.get("projection"),
                "aggregate": result.get("aggregate"),
                "elapsed_seconds": result["elapsed_seconds"],
                "peak_rss_mib": result["peak_rss_mib"],
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
