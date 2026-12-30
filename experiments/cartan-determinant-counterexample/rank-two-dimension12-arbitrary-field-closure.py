#!/usr/bin/env python3
"""Exact arbitrary-field closure of the rank-two dimension-12 frontier."""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import re
import subprocess
import sys
from collections import Counter
from functools import lru_cache, reduce
from pathlib import Path

import sympy
from sympy import Matrix, ilcm


TARGET = ((2, 3), (3, 4))
QUIVERS = ((1, 2), (2, 1), (2, 2))


def arrows_for(p: int, q: int):
    return tuple(
        [(0, 1, i, f"a{i}") for i in range(p)]
        + [(1, 0, i, f"b{i}") for i in range(q)]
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


def word_name(word, arrows):
    return "*".join(arrows[index][3] for index in word)


def cartan_of_normal_words(arrows, normal):
    answer = [[1, 0], [0, 1]]
    for word in normal:
        source, target = endpoints(arrows, word)
        answer[target][source] += 1
    return tuple(tuple(row) for row in answer)


def enumerate_languages(p, q):
    arrows = arrows_for(p, q)
    arrow_matrix = ((0, p), (q, 0))
    remaining0 = tuple(
        TARGET[target][source]
        - int(target == source)
        - arrow_matrix[source][target]
        for source in range(2)
        for target in range(2)
    )
    assert min(remaining0) >= 0
    budget = sum(remaining0)
    cutoff = budget + 1
    words_by_length = {
        length: composable_words(arrows, length)
        for length in range(2, cutoff + 1)
    }
    languages = []

    def search(length, previous, remaining, layers):
        if sum(remaining) == 0:
            higher = tuple(word for layer in layers for word in layer)
            normal = tuple((i,) for i in range(len(arrows))) + higher
            assert cartan_of_normal_words(arrows, normal) == TARGET
            languages.append(tuple(layers))
            return
        if length > cutoff:
            return
        allowed = words_by_length[length] if length == 2 else tuple(
            word
            for word in words_by_length[length]
            if word[:-1] in previous and word[1:] in previous
        )
        allowed = tuple(
            word
            for word in allowed
            if remaining[
                2 * endpoints(arrows, word)[0] + endpoints(arrows, word)[1]
            ]
        )
        for count in range(1, min(len(allowed), sum(remaining)) + 1):
            for chosen in itertools.combinations(allowed, count):
                nxt = list(remaining)
                for word in chosen:
                    source, target = endpoints(arrows, word)
                    nxt[2 * source + target] -= 1
                if min(nxt) >= 0:
                    search(
                        length + 1,
                        frozenset(chosen),
                        tuple(nxt),
                        (*layers, tuple(chosen)),
                    )

    search(2, frozenset(), remaining0, ())
    assert len(languages) == len(set(languages))
    return arrows, remaining0, cutoff, tuple(languages)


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
    reduced_matrix, _ = Matrix(rows).rref()
    return tuple(
        tuple(value for value in reduced_matrix.row(index))
        for index in range(reduced_matrix.rows)
        if any(reduced_matrix.row(index))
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
    denominator = 1
    for value in rationals:
        denominator = ilcm(denominator, int(value.q))
    integers = [int(value * denominator) for value in rationals]
    divisor = reduce(math.gcd, integers)
    integers = tuple(value // divisor for value in integers)
    assert min(integers) > 0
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
    reduced_matrix, _ = Matrix(rows).rref()
    return tuple(
        tuple(value for value in reduced_matrix.row(index))
        for index in range(reduced_matrix.rows)
        if any(reduced_matrix.row(index))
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
                        + [
                            arrow_count_vector(tail, arrow_count)
                            for tail in tails[tip]
                        ]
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
                    composition[word] = sympy.expand(composition.get(word, 0) - variable)
                for tail, variable in tails[right]:
                    word = prefix + tail
                    composition[word] = sympy.expand(composition.get(word, 0) + variable)
                remainder = reduce_symbolic_integer(composition, tips, tails)
                equations.update(
                    sympy.expand(value) for value in remainder.values() if value != 0
                )
    canonical = set()
    for equation in equations:
        polynomial = sympy.Poly(equation, *variables, domain=sympy.ZZ)
        content, primitive = polynomial.primitive()
        assert content > 0
        if primitive.LC() < 0:
            primitive = -primitive
        canonical.add(sympy.expand(primitive.as_expr()))
    return variables, tuple(sorted(canonical, key=str))


def radical_power_equations_integer(arrows, tips, coordinates, power):
    variables = sympy.symbols(f"x0:{len(coordinates)}")
    tails = {tip: [] for tip in tips}
    for variable, (tip, tail) in zip(variables, coordinates, strict=True):
        tails[tip].append((tail, variable))
    equations = set()
    for word in composable_words(arrows, power):
        remainder = reduce_symbolic_integer({word: sympy.Integer(1)}, tips, tails)
        equations.update(
            sympy.expand(value) for value in remainder.values() if value != 0
        )
    canonical = set()
    for equation in equations:
        polynomial = sympy.Poly(equation, *variables, domain=sympy.ZZ)
        content, primitive = polynomial.primitive()
        assert content > 0
        if primitive.LC() < 0:
            primitive = -primitive
        canonical.add(sympy.expand(primitive.as_expr()))
    return tuple(sorted(canonical, key=str))


def specialize_equation(equation, variables, mask):
    substitutions = {
        variable: variable if mask & (1 << index) else 0
        for index, variable in enumerate(variables)
    }
    return sympy.expand(equation.subs(substitutions))


def unit_monomial_witnesses(mask, variables, equations):
    witnesses = []
    for equation in equations:
        specialized = specialize_equation(equation, variables, mask)
        if specialized == 0:
            continue
        polynomial = sympy.Poly(specialized, *variables, domain=sympy.ZZ)
        terms = polynomial.terms()
        if len(terms) != 1:
            continue
        monomial, coefficient = terms[0]
        if abs(int(coefficient)) != 1:
            continue
        active_support = tuple(
            index for index, exponent in enumerate(monomial) if exponent
        )
        if active_support and all(mask & (1 << index) for index in active_support):
            witnesses.append(str(specialized))
    return tuple(sorted(set(witnesses)))


def arrow_permutations(p, q):
    for forward in itertools.permutations(range(p)):
        for backward in itertools.permutations(range(q)):
            yield tuple(forward) + tuple(p + index for index in backward)


def opposite_arrow_permutations(p, q):
    if p != q:
        return
    for old_backward_to_new_forward in itertools.permutations(range(p)):
        for old_forward_to_new_backward in itertools.permutations(range(p)):
            mapping = [None] * (p + q)
            for old_forward, new_backward in enumerate(old_forward_to_new_backward):
                mapping[old_forward] = p + new_backward
            for old_backward, new_forward in enumerate(old_backward_to_new_forward):
                mapping[p + old_backward] = new_forward
            yield tuple(mapping)


def transform_language(layers, mapping, opposite=False):
    return tuple(
        sorted(
            tuple(mapping[index] for index in (reversed(word) if opposite else word))
            for layer in layers
            for word in layer
        )
    )


def canonical_language(layers, p, q, include_opposite):
    signatures = [
        transform_language(layers, mapping, False)
        for mapping in arrow_permutations(p, q)
    ]
    if include_opposite and p == q:
        signatures.extend(
            transform_language(layers, mapping, True)
            for mapping in opposite_arrow_permutations(p, q)
        )
    return min(signatures)


def annihilation_matrix(arrows, tips, coordinates, mask):
    variables = sympy.symbols(f"x0:{len(coordinates)}")
    tails = {tip: [] for tip in tips}
    for index, (tip, tail) in enumerate(coordinates):
        if mask & (1 << index):
            tails[tip].append((tail, variables[index]))
    outgoing = tuple(
        index for index, (source, _target, _parallel, _name) in enumerate(arrows)
        if source == 1
    )
    relations = []
    for tip in tips:
        if endpoints(arrows, tip) != (1, 1):
            continue
        components = {arrow: {} for arrow in outgoing}
        components[tip[0]][tip[1:]] = sympy.Integer(1)
        for index, (coordinate_tip, tail) in enumerate(coordinates):
            if coordinate_tip == tip and mask & (1 << index):
                components[tail[0]][tail[1:]] = -variables[index]
        relations.append((tip, components))
    assert len(relations) == 2
    columns = []
    keys = set()
    for _tip, components in relations:
        column = {}
        for right_arrow in outgoing:
            for component_arrow in outgoing:
                polynomial = {
                    word + (right_arrow,): coefficient
                    for word, coefficient in components[component_arrow].items()
                }
                remainder = reduce_symbolic_integer(polynomial, tips, tails)
                for word, coefficient in remainder.items():
                    key = (right_arrow, component_arrow, word)
                    column[key] = sympy.expand(coefficient)
                    keys.add(key)
        columns.append(column)
    keys = sorted(keys)
    matrix = Matrix(
        [[column.get(key, 0) for column in columns] for key in keys]
    )
    return variables, relations, matrix


def nonzero_two_by_two_minors(matrix):
    return tuple(
        sympy.factor(matrix[i, 0] * matrix[j, 1] - matrix[i, 1] * matrix[j, 0])
        for i in range(matrix.rows)
        for j in range(i + 1, matrix.rows)
        if sympy.expand(
            matrix[i, 0] * matrix[j, 1] - matrix[i, 1] * matrix[j, 0]
        )
        != 0
    )


def singular_integral_lift(variable_count, equations, targets):
    if not targets:
        return []
    assert equations
    variables = ",".join(f"x{i}" for i in range(variable_count))
    def singular(value):
        return str(value).replace("**", "^")
    source = [
        f"ring r=0,({variables}),dp;",
        "ideal I=" + ",".join(singular(value) for value in equations) + ";",
        "ideal F=" + ",".join(singular(value) for value in targets) + ";",
        "matrix T=lift(I,F);",
        'print("@@DIFF@@"+string(matrix(I)*T-matrix(F)));',
    ]
    for column in range(1, len(targets) + 1):
        for row in range(1, len(equations) + 1):
            source.append(
                f'print("@@ENTRY_{row}_{column}@@"+string(T[{row},{column}]));'
            )
    source.append("quit;")
    completed = subprocess.run(
        ["Singular", "-q"],
        input="\n".join(source) + "\n",
        text=True,
        capture_output=True,
        check=True,
    )
    assert not completed.stderr.strip(), completed.stderr
    entries = [[None for _ in targets] for _ in equations]
    difference = None
    for line in completed.stdout.splitlines():
        if line.startswith("@@DIFF@@"):
            difference = line.removeprefix("@@DIFF@@")
        elif match := re.match(r"@@ENTRY_(\d+)_(\d+)@@(.*)", line):
            entries[int(match.group(1)) - 1][int(match.group(2)) - 1] = match.group(3)
    assert difference is not None and all(value == "0" for value in difference.split(","))
    assert all(value is not None for row in entries for value in row)
    assert not any(re.search(r"/\d+", value) for row in entries for value in row)
    return entries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--full-output", type=Path)
    args = parser.parse_args()
    quiver_rows = []
    all_cells = []
    residual_inputs = []
    global_categories = Counter()
    for p, q in QUIVERS:
        arrows, higher_capacities, cutoff, languages = enumerate_languages(p, q)
        isomorphism_orbits = {
            canonical_language(layers, p, q, False) for layers in languages
        }
        opposite_orbits = {
            canonical_language(layers, p, q, True) for layers in languages
        }
        isomorphism_orbit_sizes = Counter(
            canonical_language(layers, p, q, False) for layers in languages
        )
        opposite_orbit_sizes = Counter(
            canonical_language(layers, p, q, True) for layers in languages
        )
        quiver_counter = Counter(fixed_label_languages=len(languages))
        coordinate_distribution = Counter()
        maximum_length_distribution = Counter()
        for cell_index, layers in enumerate(languages):
            normal = frozenset((i,) for i in range(len(arrows))) | frozenset(
                word for layer in layers for word in layer
            )
            tips = minimal_tips(arrows, normal)
            coordinates = tail_coordinates(arrows, normal, tips)
            variables, overlap_equations = overlap_equations_integer(tips, coordinates)
            radical_fifth_equations = radical_power_equations_integer(
                arrows, tips, coordinates, 5
            )
            coordinate_distribution[len(coordinates)] += 1
            maximum_length_distribution[max(map(len, normal))] += 1
            categories = Counter()
            certificates = []
            for mask in range(1 << len(coordinates)):
                support = support_pattern_for_mask(
                    tips, coordinates, mask, len(arrows)
                )
                rref = equation_rref(support, len(arrows))
                weight = positive_integral_weight(rref, len(arrows))
                guard = saorin_guard_sequence(support, len(arrows))
                witnesses = unit_monomial_witnesses(mask, variables, overlap_equations)
                radical_fifth_witnesses = unit_monomial_witnesses(
                    mask, variables, radical_fifth_equations
                )
                if weight is not None:
                    category = "positive_weight"
                elif guard is not None:
                    category = "recursive_guard_only"
                elif witnesses:
                    category = "unit_monomial_overlap_impossible"
                elif radical_fifth_witnesses:
                    category = "radical_fifth_unit_monomial_impossible"
                else:
                    category = "survivor"
                categories[category] += 1
                if category == "survivor":
                    parameter_equations = tuple(
                        sorted(
                            {
                                specialized
                                for equation in (
                                    *overlap_equations,
                                    *radical_fifth_equations,
                                )
                                if (
                                    specialized := specialize_equation(
                                        equation, variables, mask
                                    )
                                )
                                != 0
                            },
                            key=str,
                        )
                    )
                    _matrix_variables, relations, matrix = annihilation_matrix(
                        arrows, tips, coordinates, mask
                    )
                    assert _matrix_variables == variables
                    relation_tips = tuple(tip for tip, _components in relations)
                    assert sorted(map(len, relation_tips)) == [2, 4]
                    quartic_tip = next(tip for tip in relation_tips if len(tip) == 4)
                    active_quadratic_quartic_tails = sum(
                        coordinate_tip == quartic_tip
                        and len(tail) == 2
                        and bool(mask & (1 << index))
                        for index, (coordinate_tip, tail) in enumerate(coordinates)
                    )
                    residual_inputs.append(
                        {
                            "cell": cell_index,
                            "mask": mask,
                            "relations": relations,
                            "matrix": matrix,
                            "minors": nonzero_two_by_two_minors(matrix),
                            "equations": parameter_equations,
                            "variable_count": len(variables),
                            "active_quadratic_quartic_tails": (
                                active_quadratic_quartic_tails
                            ),
                        }
                    )
                certificates.append(
                    {
                        "mask": mask,
                        "nonzero_coordinate_indices": [
                            bit
                            for bit in range(len(coordinates))
                            if mask & (1 << bit)
                        ],
                        "category": category,
                        "relation_arrow_count_supports": [
                            [list(vector) for vector in relation]
                            for relation in support
                        ],
                        "equation_rref": [[str(value) for value in row] for row in rref],
                        "positive_integral_arrow_weight": list(weight)
                        if weight is not None
                        else None,
                        "recursive_guard": [
                            {
                                "active": list(step["active"]),
                                "removed": list(step["removed"]),
                                "weight": list(step["weight"]),
                            }
                            for step in guard
                        ]
                        if guard is not None and weight is None
                        else None,
                        "unit_monomial_overlap_witnesses": list(witnesses),
                        "radical_fifth_unit_monomial_witnesses": list(
                            radical_fifth_witnesses
                        ),
                        "specialized_nonzero_overlap_equations": [
                            str(specialized)
                            for equation in overlap_equations
                            if (
                                specialized := specialize_equation(
                                    equation, variables, mask
                                )
                            )
                            != 0
                        ],
                    }
                )
            quiver_counter.update(categories)
            global_categories.update(categories)
            all_cells.append(
                {
                    "quiver": [p, q],
                    "fixed_label_cell": cell_index,
                    "normal_paths_by_length": {
                        str(length): [word_name(word, arrows) for word in layer]
                        for length, layer in enumerate(layers, start=2)
                    },
                    "maximum_normal_path_length": max(map(len, normal)),
                    "tips": [word_name(word, arrows) for word in tips],
                    "coordinates": [
                        {
                            "tip": word_name(tip, arrows),
                            "tail": word_name(tail, arrows),
                        }
                        for tip, tail in coordinates
                    ],
                    "coordinate_count": len(coordinates),
                    "overlap_equations_over_Z": [str(value) for value in overlap_equations],
                    "radical_fifth_equations_over_Z": [
                        str(value) for value in radical_fifth_equations
                    ],
                    "support_categories": dict(categories),
                    "support_certificates": certificates,
                }
            )
        quiver_rows.append(
            {
                "quiver_arrows_0_to_1_and_1_to_0": [p, q],
                "arrows": [
                    {"name": name, "source": source, "target": target}
                    for source, target, _parallel, name in arrows
                ],
                "higher_corner_capacities_source_major": list(higher_capacities),
                "higher_path_budget": sum(higher_capacities),
                "factorial_cutoff": cutoff,
                "fixed_label_languages": len(languages),
                "arrow_permutation_orbits": len(isomorphism_orbits),
                "arrow_permutation_and_opposite_orbits": len(opposite_orbits),
                "arrow_permutation_orbit_size_distribution": dict(
                    sorted(Counter(isomorphism_orbit_sizes.values()).items())
                ),
                "arrow_permutation_and_opposite_orbit_size_distribution": dict(
                    sorted(Counter(opposite_orbit_sizes.values()).items())
                ),
                "maximum_normal_path_length_distribution": dict(
                    sorted(maximum_length_distribution.items())
                ),
                "coordinate_distribution": dict(sorted(coordinate_distribution.items())),
                "counts": dict(quiver_counter),
            }
        )
    assert [row["fixed_label_languages"] for row in quiver_rows] == [0, 0, 60]
    assert quiver_rows[2]["arrow_permutation_orbits"] == 15
    assert quiver_rows[2]["arrow_permutation_and_opposite_orbits"] == 10
    assert global_categories == Counter(
        positive_weight=2196,
        recursive_guard_only=444,
        unit_monomial_overlap_impossible=10463,
        radical_fifth_unit_monomial_impossible=404,
        survivor=261,
    )
    full_result = {
        "schema": "rank-two-dimension12-support-closure-scratch-v1",
        "status": "exact fixed-label enumeration and first-stage field-independent structural classification",
        "scope": {
            "cartan_rows_target_columns_source": [list(row) for row in TARGET],
            "quivers_fixed_orientations": [list(row) for row in QUIVERS],
            "path_order": "length-left-lexicographic, a0<a1<b0<b1",
            "path_products": "left-to-right",
            "factorial_cutoff_proof": (
                "A normal path of length L contributes one normal contiguous factor "
                "in each length 2,...,L, hence L-1 does not exceed the exact higher-"
                "path budget H and L<=H+1."
            ),
        },
        "global_support_categories": dict(global_categories),
        "quivers": quiver_rows,
        "cells": all_cells,
        "reproduction": {
            "command": (
                f"uv run python {Path(__file__).resolve().relative_to(Path.cwd().resolve())} "
                f"--output {args.output}"
                + (f" --full-output {args.full_output}" if args.full_output else "")
            ),
            "python": sys.version,
            "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        },
    }
    if args.full_output:
        args.full_output.write_text(
            json.dumps(full_result, indent=2, sort_keys=True) + "\n"
        )

    compact_cells = []
    for cell in all_cells:
        grouped = {}
        for certificate in cell["support_certificates"]:
            grouped.setdefault(certificate["category"], []).append(certificate["mask"])
        compact_cells.append(
            {
                "cell": cell["fixed_label_cell"],
                "normal_paths_by_length": cell["normal_paths_by_length"],
                "tips": cell["tips"],
                "coordinates": cell["coordinates"],
                "overlap_equations_over_Z": cell["overlap_equations_over_Z"],
                "radical_fifth_equations_over_Z": cell[
                    "radical_fifth_equations_over_Z"
                ],
                "category_masks": grouped,
            }
        )
    residuals = []
    identically_small = nonzero_minor_count = 0
    quartic_tail_distribution = Counter()
    for row in residual_inputs:
        minors = row["minors"]
        if minors:
            lifts = singular_integral_lift(
                row["variable_count"], row["equations"], minors
            )
            nonzero_minor_count += len(minors)
        else:
            lifts = []
            identically_small += 1
        residuals.append(
            {
                "cell": row["cell"],
                "mask": row["mask"],
                "large_self_relation_tips": [
                    word_name(tip, arrows) for tip, _components in row["relations"]
                ],
                "annihilation_matrix": [
                    [str(row["matrix"][i, j]) for j in range(row["matrix"].cols)]
                    for i in range(row["matrix"].rows)
                ],
                "two_by_two_minors": [str(value) for value in minors],
                "parameter_equations": [str(value) for value in row["equations"]],
                "integral_lift_rows_by_equations_columns_by_minors": lifts,
                "large_self_relation_tip_lengths": [2, 4],
                "active_quadratic_normal_tails_in_quartic_relation": row[
                    "active_quadratic_quartic_tails"
                ],
            }
        )
        quartic_tail_distribution[row["active_quadratic_quartic_tails"]] += 1
    assert len(residuals) == 261
    assert identically_small == 103
    assert nonzero_minor_count == 548
    assert quartic_tail_distribution == Counter({1: 55, 2: 152, 3: 54})
    singular_version = subprocess.run(
        ["Singular", "--version"], text=True, capture_output=True, check=True
    ).stdout.splitlines()[0]
    compact_result = {
        "schema": "rank-two-dimension12-arbitrary-field-closure-v1",
        "status": "exact finite certificate; no surviving candidate",
        "scope": full_result["scope"],
        "universe": {
            "quivers": quiver_rows,
            "fixed_label_languages": 60,
            "parallel_arrow_permutation_orbits": 15,
            "parallel_arrow_permutation_and_genuine_opposite_orbits": 10,
            "support_patterns": 13768,
        },
        "classification": dict(global_categories),
        "residual_syzygy_certificate": {
            "residual_supports": 261,
            "identically_rank_at_most_one": identically_small,
            "supports_with_nonzero_symbolic_minors": 261 - identically_small,
            "nonzero_symbolic_minors": nonzero_minor_count,
            "integral_lift_bad_primes": [],
            "minimal_relation_tip_lengths": [2, 4],
            "active_quadratic_tails_in_quartic_relation_distribution": {
                str(key): value
                for key, value in sorted(quartic_tail_distribution.items())
            },
            "interpretation": (
                "The two columns are the two independent minimal self-relation "
                "top generators in the second syzygy of the right simple at the "
                "large vertex. Every 2x2 annihilation minor is either zero or has "
                "the displayed denominator-free integral lift to the specialized "
                "overlap and J^5 equations. Rank is therefore at most one over "
                "every field, yielding a nonzero top generator killed by J and a "
                "split copy of that simple in its own second syzygy."
            ),
            "top_independence": (
                "In every residual support the two monic large-vertex self-relations "
                "have distinct minimal tips of lengths 2 and 4. The quartic one has "
                "one, two, or three active quadratic normal tails, while the monic "
                "quadratic tip is nonnormal. Their classes are therefore independent "
                "in I/(rad(Q)I+I rad(Q)), so every nonzero kernel combination remains "
                "nonzero in the top of the second syzygy."
            ),
        },
        "cells": compact_cells,
        "residuals": residuals,
        "reproduction": {
            "command": (
                f"uv run python {Path(__file__).resolve().relative_to(Path.cwd().resolve())} "
                f"--output {args.output}"
                + (f" --full-output {args.full_output}" if args.full_output else "")
            ),
            "python": sys.version,
            "singular": singular_version,
            "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        },
    }
    args.output.write_text(json.dumps(compact_result, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "global": compact_result["classification"],
                "languages": 60,
                "supports": 13768,
                "residuals": 261,
                "integral_minor_identities": 548,
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
