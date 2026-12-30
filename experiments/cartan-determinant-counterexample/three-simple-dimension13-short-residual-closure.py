#!/usr/bin/env python3
"""Enumerate all normal languages for the eleven short residual dim-13 rows."""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import itertools
import json
import math
import sys
from collections import Counter
from functools import lru_cache, reduce
from pathlib import Path

import sympy
from sympy import Matrix, ilcm


ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "data/cartan-determinant-counterexample/three-simple-dimension13-structural-exclusion.json"
TARGETS = (26, 32, 33, 61, 62, 75, 76, 79, 88, 143, 144)
EXPECTED_LANGUAGE_COUNTS = {
    26: 45,
    32: 4,
    33: 21,
    61: 1,
    62: 11,
    75: 5,
    76: 16,
    79: 7,
    88: 7,
    143: 5,
    144: 8,
}
EXPECTED_SUPPORT_COUNTS = {
    26: {"positive_weight": 1029, "guard_only": 18, "neither": 129},
    32: {"positive_weight": 18},
    33: {"positive_weight": 203, "guard_only": 12, "neither": 37},
    61: {"positive_weight": 2},
    62: {"positive_weight": 55, "guard_only": 3},
    75: {"positive_weight": 18, "neither": 7},
    76: {"positive_weight": 99, "guard_only": 6, "neither": 21},
    79: {"positive_weight": 23, "guard_only": 1},
    88: {"positive_weight": 29, "neither": 7},
    143: {"positive_weight": 11, "guard_only": 1},
    144: {"positive_weight": 21, "guard_only": 1},
}


def arrows_for(matrix):
    arrows = []
    for source in range(3):
        for target in range(3):
            for parallel in range(matrix[source][target]):
                arrows.append((source, target, parallel, f"a{len(arrows)}"))
    return tuple(arrows)


def composable_words(arrows, length):
    answer = [()]
    for _ in range(length):
        answer = [
            (*prefix, arrow)
            for prefix in answer
            for arrow in range(len(arrows))
            if not prefix or arrows[prefix[-1]][1] == arrows[arrow][0]
        ]
    return tuple(answer)


def endpoints(arrows, word):
    return arrows[word[0]][0], arrows[word[-1]][1]


def radical_square_corners(cartan, arrow_matrix):
    return tuple(
        tuple(
            cartan[target][source]
            - int(target == source)
            - arrow_matrix[source][target]
            for source in range(3)
        )
        for target in range(3)
    )


def cartan_of_normal_words(arrows, normal):
    answer = [[int(i == j) for j in range(3)] for i in range(3)]
    for word in normal:
        source, target = endpoints(arrows, word)
        answer[target][source] += 1
    return answer


def enumerate_languages(cartan, arrow_matrix):
    arrows = arrows_for(arrow_matrix)
    higher = radical_square_corners(cartan, arrow_matrix)
    initial_remaining = tuple(
        higher[target][source] for source in range(3) for target in range(3)
    )
    higher_budget = sum(initial_remaining)
    maximum_length = higher_budget + 1
    words_by_length = {
        length: composable_words(arrows, length)
        for length in range(2, maximum_length + 1)
    }
    languages = []

    def search(length, previous_layer, remaining, layers):
        if sum(remaining) == 0:
            normal_higher = tuple(word for layer in layers for word in layer)
            full_normal = tuple((i,) for i in range(len(arrows))) + normal_higher
            assert cartan_of_normal_words(arrows, full_normal) == [list(row) for row in cartan]
            languages.append(tuple(layers))
            return
        if length > maximum_length:
            return
        if length == 2:
            allowed = words_by_length[length]
        else:
            allowed = tuple(
                word
                for word in words_by_length[length]
                if word[:-1] in previous_layer and word[1:] in previous_layer
            )
        allowed = tuple(
            word
            for word in allowed
            if remaining[3 * endpoints(arrows, word)[0] + endpoints(arrows, word)[1]]
        )
        for count in range(1, min(len(allowed), sum(remaining)) + 1):
            for chosen in itertools.combinations(allowed, count):
                new_remaining = list(remaining)
                valid = True
                for word in chosen:
                    source, target = endpoints(arrows, word)
                    index = 3 * source + target
                    new_remaining[index] -= 1
                    if new_remaining[index] < 0:
                        valid = False
                        break
                if valid:
                    search(
                        length + 1,
                        frozenset(chosen),
                        tuple(new_remaining),
                        (*layers, tuple(chosen)),
                    )

    search(2, frozenset(), initial_remaining, ())
    assert len(languages) == len(set(languages))
    return arrows, higher_budget, maximum_length, tuple(languages)


