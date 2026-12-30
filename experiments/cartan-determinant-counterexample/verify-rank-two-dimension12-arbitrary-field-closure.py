#!/usr/bin/env python3
"""Independently recompute and verify the arbitrary-field closure certificate."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import itertools
import json
import re
from collections import Counter
from pathlib import Path

import sympy


GENERATOR = Path(__file__).with_name(
    "rank-two-dimension12-arbitrary-field-closure.py"
)
SPEC = importlib.util.spec_from_file_location("rank_two_dim12_generator", GENERATOR)
assert SPEC is not None and SPEC.loader is not None
engine = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(engine)


ARROWS = ((0, 1), (0, 1), (1, 0), (1, 0))
NAME_TO_ARROW = {"a0": 0, "a1": 1, "b0": 2, "b1": 3}
TARGET = ((2, 3), (3, 4))


def independent_arrows(p, q):
    return tuple(
        [(0, 1, f"a{i}") for i in range(p)]
        + [(1, 0, f"b{i}") for i in range(q)]
    )


def independent_words(arrows, length):
    words = [()]
    for _ in range(length):
        words = [
            (*prefix, arrow)
            for prefix in words
            for arrow in range(len(arrows))
            if not prefix or arrows[prefix[-1]][1] == arrows[arrow][0]
        ]
    return tuple(words)


def independent_endpoints(arrows, word):
    return arrows[word[0]][0], arrows[word[-1]][1]


def independent_languages(p, q):
    arrows = independent_arrows(p, q)
    arrow_matrix = ((0, p), (q, 0))
    capacities = tuple(
        TARGET[target][source]
        - int(source == target)
        - arrow_matrix[source][target]
        for source in range(2)
        for target in range(2)
    )
    cutoff = sum(capacities) + 1
    words = {
        length: independent_words(arrows, length)
        for length in range(2, cutoff + 1)
    }
    answer = []

    def visit(length, previous, remaining, layers):
        if sum(remaining) == 0:
            answer.append(tuple(layers))
            return
        if length > cutoff:
            return
        allowed = words[length] if length == 2 else tuple(
            word
            for word in words[length]
            if word[:-1] in previous and word[1:] in previous
        )
        for size in range(1, min(len(allowed), sum(remaining)) + 1):
            for layer in itertools.combinations(allowed, size):
                new = list(remaining)
                for word in layer:
                    source, target = independent_endpoints(arrows, word)
                    new[2 * source + target] -= 1
                if min(new) >= 0:
                    visit(
                        length + 1,
                        frozenset(layer),
                        tuple(new),
                        (*layers, tuple(layer)),
                    )

    visit(2, frozenset(), capacities, ())
    return arrows, tuple(answer)


def independent_tips(arrows, normal):
    maximum = max(map(len, normal))
    return tuple(
        sorted(
            {
                word
                for length in range(2, maximum + 2)
                for word in independent_words(arrows, length)
                if word not in normal
                and all(
                    word[:cut] in normal and word[cut:] in normal
                    for cut in range(1, length)
                )
            },
            key=lambda word: (len(word), word),
        )
    )


def independent_coordinates(arrows, normal, tips):
    return tuple(
        (tip, tail)
        for tip in tips
        for tail in sorted(
            (
                word
                for word in normal
                if len(word) >= 2
                and independent_endpoints(arrows, word)
                == independent_endpoints(arrows, tip)
                and (len(word), word) < (len(tip), tip)
            ),
            key=lambda word: (len(word), word),
        )
    )


def direct_maps():
    for forward in itertools.permutations((0, 1)):
        for backward in itertools.permutations((2, 3)):
            yield forward + backward


def opposite_maps():
    for backward_to_forward in itertools.permutations((0, 1)):
        for forward_to_backward in itertools.permutations((0, 1)):
            yield tuple(2 + value for value in forward_to_backward) + backward_to_forward


def transformed(signature, mapping, opposite):
    return tuple(
        sorted(
            tuple(mapping[index] for index in (reversed(word) if opposite else word))
            for word in signature
        )
    )


def canonical(signature, include_opposite):
    choices = [transformed(signature, mapping, False) for mapping in direct_maps()]
    if include_opposite:
        choices.extend(
            transformed(signature, mapping, True) for mapping in opposite_maps()
        )
    return min(choices)


def parse_word(value):
    return tuple(NAME_TO_ARROW[name] for name in value.split("*"))


def syzygy_matrix(cell, mask):
    tips = tuple(parse_word(value) for value in cell["tips"])
    coordinates = tuple(
        (parse_word(row["tip"]), parse_word(row["tail"]))
        for row in cell["coordinates"]
    )
    variables = sympy.symbols(f"x0:{len(coordinates)}")
    tails = {tip: [] for tip in tips}
    for index, (tip, tail) in enumerate(coordinates):
        if mask & (1 << index):
            tails[tip].append((tail, variables[index]))
    outgoing = (2, 3)
    relations = []
    for tip in tips:
        if ARROWS[tip[0]][0] != 1 or ARROWS[tip[-1]][1] != 1:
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
                remainder = engine.reduce_symbolic_integer(polynomial, tips, tails)
                for word, coefficient in remainder.items():
                    key = (right_arrow, component_arrow, word)
                    column[key] = sympy.expand(coefficient)
                    keys.add(key)
        columns.append(column)
    keys = sorted(keys)
    matrix = sympy.Matrix(
        [[column.get(key, 0) for column in columns] for key in keys]
    )
    return variables, relations, matrix


def classify(tips, coordinates, variables, overlap, fifth, mask):
    support = engine.support_pattern_for_mask(tips, coordinates, mask, 4)
    rref = engine.equation_rref(support, 4)
    weight = engine.positive_integral_weight(rref, 4)
    guard = engine.saorin_guard_sequence(support, 4)
    if weight is not None:
        return "positive_weight"
    if guard is not None:
        return "recursive_guard_only"
    if engine.unit_monomial_witnesses(mask, variables, overlap):
        return "unit_monomial_overlap_impossible"
    if engine.unit_monomial_witnesses(mask, variables, fifth):
        return "radical_fifth_unit_monomial_impossible"
    return "survivor"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()
    data = json.loads(args.input.read_text())
    reproduction = data["reproduction"]
    assert reproduction["script_sha256"] == hashlib.sha256(
        GENERATOR.read_bytes()
    ).hexdigest()

    independent_by_quiver = {
        (p, q): independent_languages(p, q) for p, q in ((1, 2), (2, 1), (2, 2))
    }
    assert [
        len(independent_by_quiver[key][1]) for key in ((1, 2), (2, 1), (2, 2))
    ] == [0, 0, 60]
    independent_arrow_data, languages = independent_by_quiver[(2, 2)]
    signatures = {
        tuple(sorted(word for layer in layers for word in layer)) for layers in languages
    }
    assert len(signatures) == 60
    _arrows, _capacities, _cutoff, generated_languages = engine.enumerate_languages(
        2, 2
    )
    generated_signatures = {
        tuple(sorted(word for layer in layers for word in layer))
        for layers in generated_languages
    }
    assert generated_signatures == signatures
    direct = Counter(canonical(signature, False) for signature in signatures)
    opposite = Counter(canonical(signature, True) for signature in signatures)
    assert Counter(direct.values()) == Counter({4: 15})
    assert Counter(opposite.values()) == Counter({4: 5, 8: 5})
    totals = Counter()
    residual_keys = set()
    cell_map = {}
    numeric_cell_data = {}
    arrows = engine.arrows_for(2, 2)
    for cell in data["cells"]:
        cell_map[cell["cell"]] = cell
        signature = tuple(
            sorted(
                parse_word(value)
                for values in cell["normal_paths_by_length"].values()
                for value in values
            )
        )
        assert signature in signatures
        normal = frozenset((index,) for index in range(4)) | frozenset(signature)
        tips_independent = independent_tips(independent_arrow_data, normal)
        tips = engine.minimal_tips(arrows, normal)
        assert tips == tips_independent
        assert [engine.word_name(word, arrows) for word in tips] == cell["tips"]
        coordinates_independent = independent_coordinates(
            independent_arrow_data, normal, tips_independent
        )
        coordinates = engine.tail_coordinates(arrows, normal, tips)
        assert coordinates == coordinates_independent
        assert [
            {
                "tip": engine.word_name(tip, arrows),
                "tail": engine.word_name(tail, arrows),
            }
            for tip, tail in coordinates
        ] == cell["coordinates"]
        variables, overlap = engine.overlap_equations_integer(tips, coordinates)
        fifth = engine.radical_power_equations_integer(
            arrows, tips, coordinates, 5
        )
        assert [str(value) for value in overlap] == cell["overlap_equations_over_Z"]
        assert [str(value) for value in fifth] == cell[
            "radical_fifth_equations_over_Z"
        ]
        numeric_cell_data[cell["cell"]] = (
            tips,
            coordinates,
            variables,
            overlap,
            fifth,
        )
        grouped = {
            category: set(masks) for category, masks in cell["category_masks"].items()
        }
        union = set().union(*grouped.values())
        assert union == set(range(1 << len(cell["coordinates"])))
        assert sum(map(len, grouped.values())) == len(union)
        for mask in sorted(union):
            category = classify(*numeric_cell_data[cell["cell"]], mask)
            assert mask in grouped[category]
            totals[category] += 1
            if category == "survivor":
                residual_keys.add((cell["cell"], mask))
    assert dict(totals) == data["classification"]
    assert len(residual_keys) == 261
    assert {(row["cell"], row["mask"]) for row in data["residuals"]} == residual_keys
    minor_total = 0
    identically_small = 0
    quartic_tail_distribution = Counter()
    for row in data["residuals"]:
        key = (row["cell"], row["mask"])
        variables, relations, matrix = syzygy_matrix(cell_map[key[0]], key[1])
        relation_tips = tuple(tip for tip, _components in relations)
        assert sorted(map(len, relation_tips)) == [2, 4]
        assert row["large_self_relation_tip_lengths"] == [2, 4]
        assert [
            engine.word_name(tip, arrows) for tip, _components in relations
        ] == row["large_self_relation_tips"]
        normal_signature = frozenset(
            parse_word(value)
            for values in cell_map[key[0]]["normal_paths_by_length"].values()
            for value in values
        )
        quadratic_tip = next(tip for tip in relation_tips if len(tip) == 2)
        quartic_tip = next(tip for tip in relation_tips if len(tip) == 4)
        assert quadratic_tip not in normal_signature
        serialized_coordinates = tuple(
            (parse_word(value["tip"]), parse_word(value["tail"]))
            for value in cell_map[key[0]]["coordinates"]
        )
        active_quadratic_tails = [
            tail
            for index, (tip, tail) in enumerate(serialized_coordinates)
            if tip == quartic_tip
            and len(tail) == 2
            and key[1] & (1 << index)
        ]
        assert all(tail in normal_signature for tail in active_quadratic_tails)
        assert len(active_quadratic_tails) == row[
            "active_quadratic_normal_tails_in_quartic_relation"
        ]
        quartic_tail_distribution[len(active_quadratic_tails)] += 1
        stored_matrix = sympy.Matrix(
            [
                [
                    sympy.sympify(value, locals={str(x): x for x in variables})
                    for value in values
                ]
                for values in row["annihilation_matrix"]
            ]
        )
        assert matrix == stored_matrix
        minors = tuple(
            sympy.factor(matrix[i, 0] * matrix[j, 1] - matrix[i, 1] * matrix[j, 0])
            for i in range(matrix.rows)
            for j in range(i + 1, matrix.rows)
            if sympy.expand(matrix[i, 0] * matrix[j, 1] - matrix[i, 1] * matrix[j, 0]) != 0
        )
        local = {str(variable): variable for variable in variables}
        stored_minors = tuple(
            sympy.sympify(value, locals=local) for value in row["two_by_two_minors"]
        )
        assert all(
            sympy.expand(left - right) == 0
            for left, right in zip(minors, stored_minors, strict=True)
        )
        _tips, _coordinates, equation_variables, overlap, fifth = numeric_cell_data[
            key[0]
        ]
        assert variables == equation_variables
        expected_equations = tuple(
            sorted(
                {
                    specialized
                    for equation in (*overlap, *fifth)
                    if (
                        specialized := engine.specialize_equation(
                            equation, variables, key[1]
                        )
                    )
                    != 0
                },
                key=str,
            )
        )
        assert tuple(map(str, expected_equations)) == tuple(
            row["parameter_equations"]
        )
        if not minors:
            identically_small += 1
            continue
        equations = [
            sympy.sympify(value, locals=local)
            for value in row["parameter_equations"]
        ]
        lifts = row["integral_lift_rows_by_equations_columns_by_minors"]
        assert len(lifts) == len(equations)
        assert all(len(values) == len(minors) for values in lifts)
        for values in lifts:
            assert not any(re.search(r"/\d+", value) for value in values)
        for column, minor in enumerate(minors):
            identity = minor - sum(
                equation * sympy.sympify(lifts[index][column].replace("^", "**"), locals=local)
                for index, equation in enumerate(equations)
            )
            assert sympy.expand(identity) == 0
        minor_total += len(minors)
    assert identically_small == 103 and minor_total == 548
    assert quartic_tail_distribution == Counter({1: 55, 2: 152, 3: 54})
    assert data["residual_syzygy_certificate"][
        "active_quadratic_tails_in_quartic_relation_distribution"
    ] == {"1": 55, "2": 152, "3": 54}
    print(
        json.dumps(
            {
                "languages": 60,
                "supports": sum(totals.values()),
                "classification": dict(totals),
                "residuals": 261,
                "integral_minor_identities": minor_total,
                "bad_primes": [],
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
