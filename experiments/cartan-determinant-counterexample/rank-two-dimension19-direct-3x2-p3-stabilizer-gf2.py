#!/usr/bin/env python3
"""Exact orbit-1 filtered-isomorphism reduction for direct-(3,2) P3."""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_apply_linear_map,
    gf2_canonical_basis,
    gf2_image_basis,
    gf2_invertible_column_matrices,
    gf2_minimal_bipartite_relation_layers,
    gf2_primal_representatives_dual_to,
    gf2_span,
    gf2_standard_basis,
    gf2_tensor_endomorphism_columns,
)


ARROWS = (3, 2)
PROFILE_INDEX = 3
TAIL_DIMENSION = 12


def dot(left: int, right: int) -> int:
    return (left & right).bit_count() & 1


def inverse_columns(columns: Sequence[int]) -> tuple[int, ...]:
    dimension = len(columns)
    answer = []
    for target in gf2_standard_basis(dimension):
        sources = [
            source
            for source in range(1 << dimension)
            if gf2_apply_linear_map(columns, source) == target
        ]
        if len(sources) != 1:
            raise ValueError("columns do not encode an invertible matrix")
        answer.append(sources[0])
    return tuple(answer)


def transpose_columns(columns: Sequence[int]) -> tuple[int, ...]:
    dimension = len(columns)
    return tuple(
        sum(((columns[source] >> target) & 1) << source for source in range(dimension))
        for target in range(dimension)
    )


def dual_columns(columns: Sequence[int]) -> tuple[int, ...]:
    """Return inverse-transpose columns for the paired primal action."""

    return transpose_columns(inverse_columns(columns))


def tensor_columns(*factors: Sequence[int]) -> tuple[int, ...]:
    if not factors:
        raise ValueError("at least one tensor factor is required")
    answer = tuple(factors[0])
    for factor in factors[1:]:
        answer = gf2_tensor_endomorphism_columns(answer, factor)
    return answer


def tensor_action(
    x_columns: Sequence[int],
    y_columns: Sequence[int],
    start: int,
    degree: int,
) -> tuple[int, ...]:
    factors = []
    vertex = start
    for _ in range(degree):
        factors.append(x_columns if vertex == 0 else y_columns)
        vertex = 1 - vertex
    return tensor_columns(*factors)


@dataclass(frozen=True)
class GroupElement:
    x_columns: tuple[int, ...]
    y_columns: tuple[int, ...]
    dual_path_actions: tuple[
        tuple[tuple[int, ...], tuple[int, ...]],
        ...,
    ]
    primal_path_actions: tuple[
        tuple[tuple[int, ...], tuple[int, ...]],
        ...,
    ]


def group_elements() -> tuple[GroupElement, ...]:
    answer = []
    for x_columns in gf2_invertible_column_matrices(ARROWS[0]):
        for y_columns in gf2_invertible_column_matrices(ARROWS[1]):
            primal_x = dual_columns(x_columns)
            primal_y = dual_columns(y_columns)
            dual_actions = tuple(
                (
                    tensor_action(x_columns, y_columns, 0, degree),
                    tensor_action(x_columns, y_columns, 1, degree),
                )
                for degree in range(1, 5)
            )
            primal_actions = tuple(
                (
                    tensor_action(primal_x, primal_y, 0, degree),
                    tensor_action(primal_x, primal_y, 1, degree),
                )
                for degree in range(1, 5)
            )
            answer.append(
                GroupElement(
                    x_columns=tuple(x_columns),
                    y_columns=tuple(y_columns),
                    dual_path_actions=dual_actions,
                    primal_path_actions=primal_actions,
                )
            )
    if len(answer) != 1008:
        raise RuntimeError("incorrect GL(3,2) x GL(2,2) order")
    return tuple(answer)


def deserialize_signature(serialized: list[dict]) -> tuple:
    signature = tuple(
        (
            tuple(layer["h0_basis"]),
            tuple(layer["h1_basis"]),
        )
        for layer in serialized
    )
    if len(signature) != 4:
        raise ValueError("P3 must have four nonzero homogeneous layers")
    return signature


def stabilizes_signature(element: GroupElement, signature: tuple) -> bool:
    return all(
        gf2_image_basis(
            element.dual_path_actions[degree - 1][start],
            signature[degree - 1][start],
        )
        == signature[degree - 1][start]
        for degree in range(1, 5)
        for start in (0, 1)
    )


