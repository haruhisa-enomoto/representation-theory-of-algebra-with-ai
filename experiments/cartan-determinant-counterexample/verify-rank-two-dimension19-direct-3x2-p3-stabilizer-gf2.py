#!/usr/bin/env python3
"""Independent bilinear-form verification of the P3 stabilizer quotient."""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Sequence


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_apply_linear_map,
    gf2_canonical_basis,
    gf2_image_basis,
    gf2_minimal_bipartite_relation_layers,
    gf2_span,
    gf2_standard_basis,
    gf2_tensor_endomorphism_columns,
)


ARROWS = (3, 2)
TAIL_DIMENSION = 12


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def inverse_columns(columns: Sequence[int]) -> tuple[int, ...]:
    dimension = len(columns)
    inverse = []
    for target in gf2_standard_basis(dimension):
        preimages = [
            value
            for value in range(1 << dimension)
            if gf2_apply_linear_map(columns, value) == target
        ]
        require(len(preimages) == 1, "matrix is not invertible")
        inverse.append(preimages[0])
    return tuple(inverse)


def transpose_columns(columns: Sequence[int]) -> tuple[int, ...]:
    dimension = len(columns)
    return tuple(
        sum(((columns[source] >> target) & 1) << source for source in range(dimension))
        for target in range(dimension)
    )


def inverse_transpose_columns(columns: Sequence[int]) -> tuple[int, ...]:
    return transpose_columns(inverse_columns(columns))


def compose_columns(
    left: Sequence[int],
    right: Sequence[int],
) -> tuple[int, ...]:
    """Return columns for left after right."""

    return tuple(gf2_apply_linear_map(left, column) for column in right)


def tensor_columns(*factors: Sequence[int]) -> tuple[int, ...]:
    answer = tuple(factors[0])
    for factor in factors[1:]:
        answer = gf2_tensor_endomorphism_columns(answer, factor)
    return answer