def minimal_tips(arrows, normal):
    maximum_normal_length = max(map(len, normal))
    tips = set()
    for length in range(2, maximum_normal_length + 2):
        for word in composable_words(arrows, length):
            if word in normal:
                continue
            if all(
                word[:cut] in normal and word[cut:] in normal
                for cut in range(1, length)
            ):
                tips.add(word)
    return tuple(sorted(tips, key=lambda word: (len(word), word)))


def tail_coordinates(arrows, normal, tips):
    coordinates = []
    for tip in tips:
        tails = sorted(
            (
                word
                for word in normal
                if len(word) >= 2
                and endpoints(arrows, word) == endpoints(arrows, tip)
                and (len(word), word) < (len(tip), tip)
            ),
            key=lambda word: (len(word), word),
        )
        coordinates.extend((tip, tail) for tail in tails)
    return tuple(coordinates)


def word_name(word, arrows):
    return "*".join(arrows[index][3] for index in word)


def arrow_count_vector(word, arrow_count):
    return tuple(word.count(index) for index in range(arrow_count))


def equation_rref(support_pattern, arrow_count):
    rows = []
    for support in support_pattern:
        base = support[0]
        for vector in support[1:]:
            difference = tuple(
                vector[index] - base[index] for index in range(arrow_count)
            )
            if any(difference):
                rows.append(difference)
    if not rows:
        return ()
    reduced, _pivots = Matrix(rows).rref()
    return tuple(
        tuple(value for value in reduced.row(index))
        for index in range(reduced.rows)
        if any(reduced.row(index))
    )


