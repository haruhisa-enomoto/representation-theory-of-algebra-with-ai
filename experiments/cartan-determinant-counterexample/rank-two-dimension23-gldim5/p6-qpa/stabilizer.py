#!/usr/bin/env python3
"""Exact homogeneous-stabilizer quotient of the D23 P6 GF(2) tail cover."""

from __future__ import annotations

import argparse
import collections
import json
import shlex
import sys
import time
from functools import lru_cache
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_apply_linear_map,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_canonical_basis,
    gf2_complement_basis,
    gf2_coordinates_in_basis,
    gf2_image_basis,
    gf2_inverse_columns,
    gf2_invertible_column_matrices,
    gf2_minimal_bipartite_relation_layers,
    gf2_span,
    gf2_standard_basis,
    gf2_tensor_endomorphism_columns,
    gf2_transpose_columns,
)


ARROWS = (3, 2)
FULL_GROUP_ORDER = 1008
EXPECTED_STABILIZER_ORDER = 16
EXPECTED_RESIDUAL_COVER_CLASSES = 32
HOMOGENEOUS_ORBIT = 2


def deserialize_signature(serialized):
    return tuple(
        (
            tuple(int(value) for value in layer["h0_basis"]),
            tuple(int(value) for value in layer["h1_basis"]),
        )
        for layer in serialized
    )


def tensor_columns(*factors):
    answer = tuple(factors[0])
    for factor in factors[1:]:
        answer = gf2_tensor_endomorphism_columns(answer, factor)
    return answer


@lru_cache(maxsize=None)
def action_columns(g0, g1, start, degree):
    factors = []
    vertex = start
    for _ in range(degree):
        factors.append(g0 if vertex == 0 else g1)
        vertex = 1 - vertex
    return tensor_columns(*factors)


def inverse_transpose(columns):
    return gf2_transpose_columns(gf2_inverse_columns(columns))


def transform_signature(signature, g0, g1):
    return tuple(
        (
            gf2_image_basis(
                action_columns(g0, g1, 0, degree),
                layer[0],
            ),
            gf2_image_basis(
                action_columns(g0, g1, 1, degree),
                layer[1],
            ),
        )
        for degree, layer in enumerate(signature, start=1)
    )


def restricted_action(ambient_columns, basis):
    return tuple(
        gf2_coordinates_in_basis(
            gf2_apply_linear_map(ambient_columns, vector),
            basis,
        )
        for vector in basis
    )


def dot(left, right):
    return (left & right).bit_count() & 1


