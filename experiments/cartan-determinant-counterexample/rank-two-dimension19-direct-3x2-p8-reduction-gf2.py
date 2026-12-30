#!/usr/bin/env python3
"""Exact GF(2) tail, gauge, stabilizer, and theory reduction for P8."""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Sequence


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    equation_rref,
    gf2_apply_linear_map,
    gf2_canonical_basis,
    gf2_image_basis,
    gf2_invertible_column_matrices,
    gf2_minimal_bipartite_relation_layers,
    gf2_nullspace,
    gf2_primal_representatives_dual_to,
    gf2_span,
    gf2_standard_basis,
    gf2_tensor_endomorphism_columns,
    gf2_tensor_subspace,
    positive_integral_weight,
    saorin_guard_sequence,
)


ARROWS = (3, 2)
ARROW_COUNT = sum(ARROWS)
PROFILE_INDEX = 8
TAIL_DIMENSION = 8


def dot(left: int, right: int) -> int:
    return (left & right).bit_count() & 1


def tensor_pair(left: int, right: int, right_dimension: int) -> int:
    answer = 0
    for left_index in range(left.bit_length()):
        if not left >> left_index & 1:
            continue
        answer ^= right << (left_index * right_dimension)
    return answer


def inverse_columns(columns: Sequence[int]) -> tuple[int, ...]:
    dimension = len(columns)
    answer = []
    for target in gf2_standard_basis(dimension):
        preimages = [
            source
            for source in range(1 << dimension)
            if gf2_apply_linear_map(columns, source) == target
        ]
        if len(preimages) != 1:
            raise ValueError("columns do not encode an invertible matrix")
        answer.append(preimages[0])
    return tuple(answer)


def transpose_columns(columns: Sequence[int]) -> tuple[int, ...]:
    dimension = len(columns)
    return tuple(
        sum(((columns[source] >> target) & 1) << source for source in range(dimension))
        for target in range(dimension)
    )


def inverse_transpose_columns(columns: Sequence[int]) -> tuple[int, ...]:
    return transpose_columns(inverse_columns(columns))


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


@dataclass(frozen=True)
class GroupElement:
    x_columns: tuple[int, ...]
    y_columns: tuple[int, ...]
    dual_actions: tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]


def group_elements() -> tuple[GroupElement, ...]:
    answer = []
    for x_columns in gf2_invertible_column_matrices(ARROWS[0]):
        for y_columns in gf2_invertible_column_matrices(ARROWS[1]):
            answer.append(
                GroupElement(
                    x_columns=tuple(x_columns),
                    y_columns=tuple(y_columns),
                    dual_actions=tuple(
                        (
                            alternating_tensor_action(
                                x_columns,
                                y_columns,
                                0,
                                degree,
                            ),
                            alternating_tensor_action(
                                x_columns,
                                y_columns,
                                1,
                                degree,
                            ),
                        )
                        for degree in range(1, 5)
                    ),
                )
            )
    if len(answer) != 1008:
        raise RuntimeError("incorrect GL(3,2) x GL(2,2) order")
    return tuple(answer)


def deserialize_signature(serialized: list[dict]) -> tuple:
    signature = tuple(
        (tuple(layer["h0_basis"]), tuple(layer["h1_basis"]))
        for layer in serialized
    )
    if tuple((len(h0), len(h1)) for h0, h1 in signature) != (
        (3, 2),
        (3, 2),
        (4, 1),
        (0, 2),
    ):
        raise ValueError("signature is not P8")
    return (*signature, ((), ()))


def stabilizes_signature(element: GroupElement, signature: tuple) -> bool:
    return all(
        gf2_image_basis(
            element.dual_actions[degree - 1][start],
            signature[degree - 1][start],
        )
        == signature[degree - 1][start]
        for degree in range(1, 5)
        for start in (0, 1)
    )


def coordinates_in_basis(value: int, basis: Sequence[int]) -> int:
    for coordinates in range(1 << len(basis)):
        if gf2_apply_linear_map(basis, coordinates) == value:
            return coordinates
    raise ValueError("vector does not lie in the supplied basis")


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


