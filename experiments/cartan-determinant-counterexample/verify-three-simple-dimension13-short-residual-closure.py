#!/usr/bin/env python3
"""Small structural checker for the eleven-row dimension-13 closure certificate."""

from __future__ import annotations

import argparse
import collections
import itertools
import json
from pathlib import Path

import sympy


def composable_words(arrows, length):
    words = [()]
    for _ in range(length):
        words = [
            (*word, arrow)
            for word in words
            for arrow in range(len(arrows))
            if not word or arrows[word[-1]]["target"] == arrows[arrow]["source"]
        ]
    return tuple(words)


def endpoints(arrows, word):
    return arrows[word[0]]["source"], arrows[word[-1]]["target"]


def parse_word(name, name_to_index):
    return tuple(name_to_index[part] for part in name.split("*"))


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


def arrow_count(word, number_of_arrows):
    return tuple(word.count(index) for index in range(number_of_arrows))


def support_pattern(tips, coordinates, mask, number_of_arrows):
    tails = {tip: [] for tip in tips}
    for index, (tip, tail) in enumerate(coordinates):
        if mask & (1 << index):
            tails[tip].append(tail)
    relations = []
    for tip in tips:
        if tails[tip]:
            relations.append(
                tuple(
                    sorted(
                        [arrow_count(tip, number_of_arrows)]
                        + [arrow_count(tail, number_of_arrows) for tail in tails[tip]]
                    )
                )
            )
    return tuple(sorted(relations))


def dot(vector, weight):
    return sum(a * b for a, b in zip(vector, weight, strict=True))


def verify_positive(relations, weight, number_of_arrows):
    assert len(weight) == number_of_arrows and all(value > 0 for value in weight)
    for relation in relations:
        assert len({dot(vector, weight) for vector in relation}) == 1


def verify_guard(relations, sequence, number_of_arrows):
    relation_pairs = tuple(
        pair
        for relation in relations
        for pair in itertools.combinations(relation, 2)
    )
    active = tuple(range(number_of_arrows))
    for step in sequence:
        assert tuple(step["active"]) == active
        removed = tuple(step["removed"])
        assert removed and set(removed) <= set(active)
        weight = tuple(step["weight"])
        assert len(weight) == number_of_arrows and all(value >= 0 for value in weight)
        assert {index for index, value in enumerate(weight) if value > 0} == set(removed)
        active_set = set(active)
        internal_pairs = tuple(
            pair
            for pair in relation_pairs
            if all(
                all(
                    value == 0
                    for index, value in enumerate(vector)
                    if index not in active_set
                )
                for vector in pair
            )
        )
        assert all(dot(left, weight) == dot(right, weight) for left, right in internal_pairs)
        active = tuple(index for index in active if index not in set(removed))
    assert not active


def verify_overlap_witnesses(cell, certificate, coordinate_count):
    mask = certificate["mask"]
    witnesses = certificate["unit_monomial_overlap_witnesses"]
    assert witnesses
    equation_set = set(cell["overlap_equations_over_Z"])
    variables = sympy.symbols(f"x0:{coordinate_count}")
    namespace = {str(variable): variable for variable in variables}
    for witness in witnesses:
        assert witness in equation_set
        polynomial = sympy.Poly(sympy.sympify(witness, locals=namespace), *variables, domain=sympy.ZZ)
        assert len(polynomial.terms()) == 1
        monomial, coefficient = polynomial.terms()[0]
        assert abs(int(coefficient)) == 1
        assert all(
            mask & (1 << index)
            for index, exponent in enumerate(monomial)
            if exponent
        )


