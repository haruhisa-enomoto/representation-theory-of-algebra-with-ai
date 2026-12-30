#!/usr/bin/env python3
"""Exact fixed-label support frontier for the rank-two dimension-13 target."""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import sys
import time
from collections import Counter, defaultdict
from functools import lru_cache, reduce
from pathlib import Path
from types import SimpleNamespace

import sympy
from sympy import Matrix, ilcm


TARGET = ((3, 2), (5, 3))
# p arrows 0->1 live in C[1,0], q arrows 1->0 live in C[0,1].
QUIVERS = ((2, 1), (3, 1), (4, 1))
RADICAL_POWER = 6
CANONICAL_PROGRAM = (
    "experiments/cartan-determinant-counterexample/"
    "rank-two-dimension13-arbitrary-field-closure.py"
)


def repository_root():
    for parent in Path(__file__).resolve().parents:
        if (parent / "pyproject.toml").exists() and (parent / "threads").is_dir():
            return parent
    raise RuntimeError("repository root not found")


REPOSITORY = repository_root()


def arrows_for(p, q):
    return tuple(
        [(0, 1, index, f"a{index}") for index in range(p)]
        + [(1, 0, index, f"b{index}") for index in range(q)]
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
    cutoff = sum(remaining0) + 1
    words_by_length = {
        length: composable_words(arrows, length)
        for length in range(2, cutoff + 1)
    }
    languages = []

    def search(length, previous, remaining, layers):
        if sum(remaining) == 0:
            higher = tuple(word for layer in layers for word in layer)
            normal = tuple((index,) for index in range(len(arrows))) + higher
            assert cartan_of_normal_words(arrows, normal) == TARGET
            languages.append(tuple(layers))
            return
        if length > cutoff:
            return
        allowed = (
            words_by_length[length]
            if length == 2
            else tuple(
                word
                for word in words_by_length[length]
                if word[:-1] in previous and word[1:] in previous
            )
        )
        allowed = tuple(
            word
            for word in allowed
            if remaining[2 * endpoints(arrows, word)[0] + endpoints(arrows, word)[1]]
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
    maximum = max(map(len, normal))
    tips = set()
    for length in range(2, maximum + 2):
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
    reduced, _ = Matrix(rows).rref()
    return tuple(
        tuple(value for value in reduced.row(index))
        for index in range(reduced.rows)
        if any(reduced.row(index))
    )


@lru_cache(maxsize=None)
def positive_integral_weight(rref, arrow_count):
    coefficient_rows = [list(row) for row in rref]
    constants = [0] * len(coefficient_rows)
    coefficient_rows.append([1] * arrow_count)
    constants.append(1)
    coefficient_matrix = Matrix(coefficient_rows)
    augmented = coefficient_matrix.row_join(Matrix(constants))
    rank = coefficient_matrix.rank()
    if augmented.rank() != rank:
        return None
    independent = coefficient_matrix.T.rref()[1]
    equations = Matrix([coefficient_rows[index] for index in independent])
    values = Matrix([constants[index] for index in independent])
    vertices = set()
    for zeros in itertools.combinations(range(arrow_count), arrow_count - rank):
        rows = [list(equations.row(index)) for index in range(equations.rows)]
        rhs = list(values)
        for coordinate in zeros:
            row = [0] * arrow_count
            row[coordinate] = 1
            rows.append(row)
            rhs.append(0)
        square = Matrix(rows)
        if square.rank() != arrow_count:
            continue
        solution = tuple(square.inv() * Matrix(rhs))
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
    return integers


def projected_rref(rref, columns):
    if not rref:
        return ()
    rows = [tuple(row[index] for index in columns) for row in rref]
    if not any(any(row) for row in rows):
        return ()
    reduced, _ = Matrix(rows).rref()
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
                weight = positive_integral_weight(restricted, len(removed))
                if weight is None:
                    continue
                remaining = tuple(index for index in active if index not in removed)
                tail = search(remaining)
                if tail is None:
                    continue
                full_weight = [0] * arrow_count
                for index, value in zip(removed, weight, strict=True):
                    full_weight[index] = value
                return (
                    {
                        "active": active,
                        "removed": removed,
                        "weight": tuple(full_weight),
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


def canonical_integral_equations(equations, variables):
    canonical = set()
    for equation in equations:
        polynomial = sympy.Poly(equation, *variables, domain=sympy.ZZ)
        content, primitive = polynomial.primitive()
        assert content > 0
        if primitive.LC() < 0:
            primitive = -primitive
        canonical.add(sympy.expand(primitive.as_expr()))
    return tuple(sorted(canonical, key=str))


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
                equations.update(value for value in remainder.values() if value != 0)
    return variables, canonical_integral_equations(equations, variables)


def radical_power_equations_integer(arrows, tips, coordinates, power):
    variables = sympy.symbols(f"x0:{len(coordinates)}")
    tails = {tip: [] for tip in tips}
    for variable, (tip, tail) in zip(variables, coordinates, strict=True):
        tails[tip].append((tail, variable))
    equations = set()
    for word in composable_words(arrows, power):
        remainder = reduce_symbolic_integer({word: sympy.Integer(1)}, tips, tails)
        equations.update(value for value in remainder.values() if value != 0)
    return canonical_integral_equations(equations, variables)


def specialize_equation(equation, variables, mask):
    return sympy.expand(
        equation.subs(
            {
                variable: variable if mask & (1 << index) else 0
                for index, variable in enumerate(variables)
            }
        )
    )


def arrow_permutations(p, q):
    for forward in itertools.permutations(range(p)):
        for backward in itertools.permutations(range(q)):
            yield tuple(forward) + tuple(p + index for index in backward)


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
    if include_opposite:
        signatures.extend(
            transform_language(layers, mapping, True)
            for mapping in arrow_permutations(p, q)
        )
    return min(signatures)


engine = SimpleNamespace(
    arrow_permutations=arrow_permutations,
    arrows_for=arrows_for,
    canonical_language=canonical_language,
    composable_words=composable_words,
    endpoints=endpoints,
    enumerate_languages=enumerate_languages,
    equation_rref=equation_rref,
    minimal_tips=minimal_tips,
    overlap_equations_integer=overlap_equations_integer,
    positive_integral_weight=positive_integral_weight,
    radical_power_equations_integer=radical_power_equations_integer,
    saorin_guard_sequence=saorin_guard_sequence,
    specialize_equation=specialize_equation,
    support_pattern_for_mask=support_pattern_for_mask,
    tail_coordinates=tail_coordinates,
    transform_language=transform_language,
    word_name=word_name,
)


def language_signature(layers):
    return tuple(sorted(word for layer in layers for word in layer))


def normalized_opposite_signature(layers, p, q):
    """Canonical path reversal after swapping the two vertices of A^op.

    This preserves the forward and backward arrow sets for the normalized
    asymmetric Cartan matrix.  It is recorded only as seed-level symmetry.
    """

    return min(
        engine.transform_language(layers, mapping, opposite)
        for mapping in engine.arrow_permutations(p, q)
        for opposite in (False, True)
    )


def coordinate_data(arrows, layers):
    normal = frozenset((index,) for index in range(len(arrows))) | frozenset(
        word for layer in layers for word in layer
    )
    tips = engine.minimal_tips(arrows, normal)
    coordinates = engine.tail_coordinates(arrows, normal, tips)
    return normal, tips, coordinates


def compiled_equations(equations, variables):
    """Compile each integral polynomial to (variable-support mask, coefficient)."""

    answer = []
    for equation in equations:
        terms = []
        for monomial, coefficient in sympy.Poly(
            equation, *variables, domain=sympy.ZZ
        ).terms():
            support = 0
            for index, exponent in enumerate(monomial):
                if exponent:
                    support |= 1 << index
            terms.append((support, int(coefficient), str(equation)))
        answer.append(tuple(terms))
    return tuple(answer)


def unit_monomial_witness(mask, compiled):
    for equation in compiled:
        surviving = [term for term in equation if term[0] & ~mask == 0]
        if (
            len(surviving) == 1
            and surviving[0][0]
            and abs(surviving[0][1]) == 1
        ):
            return surviving[0][2]
    return None


def serialize_guard(guard):
    if guard is None:
        return None
    return [
        {
            "active": list(step["active"]),
            "removed": list(step["removed"]),
            "weight": list(step["weight"]),
        }
        for step in guard
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--progress-every", type=int, default=10)
    args = parser.parse_args()

    started = time.monotonic()
    global_categories = Counter()
    global_support_cache = {}
    quiver_rows = []
    cells = []
    all_residuals = []

    for p, q in QUIVERS:
        arrows, remaining, cutoff, languages = engine.enumerate_languages(p, q)
        arrow_orbits = Counter(
            engine.canonical_language(layers, p, q, False) for layers in languages
        )
        opposite_orbits = defaultdict(list)
        for layers in languages:
            opposite_orbits[normalized_opposite_signature(layers, p, q)].append(
                layers
            )

        coordinate_distribution = Counter()
        maximum_length_distribution = Counter()
        category_counts = Counter()
        support_masks = 0
        residual_count = 0
        minimum_seed_coordinates = Counter()
        for orbit_languages in opposite_orbits.values():
            minimum_seed_coordinates[
                min(
                    len(coordinate_data(arrows, layers)[2])
                    for layers in orbit_languages
                )
            ] += 1

        for cell_index, layers in enumerate(languages):
            normal, tips, coordinates = coordinate_data(arrows, layers)
            variables, overlap = engine.overlap_equations_integer(tips, coordinates)
            radical_sixth = engine.radical_power_equations_integer(
                arrows, tips, coordinates, RADICAL_POWER
            )
            overlap_compiled = compiled_equations(overlap, variables)
            radical_compiled = compiled_equations(radical_sixth, variables)
            coordinate_distribution[len(coordinates)] += 1
            maximum_length_distribution[max(map(len, normal))] += 1
            support_masks += 1 << len(coordinates)

            cell_categories = Counter()
            category_masks = defaultdict(list)
            category_examples = {}
            residuals = []
            for mask in range(1 << len(coordinates)):
                support = engine.support_pattern_for_mask(
                    tips, coordinates, mask, len(arrows)
                )
                support_key = (len(arrows), support)
                structural = global_support_cache.get(support_key)
                if structural is None:
                    rref = engine.equation_rref(support, len(arrows))
                    weight = engine.positive_integral_weight(rref, len(arrows))
                    guard = None
                    if weight is None:
                        guard = engine.saorin_guard_sequence(support, len(arrows))
                    structural = (rref, weight, guard)
                    global_support_cache[support_key] = structural
                rref, weight, guard = structural

                overlap_witness = radical_witness = None
                if weight is not None:
                    category = "positive_weight"
                elif guard is not None:
                    category = "recursive_guard_only"
                elif overlap_witness := unit_monomial_witness(
                    mask, overlap_compiled
                ):
                    category = "unit_monomial_overlap_impossible"
                elif radical_witness := unit_monomial_witness(
                    mask, radical_compiled
                ):
                    category = "radical_sixth_unit_monomial_impossible"
                else:
                    category = "residual"

                cell_categories[category] += 1
                category_masks[category].append(mask)
                if category not in category_examples:
                    category_examples[category] = {
                        "mask": mask,
                        "equation_rref": [
                            [str(value) for value in row] for row in rref
                        ],
                        "positive_integral_arrow_weight": (
                            list(weight) if weight is not None else None
                        ),
                        "recursive_guard": serialize_guard(guard),
                        "unit_monomial_overlap_witness": overlap_witness,
                        "radical_sixth_unit_monomial_witness": radical_witness,
                    }
                if category == "residual":
                    specialized = tuple(
                        sorted(
                            {
                                value
                                for equation in (*overlap, *radical_sixth)
                                if (
                                    value := engine.specialize_equation(
                                        equation, variables, mask
                                    )
                                )
                                != 0
                            },
                            key=str,
                        )
                    )
                    residuals.append(
                        {
                            "mask": mask,
                            "nonzero_coordinate_indices": [
                                index
                                for index in range(len(coordinates))
                                if mask & (1 << index)
                            ],
                            "relation_arrow_count_supports": [
                                [list(vector) for vector in relation]
                                for relation in support
                            ],
                            "equation_rref": [
                                [str(value) for value in row] for row in rref
                            ],
                            "specialized_overlap_and_J6_equations": [
                                str(value) for value in specialized
                            ],
                        }
                    )

            residual_count += len(residuals)
            category_counts.update(cell_categories)
            global_categories.update(cell_categories)
            all_residuals.extend(
                {
                    "quiver": [p, q],
                    "fixed_label_cell": cell_index,
                    **row,
                }
                for row in residuals
            )
            cells.append(
                {
                    "quiver": [p, q],
                    "fixed_label_cell": cell_index,
                    "normal_paths_by_length": {
                        str(length): [
                            engine.word_name(word, arrows) for word in layer
                        ]
                        for length, layer in enumerate(layers, start=2)
                    },
                    "maximum_normal_path_length": max(map(len, normal)),
                    "minimal_tips": [
                        engine.word_name(word, arrows) for word in tips
                    ],
                    "coordinates": [
                        {
                            "tip": engine.word_name(tip, arrows),
                            "tail": engine.word_name(tail, arrows),
                        }
                        for tip, tail in coordinates
                    ],
                    "overlap_equations_over_Z": [str(value) for value in overlap],
                    "radical_sixth_equations_over_Z": [
                        str(value) for value in radical_sixth
                    ],
                    "category_masks": {
                        key: values for key, values in sorted(category_masks.items())
                    },
                    "category_examples": category_examples,
                }
            )
            if args.progress_every and (
                (cell_index + 1) % args.progress_every == 0
                or cell_index + 1 == len(languages)
            ):
                print(
                    f"quiver={(p, q)} cells={cell_index + 1}/{len(languages)} "
                    f"supports={sum(cell_categories.values())} "
                    f"residuals={len(residuals)} elapsed={time.monotonic()-started:.1f}s",
                    flush=True,
                )

        quiver_rows.append(
            {
                "arrows_0_to_1_and_1_to_0": [p, q],
                "higher_corner_capacities_source_major": list(remaining),
                "higher_path_budget": sum(remaining),
                "factorial_cutoff": cutoff,
                "fixed_label_languages": len(languages),
                "arrow_permutation_language_orbits": len(arrow_orbits),
                "normalized_opposite_seed_orbits": len(opposite_orbits),
                "fixed_label_language_orbit_size_distribution": dict(
                    sorted(Counter(arrow_orbits.values()).items())
                ),
                "normalized_opposite_seed_orbit_size_distribution": dict(
                    sorted(Counter(map(len, opposite_orbits.values())).items())
                ),
                "minimum_coordinate_distribution_on_opposite_seed_orbits": dict(
                    sorted(minimum_seed_coordinates.items())
                ),
                "maximum_normal_path_length_distribution": dict(
                    sorted(maximum_length_distribution.items())
                ),
                "fixed_label_coordinate_distribution": dict(
                    sorted(coordinate_distribution.items())
                ),
                "fixed_label_support_masks": support_masks,
                "support_categories": dict(category_counts),
                "residual_supports": residual_count,
            }
        )

    assert [row["fixed_label_languages"] for row in quiver_rows] == [8, 87, 172]
    assert [row["arrow_permutation_language_orbits"] for row in quiver_rows] == [
        4,
        15,
        11,
    ]
    assert [row["normalized_opposite_seed_orbits"] for row in quiver_rows] == [
        3,
        10,
        8,
    ]
    assert sum(row["fixed_label_support_masks"] for row in quiver_rows) == 348544
    assert sum(global_categories.values()) == 348544
    assert global_categories["residual"] == len(all_residuals)

    result = {
        "schema": "rank-two-dimension13-fixed-label-support-frontier-v1",
        "status": (
            "exact exhaustive fixed-label language/support census and first-stage "
            "field-independent structural classification"
        ),
        "scope": {
            "cartan_rows_target_columns_source": [list(row) for row in TARGET],
            "quivers_arrows_0_to_1_and_1_to_0": [list(row) for row in QUIVERS],
            "path_order": "length-left-lexicographic, arrows indexed a0,...,b0",
            "path_products": "left-to-right",
            "radical_cap": "J^6=0",
            "factorial_cutoff_proof": (
                "A normal path of length L has a normal contiguous factor in each "
                "length 2,...,L. These have distinct lengths, so the exact higher-"
                "path budget H satisfies L-1<=H and L<=H+1. If a layer is empty, "
                "factoriality forces every later layer to be empty."
            ),
            "symmetry_warning": (
                "Arrow-order changes and normalized opposite can change the chosen "
                "completely reduced chart. They are counted for language/seed "
                "comparison only; no such quotient reduces the 348,544 support "
                "masks used in the exhaustive classification."
            ),
        },
        "universe": {
            "fixed_label_languages": sum(
                row["fixed_label_languages"] for row in quiver_rows
            ),
            "arrow_permutation_language_orbits": sum(
                row["arrow_permutation_language_orbits"] for row in quiver_rows
            ),
            "normalized_opposite_seed_orbits": sum(
                row["normalized_opposite_seed_orbits"] for row in quiver_rows
            ),
            "fixed_label_support_masks": sum(
                row["fixed_label_support_masks"] for row in quiver_rows
            ),
        },
        "global_support_categories": dict(global_categories),
        "distinct_relation_arrow_count_supports_seen": len(global_support_cache),
        "quivers": quiver_rows,
        "cells": cells,
        "residuals": all_residuals,
        "reproduction": {
            "command": (
                f"uv run python {CANONICAL_PROGRAM} --output {args.output}"
            ),
            "python": sys.version,
            "generic_engine": "self-contained exact rank-two support routines",
            "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "elapsed_seconds": time.monotonic() - started,
        },
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "universe": result["universe"],
                "categories": result["global_support_categories"],
                "residuals": len(all_residuals),
                "elapsed_seconds": result["reproduction"]["elapsed_seconds"],
            },
            sort_keys=True,
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