def tail_slots(signature: tuple, minimal: tuple) -> tuple[dict, ...]:
    slots = []
    for start in (0, 1):
        target_dual = signature[3][start]
        target_primal = gf2_primal_representatives_dual_to(
            target_dual,
            len(bipartite_words(ARROWS, start, 4)),
        )
        for relation_index, relation in enumerate(minimal[1][start]):
            for target_index, target in enumerate(target_primal):
                slots.append(
                    {
                        "slot_index": len(slots),
                        "leading_degree": 2,
                        "start": start,
                        "relation_index": relation_index,
                        "leading_bits": relation,
                        "target_degree": 4,
                        "target_index": target_index,
                        "target_bits": target,
                    }
                )
    if len(slots) != TAIL_DIMENSION:
        raise RuntimeError("P8 tail space is not eight-dimensional")
    if {slot["start"] for slot in slots} != {1}:
        raise RuntimeError("P8 has an unexpected effective start-zero tail")
    return tuple(slots)


def arrow_count_vector(start: int, word: tuple[int, ...]) -> tuple[int, ...]:
    counts = [0] * ARROW_COUNT
    vertex = start
    for arrow_index in word:
        coordinate = arrow_index if vertex == 0 else ARROWS[0] + arrow_index
        counts[coordinate] += 1
        vertex = 1 - vertex
    return tuple(counts)


@lru_cache(maxsize=None)
def relation_support(start: int, degree: int, bits: int) -> tuple:
    return tuple(
        sorted(
            arrow_count_vector(start, word)
            for word_index, word in enumerate(
                bipartite_words(ARROWS, start, degree)
            )
            if bits >> word_index & 1
        )
    )


@lru_cache(maxsize=None)
def classify_support(support_pattern: tuple) -> tuple[str, tuple[int, ...] | None]:
    rref = equation_rref(support_pattern, ARROW_COUNT)
    weight = positive_integral_weight(rref, ARROW_COUNT)
    guard = (
        None
        if weight is not None
        else saorin_guard_sequence(support_pattern, ARROW_COUNT)
    )
    return (
        "positive_weight"
        if weight is not None
        else "saorin_guard_only"
        if guard is not None
        else "neither",
        weight,
    )


def classify_tail_assignments(
    signature: tuple,
    minimal: tuple,
    slots: tuple[dict, ...],
) -> tuple[list[dict], Counter]:
    rows = []
    categories = Counter()
    for tail_bits in range(1 << len(slots)):
        additions: dict[tuple[int, int, int], list[tuple[int, int]]] = {}
        for slot_index, slot in enumerate(slots):
            if tail_bits >> slot_index & 1:
                key = (
                    int(slot["leading_degree"]),
                    int(slot["start"]),
                    int(slot["relation_index"]),
                )
                additions.setdefault(key, []).append(
                    (int(slot["target_degree"]), int(slot["target_bits"]))
                )
        support_pattern = []
        for degree in range(2, len(signature) + 1):
            for start in (0, 1):
                for relation_index, leading_bits in enumerate(
                    minimal[degree - 1][start]
                ):
                    support = list(relation_support(start, degree, leading_bits))
                    for target_degree, target_bits in additions.get(
                        (degree, start, relation_index),
                        (),
                    ):
                        support.extend(
                            relation_support(start, target_degree, target_bits)
                        )
                    if len(support) >= 2:
                        support_pattern.append(tuple(sorted(support)))
        category, weight = classify_support(tuple(sorted(support_pattern)))
        categories[category] += 1
        rows.append(
            {
                "tail_bits": tail_bits,
                "category": category,
                "positive_integral_weight": (
                    list(weight) if weight is not None else None
                ),
            }
        )
    return rows, categories


def substitute_arrow(
    relation: int,
    *,
    relation_start: int,
    relation_degree: int,
    arrow_start: int,
    arrow_index: int,
    lift: int,
    lift_degree: int,
) -> int:
    old_words = bipartite_words(ARROWS, relation_start, relation_degree)
    lift_words = bipartite_words(ARROWS, arrow_start, lift_degree)
    target_degree = relation_degree + lift_degree - 1
    target_words = bipartite_words(ARROWS, relation_start, target_degree)
    target_indices = {word: index for index, word in enumerate(target_words)}
    answer = 0
    for relation_word_index, word in enumerate(old_words):
        if not relation >> relation_word_index & 1:
            continue
        vertex = relation_start
        for position, local_arrow in enumerate(word):
            if vertex == arrow_start and local_arrow == arrow_index:
                for lift_word_index, lift_word in enumerate(lift_words):
                    if lift >> lift_word_index & 1:
                        changed = word[:position] + lift_word + word[position + 1 :]
                        answer ^= 1 << target_indices[changed]
            vertex = 1 - vertex
    return answer


