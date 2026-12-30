#!/usr/bin/env python3
"""Enumerate factorial normal languages for dim-13 rows 24, 27, 43, and 48."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

import sympy
from sympy import Eq, Matrix, ilcm, symbols
from sympy.solvers.simplex import InfeasibleLPError, lpmin


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data/cartan-determinant-counterexample/three-simple-dimension13-structural-exclusion.json"
TARGETS = (24, 27, 43, 48)
EXPECTED_LANGUAGE_COUNTS = {24: 12, 27: 6, 43: 0, 48: 12}
EXPECTED_AMBIENT_GF2_POINTS = {24: 144, 27: 34, 43: 0, 48: 84}
EXPECTED_NONWEIGHT_SUPPORT_CLASSIFICATIONS = {
    24: {"overlap_forbidden": 51, "nonadmissible_idempotent": 9},
    27: {"overlap_forbidden": 12, "nonadmissible_idempotent": 3},
    43: {},
    48: {"overlap_forbidden": 13},
}


def arrows_for(matrix):
    return tuple(
        (source, target, parallel, f"a{index}")
        for index, (source, target, parallel) in enumerate(
            (source, target, parallel)
            for source in range(3)
            for target in range(3)
            for parallel in range(matrix[source][target])
        )
    )


def composable_words(arrows, length):
    words = [()]
    for _ in range(length):
        words = [
            (*prefix, arrow)
            for prefix in words
            for arrow in range(len(arrows))
            if not prefix or arrows[prefix[-1]][1] == arrows[arrow][0]
        ]
    return tuple(words)


def endpoints(arrows, word):
    return arrows[word[0]][0], arrows[word[-1]][1]


def word_name(arrows, word):
    return "*".join(arrows[index][3] for index in word)


def higher_corner_dimensions(cartan, matrix):
    return tuple(
        tuple(
            cartan[target][source]
            - int(source == target)
            - matrix[source][target]
            for source in range(3)
        )
        for target in range(3)
    )


def enumerate_languages(cartan, matrix):
    arrows = arrows_for(matrix)
    higher = higher_corner_dimensions(cartan, matrix)
    remaining = tuple(
        higher[target][source]
        for source in range(3)
        for target in range(3)
    )
    budget = sum(remaining)
    words = {
        length: composable_words(arrows, length)
        for length in range(2, budget + 2)
    }
    languages = []

    def search(length, previous, capacities, layers):
        if sum(capacities) == 0:
            languages.append(tuple(layers))
            return
        if length > budget + 1:
            return
        if length == 2:
            allowed = words[length]
        else:
            allowed = tuple(
                word
                for word in words[length]
                if word[:-1] in previous and word[1:] in previous
            )
        allowed = tuple(
            word
            for word in allowed
            if capacities[3 * endpoints(arrows, word)[0] + endpoints(arrows, word)[1]]
        )
        # A nonempty layer is necessary until all capacities are used.
        from itertools import combinations

        for count in range(1, min(len(allowed), sum(capacities)) + 1):
            for chosen in combinations(allowed, count):
                next_capacities = list(capacities)
                for word in chosen:
                    source, target = endpoints(arrows, word)
                    next_capacities[3 * source + target] -= 1
                if min(next_capacities) >= 0:
                    search(
                        length + 1,
                        frozenset(chosen),
                        tuple(next_capacities),
                        (*layers, tuple(chosen)),
                    )

    search(2, frozenset(), remaining, ())
    assert len(languages) == len(set(languages))
    return arrows, higher, tuple(languages)


def minimal_tips(arrows, normal):
    maximum = max(map(len, normal))
    tips = []
    for length in range(2, maximum + 2):
        for word in composable_words(arrows, length):
            if word in normal:
                continue
            if all(
                word[:cut] in normal and word[cut:] in normal
                for cut in range(1, length)
            ):
                tips.append(word)
    return tuple(sorted(tips, key=lambda word: (len(word), word)))


def tail_coordinates(arrows, normal, tips):
    return tuple(
        (tip, tail)
        for tip in tips
        for tail in sorted(normal, key=lambda word: (len(word), word))
        if len(tail) >= 2
        and endpoints(arrows, tip) == endpoints(arrows, tail)
        and (len(tail), tail) < (len(tip), tip)
    )


def find_reduction(word, tips):
    candidates = []
    for tip in tips:
        for position in range(len(word) - len(tip) + 1):
            if word[position : position + len(tip)] == tip:
                candidates.append((position, tip))
    return min(candidates, default=None, key=lambda item: (item[0], len(item[1]), item[1]))


def reduce_symbolic(polynomial, tips, tails):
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
            if value:
                polynomial[replacement] = value
            else:
                polynomial.pop(replacement, None)


def overlap_equations(tips, coordinates):
    variables = symbols(f"x0:{len(coordinates)}")
    tails = {tip: [] for tip in tips}
    for variable, (tip, tail) in zip(variables, coordinates, strict=True):
        tails[tip].append((tail, variable))
    equations = set()
    for left in tips:
        for right in tips:
            for overlap_length in range(1, min(len(left), len(right))):
                if left[-overlap_length:] != right[:overlap_length]:
                    continue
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
                remainder = reduce_symbolic(composition, tips, tails)
                equations.update(
                    sympy.expand(value) for value in remainder.values() if value != 0
                )
    canonical = set()
    for equation in equations:
        polynomial = sympy.Poly(equation, *variables, domain=sympy.ZZ)
        content, primitive = polynomial.primitive()
        assert abs(int(content)) == 1
        if primitive.LC() < 0:
            primitive = -primitive
        canonical.add(sympy.expand(primitive.as_expr()))
    return variables, tuple(sorted(canonical, key=str))


def arrow_count_vector(word, number_of_arrows):
    return tuple(word.count(index) for index in range(number_of_arrows))


def positive_weight(number_of_arrows, supports):
    rows = []
    for support in supports:
        vectors = [arrow_count_vector(word, number_of_arrows) for word in support]
        for vector in vectors[1:]:
            difference = tuple(a - b for a, b in zip(vector, vectors[0], strict=True))
            if any(difference):
                rows.append(difference)
    if rows:
        reduced, _ = Matrix(rows).rref()
        rows = [
            tuple(reduced[row, column] for column in range(number_of_arrows))
            for row in range(reduced.rows)
            if any(reduced[row, column] for column in range(number_of_arrows))
        ]
    variables = symbols(f"w0:{number_of_arrows}")
    constraints = [variable >= 1 for variable in variables]
    constraints.extend(
        Eq(
            sum(coefficient * variable for coefficient, variable in zip(row, variables, strict=True)),
            0,
        )
        for row in rows
    )
    # Sequential minimization gives a unique lexicographically least rational
    # certificate, avoiding solver-dependent choices among equally small weights.
    rationals = []
    try:
        for variable in variables:
            optimum, _ = lpmin(variable, constraints)
            rationals.append(optimum)
            constraints.append(Eq(variable, optimum))
    except InfeasibleLPError:
        return None
    assert all(value.is_Rational for value in rationals)
    denominator = 1
    for value in rationals:
        denominator = ilcm(denominator, int(value.q))
    answer = tuple(int(value * denominator) for value in rationals)
    assert min(answer) > 0
    assert all(
        sum(coefficient * value for coefficient, value in zip(row, answer, strict=True))
        == 0
        for row in rows
    )
    return answer


def evaluate_mod_two(equations, variables, mask):
    values = {
        variable: int(bool(mask & (1 << index)))
        for index, variable in enumerate(variables)
    }
    return all(int(equation.subs(values)) % 2 == 0 for equation in equations)


def relation_supports(tips, coordinates, mask):
    tails = {tip: [] for tip in tips}
    for index, (tip, tail) in enumerate(coordinates):
        if mask & (1 << index):
            tails[tip].append(tail)
    return tuple((tip, *tails[tip]) for tip in tips)


def support_forbidden_witnesses(equations, variables, mask):
    """Find equations restricting to one unit monomial on a support torus."""
    substitutions = {
        variable: 0
        for index, variable in enumerate(variables)
        if not (mask & (1 << index))
    }
    witnesses = []
    for equation in equations:
        restricted = sympy.Poly(
            sympy.expand(equation.subs(substitutions)), *variables, domain=sympy.ZZ
        )
        terms = restricted.terms()
        if len(terms) == 1 and abs(int(terms[0][1])) == 1:
            witnesses.append(str(equation))
    return witnesses


def idempotent_coordinate_indices(coordinates, mask):
    return [
        index
        for index, (tip, tail) in enumerate(coordinates)
        if mask & (1 << index)
        and tip == tail + tail
        and [
            other_index
            for other_index, (other_tip, _other_tail) in enumerate(coordinates)
            if other_tip == tip
        ]
        == [index]
    ]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rows = {row["pair_index"]: row for row in json.loads(SOURCE.read_text())["rows"]}
    output = []
    for pair_index in TARGETS:
        row = rows[pair_index]
        arrows, higher, languages = enumerate_languages(
            row["cartan"], row["arrow_multiplicities_rows_are_sources"]
        )
        cells = []
        coordinate_distribution = Counter()
        layer_distribution = Counter()
        support_classifications = Counter()
        for cell_index, layers in enumerate(languages):
            normal = frozenset((index,) for index in range(len(arrows))) | frozenset(
                word for layer in layers for word in layer
            )
            tips = minimal_tips(arrows, normal)
            coordinates = tail_coordinates(arrows, normal, tips)
            variables, equations = overlap_equations(tips, coordinates)
            weight_by_mask = {
                mask: positive_weight(
                    len(arrows), relation_supports(tips, coordinates, mask)
                )
                for mask in range(1 << len(coordinates))
            }
            ambient_nonweighted_masks = [
                mask
                for mask, weight in weight_by_mask.items()
                if weight is None
            ]
            nonweighted_support_analysis = []
            for mask in ambient_nonweighted_masks:
                witnesses = support_forbidden_witnesses(equations, variables, mask)
                idempotent_coordinates = idempotent_coordinate_indices(
                    coordinates, mask
                )
                if witnesses:
                    classification = "overlap_forbidden"
                else:
                    assert idempotent_coordinates
                    assert all(
                        len(coordinates[index][1]) == 2
                        and coordinates[index][1] in normal
                        and coordinates[index][0]
                        == coordinates[index][1] + coordinates[index][1]
                        and mask & (1 << index)
                        for index in idempotent_coordinates
                    )
                    classification = "nonadmissible_idempotent"
                support_classifications[classification] += 1
                nonweighted_support_analysis.append(
                    {
                        "mask": mask,
                        "classification": classification,
                        "overlap_witnesses": witnesses,
                        "idempotent_coordinate_indices": idempotent_coordinates,
                        "nonzero_idempotent_relations": [
                            {
                                "coordinate_index": index,
                                "tip_square": word_name(arrows, coordinates[index][0]),
                                "normal_nonzero_quadratic": word_name(
                                    arrows, coordinates[index][1]
                                ),
                                "coefficient_is_support_nonzero": True,
                            }
                            for index in idempotent_coordinates
                        ],
                    }
                )
            masks = range(1 << len(coordinates))
            fixed_masks = [
                mask for mask in masks if evaluate_mod_two(equations, variables, mask)
            ]
            weighted_masks = []
            nonweighted_masks = []
            for mask in fixed_masks:
                weight = weight_by_mask[mask]
                if weight is None:
                    nonweighted_masks.append(mask)
                else:
                    weighted_masks.append({"mask": mask, "weight": weight})
            coordinate_distribution[len(coordinates)] += 1
            layer_distribution[max(map(len, normal))] += 1
            cells.append(
                {
                    "cell_index": cell_index,
                    "normal_paths_by_length": {
                        str(length): [word_name(arrows, word) for word in layer]
                        for length, layer in enumerate(layers, start=2)
                    },
                    "tips": [word_name(arrows, word) for word in tips],
                    "coordinate_count": len(coordinates),
                    "overlap_equations_over_Z": [str(equation) for equation in equations],
                    "ambient_not_positive_weight_masks": ambient_nonweighted_masks,
                    "ambient_positive_weight_certificates": [
                        {"mask": mask, "weight": weight}
                        for mask, weight in weight_by_mask.items()
                        if weight is not None
                    ],
                    "ambient_not_positive_weight_support_analysis": nonweighted_support_analysis,
                    "fixed_tip_gf2_masks": fixed_masks,
                    "positive_weight_gf2_masks": weighted_masks,
                    "not_positive_weight_gf2_masks": nonweighted_masks,
                    "coordinates": [
                        {
                            "tip": word_name(arrows, tip),
                            "tail": word_name(arrows, tail),
                        }
                        for tip, tail in coordinates
                    ],
                }
            )
        output.append(
            {
                "pair_index": pair_index,
                "cartan": row["cartan"],
                "arrow_matrix": row["arrow_multiplicities_rows_are_sources"],
                "arrows": [
                    {
                        "index": index,
                        "source": arrow[0],
                        "target": arrow[1],
                        "parallel": arrow[2],
                        "name": arrow[3],
                    }
                    for index, arrow in enumerate(arrows)
                ],
                "higher_corner_dimensions_rows_are_targets": higher,
                "language_count": len(languages),
                "maximum_normal_length_distribution": dict(layer_distribution),
                "coordinate_count_distribution": dict(coordinate_distribution),
                "ambient_gf2_points": sum(
                    2 ** cell["coordinate_count"] for cell in cells
                ),
                "nonpositive_weight_support_classification": dict(
                    support_classifications
                ),
                "cells": cells,
            }
        )
        assert len(languages) == EXPECTED_LANGUAGE_COUNTS[pair_index]
        assert output[-1]["ambient_gf2_points"] == EXPECTED_AMBIENT_GF2_POINTS[
            pair_index
        ]
        assert dict(support_classifications) == EXPECTED_NONWEIGHT_SUPPORT_CLASSIFICATIONS[
            pair_index
        ]
    rendered = json.dumps(output, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(rendered)
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