def alternating_tensor_action(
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


def coordinates_in_basis(value: int, basis: Sequence[int]) -> int:
    for coordinates in range(1 << len(basis)):
        if gf2_apply_linear_map(basis, coordinates) == value:
            return coordinates
    raise RuntimeError("vector lies outside an asserted invariant subspace")


def restricted_action(
    ambient_columns: Sequence[int],
    basis: Sequence[int],
) -> tuple[int, ...]:
    return tuple(
        coordinates_in_basis(
            gf2_apply_linear_map(ambient_columns, vector),
            basis,
        )
        for vector in basis
    )


def bilinear_value(
    tail_bits: int,
    offset: int,
    relation_dimension: int,
    quotient_dimension: int,
    relation_coordinates: int,
    quotient_coordinates: int,
) -> int:
    answer = 0
    for relation_index in range(relation_dimension):
        if not relation_coordinates >> relation_index & 1:
            continue
        row = (
            tail_bits >> (offset + relation_index * quotient_dimension)
        ) & ((1 << quotient_dimension) - 1)
        answer ^= (row & quotient_coordinates).bit_count() & 1
    return answer


def transform_tail_as_bilinear_form(
    tail_bits: int,
    element: tuple[tuple[int, ...], tuple[int, ...]],
    blocks: Sequence[dict[str, object]],
) -> int:
    """Use b'(r,q)=b(phi_2^-1 r,g_4^-1 q), independently of target lifts."""

    x_columns, y_columns = element
    primal_x = inverse_transpose_columns(x_columns)
    primal_y = inverse_transpose_columns(y_columns)
    transformed = 0
    for block in blocks:
        start = int(block["start"])
        offset = int(block["offset"])
        relations = tuple(block["relations"])
        quotient_dual = tuple(block["quotient_dual"])
        relation_dimension = len(relations)
        quotient_dimension = len(quotient_dual)
        relation_ambient_action = alternating_tensor_action(
            primal_x,
            primal_y,
            start,
            2,
        )
        quotient_ambient_action = alternating_tensor_action(
            x_columns,
            y_columns,
            start,
            4,
        )
        relation_inverse = inverse_columns(
            restricted_action(relation_ambient_action, relations)
        )
        quotient_inverse = inverse_columns(
            restricted_action(quotient_ambient_action, quotient_dual)
        )
        for relation_index in range(relation_dimension):
            relation_preimage = relation_inverse[relation_index]
            for quotient_index in range(quotient_dimension):
                quotient_preimage = quotient_inverse[quotient_index]
                if bilinear_value(
                    tail_bits,
                    offset,
                    relation_dimension,
                    quotient_dimension,
                    relation_preimage,
                    quotient_preimage,
                ):
                    transformed |= 1 << (
                        offset
                        + relation_index * quotient_dimension
                        + quotient_index
                    )
    return transformed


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
    parser.add_argument("--result", required=True, type=Path)
    args = parser.parse_args()

    orbit_source = json.loads(args.orbits.read_text(encoding="utf-8"))
    grading_source = json.loads(args.gradings.read_text(encoding="utf-8"))
    gauge_source = json.loads(args.gauge.read_text(encoding="utf-8"))
    result = json.loads(args.result.read_text(encoding="utf-8"))

    orbit1 = orbit_source["profiles"][0]["terminal_orbit_representatives"][0]
    signature = tuple(
        (tuple(layer["h0_basis"]), tuple(layer["h1_basis"]))
        for layer in orbit1["signature"]
    )
    relation_layers = gf2_minimal_bipartite_relation_layers(
        (*signature, ((), ())),
        ARROWS,
    )
    blocks = []
    offset = 0
    for start in (0, 1):
        relations = relation_layers[1][start]
        quotient_dual = signature[3][start]
        blocks.append(
            {
                "start": start,
                "offset": offset,
                "relations": relations,
                "quotient_dual": quotient_dual,
            }
        )
        offset += len(relations) * len(quotient_dual)
    require(offset == TAIL_DIMENSION, "independent tail dimension is not twelve")

    elements = tuple(
        (
            tuple(row["gl3_columns"]),
            tuple(row["gl2_columns"]),
        )
        for row in result["graded_flag_stabilizer_elements"]
    )
    require(len(elements) == 16, "recorded stabilizer does not have sixteen elements")
    require(len(set(elements)) == 16, "recorded stabilizer repeats an element")
    for x_columns, y_columns in elements:
        require(
            len(gf2_canonical_basis(x_columns)) == 3
            and len(gf2_canonical_basis(y_columns)) == 2,
            "recorded arrow change is singular",
        )
        for degree, layer in enumerate(signature, start=1):
            for start in (0, 1):
                action = alternating_tensor_action(
                    x_columns,
                    y_columns,
                    start,
                    degree,
                )
                require(
                    gf2_image_basis(action, layer[start]) == layer[start],
                    "recorded element does not stabilize the graded flag",
                )

    element_set = set(elements)
    identity = (
        tuple(gf2_standard_basis(3)),
        tuple(gf2_standard_basis(2)),
    )
    require(identity in element_set, "stabilizer omits the identity")
    for left_x, left_y in elements:
        for right_x, right_y in elements:
            require(
                (
                    compose_columns(left_x, right_x),
                    compose_columns(left_y, right_y),
                )
                in element_set,
                "the sixteen recorded changes are not closed under composition",
            )

    gauge_basis = tuple(gauge_source["rows"][0]["gauge_basis"])
    translations = gf2_span(gauge_basis)
    require(len(translations) == 8, "arrow-gauge image does not have order eight")
    for element in elements:
        transformed_gauge = gf2_canonical_basis(
            transform_tail_as_bilinear_form(vector, element, blocks)
            for vector in gauge_basis
        )
        require(
            transformed_gauge == gauge_basis,
            "bilinear-form action does not normalize arrow gauge",
        )

    gauge_cosets = {
        canonical_gauge_representative(tail_bits, translations)
        for tail_bits in range(1 << TAIL_DIMENSION)
    }
    require(len(gauge_cosets) == 512, "gauge quotient does not contain 512 cosets")
    images = {
        (element_index, representative): canonical_gauge_representative(
            transform_tail_as_bilinear_form(representative, element, blocks),
            translations,
        )
        for element_index, element in enumerate(elements)
        for representative in gauge_cosets
    }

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
        constituent_categories = {
            category_by_tail[representative ^ translation]
            for translation in translations
        }
        coset_category[representative] = (
            "positive_weight"
            if "positive_weight" in constituent_categories
            else "saorin_guard_only"
            if "saorin_guard_only" in constituent_categories
            else "uncovered"
        )
    initial_counts = Counter(coset_category.values())
    require(
        initial_counts
        == Counter({"positive_weight": 310, "saorin_guard_only": 7, "uncovered": 195}),
        "independent initial gauge-coset categories changed",
    )

    remaining = set(gauge_cosets)
    verified_rows = []
    while remaining:
        seed = min(remaining)
        orbit = {
            images[element_index, seed]
            for element_index in range(len(elements))
        }
        require(
            all(
                {
                    images[element_index, representative]
                    for element_index in range(len(elements))
                }
                == orbit
                for representative in orbit
            ),
            "single-step images do not form a full group orbit",
        )
        categories = {coset_category[representative] for representative in orbit}
        category = (
            "positive_weight"
            if "positive_weight" in categories
            else "saorin_guard_only"
            if "saorin_guard_only" in categories
            else "uncovered"
        )
        stabilizer_order = sum(
            images[element_index, seed] == seed
            for element_index in range(len(elements))
        )
        verified_rows.append(
            {
                "canonical_tail_bits": seed,
                "graded_stabilizer_orbit_size_on_gauge_cosets": len(orbit),
                "graded_stabilizer_order_on_gauge_coset": stabilizer_order,
                "semidirect_raw_tail_orbit_size": len(orbit) * len(translations),
                "coverage_category": category,
                "constituent_gauge_coset_representatives": sorted(orbit),
            }
        )
        remaining.difference_update(orbit)

    recorded_rows = result["filtered_isomorphism_representatives"]
    require(len(verified_rows) == len(recorded_rows) == 88, "orbit count is not 88")
    comparison_keys = tuple(verified_rows[0])
    require(
        [
            {key: row[key] for key in comparison_keys}
            for row in recorded_rows
        ]
        == verified_rows,
        "independent bilinear-form orbits disagree with the recorded result",
    )

    orbit_categories = Counter(row["coverage_category"] for row in verified_rows)
    category_cosets = Counter()
    category_raw = Counter()
    for row in verified_rows:
        category = row["coverage_category"]
        category_cosets[category] += row[
            "graded_stabilizer_orbit_size_on_gauge_cosets"
        ]
        category_raw[category] += row["semidirect_raw_tail_orbit_size"]
    require(sum(category_cosets.values()) == 512, "coset weights do not total 512")
    require(sum(category_raw.values()) == 4096, "raw weights do not total 4096")
    require(
        orbit_categories
        == Counter({"positive_weight": 81, "saorin_guard_only": 1, "uncovered": 6}),
        "coverage-labelled isomorphism orbit counts changed",
    )
    require(
        category_cosets
        == Counter({"positive_weight": 460, "saorin_guard_only": 8, "uncovered": 44}),
        "coverage-labelled gauge-coset weights changed",
    )
    require(
        category_raw
        == Counter(
            {"positive_weight": 3680, "saorin_guard_only": 64, "uncovered": 352}
        ),
        "coverage-labelled raw-tail weights changed",
    )
    require(
        result["uncovered_filtered_isomorphism_class_count"] == 6
        and result["uncovered_gauge_coset_count"] == 44
        and result["uncovered_raw_tail_assignment_count"] == 352,
        "recorded uncovered totals disagree",
    )

    print(
        json.dumps(
            {
                "status": "pass",
                "independent_action_model": (
                    "bilinear b'(r,q)=b(phi_2^-1 r,g_4^-1 q)"
                ),
                "graded_flag_stabilizer_order": len(elements),
                "arrow_gauge_order": len(translations),
                "gauge_cosets": len(gauge_cosets),
                "filtered_isomorphism_orbits": len(verified_rows),
                "isomorphism_orbit_categories": dict(
                    sorted(orbit_categories.items())
                ),
                "category_gauge_coset_weights": dict(
                    sorted(category_cosets.items())
                ),
                "category_raw_tail_weights": dict(sorted(category_raw.items())),
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
