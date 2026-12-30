#!/usr/bin/env python3
"""Verify the compact rank-two dimension-13 closure without discovery JSON."""

from __future__ import annotations

import argparse
import itertools
import json
import math
from collections import Counter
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


def normalized_opposite_signature(layers, p, q):
    return min(
        engine.transform_language(layers, mapping, opposite)
        for mapping in engine.arrow_permutations(p, q)
        for opposite in (False, True)
    )


def cell_data(arrows, layers):
    normal = frozenset((index,) for index in range(len(arrows))) | frozenset(
        word for layer in layers for word in layer
    )
    tips = engine.minimal_tips(arrows, normal)
    coordinates = engine.tail_coordinates(arrows, normal, tips)
    return normal, tips, coordinates


def compiled_equations(equations, variables):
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
            terms.append((support, int(coefficient)))
        answer.append(tuple(terms))
    return tuple(answer)


def has_unit_monomial(mask, compiled):
    # Setting inactive variables to zero retains exactly the terms whose
    # variable-support masks lie inside mask. SymPy has already combined equal
    # monomials, so a sole surviving term with coefficient +/-1 is exact.
    for equation in compiled:
        surviving = [term for term in equation if term[0] & ~mask == 0]
        if (
            len(surviving) == 1
            and surviving[0][0]
            and abs(surviving[0][1]) == 1
        ):
            return True
    return False


def classify_small_quiver(p, q, languages):
    arrows = engine.arrows_for(p, q)
    categories = Counter()
    residuals = set()
    structural_cache = {}
    for cell_index, layers in enumerate(languages):
        _normal, tips, coordinates = cell_data(arrows, layers)
        variables, overlap = engine.overlap_equations_integer(tips, coordinates)
        radical_sixth = engine.radical_power_equations_integer(
            arrows, tips, coordinates, 6
        )
        overlap_compiled = compiled_equations(overlap, variables)
        radical_compiled = compiled_equations(radical_sixth, variables)
        for mask in range(1 << len(coordinates)):
            support = engine.support_pattern_for_mask(
                tips, coordinates, mask, len(arrows)
            )
            if support not in structural_cache:
                rref = engine.equation_rref(support, len(arrows))
                weight = engine.positive_integral_weight(rref, len(arrows))
                guard = (
                    None
                    if weight is not None
                    else engine.saorin_guard_sequence(support, len(arrows))
                )
                structural_cache[support] = weight, guard
            weight, guard = structural_cache[support]
            if weight is not None:
                category = "positive_weight"
            elif guard is not None:
                category = "recursive_guard_only"
            elif has_unit_monomial(mask, overlap_compiled):
                category = "unit_monomial_overlap_impossible"
            elif has_unit_monomial(mask, radical_compiled):
                category = "radical_sixth_unit_monomial_impossible"
            else:
                category = "residual"
                residuals.add((cell_index, mask))
            categories[category] += 1
    return categories, residuals


def degree_two_self_relation_matrix(arrows, tips, coordinates, mask, vertex):
    variables = sympy.symbols(f"x0:{len(coordinates)}")
    quadratic_words = tuple(
        word
        for word in engine.composable_words(arrows, 2)
        if engine.endpoints(arrows, word) == (vertex, vertex)
    )
    self_tips = tuple(
        tip for tip in tips if engine.endpoints(arrows, tip) == (vertex, vertex)
    )
    matrix = Matrix(
        [
            [
                int(len(tip) == 2 and tip == word)
                - sum(
                    variables[index]
                    for index, (coordinate_tip, tail) in enumerate(coordinates)
                    if coordinate_tip == tip
                    and len(tail) == 2
                    and tail == word
                    and mask & (1 << index)
                )
                for tip in self_tips
            ]
            for word in quadratic_words
        ]
    )
    return variables, matrix


def unit_minor(matrix, variables, mask):
    substitutions = {
        variable: variable if mask & (1 << index) else 0
        for index, variable in enumerate(variables)
    }
    for rows in itertools.combinations(range(matrix.rows), 2):
        for columns in itertools.combinations(range(matrix.cols), 2):
            value = sympy.expand(matrix.extract(rows, columns).det().subs(substitutions))
            if value == 0:
                continue
            terms = sympy.Poly(value, *variables, domain=sympy.ZZ).terms()
            if len(terms) != 1 or abs(int(terms[0][1])) != 1:
                continue
            support = tuple(
                index
                for index, exponent in enumerate(terms[0][0])
                if exponent
            )
            if all(mask & (1 << index) for index in support):
                return str(value)
    return None