def arrow_gauge_basis(
    signature: tuple,
    minimal: tuple,
    slots: tuple[dict, ...],
) -> tuple[int, ...]:
    columns = []
    for arrow_start in (0, 1):
        quotient_lifts = gf2_primal_representatives_dual_to(
            signature[2][arrow_start],
            len(bipartite_words(ARROWS, arrow_start, 3)),
        )
        for arrow_index in range(ARROWS[arrow_start]):
            for lift in quotient_lifts:
                column = 0
                for slot_index, slot in enumerate(slots):
                    variation = substitute_arrow(
                        int(slot["leading_bits"]),
                        relation_start=int(slot["start"]),
                        relation_degree=int(slot["leading_degree"]),
                        arrow_start=arrow_start,
                        arrow_index=arrow_index,
                        lift=lift,
                        lift_degree=3,
                    )
                    if dot(
                        signature[3][int(slot["start"])][
                            int(slot["target_index"])
                        ],
                        variation,
                    ):
                        column |= 1 << slot_index
                columns.append(column)
    basis = gf2_canonical_basis(columns)
    if len(basis) != 3:
        raise RuntimeError("P8 cubic-arrow gauge rank is not three")
    return basis


def transform_tail(
    tail_bits: int,
    element: GroupElement,
    signature: tuple,
    minimal: tuple,
) -> int:
    """Transport the P8 tail as a bilinear form on R1 x H4^1."""

    primal_x = inverse_transpose_columns(element.x_columns)
    primal_y = inverse_transpose_columns(element.y_columns)
    relations = minimal[1][1]
    quotient_dual = signature[3][1]
    relation_action = restricted_action(
        alternating_tensor_action(primal_x, primal_y, 1, 2),
        relations,
    )
    quotient_action = restricted_action(
        element.dual_actions[3][1],
        quotient_dual,
    )
    relation_inverse = inverse_columns(relation_action)
    quotient_inverse = inverse_columns(quotient_action)
    transformed = 0
    for relation_index in range(len(relations)):
        relation_preimage = relation_inverse[relation_index]
        for quotient_index in range(len(quotient_dual)):
            quotient_preimage = quotient_inverse[quotient_index]
            value = 0
            for old_relation_index in range(len(relations)):
                if not relation_preimage >> old_relation_index & 1:
                    continue
                row = (tail_bits >> (2 * old_relation_index)) & 3
                value ^= dot(row, quotient_preimage)
            if value:
                transformed |= 1 << (2 * relation_index + quotient_index)
    return transformed


def canonical_gauge_representative(
    tail_bits: int,
    translations: frozenset[int],
) -> int:
    return min(tail_bits ^ translation for translation in translations)