def verify_cell(row, cell):
    arrows = row["arrows"]
    name_to_index = {arrow["name"]: arrow["index"] for arrow in arrows}
    assert set(name_to_index.values()) == set(range(len(arrows)))
    for arrow in arrows:
        assert arrow["index"] == name_to_index[arrow["name"]]

    layers = tuple(
        tuple(parse_word(word, name_to_index) for word in layer)
        for layer in cell["layers"]
    )
    for layer_index, layer in enumerate(layers):
        assert layer and all(len(word) == layer_index + 2 for word in layer)
    arrow_words = tuple((index,) for index in range(len(arrows)))
    normal = arrow_words + tuple(word for layer in layers for word in layer)
    normal_set = set(normal)
    assert len(normal_set) == len(normal)
    for word in normal:
        assert all(
            arrows[left]["target"] == arrows[right]["source"]
            for left, right in zip(word, word[1:])
        )
        for start in range(len(word)):
            for stop in range(start + 2, len(word) + 1):
                assert word[start:stop] in normal_set

    cartan = [[int(target == source) for source in range(3)] for target in range(3)]
    for word in normal:
        source, target = endpoints(arrows, word)
        cartan[target][source] += 1
    assert cartan == row["cartan"]

    tips = minimal_tips(arrows, normal_set)
    stored_tips = tuple(parse_word(name, name_to_index) for name in cell["tips"])
    assert tips == stored_tips
    expected_coordinates = []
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
        expected_coordinates.extend((tip, tail) for tail in tails)
    stored_coordinates = tuple(
        (
            parse_word(coordinate["tip"], name_to_index),
            parse_word(coordinate["tail"], name_to_index),
        )
        for coordinate in cell["coordinates"]
    )
    assert tuple(expected_coordinates) == stored_coordinates
    assert cell["coordinate_count"] == len(stored_coordinates)

    certificates = cell["support_certificates"]
    assert [certificate["mask"] for certificate in certificates] == list(
        range(1 << len(stored_coordinates))
    )
    categories = collections.Counter()
    for certificate in certificates:
        mask = certificate["mask"]
        assert certificate["nonzero_coordinate_indices"] == [
            index for index in range(len(stored_coordinates)) if mask & (1 << index)
        ]
        relations = support_pattern(tips, stored_coordinates, mask, len(arrows))
        stored_relations = tuple(
            tuple(tuple(vector) for vector in relation)
            for relation in certificate["relation_arrow_count_supports"]
        )
        assert relations == stored_relations
        category = certificate["category"]
        if category == "positive_weight":
            categories["positive_weight"] += 1
            verify_positive(
                relations,
                tuple(certificate["positive_integral_arrow_weight"]),
                len(arrows),
            )
            assert certificate["recursive_saorin_guard"] is None
            assert not certificate["unit_monomial_overlap_witnesses"]
        elif category == "recursive_saorin_guard":
            categories["guard_only"] += 1
            assert certificate["positive_integral_arrow_weight"] is None
            verify_guard(relations, certificate["recursive_saorin_guard"], len(arrows))
            assert not certificate["unit_monomial_overlap_witnesses"]
        elif category == "overlap_impossible_unit_monomial":
            categories["neither"] += 1
            assert certificate["positive_integral_arrow_weight"] is None
            assert certificate["recursive_saorin_guard"] is None
            verify_overlap_witnesses(cell, certificate, len(stored_coordinates))
        else:
            raise AssertionError(category)
    assert dict(categories) == cell["all_boolean_support_categories"]
    assert not cell["neither_masks_not_forbidden_by_unit_monomial_overlap"]
    return categories, normal


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    source = json.loads(args.input.read_text())
    assert source["schema"] == "cartan-three-simple-dimension13-eleven-short-residual-closure-v1"
    assert source["summary"] == {
        "boolean_coefficient_support_patterns": 1751,
        "normal_language_cells": 130,
        "pair_patterns": 11,
        "positive_weight_support_patterns": 1508,
        "recursive_guard_only_support_patterns": 42,
        "support_patterns_without_grading_certificate": 201,
        "unresolved_after_unit_monomial_overlaps": 0,
    }
    total_categories = collections.Counter()
    total_cells = 0
    for row in source["rows"]:
        assert row["language_count"] == len(row["cells"])
        normal_languages = set()
        row_categories = collections.Counter()
        for cell in row["cells"]:
            categories, normal = verify_cell(row, cell)
            row_categories.update(categories)
            signature = tuple(sorted(normal, key=lambda word: (len(word), word)))
            assert signature not in normal_languages
            normal_languages.add(signature)
        assert dict(row_categories) == row["all_boolean_support_categories"]
        total_categories.update(row_categories)
        total_cells += len(row["cells"])
    assert total_cells == 130
    assert total_categories == {
        "positive_weight": 1508,
        "guard_only": 42,
        "neither": 201,
    }
    print(
        json.dumps(
            {
                "verified_cells": total_cells,
                "verified_supports": sum(total_categories.values()),
                "categories": dict(total_categories),
                "unresolved": 0,
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