@lru_cache(maxsize=None)
def positive_integral_weight(rref, arrow_count):
    coefficient_rows = [list(row) for row in rref]
    right_hand_side = [0] * len(coefficient_rows)
    coefficient_rows.append([1] * arrow_count)
    right_hand_side.append(1)
    coefficient_matrix = Matrix(coefficient_rows)
    augmented = coefficient_matrix.row_join(Matrix(right_hand_side))
    rank = coefficient_matrix.rank()
    if augmented.rank() != rank:
        return None
    independent_rows = coefficient_matrix.T.rref()[1]
    equations = Matrix([coefficient_rows[index] for index in independent_rows])
    constants = Matrix([right_hand_side[index] for index in independent_rows])
    vertices = set()
    for zero_coordinates in itertools.combinations(
        range(arrow_count), arrow_count - rank
    ):
        rows = [list(equations.row(index)) for index in range(equations.rows)]
        values = list(constants)
        for coordinate in zero_coordinates:
            row = [0] * arrow_count
            row[coordinate] = 1
            rows.append(row)
            values.append(0)
        square = Matrix(rows)
        if square.rank() != arrow_count:
            continue
        solution = tuple(square.inv() * Matrix(values))
        if all(value >= 0 for value in solution):
            vertices.add(solution)
    if not vertices or any(
        all(vertex[index] == 0 for vertex in vertices)
        for index in range(arrow_count)
    ):
        return None
    rationals = [
        sum(vertex[index] for vertex in vertices) for index in range(arrow_count)
    ]
    common_denominator = 1
    for value in rationals:
        common_denominator = ilcm(common_denominator, int(value.q))
    integers = [int(value * common_denominator) for value in rationals]
    divisor = reduce(math.gcd, integers)
    integers = tuple(value // divisor for value in integers)
    assert all(value > 0 for value in integers)
    assert all(
        sum(coefficient * value for coefficient, value in zip(row, integers)) == 0
        for row in rref
    )
    return integers


def projected_rref(rref, columns):
    if not rref:
        return ()
    rows = [tuple(row[index] for index in columns) for row in rref]
    if not any(any(row) for row in rows):
        return ()
    reduced, _pivots = Matrix(rows).rref()
    return tuple(
        tuple(value for value in reduced.row(index))
        for index in range(reduced.rows)
        if any(reduced.row(index))
    )


def saorin_guard_sequence(support_pattern, arrow_count):
    relation_pairs = tuple(
        pair
        for relation_support in support_pattern
        for pair in itertools.combinations(relation_support, 2)
    )

    @lru_cache(maxsize=None)
    def search(active):
        if not active:
            return ()
        active_set = set(active)
        internal_pairs = tuple(
            pair
            for pair in relation_pairs
            if all(
                all(
                    count == 0
                    for index, count in enumerate(vector)
                    if index not in active_set
                )
                for vector in pair
            )
        )
        internal_rref = equation_rref(internal_pairs, arrow_count)
        for size in range(len(active), 0, -1):
            for removed in itertools.combinations(active, size):
                restricted = projected_rref(internal_rref, removed)
                local_weight = positive_integral_weight(restricted, len(removed))
                if local_weight is None:
                    continue
                remaining = tuple(index for index in active if index not in removed)
                tail = search(remaining)
                if tail is None:
                    continue
                weight = [0] * arrow_count
                for index, value in zip(removed, local_weight, strict=True):
                    weight[index] = value
                assert all(
                    sum(coefficient * value for coefficient, value in zip(row, weight))
                    == 0
                    for row in internal_rref
                )
                return (
                    {
                        "active": active,
                        "removed": removed,
                        "weight": tuple(weight),
                    },
                    *tail,
                )
        return None

    return search(tuple(range(arrow_count)))


def support_pattern_for_mask(tips, coordinates, mask, arrow_count):
    tails = {tip: [] for tip in tips}
    for bit, (tip, tail) in enumerate(coordinates):
        if mask & (1 << bit):
            tails[tip].append(tail)
    supports = []
    for tip in tips:
        if tails[tip]:
            supports.append(
                tuple(
                    sorted(
                        [arrow_count_vector(tip, arrow_count)]
                        + [arrow_count_vector(tail, arrow_count) for tail in tails[tip]]
                    )
                )
            )
    return tuple(sorted(supports))


def find_reduction(word, tips):
    candidates = []
    for tip in tips:
        for position in range(len(word) - len(tip) + 1):
            if word[position : position + len(tip)] == tip:
                candidates.append((position, tip))
    return min(candidates, default=None, key=lambda item: (item[0], len(item[1]), item[1]))


def reduce_symbolic_integer(polynomial, tips, tails):
    polynomial = {
        word: sympy.expand(coefficient)
        for word, coefficient in polynomial.items()
        if coefficient != 0
    }
    while True:
        reducible = [word for word in polynomial if find_reduction(word, tips)]
        if not reducible:
            return polynomial
        word = max(reducible, key=lambda value: (len(value), value))
        coefficient = polynomial.pop(word)
        position, tip = find_reduction(word, tips)
        prefix = word[:position]
        suffix = word[position + len(tip) :]
        for tail, variable in tails[tip]:
            replacement = prefix + tail + suffix
            value = sympy.expand(polynomial.get(replacement, 0) + coefficient * variable)
            if value != 0:
                polynomial[replacement] = value
            else:
                polynomial.pop(replacement, None)


def proper_overlaps(left, right):
    for length in range(1, min(len(left), len(right))):
        if left[-length:] == right[:length]:
            yield length


def overlap_equations_integer(tips, coordinates):
    variables = sympy.symbols(f"x0:{len(coordinates)}")
    tails = {tip: [] for tip in tips}
    for variable, (tip, tail) in zip(variables, coordinates, strict=True):
        tails[tip].append((tail, variable))
    equations = set()
    for left in tips:
        for right in tips:
            for overlap_length in proper_overlaps(left, right):
                prefix = left[:-overlap_length]
                suffix = right[overlap_length:]
                composition = {}
                for tail, variable in tails[left]:
                    word = tail + suffix
                    composition[word] = sympy.expand(
                        composition.get(word, 0) - variable
                    )
                for tail, variable in tails[right]:
                    word = prefix + tail
                    composition[word] = sympy.expand(
                        composition.get(word, 0) + variable
                    )
                remainder = reduce_symbolic_integer(composition, tips, tails)
                equations.update(
                    sympy.expand(value) for value in remainder.values() if value != 0
                )
    canonical = set()
    for equation in equations:
        polynomial = sympy.Poly(equation, *variables, domain=sympy.ZZ)
        if polynomial.LC() < 0:
            polynomial = -polynomial
        canonical.add(sympy.expand(polynomial.as_expr()))
    return variables, tuple(sorted(canonical, key=str))


def universally_forbidden_by_unit_monomial(mask, variables, equations):
    witnesses = []
    for equation in equations:
        polynomial = sympy.Poly(equation, *variables, domain=sympy.ZZ)
        if len(polynomial.terms()) != 1:
            continue
        monomial, coefficient = polynomial.terms()[0]
        if abs(int(coefficient)) != 1:
            continue
        support = tuple(index for index, exponent in enumerate(monomial) if exponent)
        if all(mask & (1 << index) for index in support):
            witnesses.append(str(equation))
    return tuple(witnesses)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    source = json.loads(INPUT.read_text())
    rows = {row["pair_index"]: row for row in source["rows"]}
    output_rows = []
    global_categories = Counter()
    for index in TARGETS:
        row = rows[index]
        assert row["classification"] == "survives_current_structural_filters"
        cartan = row["cartan"]
        matrix = row["arrow_multiplicities_rows_are_sources"]
        arrows, budget, cutoff, languages = enumerate_languages(cartan, matrix)
        assert len(languages) == EXPECTED_LANGUAGE_COUNTS[index]
        cell_data = []
        row_categories = Counter()
        for cell, layers in enumerate(languages):
            assert layers and max(len(word) for layer in layers for word in layer) <= 3
            normal = tuple((i,) for i in range(len(arrows))) + tuple(
                word for layer in layers for word in layer
            )
            tips = minimal_tips(arrows, normal)
            coordinates = tail_coordinates(arrows, normal, tips)
            variables, overlap_equations = overlap_equations_integer(tips, coordinates)
            categories = Counter()
            example_neither = None
            neither_after_unit_monomial = []
            support_certificates = []
            for mask in range(1 << len(coordinates)):
                support_pattern = support_pattern_for_mask(
                    tips, coordinates, mask, len(arrows)
                )
                rref = equation_rref(support_pattern, len(arrows))
                weight = positive_integral_weight(rref, len(arrows))
                guard = saorin_guard_sequence(support_pattern, len(arrows))
                witnesses = ()
                if weight is not None:
                    categories["positive_weight"] += 1
                    category = "positive_weight"
                elif guard is not None:
                    categories["guard_only"] += 1
                    category = "recursive_saorin_guard"
                else:
                    categories["neither"] += 1
                    witnesses = universally_forbidden_by_unit_monomial(
                        mask, variables, overlap_equations
                    )
                    if not witnesses:
                        neither_after_unit_monomial.append(mask)
                    category = "overlap_impossible_unit_monomial"
                    if example_neither is None:
                        example_neither = {
                            "mask": mask,
                            "support_pattern": support_pattern,
                            "rref": rref,
                        }
                support_certificates.append(
                    {
                        "mask": mask,
                        "nonzero_coordinate_indices": [
                            bit for bit in range(len(coordinates)) if mask & (1 << bit)
                        ],
                        "relation_arrow_count_supports": [
                            [list(vector) for vector in relation]
                            for relation in support_pattern
                        ],
                        "category": category,
                        "positive_integral_arrow_weight": list(weight)
                        if weight is not None
                        else None,
                        "recursive_saorin_guard": list(guard)
                        if guard is not None and weight is None
                        else None,
                        "unit_monomial_overlap_witnesses": list(witnesses),
                    }
                )
            assert not neither_after_unit_monomial
            row_categories.update(categories)
            cell_data.append(
                {
                    "cell": cell,
                    "layers": [
                        [word_name(word, arrows) for word in layer] for layer in layers
                    ],
                    "tips": [word_name(word, arrows) for word in tips],
                    "coordinate_count": len(coordinates),
                    "coordinates": [
                        {
                            "tip": word_name(tip, arrows),
                            "tail": word_name(tail, arrows),
                        }
                        for tip, tail in coordinates
                    ],
                    "all_boolean_support_categories": dict(categories),
                    "example_neither": example_neither,
                    "overlap_equations_over_Z": [str(value) for value in overlap_equations],
                    "neither_masks_not_forbidden_by_unit_monomial_overlap": neither_after_unit_monomial,
                    "support_certificates": support_certificates,
                }
            )
        assert dict(row_categories) == EXPECTED_SUPPORT_COUNTS[index], (
            index,
            row_categories,
            EXPECTED_SUPPORT_COUNTS[index],
        )
        global_categories.update(row_categories)
        output_rows.append(
            {
                "pair_index": index,
                "cartan": cartan,
                "arrow_matrix": matrix,
                "arrows": [
                    {"index": i, "source": a[0], "target": a[1], "parallel": a[2], "name": a[3]}
                    for i, a in enumerate(arrows)
                ],
                "higher_budget": budget,
                "cutoff": cutoff,
                "language_count": len(languages),
                "cells": cell_data,
                "all_boolean_support_categories": dict(row_categories),
            }
        )
    assert sum(EXPECTED_LANGUAGE_COUNTS.values()) == 130
    assert global_categories == {
        "positive_weight": 1508,
        "guard_only": 42,
        "neither": 201,
    }
    assert sum(
        1 << cell["coordinate_count"]
        for row in output_rows
        for cell in row["cells"]
    ) == 1751

    script_path = Path(__file__).resolve()
    result = {
        "schema": "cartan-three-simple-dimension13-eleven-short-residual-closure-v1",
        "status": "exact combinatorial closure plus proved/agent field-independent exclusion",
        "scope": {
            "dimension": 13,
            "split_basic_simples": 3,
            "pair_indices": list(TARGETS),
            "coefficient_fields": "arbitrary fields",
            "path_order": "length then arrow-index lexicographic order",
            "arrow_products": "left-to-right",
            "normal_language_scope": (
                "all factorial normal-word languages with the recorded Cartan "
                "and arrow matrices; the rigorous all-length cutoff is dim(J^2)+1"
            ),
        },
        "summary": {
            "pair_patterns": len(TARGETS),
            "normal_language_cells": sum(EXPECTED_LANGUAGE_COUNTS.values()),
            "boolean_coefficient_support_patterns": 1751,
            "positive_weight_support_patterns": global_categories["positive_weight"],
            "recursive_guard_only_support_patterns": global_categories["guard_only"],
            "support_patterns_without_grading_certificate": global_categories["neither"],
            "unresolved_after_unit_monomial_overlaps": 0,
        },
        "proof_notes": {
            "language_exhaustion": (
                "A normal word of length L forces distinct normal contiguous words "
                "in lengths 2 through L, so L-1<=dim(J^2). The recursion enforces "
                "factoriality and exact corner capacities through that cutoff."
            ),
            "grading": (
                "Every completely reduced relation support in 1508 cases preserves "
                "a strictly positive integral arrow weight. Another 42 cases have "
                "recursive nonnegative guard sequences, so claim 26 and Saorin apply."
            ),
            "overlaps": (
                "For each of the other 201 zero/nonzero supports, a proper overlap "
                "reduces over Z to a unit-coefficient monomial in coordinates all "
                "declared nonzero. Such a support is impossible over every field."
            ),
        },
        "rows": output_rows,
        "reproduction": {
            "command": f"uv run python {script_path.relative_to(ROOT)} --output {args.output}",
            "python": sys.version,
            "script_sha256": hashlib.sha256(script_path.read_bytes()).hexdigest(),
            "input_relative_path": str(INPUT.relative_to(ROOT)),
            "input_sha256": hashlib.sha256(INPUT.read_bytes()).hexdigest(),
            "generated_at": dt.datetime.now().astimezone().isoformat(),
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True, default=str) + "\n")
    print(json.dumps(result["summary"], sort_keys=True))


if __name__ == "__main__":
    main()