def recover_p8_theory_data(signature: tuple, minimal: tuple) -> dict[str, object]:
    full_u = gf2_standard_basis(3)
    f_space = signature[1][1]
    b_candidates = []
    for b_vector in range(1, 1 << 2):
        row = gf2_tensor_subspace((b_vector,), full_u, 3)
        if gf2_canonical_basis((*row, *f_space)) == row:
            b_candidates.append(b_vector)
    if len(b_candidates) != 1:
        raise RuntimeError("P8 flag does not recover a unique b-line")
    b_vector = b_candidates[0]
    b_tensor_u = tuple(tensor_pair(b_vector, unit, 3) for unit in full_u)
    l_space = gf2_canonical_basis(
        coordinates_in_basis(vector, b_tensor_u) for vector in f_space
    )
    if len(l_space) != 2:
        raise RuntimeError("P8 flag does not recover an L-plane")

    q_space = signature[2][1]
    u_candidates = []
    for u_vector in gf2_span(l_space) - {0}:
        candidate = tensor_pair(tensor_pair(b_vector, u_vector, 3), b_vector, 2)
        if gf2_canonical_basis((candidate,)) == q_space:
            u_candidates.append(u_vector)
    if len(u_candidates) != 1:
        raise RuntimeError("P8 flag does not recover a unique u-line")

    e_space = signature[1][0]
    e_span = gf2_span(e_space)
    e0_space = gf2_canonical_basis(
        e_vector
        for e_vector in range(1 << 3)
        if tensor_pair(e_vector, b_vector, 2) in e_span
    )
    left_support_vectors = []
    for tensor in e_space:
        for v_index in range(2):
            left_support_vectors.append(
                sum(
                    ((tensor >> (u_index * 2 + v_index)) & 1) << u_index
                    for u_index in range(3)
                )
            )
    left_support = gf2_canonical_basis(left_support_vectors)
    z0_space = gf2_nullspace(l_space, 3)
    y0_space = gf2_nullspace((b_vector,), 2)
    if len(z0_space) != 1 or len(y0_space) != 1:
        raise RuntimeError("P8 annihilator lines were not recovered")
    z0 = z0_space[0]
    y0 = y0_space[0]

    contractions = []
    for tensor in e_space:
        contraction = 0
        for u_index in range(3):
            if z0 >> u_index & 1:
                contraction ^= (tensor >> (u_index * 2)) & 3
        contractions.append(contraction)
    c_space = gf2_canonical_basis(contractions)
    g_relation = tensor_pair(y0, z0, 3)
    g_relation_coordinates = coordinates_in_basis(
        g_relation,
        minimal[1][1],
    )
    return {
        "b_vector": b_vector,
        "l_basis": list(l_space),
        "u_vector": u_candidates[0],
        "e0_dimension": len(e0_space),
        "left_support_dimension": len(left_support),
        "z0_vector": z0,
        "y0_vector": y0,
        "c_z0_dimension": len(c_space),
        "g_relation_coordinates": g_relation_coordinates,
    }


def g_z0_is_zero(tail_bits: int, theory_data: dict[str, object]) -> bool:
    relation_coordinates = int(theory_data["g_relation_coordinates"])
    output = 0
    for relation_index in range(4):
        if relation_coordinates >> relation_index & 1:
            output ^= (tail_bits >> (2 * relation_index)) & 3
    return output == 0