def coordinates_in_basis(value: int, basis: tuple[int, ...]) -> int:
    for coordinates in range(1 << len(basis)):
        if gf2_apply_linear_map(basis, coordinates) == value:
            return coordinates
    raise ValueError("vector does not lie in the supplied basis")


def tail_blocks(signature: tuple) -> tuple[dict[str, object], ...]:
    extended = (*signature, ((), ()))
    minimal = gf2_minimal_bipartite_relation_layers(extended, ARROWS)
    blocks = []
    offset = 0
    for start in (0, 1):
        relations = minimal[1][start]
        quotient_dual = signature[3][start]
        quotient_primal = gf2_primal_representatives_dual_to(
            quotient_dual,
            len(bipartite_words(ARROWS, start, 4)),
        )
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
        raise RuntimeError("P3 tail blocks do not have dimension twelve")
    return tuple(blocks)


def evaluate_tail_block(
    tail_bits: int,
    block: dict[str, object],
    relation_coordinates: int,
) -> int:
    offset = int(block["offset"])
    source_dimension = int(block["source_dimension"])
    target_dimension = int(block["target_dimension"])
    output = 0
    for relation_index in range(source_dimension):
        if not relation_coordinates >> relation_index & 1:
            continue
        for target_index in range(target_dimension):
            coordinate = offset + relation_index * target_dimension + target_index
            if tail_bits >> coordinate & 1:
                output ^= 1 << target_index
    return output


def induced_tail_action_columns(
    element: GroupElement,
    blocks: tuple[dict[str, object], ...],
) -> tuple[int, ...]:
    """Return tau -> phi_4 tau phi_2^{-1} on the twelve tail coordinates."""

    action_data = []
    for block in blocks:
        start = int(block["start"])
        relations = tuple(block["relations"])
        quotient_dual = tuple(block["quotient_dual"])
        quotient_primal = tuple(block["quotient_primal"])
        relation_action = tuple(
            coordinates_in_basis(
                gf2_apply_linear_map(
                    element.primal_path_actions[1][start],
                    relation,
                ),
                relations,
            )
            for relation in relations
        )
        relation_inverse = inverse_columns(relation_action)
        target_action = tuple(
            sum(
                dot(
                    covector,
                    gf2_apply_linear_map(
                        element.primal_path_actions[3][start],
                        representative,
                    ),
                )
                << index
                for index, covector in enumerate(quotient_dual)
            )
            for representative in quotient_primal
        )
        if len(gf2_canonical_basis(target_action)) != len(quotient_primal):
            raise RuntimeError("stabilizer acts singularly on a quartic quotient")
        action_data.append((block, relation_inverse, target_action))

    columns = []
    for coordinate in range(TAIL_DIMENSION):
        source_tail = 1 << coordinate
        transformed_tail = 0
        for block, relation_inverse, target_action in action_data:
            offset = int(block["offset"])
            source_dimension = int(block["source_dimension"])
            target_dimension = int(block["target_dimension"])
            for new_relation_index in range(source_dimension):
                old_coordinates = relation_inverse[new_relation_index]
                old_output = evaluate_tail_block(
                    source_tail,
                    block,
                    old_coordinates,
                )
                new_output = gf2_apply_linear_map(target_action, old_output)
                for target_index in range(target_dimension):
                    if new_output >> target_index & 1:
                        transformed_tail |= 1 << (
                            offset
                            + new_relation_index * target_dimension
                            + target_index
                        )
        columns.append(transformed_tail)
    answer = tuple(columns)
    if len(gf2_canonical_basis(answer)) != TAIL_DIMENSION:
        raise RuntimeError("stabilizer tail action is not invertible")
    return answer


