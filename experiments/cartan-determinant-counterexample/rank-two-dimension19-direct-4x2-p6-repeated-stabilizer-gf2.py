#!/usr/bin/env python3
"""Saturate repeated-pure P6 residuals by exact homogeneous stabilizers.

This stage is deliberately separate from the cheap screens.  A presentation
screened in one arrow basis excludes its complete homogeneous-stabilizer
orbit, so only stabilizer orbits wholly contained in the input residual set
survive.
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
    gf2_complement_basis,
    gf2_coordinates_in_basis,
    gf2_direct_sum_coordinate_lookup,
    gf2_dual_action_to_primal_columns,
    gf2_image_basis,
    gf2_inverse_columns,
    gf2_minimal_bipartite_relation_layers,
    gf2_primal_representatives_dual_to,
    gf2_standard_basis,
)


ARROWS = (4, 2)
Q_REPRESENTATIVE = 1
Q_ORBIT_SIZE = 45
Q_STABILIZER_ORDER = 2_688
TAIL_DIMENSION = 11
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


def signature_key(serialized) -> tuple:
    return deserialize_signature(serialized)


def dot(left: int, right: int) -> int:
    return (left & right).bit_count() & 1


def build_homogeneous_catalog(five_source: dict, uu_source: dict) -> dict:
    """Index all 585 exact repeated-pure homogeneous representatives."""

    catalog = {}
    for source_name, source in (
        ("five_normalized_anchors", five_source),
        ("all_equal_anchor", uu_source),
    ):
        for anchor in source["anchors"]:
            local_index = 0
            anchor_orbit_size = int(anchor["anchor_orbit_size"])
            for pair_row in anchor["quadratic_pair_orbits"]:
                for p_row in pair_row["p_orbits"]:
                    local_index += 1
                    serialized = p_row["tail"]["signature"]
                    key = signature_key(serialized)
                    if key in catalog:
                        raise RuntimeError("homogeneous signature is duplicated")
                    full_group_size = p_row.get("full_group_orbit_size")
                    if full_group_size is None:
                        full_group_size = (
                            Q_ORBIT_SIZE
                            * anchor_orbit_size
                            * int(p_row["normalized_flag_orbit_size"])
                        )
                    expected_from_orbits = (
                        Q_ORBIT_SIZE
                        * anchor_orbit_size
                        * int(p_row["normalized_flag_orbit_size"])
                    )
                    if int(full_group_size) != expected_from_orbits:
                        raise RuntimeError(
                            "homogeneous full-group weight is inconsistent"
                        )
                    catalog[key] = {
                        "source_name": source_name,
                        "anchor_name": anchor["anchor_name"],
                        "anchor_description": anchor["description"],
                        "anchor_orbit_size": anchor_orbit_size,
                        "homogeneous_orbit_index_within_anchor": local_index,
                        "signature": serialized,
                        "normalized_flag_orbit_size": int(
                            p_row["normalized_flag_orbit_size"]
                        ),
                        "full_group_homogeneous_orbit_size": int(
                            full_group_size
                        ),
                        "homogeneous_stabilizer_order": int(
                            p_row["homogeneous_stabilizer_order"]
                        ),
                    }
    if len(catalog) != 585:
        raise RuntimeError("expected 585 repeated-pure homogeneous signatures")
    return catalog


def iter_screen_rows(screen: dict):
    """Accept a flat cheap-screen artifact or rows nested by anchor."""

    if isinstance(screen.get("rows"), list):
        yield from screen["rows"]
        return
    if isinstance(screen.get("anchors"), list):
        for anchor in screen["anchors"]:
            for row in anchor.get("rows", ()):
                yield {
                    "anchor_name": anchor.get("anchor_name"),
                    **row,
                }
        return
    raise RuntimeError("unrecognized repeated-pure cheap-screen schema")


def normalized_screen_row(row: dict, catalog: dict) -> dict:
    serialized = row.get("signature", row.get("homogeneous_signature"))
    if serialized is None:
        raise RuntimeError("screen row lacks a homogeneous signature")
    catalog_row = catalog.get(signature_key(serialized))
    if catalog_row is None:
        raise RuntimeError("screen signature is absent from homogeneous catalog")
    if (
        row.get("anchor_name") is not None
        and row["anchor_name"] != catalog_row["anchor_name"]
    ):
        raise RuntimeError("screen anchor name disagrees with its signature")
    if (
        row.get("homogeneous_orbit_index") is not None
        and int(row["homogeneous_orbit_index"])
        != catalog_row["homogeneous_orbit_index_within_anchor"]
    ):
        raise RuntimeError("screen homogeneous index linkage failed")

    residuals = row.get("residual_gauge_cosets")
    if residuals is None and isinstance(row.get("cosets"), list):
        residuals = [
            {
                "gauge_coset_index": int(
                    coset["gauge_coset_index"]
                    if "gauge_coset_index" in coset
                    else coset["theory_source_gauge_coset_index"]
                ),
                "canonical_tail_bits": int(
                    coset["canonical_tail_bits"]
                ),
            }
            for coset in row["cosets"]
            if coset["category"] == "residual"
        ]
    if residuals is None:
        raise RuntimeError("screen row lacks residual gauge cosets or categories")
    if row.get("full_group_homogeneous_orbit_size") is not None and int(
        row["full_group_homogeneous_orbit_size"]
    ) != catalog_row["full_group_homogeneous_orbit_size"]:
        raise RuntimeError("screen homogeneous full-group weight changed")
    if row.get("homogeneous_stabilizer_order") is not None and int(
        row["homogeneous_stabilizer_order"]
    ) != catalog_row["homogeneous_stabilizer_order"]:
        raise RuntimeError("screen homogeneous stabilizer order changed")
    return {
        **row,
        **catalog_row,
        "signature": serialized,
        "residual_gauge_cosets": residuals,
    }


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
    quotient_basis = gf2_complement_basis(
        gf2_standard_basis(len(slots)),
        gauge_basis,
    )
    if len(slots) != TAIL_DIMENSION:
        raise RuntimeError("P6 tail dimension changed")
    if any(
        slot.degree != 2 or slot.target_degree != 4
        for slot in slots
    ):
        raise RuntimeError("P6 tail slots changed")
    expected_gauge = screen_row.get(
        "arrow_gauge_rank",
        screen_row.get("gauge_rank"),
    )
    expected_quotient = screen_row.get(
        "tail_quotient_dimension",
        screen_row.get(
            "tail_quotient_dimension_before_homogeneous_stabilizer"
        ),
    )
    if expected_gauge is not None and len(gauge_basis) != int(expected_gauge):
        raise RuntimeError("recomputed gauge rank disagrees with cheap screen")
    if (
        expected_quotient is not None
        and len(quotient_basis) != int(expected_quotient)
    ):
        raise RuntimeError("recomputed quotient dimension disagrees with screen")
    if screen_row.get("arrow_gauge_basis") is not None and list(
        gauge_basis
    ) != screen_row["arrow_gauge_basis"]:
        raise RuntimeError("recomputed gauge basis disagrees with cheap screen")
    if screen_row.get("tail_quotient_basis") is not None and list(
        quotient_basis
    ) != screen_row["tail_quotient_basis"]:
        raise RuntimeError("recomputed quotient basis disagrees with cheap screen")
    combined = (*gauge_basis, *quotient_basis)
    if len(gf2_canonical_basis(combined)) != TAIL_DIMENSION:
        raise RuntimeError("gauge and quotient bases do not split tail space")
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
    if [
        (
            row["start"],
            row["source_dimension"],
            row["target_dimension"],
        )
        for row in blocks
    ] != [(0, 6, 1), (1, 5, 1)]:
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
        raise RuntimeError(
            "recomputed homogeneous stabilizer has wrong order"
        )

    gauge_rank = len(context["gauge_basis"])
    quotient_dimension = len(context["quotient_basis"])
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
            >> gauge_rank
            for basis_vector in context["quotient_basis"]
        )
        if len(gf2_canonical_basis(quotient_action)) != quotient_dimension:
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
    gauge_rank = len(action_data["gauge_basis"])
    quotient_dimension = len(quotient_basis)
    residual_records = screen_row["residual_gauge_cosets"]
    residual = {
        int(row["gauge_coset_index"])
        for row in residual_records
    }
    if len(residual) != len(residual_records):
        raise RuntimeError("screen residual gauge indices are duplicated")
    if any(not 0 <= index < 1 << quotient_dimension for index in residual):
        raise RuntimeError("screen residual index lies outside quotient")
    for row in residual_records:
        index = int(row["gauge_coset_index"])
        expected_tail = gf2_apply_linear_map(quotient_basis, index)
        if int(row["canonical_tail_bits"]) != expected_tail:
            raise RuntimeError("screen residual tail is not its quotient lift")

    remaining = set(range(1 << quotient_dimension))
    orbit_rows = []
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
        residual_constituents = orbit & residual
        if residual_constituents:
            screened_constituents = orbit - residual
            wholly_residual = not screened_constituents
            homogeneous_weight = screen_row[
                "full_group_homogeneous_orbit_size"
            ]
            orbit_rows.append(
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
                    "constituent_full_orbit_gauge_coset_indices": sorted(orbit),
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
                        len(residual_constituents) * (1 << gauge_rank)
                    ),
                    "full_semidirect_raw_tail_orbit_size": (
                        len(orbit) * (1 << gauge_rank)
                    ),
                    "full_filtered_gauge_coset_pair_orbit_size": (
                        len(orbit) * homogeneous_weight
                    ),
                    "full_raw_flag_tail_weight": (
                        len(orbit)
                        * (1 << gauge_rank)
                        * homogeneous_weight
                    ),
                }
            )
        remaining.difference_update(orbit)

    if sum(
        row["input_residual_intersection_size"] for row in orbit_rows
    ) != len(residual):
        raise RuntimeError("residual stabilizer-orbit coverage failed")
    wholly = [
        row
        for row in orbit_rows
        if row["saturation_status"] == "wholly_residual_stabilizer_orbit"
    ]
    mixed = [
        row
        for row in orbit_rows
        if row["saturation_status"]
        == "mixed_orbit_excluded_by_screened_representative"
    ]
    homogeneous_weight = screen_row["full_group_homogeneous_orbit_size"]
    return orbit_rows, {
        "input_residual_gauge_coset_count": len(residual),
        "input_residual_full_filtered_pair_weight": (
            len(residual) * homogeneous_weight
        ),
        "input_residual_full_raw_flag_tail_weight": (
            len(residual) * (1 << gauge_rank) * homogeneous_weight
        ),
        "full_tail_quotient_orbit_count": full_orbit_count,
        "full_orbits_intersecting_input_residual": len(orbit_rows),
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
        "anchor_name": screen_row["anchor_name"],
        "anchor_description": screen_row["anchor_description"],
        "homogeneous_orbit_index_within_anchor": screen_row[
            "homogeneous_orbit_index_within_anchor"
        ],
        "homogeneous_signature": screen_row["signature"],
        "normalized_flag_orbit_size": screen_row[
            "normalized_flag_orbit_size"
        ],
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


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--screen", required=True, type=Path)
    parser.add_argument("--five-homogeneous", required=True, type=Path)
    parser.add_argument("--uu-homogeneous", required=True, type=Path)
    parser.add_argument("--limit", type=int)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    screen_path = resolve(args.screen)
    five_path = resolve(args.five_homogeneous)
    uu_path = resolve(args.uu_homogeneous)
    output_path = resolve(args.output)
    screen = json.loads(screen_path.read_text(encoding="utf-8"))
    five_source = json.loads(five_path.read_text(encoding="utf-8"))
    uu_source = json.loads(uu_path.read_text(encoding="utf-8"))
    catalog = build_homogeneous_catalog(five_source, uu_source)
    all_screen_rows = [
        normalized_screen_row(row, catalog)
        for row in iter_screen_rows(screen)
    ]
    if len({signature_key(row["signature"]) for row in all_screen_rows}) != len(
        all_screen_rows
    ):
        raise RuntimeError("cheap screen repeats a homogeneous signature")
    selected = [
        row for row in all_screen_rows if row["residual_gauge_cosets"]
    ]
    if args.limit is not None:
        selected = selected[: args.limit]

    started = time.monotonic()
    q_started = time.monotonic()
    q_stabilizer = CONTEXT.q_stabilizer(
        Q_REPRESENTATIVE,
        (2, 3, 4),
    )
    q_seconds = time.monotonic() - q_started
    if len(q_stabilizer) != Q_STABILIZER_ORDER:
        raise RuntimeError("repeated-pure q stabilizer order changed")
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
        "screen_homogeneous_orbit_count": len(all_screen_rows),
        "selected_homogeneous_orbit_count": len(rows),
        "complete": args.limit is None,
        "input_residual_gauge_coset_count_before_stabilizer": sum(
            row["residual_summary"]["input_residual_gauge_coset_count"]
            for row in rows
        ),
        "input_residual_full_filtered_pair_weight": sum(
            row["residual_summary"][
                "input_residual_full_filtered_pair_weight"
            ]
            for row in rows
        ),
        "input_residual_full_raw_flag_tail_weight": sum(
            row["residual_summary"][
                "input_residual_full_raw_flag_tail_weight"
            ]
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
    elapsed = time.monotonic() - started
    artifact = {
        "artifact": (
            "dimension19-direct4x2-P6-repeated-pure-residual-"
            "homogeneous-stabilizer-saturation-gf2"
        ),
        "status": "exact" if args.limit is None else "pilot",
        "field": "GF(2)",
        "direct_arrows": list(ARROWS),
        "profile_index": 6,
        "source_tail_screen": str(screen_path.relative_to(ROOT)),
        "source_five_anchor_homogeneous": str(five_path.relative_to(ROOT)),
        "source_uu_homogeneous": str(uu_path.relative_to(ROOT)),
        "q_representative": Q_REPRESENTATIVE,
        "q_stabilizer_order": len(q_stabilizer),
        "q_stabilizer_construction_seconds": q_seconds,
        "aggregate": aggregate,
        "rows": rows,
        "elapsed_seconds": elapsed,
        "empirical_projected_seconds": (
            elapsed
            if args.limit is None or not rows
            else q_seconds
            + (elapsed - q_seconds)
            * (
                sum(
                    bool(row["residual_gauge_cosets"])
                    for row in all_screen_rows
                )
                / len(rows)
            )
        ),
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
                "empirical_projected_seconds": artifact[
                    "empirical_projected_seconds"
                ],
                "peak_rss_mib": artifact["peak_rss_mib"],
            },
            indent=2,
            sort_keys=True,
        )
    )
    print(f"output: {output_path}")


if __name__ == "__main__":
    main()
