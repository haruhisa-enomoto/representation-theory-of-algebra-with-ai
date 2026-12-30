#!/usr/bin/env python3
"""Exact homogeneous-stabilizer quotient of D23 P25 GF(2) residuals."""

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
    gf2_inverse_columns,
    gf2_invertible_column_matrices,
    gf2_minimal_bipartite_relation_layers,
    gf2_span,
    gf2_standard_basis,
    gf2_tensor_endomorphism_columns,
    gf2_transpose_columns,
)


ARROWS = (3, 2)
GROUP_ORDER = 1_008
EXPECTED_INPUT_RESIDUALS = 2_128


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
    transformed = 0
    for degree, start in sorted(
        {(slot.degree, slot.start) for slot in slots}
    ):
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
                    transformed |= 1 << slot_lookup[
                        (degree, start, relation_index, target_index)
                    ]
    return transformed


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    started = time.monotonic()
    census = json.loads(args.census.read_text())
    if census["counts"]["qpa_residual_gauge_classes"] != (
        EXPECTED_INPUT_RESIDUALS
    ):
        raise RuntimeError("the P25 input residual count changed")
    group = tuple(
        (tuple(g0), tuple(g1))
        for g0 in gf2_invertible_column_matrices(ARROWS[0])
        for g1 in gf2_invertible_column_matrices(ARROWS[1])
    )
    if len(group) != GROUP_ORDER:
        raise RuntimeError("the P25 arrow-change group order changed")

    residuals_by_orbit = collections.defaultdict(set)
    for row in census["residual_rows"]:
        residuals_by_orbit[int(row["homogeneous_orbit"])].add(
            int(row["canonical_tail"])
        )

    post_residual_rows = []
    orbit_audits = []
    input_recovered = 0
    closed_by_stabilizer = 0
    for orbit_index in sorted(residuals_by_orbit):
        source_orbit = census["orbit_rows"][orbit_index - 1]
        if source_orbit["homogeneous_orbit"] != orbit_index:
            raise RuntimeError("P25 census orbit ordering changed")
        signature = (
            *deserialize_signature(source_orbit["signature"]),
            ((), ()),
        )
        minimal = gf2_minimal_bipartite_relation_layers(
            signature,
            ARROWS,
        )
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
        stabilizer = tuple(
            group[int(index)]
            for index in source_orbit["stabilizer_group_indices"]
        )
        if len(stabilizer) != source_orbit["homogeneous_stabilizer_size"]:
            raise RuntimeError("a P25 homogeneous stabilizer changed")

        def project_to_cover(tail):
            representatives = [
                tail ^ translation
                for translation in translations
                if tail ^ translation in cover_set
            ]
            if len(representatives) != 1:
                raise RuntimeError("tail has no unique gauge representative")
            return representatives[0]

        actions = []
        for g0, g1 in stabilizer:
            transformed_gauge = gf2_canonical_basis(
                transform_tail(
                    vector,
                    g0,
                    g1,
                    signature,
                    minimal,
                    slots,
                )
                for vector in gauge
            )
            if transformed_gauge != gauge:
                raise RuntimeError("a P25 stabilizer moved the arrow gauge")
            raw_columns = tuple(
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
            actions.append(
                {
                    representative: project_to_cover(
                        gf2_apply_linear_map(raw_columns, representative)
                    )
                    for representative in cover
                }
            )
        if any(set(action.values()) != cover_set for action in actions):
            raise RuntimeError("a P25 induced tail action is not bijective")

        source_categories = {
            int(row["canonical_tail"]): row["category"]
            for row in source_orbit["flat_rows"]
        }
        if set(source_categories) != cover_set:
            raise RuntimeError("P25 flat rows do not cover a full tail cover")
        input_residuals = residuals_by_orbit[orbit_index]
        remaining = set(input_residuals)
        local_filtered_rows = []
        while remaining:
            seed = min(remaining)
            constituents = frozenset(
                action[seed] for action in actions
            )
            if any(
                frozenset(action[value] for action in actions)
                != constituents
                for value in constituents
            ):
                raise RuntimeError("P25 stabilizer images are not an orbit")
            fixing = sum(action[seed] == seed for action in actions)
            if len(constituents) * fixing != len(stabilizer):
                raise RuntimeError("P25 tail orbit-stabilizer identity failed")
            categories = {
                source_categories[value] for value in constituents
            }
            assigned = (
                "quadratic_top_socle"
                if "quadratic_top_socle" in categories
                else "path_length_graded"
                if "path_length_graded" in categories
                else "positive_weight"
                if "positive_weight" in categories
                else "saorin_guard_only"
                if "saorin_guard_only" in categories
                else "qpa_residual"
            )
            residual_constituents = sorted(
                constituents & input_residuals
            )
            input_recovered += len(residual_constituents)
            row = {
                "homogeneous_orbit": orbit_index,
                "canonical_tail": seed,
                "constituent_cover_tails": sorted(constituents),
                "source_categories": sorted(categories),
                "category": assigned,
                "gauge_coset_orbit_size": len(constituents),
                "tail_coset_stabilizer_size": fixing,
                "input_residual_constituents": residual_constituents,
            }
            local_filtered_rows.append(row)
            if assigned == "qpa_residual":
                post_residual_rows.append(row)
            else:
                closed_by_stabilizer += len(residual_constituents)
            remaining -= constituents

        orbit_audits.append(
            {
                "homogeneous_orbit": orbit_index,
                "homogeneous_stabilizer_order": len(stabilizer),
                "induced_tail_action_count": len(
                    {
                        tuple(action[value] for value in cover)
                        for action in actions
                    }
                ),
                "input_residual_gauge_classes": len(input_residuals),
                "residual_touching_filtered_orbits": len(
                    local_filtered_rows
                ),
                "post_stabilizer_residual_filtered_orbits": sum(
                    row["category"] == "qpa_residual"
                    for row in local_filtered_rows
                ),
                "post_stabilizer_residual_cover_weight": sum(
                    row["gauge_coset_orbit_size"]
                    for row in local_filtered_rows
                    if row["category"] == "qpa_residual"
                ),
            }
        )

    if input_recovered != EXPECTED_INPUT_RESIDUALS:
        raise RuntimeError("P25 stabilizer quotient lost input residuals")
    post_weight = sum(
        row["gauge_coset_orbit_size"] for row in post_residual_rows
    )
    if closed_by_stabilizer + post_weight != EXPECTED_INPUT_RESIDUALS:
        raise RuntimeError("P25 post-stabilizer weights do not partition input")
    output = {
        "schema": "rank-two-dimension23-p25-gf2-stabilizer-v1",
        "status": "verified-computationally",
        "command": "uv run python "
        + " ".join(shlex.quote(part) for part in sys.argv),
        "scope": (
            "exact homogeneous-stabilizer quotient of all 2128 structural "
            "residual gauge classes across 367 P25 homogeneous orbits"
        ),
        "source": str(args.census),
        "counts": {
            "input_residual_homogeneous_orbits": len(
                residuals_by_orbit
            ),
            "input_residual_gauge_classes": EXPECTED_INPUT_RESIDUALS,
            "input_residuals_closed_by_stabilizer": closed_by_stabilizer,
            "post_stabilizer_residual_gauge_classes": post_weight,
            "post_stabilizer_residual_filtered_orbits": len(
                post_residual_rows
            ),
            "post_stabilizer_orbit_size_distribution": {
                str(key): value
                for key, value in sorted(
                    collections.Counter(
                        row["gauge_coset_orbit_size"]
                        for row in post_residual_rows
                    ).items()
                )
            },
        },
        "qpa_residual_filtered_orbits": post_residual_rows,
        "homogeneous_orbit_audits": orbit_audits,
        "seconds": time.monotonic() - started,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))


if __name__ == "__main__":
    main()