def integer_keyed(value):
    return {int(key): item for key, item in value.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    certificate = json.loads(args.certificate.read_text())

    assert certificate["schema"] == (
        "rank-two-dimension13-arbitrary-field-closure-v1"
    )
    quiver_certificates = {
        tuple(row["arrows_0_to_1_and_1_to_0"]): row
        for row in certificate["quivers"]
    }
    language_tables = {}
    total_languages = total_supports = total_arrow_orbits = total_opposite_orbits = 0
    for p, q in ((2, 1), (3, 1), (4, 1)):
        row = quiver_certificates[(p, q)]
        arrows, remaining, cutoff, languages = engine.enumerate_languages(p, q)
        language_tables[(p, q)] = (arrows, languages)
        coordinate_distribution = Counter()
        maximum_length_distribution = Counter()
        support_masks = 0
        for layers in languages:
            normal, _tips, coordinates = cell_data(arrows, layers)
            coordinate_distribution[len(coordinates)] += 1
            maximum_length_distribution[max(map(len, normal))] += 1
            support_masks += 1 << len(coordinates)
        arrow_orbits = {
            engine.canonical_language(layers, p, q, False) for layers in languages
        }
        opposite_orbits = {
            normalized_opposite_signature(layers, p, q) for layers in languages
        }
        assert list(remaining) == row["higher_corner_capacities_source_major"]
        assert sum(remaining) == row["higher_path_budget"]
        assert cutoff == row["factorial_cutoff"]
        assert len(languages) == row["fixed_label_languages"]
        assert len(arrow_orbits) == row["arrow_permutation_language_orbits"]
        assert len(opposite_orbits) == row["normalized_opposite_seed_orbits"]
        assert dict(coordinate_distribution) == integer_keyed(
            row["fixed_label_coordinate_distribution"]
        )
        assert dict(maximum_length_distribution) == integer_keyed(
            row["maximum_normal_path_length_distribution"]
        )
        assert support_masks == row["fixed_label_support_masks"]
        total_languages += len(languages)
        total_supports += support_masks
        total_arrow_orbits += len(arrow_orbits)
        total_opposite_orbits += len(opposite_orbits)

    assert certificate["universe"] == {
        "fixed_label_languages": total_languages,
        "arrow_permutation_language_orbits": total_arrow_orbits,
        "normalized_opposite_seed_orbits": total_opposite_orbits,
        "fixed_label_support_masks": total_supports,
    }
    assert (total_languages, total_supports) == (267, 348544)

    # Recompute all 5,664 m=2 and 117,202 m=3 supports. The m=4 branch is
    # coefficient-independent and is checked below, so its discovery-only
    # first-stage category split need not be rerun here.
    m2_categories, m2_residuals = classify_small_quiver(
        2, 1, language_tables[(2, 1)][1]
    )
    m3_categories, m3_residuals = classify_small_quiver(
        3, 1, language_tables[(3, 1)][1]
    )
    assert dict(m2_categories) == quiver_certificates[(2, 1)]["support_categories"]
    assert dict(m3_categories) == quiver_certificates[(3, 1)]["support_categories"]
    assert not m2_residuals
    assert len(m3_residuals) == 227

    witness_rows = certificate["m3_residual_quadratic_minor_certificate"][
        "witnesses"
    ]
    recorded_rows = {
        (row["fixed_label_cell"], row["mask"]): row for row in witness_rows
    }
    recorded_residuals = set(recorded_rows)
    assert len(recorded_rows) == len(witness_rows) == 227
    assert recorded_residuals == m3_residuals
    arrows3, languages3 = language_tables[(3, 1)]
    flags = Counter()
    for cell_index, mask in sorted(recorded_residuals):
        _normal, tips, coordinates = cell_data(arrows3, languages3[cell_index])
        witnesses = []
        for vertex in (0, 1):
            variables, matrix = degree_two_self_relation_matrix(
                arrows3, tips, coordinates, mask, vertex
            )
            witnesses.append(unit_minor(matrix, variables, mask))
        assert any(witnesses)
        recorded = recorded_rows[(cell_index, mask)]
        assert witnesses == [
            recorded["vertex_0_unit_minor"],
            recorded["vertex_1_unit_minor"],
        ]
        flags[tuple(value is not None for value in witnesses)] += 1
    assert flags == Counter(
        {(False, True): 35, (True, False): 35, (True, True): 157}
    )

    arrows4, languages4 = language_tables[(4, 1)]
    m4_tip_distribution = Counter()
    for layers in languages4:
        _normal, tips, _coordinates = cell_data(arrows4, layers)
        count = sum(
            len(tip) == 2 and engine.endpoints(arrows4, tip) == (1, 1)
            for tip in tips
        )
        assert count >= 2
        m4_tip_distribution[count] += 1
    expected_m4 = certificate["m4_universal_quadratic_relation_certificate"]
    assert dict(m4_tip_distribution) == integer_keyed(
        expected_m4["quadratic_self_tip_count_distribution_at_unique_outgoing_vertex"]
    )
    assert m4_tip_distribution == Counter({2: 156, 3: 16})

    # Certificate arithmetic, including the discovery-only m=4 category split.
    category_sum = Counter()
    for row in certificate["quivers"]:
        assert sum(row["support_categories"].values()) == row[
            "fixed_label_support_masks"
        ]
        category_sum.update(row["support_categories"])
    assert dict(category_sum) == certificate["global_support_categories"]
    assert sum(category_sum.values()) == 348544

    print(
        json.dumps(
            {
                "fixed_label_languages": total_languages,
                "fixed_label_support_masks": total_supports,
                "m2_categories": dict(m2_categories),
                "m3_categories": dict(m3_categories),
                "m3_unit_minor_flags": {
                    str(key): value for key, value in sorted(flags.items())
                },
                "m4_quadratic_self_tip_distribution": dict(m4_tip_distribution),
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