def canonical_gauge_representative(
    tail_bits: int,
    translations: frozenset[int],
) -> int:
    return min(tail_bits ^ translation for translation in translations)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--orbits", required=True, type=Path)
    parser.add_argument("--gradings", required=True, type=Path)
    parser.add_argument("--gauge", required=True, type=Path)
    args = parser.parse_args()
    started = time.monotonic()

    orbit_source = json.loads(args.orbits.read_text(encoding="utf-8"))
    grading_source = json.loads(args.gradings.read_text(encoding="utf-8"))
    gauge_source = json.loads(args.gauge.read_text(encoding="utf-8"))
    profile = orbit_source["profiles"][0]
    if profile["profile_index"] != PROFILE_INDEX:
        raise ValueError("orbit input is not direct-(3,2) P3")
    orbit1 = profile["terminal_orbit_representatives"][0]
    if orbit1["stabilizer_order"] != 16:
        raise RuntimeError("orbit-1 recorded stabilizer order is not sixteen")
    signature = deserialize_signature(orbit1["signature"])
    blocks = tail_blocks(signature)

    group_started = time.monotonic()
    group = group_elements()
    stabilizer = tuple(
        element for element in group if stabilizes_signature(element, signature)
    )
    group_elapsed = time.monotonic() - group_started
    if len(stabilizer) != 16:
        raise RuntimeError("reconstructed graded-flag stabilizer is not order 16")

    action_started = time.monotonic()
    tail_actions = tuple(
        induced_tail_action_columns(element, blocks) for element in stabilizer
    )
    if len(set(tail_actions)) != len(tail_actions):
        raise RuntimeError("graded stabilizer action on tails is not faithful")

    gauge_row = gauge_source["rows"][0]
    if gauge_row["graded_orbit_index"] != 1 or gauge_row["gauge_rank"] != 3:
        raise RuntimeError("gauge input does not contain the orbit-1 rank-three action")
    gauge_basis = tuple(gauge_row["gauge_basis"])
    translations = gf2_span(gauge_basis)
    if len(translations) != 8:
        raise RuntimeError("orbit-1 arrow-gauge translation group is not order eight")
    for action in tail_actions:
        if gf2_image_basis(action, gauge_basis) != gauge_basis:
            raise RuntimeError("graded stabilizer does not normalize arrow gauge")

    gauge_cosets = {
        canonical_gauge_representative(tail_bits, translations)
        for tail_bits in range(1 << TAIL_DIMENSION)
    }
    if len(gauge_cosets) != 512:
        raise RuntimeError("rank-three gauge quotient does not have 512 cosets")
    induced_images = {
        (index, representative): canonical_gauge_representative(
            gf2_apply_linear_map(action, representative),
            translations,
        )
        for index, action in enumerate(tail_actions)
        for representative in gauge_cosets
    }
    for index in range(len(tail_actions)):
        images = {
            induced_images[index, representative]
            for representative in gauge_cosets
        }
        if images != gauge_cosets:
            raise RuntimeError("stabilizer element does not permute gauge cosets")
    action_elapsed = time.monotonic() - action_started

    grading_orbit1 = next(
        row
        for row in grading_source["orbits"]
        if row["graded_orbit_index"] == 1
    )
    category_by_tail = {
        row["tail_bits"]: row["category"]
        for row in grading_orbit1["assignments"]
    }
    coset_category = {}
    for representative in gauge_cosets:
        categories = {
            category_by_tail[representative ^ translation]
            for translation in translations
        }
        coset_category[representative] = (
            "positive_weight"
            if "positive_weight" in categories
            else "saorin_guard_only"
            if "saorin_guard_only" in categories
            else "uncovered"
        )
    if Counter(coset_category.values()) != Counter(
        {"positive_weight": 310, "saorin_guard_only": 7, "uncovered": 195}
    ):
        raise RuntimeError("reconstructed gauge-coset categories disagree")
    initial_category_counts = Counter(coset_category.values())

    residual_annotations = {
        row["canonical_tail_bits"]: row
        for row in gauge_source["residual_labels"]
        if row["graded_orbit_index"] == 1
    }
    if set(residual_annotations) != {
        representative
        for representative, category in coset_category.items()
        if category == "uncovered"
    }:
        raise RuntimeError("terminal annotations do not match uncovered cosets")

    remaining = set(gauge_cosets)
    isomorphism_rows = []
    orbit_size_distribution = Counter()
    category_counts = Counter()
    category_gauge_coset_counts = Counter()
    category_assignment_counts = Counter()
    while remaining:
        seed = min(remaining)
        orbit = {
            induced_images[index, seed] for index in range(len(tail_actions))
        }
        stabilizer_order = sum(
            induced_images[index, seed] == seed
            for index in range(len(tail_actions))
        )
        if len(orbit) * stabilizer_order != len(tail_actions):
            raise RuntimeError("induced orbit-stabilizer check failed")
        categories = {coset_category[representative] for representative in orbit}
        category = (
            "positive_weight"
            if "positive_weight" in categories
            else "saorin_guard_only"
            if "saorin_guard_only" in categories
            else "uncovered"
        )
        terminal_availability = []
        if category == "uncovered":
            terminal_availability = sorted(
                {
                    residual_annotations[representative][
                        "terminal_availability"
                    ]
                    for representative in orbit
                }
            )
        record = {
            "canonical_tail_bits": seed,
            "graded_stabilizer_orbit_size_on_gauge_cosets": len(orbit),
            "graded_stabilizer_order_on_gauge_coset": stabilizer_order,
            "semidirect_raw_tail_orbit_size": len(orbit) * len(translations),
            "coverage_category": category,
            "constituent_gauge_coset_representatives": sorted(orbit),
            "terminal_availability_annotations": terminal_availability,
        }
        isomorphism_rows.append(record)
        orbit_size_distribution[len(orbit)] += 1
        category_counts[category] += 1
        category_gauge_coset_counts[category] += len(orbit)
        category_assignment_counts[category] += len(orbit) * len(translations)
        remaining.difference_update(orbit)

    if sum(
        row["graded_stabilizer_orbit_size_on_gauge_cosets"]
        for row in isomorphism_rows
    ) != len(gauge_cosets):
        raise RuntimeError("isomorphism orbits do not cover all gauge cosets")
    if sum(
        row["semidirect_raw_tail_orbit_size"] for row in isomorphism_rows
    ) != 1 << TAIL_DIMENSION:
        raise RuntimeError("semidirect orbit weights do not cover the tail box")

    uncovered = [
        row for row in isomorphism_rows if row["coverage_category"] == "uncovered"
    ]
    print(
        json.dumps(
            {
                "field": "GF(2)",
                "direct_arrows": list(ARROWS),
                "profile_index": PROFILE_INDEX,
                "graded_orbit_index": 1,
                "tail_coordinate_count": TAIL_DIMENSION,
                "arrow_gauge_rank": len(gauge_basis),
                "arrow_gauge_order": len(translations),
                "graded_flag_stabilizer_order": len(stabilizer),
                "graded_flag_stabilizer_elements": [
                    {
                        "gl3_columns": list(element.x_columns),
                        "gl2_columns": list(element.y_columns),
                    }
                    for element in stabilizer
                ],
                "tail_action_faithful": len(set(tail_actions)) == len(stabilizer),
                "arrow_gauge_normalized": True,
                "gauge_coset_count": len(gauge_cosets),
                "initial_gauge_coset_category_counts": dict(
                    sorted(initial_category_counts.items())
                ),
                "filtered_isomorphism_orbit_count": len(isomorphism_rows),
                "orbit_size_distribution_on_gauge_cosets": {
                    str(size): count
                    for size, count in sorted(orbit_size_distribution.items())
                },
                "isomorphism_orbit_category_counts": dict(
                    sorted(category_counts.items())
                ),
                "category_gauge_coset_counts": dict(
                    sorted(category_gauge_coset_counts.items())
                ),
                "category_raw_tail_assignment_counts": dict(
                    sorted(category_assignment_counts.items())
                ),
                "uncovered_filtered_isomorphism_class_count": len(uncovered),
                "uncovered_gauge_coset_count": sum(
                    row["graded_stabilizer_orbit_size_on_gauge_cosets"]
                    for row in uncovered
                ),
                "uncovered_raw_tail_assignment_count": sum(
                    row["semidirect_raw_tail_orbit_size"] for row in uncovered
                ),
                "filtered_isomorphism_representatives": isomorphism_rows,
                "uncovered_filtered_isomorphism_representatives": uncovered,
                "weighted_coverage_checks": {
                    "gauge_cosets": sum(category_gauge_coset_counts.values()),
                    "raw_tail_assignments": sum(category_assignment_counts.values()),
                },
                "timings_seconds": {
                    "group_and_stabilizer_construction": group_elapsed,
                    "tail_actions_and_512_coset_permutations": action_elapsed,
                    "total": time.monotonic() - started,
                },
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