def transform_tail(tail, g0, g1, signature, minimal, slots):
    """Transport all tail blocks under a stabilizer of ``signature``."""

    primal0 = inverse_transpose(g0)
    primal1 = inverse_transpose(g1)
    slot_lookup = {
        (
            slot.degree,
            slot.start,
            slot.relation_index,
            slot.target_index,
        ): index
        for index, slot in enumerate(slots)
    }
    block_keys = sorted({(slot.degree, slot.start) for slot in slots})
    transformed = 0
    for degree, start in block_keys:
        relations = minimal[degree - 1][start]
        target_degree = degree + 2
        target_dual = signature[target_degree - 1][start]
        relation_action = restricted_action(
            action_columns(primal0, primal1, start, degree),
            relations,
        )
        target_action = restricted_action(
            action_columns(g0, g1, start, target_degree),
            target_dual,
        )
        relation_inverse = gf2_inverse_columns(relation_action)
        target_inverse = gf2_inverse_columns(target_action)
        target_dimension = len(target_dual)
        for relation_index in range(len(relations)):
            relation_preimage = relation_inverse[relation_index]
            for target_index in range(target_dimension):
                target_preimage = target_inverse[target_index]
                value = 0
                for old_relation_index in range(len(relations)):
                    if not relation_preimage >> old_relation_index & 1:
                        continue
                    row = 0
                    for old_target_index in range(target_dimension):
                        slot_index = slot_lookup[
                            (
                                degree,
                                start,
                                old_relation_index,
                                old_target_index,
                            )
                        ]
                        if tail >> slot_index & 1:
                            row |= 1 << old_target_index
                    value ^= dot(row, target_preimage)
                if value:
                    transformed_slot = slot_lookup[
                        (degree, start, relation_index, target_index)
                    ]
                    transformed |= 1 << transformed_slot
    return transformed


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cost", required=True, type=Path)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    started = time.monotonic()
    cost = json.loads(args.cost.read_text())
    census = json.loads(args.census.read_text())
    profile = cost["profiles"][0]
    source_orbit = profile["orbit_representatives"][
        HOMOGENEOUS_ORBIT - 1
    ]
    signature_nonzero = deserialize_signature(source_orbit["signature"])
    signature = (*signature_nonzero, ((), ()))
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    slots = gf2_bipartite_tail_slots(
        signature,
        minimal,
        ARROWS,
        relation_degrees=(2, 3),
    )
    gauge = gf2_bipartite_arrow_lift_gauge_basis(
        signature,
        ARROWS,
        slots,
    )
    complement = gf2_complement_basis(
        gf2_standard_basis(len(slots)),
        gauge,
    )
    translations = frozenset(gf2_span(gauge))
    cover = tuple(sorted(gf2_span(complement)))
    cover_set = frozenset(cover)
    if (
        len(slots) != 13
        or len(gauge) != 4
        or len(complement) != 9
        or len(translations) * len(cover) != 1 << len(slots)
    ):
        raise RuntimeError("the reconstructed P6 orbit-2 gauge cover changed")

    full_group = tuple(
        (tuple(g0), tuple(g1))
        for g0 in gf2_invertible_column_matrices(ARROWS[0])
        for g1 in gf2_invertible_column_matrices(ARROWS[1])
    )
    if len(full_group) != FULL_GROUP_ORDER:
        raise RuntimeError("the full arrow-change group order changed")
    stabilizer = tuple(
        (g0, g1)
        for g0, g1 in full_group
        if transform_signature(signature_nonzero, g0, g1)
        == signature_nonzero
    )
    if len(stabilizer) != EXPECTED_STABILIZER_ORDER:
        raise RuntimeError("the P6 orbit-2 homogeneous stabilizer changed")

    tail_block_keys = {(slot.degree, slot.start) for slot in slots}
    primal_checks = []
    for g0, g1 in stabilizer:
        primal0 = inverse_transpose(g0)
        primal1 = inverse_transpose(g1)
        for degree, layer in enumerate(minimal, start=1):
            for start in (0, 1):
                if (degree, start) not in tail_block_keys:
                    continue
                transformed_layer = gf2_image_basis(
                    action_columns(primal0, primal1, start, degree),
                    layer[start],
                )
                primal_checks.append(transformed_layer == layer[start])
    if not all(primal_checks):
        raise RuntimeError("the stabilizer did not preserve minimal relations")

    def project_to_cover(tail):
        representatives = [
            tail ^ translation
            for translation in translations
            if tail ^ translation in cover_set
        ]
        if len(representatives) != 1:
            raise RuntimeError("tail did not have a unique cover representative")
        return representatives[0]

    raw_actions = []
    actions = []
    for g0, g1 in stabilizer:
        transformed_gauge = gf2_canonical_basis(
            transform_tail(vector, g0, g1, signature, minimal, slots)
            for vector in gauge
        )
        if transformed_gauge != gauge:
            raise RuntimeError("the homogeneous stabilizer moved the gauge")
        raw_action = tuple(
            transform_tail(
                1 << coordinate,
                g0,
                g1,
                signature,
                minimal,
                slots,
            )
            for coordinate in range(len(slots))
        )
        raw_actions.append(raw_action)
        actions.append(
            tuple(
                project_to_cover(
                    gf2_apply_linear_map(raw_action, representative)
                )
                for representative in cover
            )
        )
    if any(set(action) != cover_set for action in actions):
        raise RuntimeError("an induced action is not a cover permutation")

    orbit_row = census["orbit_rows"][HOMOGENEOUS_ORBIT - 1]
    if (
        orbit_row["homogeneous_orbit"] != HOMOGENEOUS_ORBIT
        or orbit_row["homogeneous_stabilizer_size"]
        != EXPECTED_STABILIZER_ORDER
    ):
        raise RuntimeError("the source census orbit order changed")
    category_by_tail = {tail: "dimension_below_23" for tail in cover}
    for row in orbit_row["flat_rows"]:
        category_by_tail[int(row["canonical_tail"])] = row["category"]
    residual_set = frozenset(
        int(row["canonical_tail"])
        for row in census["residual_rows"]
        if row["homogeneous_orbit"] == HOMOGENEOUS_ORBIT
    )
    if len(residual_set) != EXPECTED_RESIDUAL_COVER_CLASSES:
        raise RuntimeError("the source residual set changed")

    action_lookup = {
        (element_index, representative): action[cover.index(representative)]
        for element_index, action in enumerate(actions)
        for representative in cover
    }
    remaining = set(cover)
    filtered_orbits = []
    while remaining:
        seed = min(remaining)
        constituents = frozenset(
            action_lookup[element_index, seed]
            for element_index in range(len(stabilizer))
        )
        if any(
            frozenset(
                action_lookup[element_index, constituent]
                for element_index in range(len(stabilizer))
            )
            != constituents
            for constituent in constituents
        ):
            raise RuntimeError("single-step stabilizer images are not an orbit")
        source_categories = {
            category_by_tail[constituent] for constituent in constituents
        }
        if (
            "dimension_below_23" in source_categories
            and len(source_categories) != 1
        ):
            raise RuntimeError("filtered dimension is not stabilizer-invariant")
        category = (
            "dimension_below_23"
            if source_categories == {"dimension_below_23"}
            else "quadratic_top_socle"
            if "quadratic_top_socle" in source_categories
            else "path_length_graded"
            if "path_length_graded" in source_categories
            else "positive_weight"
            if "positive_weight" in source_categories
            else "saorin_guard_only"
            if "saorin_guard_only" in source_categories
            else "qpa_residual"
        )
        fixing = tuple(
            element_index
            for element_index in range(len(stabilizer))
            if action_lookup[element_index, seed] == seed
        )
        if len(constituents) * len(fixing) != len(stabilizer):
            raise RuntimeError("filtered orbit-stabilizer identity failed")
        filtered_orbits.append(
            {
                "canonical_tail": seed,
                "constituent_cover_tails": sorted(constituents),
                "source_categories": sorted(source_categories),
                "category": category,
                "gauge_coset_orbit_size": len(constituents),
                "tail_coset_stabilizer_size": len(fixing),
                "tail_coset_stabilizer_element_indices": list(fixing),
                "original_qpa_residual_constituents": sorted(
                    constituents & residual_set
                ),
            }
        )
        remaining -= constituents

    residual_orbits = [
        row for row in filtered_orbits if row["category"] == "qpa_residual"
    ]
    post_stabilizer_residuals = frozenset(
        tail
        for row in residual_orbits
        for tail in row["constituent_cover_tails"]
    )
    if not post_stabilizer_residuals <= residual_set:
        raise RuntimeError("a post-stabilizer residual was previously covered")
    recovered_input_residuals = frozenset(
        tail
        for row in filtered_orbits
        for tail in row["original_qpa_residual_constituents"]
    )
    if recovered_input_residuals != residual_set:
        raise RuntimeError("filtered orbits do not cover all input residuals")

    category_cover_counts = collections.Counter(category_by_tail.values())
    category_orbit_counts = collections.Counter(
        row["category"] for row in filtered_orbits
    )
    output = {
        "schema": "rank-two-dimension23-p6-gf2-stabilizer-v1",
        "status": "verified-computationally",
        "scope": (
            "exact order-16 homogeneous-stabilizer action on all 512 "
            "orbit-2 P6 arrow-lift gauge classes, including all 32 QPA "
            "residual classes"
        ),
        "source": {
            "cost": str(args.cost),
            "census": str(args.census),
        },
        "conventions": {
            "field": "GF(2)",
            "arrow_counts": list(ARROWS),
            "homogeneous_orbit": HOMOGENEOUS_ORBIT,
            "tail_coordinates": (
                "maintained minimal-relation/quotient-dual slot order"
            ),
        },
        "counts": {
            "full_arrow_change_group_order": len(full_group),
            "homogeneous_stabilizer_order": len(stabilizer),
            "tail_dimension": len(slots),
            "arrow_lift_gauge_rank": len(gauge),
            "cover_dimension": len(complement),
            "cover_gauge_classes": len(cover),
            "induced_tail_action_count": len(set(actions)),
            "filtered_isomorphism_orbits": len(filtered_orbits),
            "category_cover_class_counts": dict(
                sorted(category_cover_counts.items())
            ),
            "category_filtered_orbit_counts": dict(
                sorted(category_orbit_counts.items())
            ),
            "input_qpa_residual_cover_classes": len(residual_set),
            "input_residuals_closed_by_stabilizer": (
                len(residual_set) - len(post_stabilizer_residuals)
            ),
            "post_stabilizer_qpa_residual_cover_classes": len(
                post_stabilizer_residuals
            ),
            "qpa_residual_filtered_orbits": len(residual_orbits),
            "qpa_residual_orbit_size_distribution": dict(
                sorted(
                    collections.Counter(
                        row["gauge_coset_orbit_size"]
                        for row in residual_orbits
                    ).items()
                )
            ),
        },
        "signature": source_orbit["signature"],
        "gauge_basis": list(gauge),
        "cover_basis": list(complement),
        "stabilizer": [
            {
                "element_index": index,
                "g0_columns": list(g0),
                "g1_columns": list(g1),
                "raw_tail_action_columns": list(raw_actions[index]),
            }
            for index, (g0, g1) in enumerate(stabilizer)
        ],
        "filtered_isomorphism_orbits": filtered_orbits,
        "qpa_residual_filtered_orbits": residual_orbits,
        "seconds": time.monotonic() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))


if __name__ == "__main__":
    main()