def theory_category(
    gauge_representative: int,
    theory_data: dict[str, object],
) -> str:
    if gauge_representative == 0:
        return "graded_same_simple_split"
    if int(theory_data["e0_dimension"]) == 3:
        return "e0_full_opposite_same_simple_split"
    if (
        int(theory_data["e0_dimension"]) == 2
        and int(theory_data["left_support_dimension"]) < 3
    ):
        return "proper_left_support_same_simple_split"
    if (
        int(theory_data["e0_dimension"]) == 2
        and int(theory_data["c_z0_dimension"]) <= 1
        and g_z0_is_zero(gauge_representative, theory_data)
    ):
        return "c_z0_and_g_z0_opposite_same_simple_split"
    return "theory_residual"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--orbits", required=True, type=Path)
    args = parser.parse_args()
    started = time.monotonic()
    source = json.loads(args.orbits.read_text(encoding="utf-8"))
    profile = source["profiles"][0]
    if profile["profile_index"] != PROFILE_INDEX:
        raise ValueError("orbit input is not direct-(3,2) P8")
    representatives = profile["terminal_orbit_representatives"]
    if len(representatives) != 25:
        raise RuntimeError("P8 does not have 25 homogeneous orbits")

    group_started = time.monotonic()
    group = group_elements()
    group_seconds = time.monotonic() - group_started

    orbit_rows = []
    raw_categories = Counter()
    initial_gauge_categories = Counter()
    filtered_categories = Counter()
    filtered_category_cosets = Counter()
    filtered_category_raw = Counter()
    theory_categories = Counter()
    theory_category_cosets = Counter()
    theory_category_raw = Counter()
    all_filtered_rows = []
    for orbit_index, orbit in enumerate(representatives, start=1):
        orbit_started = time.monotonic()
        signature = deserialize_signature(orbit["signature"])
        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        slots = tail_slots(signature, minimal)
        assignments, assignment_categories = classify_tail_assignments(
            signature,
            minimal,
            slots,
        )
        raw_categories.update(assignment_categories)
        category_by_tail = {
            row["tail_bits"]: row["category"] for row in assignments
        }

        gauge_basis = arrow_gauge_basis(signature, minimal, slots)
        translations = gf2_span(gauge_basis)
        gauge_cosets = {
            canonical_gauge_representative(tail_bits, translations)
            for tail_bits in range(1 << TAIL_DIMENSION)
        }
        if len(gauge_cosets) != 32:
            raise RuntimeError("P8 gauge quotient does not have 32 cosets")
        coset_category = {}
        for representative in gauge_cosets:
            constituent_categories = {
                category_by_tail[representative ^ translation]
                for translation in translations
            }
            category = (
                "positive_weight"
                if "positive_weight" in constituent_categories
                else "saorin_guard_only"
                if "saorin_guard_only" in constituent_categories
                else "uncovered"
            )
            coset_category[representative] = category
            initial_gauge_categories[category] += 1

        stabilizer = tuple(
            element
            for element in group
            if stabilizes_signature(element, signature)
        )
        if len(stabilizer) != orbit["stabilizer_order"]:
            raise RuntimeError("reconstructed P8 stabilizer order changed")
        for element in stabilizer:
            transformed_gauge = gf2_canonical_basis(
                transform_tail(vector, element, signature, minimal)
                for vector in gauge_basis
            )
            if transformed_gauge != gauge_basis:
                raise RuntimeError("P8 stabilizer does not normalize arrow gauge")
        images = {
            (element_index, representative): canonical_gauge_representative(
                transform_tail(representative, element, signature, minimal),
                translations,
            )
            for element_index, element in enumerate(stabilizer)
            for representative in gauge_cosets
        }

        theory_data = recover_p8_theory_data(signature, minimal)
        remaining = set(gauge_cosets)
        filtered_rows = []
        while remaining:
            seed = min(remaining)
            stabilizer_orbit = {
                images[element_index, seed]
                for element_index in range(len(stabilizer))
            }
            if any(
                {
                    images[element_index, representative]
                    for element_index in range(len(stabilizer))
                }
                != stabilizer_orbit
                for representative in stabilizer_orbit
            ):
                raise RuntimeError("P8 single-step images are not a full orbit")
            coverage_categories = {
                coset_category[representative]
                for representative in stabilizer_orbit
            }
            coverage = (
                "positive_weight"
                if "positive_weight" in coverage_categories
                else "saorin_guard_only"
                if "saorin_guard_only" in coverage_categories
                else "uncovered"
            )
            constituent_theory = {
                theory_category(representative, theory_data)
                for representative in stabilizer_orbit
            }
            if len(constituent_theory) != 1:
                raise RuntimeError("P8 theory category is not stabilizer-invariant")
            theory = next(iter(constituent_theory))
            post_theory = (
                "covered_by_support_or_guard"
                if coverage != "uncovered"
                else "excluded_by_p8_same_simple_split"
                if theory != "theory_residual"
                else "live_bounded_residual"
            )
            stabilizer_order = sum(
                images[element_index, seed] == seed
                for element_index in range(len(stabilizer))
            )
            record = {
                "graded_orbit_index": orbit_index,
                "canonical_tail_bits": seed,
                "constituent_gauge_coset_representatives": sorted(
                    stabilizer_orbit
                ),
                "graded_stabilizer_orbit_size_on_gauge_cosets": len(
                    stabilizer_orbit
                ),
                "graded_stabilizer_order_on_gauge_coset": stabilizer_order,
                "semidirect_raw_tail_orbit_size": (
                    len(stabilizer_orbit) * len(translations)
                ),
                "coverage_category": coverage,
                "theory_category": theory,
                "post_theory_status": post_theory,
                "theory_invariants": {
                    "e0_dimension": theory_data["e0_dimension"],
                    "left_support_dimension": theory_data[
                        "left_support_dimension"
                    ],
                    "c_z0_dimension": theory_data["c_z0_dimension"],
                    "g_z0_is_zero": g_z0_is_zero(seed, theory_data),
                },
            }
            filtered_rows.append(record)
            all_filtered_rows.append(record)
            filtered_categories[coverage] += 1
            filtered_category_cosets[coverage] += len(stabilizer_orbit)
            filtered_category_raw[coverage] += (
                len(stabilizer_orbit) * len(translations)
            )
            if coverage == "uncovered":
                theory_categories[post_theory] += 1
                theory_category_cosets[post_theory] += len(stabilizer_orbit)
                theory_category_raw[post_theory] += (
                    len(stabilizer_orbit) * len(translations)
                )
            remaining.difference_update(stabilizer_orbit)

        orbit_rows.append(
            {
                "graded_orbit_index": orbit_index,
                "homogeneous_flag_orbit_size": orbit["orbit_size"],
                "graded_flag_stabilizer_order": len(stabilizer),
                "tail_coordinate_count": len(slots),
                "tail_assignment_count": len(assignments),
                "raw_assignment_category_codes": "".join(
                    {
                        "positive_weight": "P",
                        "saorin_guard_only": "S",
                        "neither": "N",
                    }[row["category"]]
                    for row in assignments
                ),
                "raw_support_category_counts": dict(
                    sorted(assignment_categories.items())
                ),
                "arrow_gauge_rank": len(gauge_basis),
                "arrow_gauge_basis": list(gauge_basis),
                "gauge_coset_count": len(gauge_cosets),
                "initial_gauge_coset_category_counts": dict(
                    sorted(Counter(coset_category.values()).items())
                ),
                "initial_gauge_cosets": [
                    {
                        "canonical_tail_bits": representative,
                        "category": coset_category[representative],
                    }
                    for representative in sorted(gauge_cosets)
                ],
                "theory_flag_data": theory_data,
                "filtered_isomorphism_orbit_count": len(filtered_rows),
                "filtered_isomorphism_orbits": filtered_rows,
                "elapsed_seconds": time.monotonic() - orbit_started,
            }
        )

    uncovered_filtered = [
        row
        for row in all_filtered_rows
        if row["coverage_category"] == "uncovered"
    ]
    theory_excluded = [
        row
        for row in uncovered_filtered
        if row["post_theory_status"] == "excluded_by_p8_same_simple_split"
    ]
    live = [
        row
        for row in uncovered_filtered
        if row["post_theory_status"] == "live_bounded_residual"
    ]
    if initial_gauge_categories != Counter(
        {"positive_weight": 718, "saorin_guard_only": 15, "uncovered": 67}
    ):
        raise RuntimeError("P8 gauge-coset support counts changed")
    if len(uncovered_filtered) != 13:
        raise RuntimeError("P8 stabilizer residual is not thirteen classes")
    if {
        (row["graded_orbit_index"], row["canonical_tail_bits"])
        for row in theory_excluded
    } != {(22, 12), (22, 28)}:
        raise RuntimeError("P8 exact theory exclusions changed")
    if len(live) != 11:
        raise RuntimeError("P8 theory residual is not eleven classes")

    print(
        json.dumps(
            {
                "field": "GF(2)",
                "direct_arrows": list(ARROWS),
                "profile_index": PROFILE_INDEX,
                "homogeneous_flag_orbit_count": len(orbit_rows),
                "tail_coordinate_count": TAIL_DIMENSION,
                "tail_assignments_per_homogeneous_orbit": 1 << TAIL_DIMENSION,
                "raw_tail_assignment_count": sum(raw_categories.values()),
                "raw_support_category_counts": dict(sorted(raw_categories.items())),
                "arrow_gauge_rank_distribution": {"3": len(orbit_rows)},
                "gauge_coset_count": sum(
                    row["gauge_coset_count"] for row in orbit_rows
                ),
                "initial_gauge_coset_category_counts": dict(
                    sorted(initial_gauge_categories.items())
                ),
                "filtered_isomorphism_orbit_count": len(all_filtered_rows),
                "filtered_isomorphism_coverage_category_counts": dict(
                    sorted(filtered_categories.items())
                ),
                "filtered_coverage_gauge_coset_weights": dict(
                    sorted(filtered_category_cosets.items())
                ),
                "filtered_coverage_raw_tail_weights": dict(
                    sorted(filtered_category_raw.items())
                ),
                "support_guard_uncovered_filtered_class_count": len(
                    uncovered_filtered
                ),
                "post_theory_status_counts_on_uncovered": dict(
                    sorted(theory_categories.items())
                ),
                "post_theory_gauge_coset_weights_on_uncovered": dict(
                    sorted(theory_category_cosets.items())
                ),
                "post_theory_raw_tail_weights_on_uncovered": dict(
                    sorted(theory_category_raw.items())
                ),
                "theory_excluded_representatives": theory_excluded,
                "live_filtered_isomorphism_class_count": len(live),
                "live_filtered_isomorphism_representatives": live,
                "orbits": orbit_rows,
                "cache_sizes": {
                    "support_patterns": classify_support.cache_info().currsize,
                    "relation_supports": relation_support.cache_info().currsize,
                },
                "timings_seconds": {
                    "group_construction": group_seconds,
                    "total": time.monotonic() - started,
                },
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
