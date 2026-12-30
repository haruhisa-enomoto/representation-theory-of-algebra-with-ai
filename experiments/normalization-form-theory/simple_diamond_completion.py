#!/usr/bin/env python3
"""Exact supplementary-arrow census and clean-diamond presentation check.

The separated graph of the six-arrow clean diamond has two ``A4``
components.  The first calculation enumerates every single extra quiver edge
which preserves Dynkin type and verifies that no two such edges coexist.

The second calculation checks the 21-element normal basis of the final
presentation and certifies that ``ablb`` spans its unique minimal two-sided
ideal.  Products are written left-to-right.
"""

from __future__ import annotations

from itertools import combinations, product
from pathlib import Path
import sys

import qpa


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.normalization_form.exact_cleaving import (  # noqa: E402
    completed_normalizer,
    nonpositive_tits_vector,
    positive_definite,
    target_basis,
)


OBJECTS = ("t", "y", "z", "x")
ARROWS = {
    "a": ("t", "y"),
    "b": ("y", "x"),
    "g": ("t", "z"),
    "d": ("z", "x"),
    "l": ("x", "y"),
    "k": ("y", "t"),
}
BASE_EDGES = frozenset(ARROWS.values())


def separated_tits_certificate(
    edges: frozenset[tuple[str, str]],
) -> tuple[int, ...] | None:
    nodes = tuple((obj, sign) for obj in OBJECTS for sign in ("+", "-"))
    adjacency = [[0 for _ in nodes] for _ in nodes]
    for source, target in edges:
        left = nodes.index((source, "+"))
        right = nodes.index((target, "-"))
        adjacency[left][right] = adjacency[right][left] = 1

    unseen = set(range(len(nodes)))
    while unseen:
        start = unseen.pop()
        component = [start]
        frontier = [start]
        while frontier:
            vertex = frontier.pop()
            for neighbor, entry in enumerate(adjacency[vertex]):
                if entry and neighbor in unseen:
                    unseen.remove(neighbor)
                    component.append(neighbor)
                    frontier.append(neighbor)
        cartan = [
            [
                2 * int(row == column)
                - adjacency[component[row]][component[column]]
                for column in range(len(component))
            ]
            for row in range(len(component))
        ]
        witness = nonpositive_tits_vector(cartan)
        if witness is not None:
            expanded = [0 for _ in nodes]
            for index, vertex in enumerate(component):
                expanded[vertex] = witness[index]
            value = sum(
                expanded[i]
                * (2 * int(i == j) - adjacency[i][j])
                * expanded[j]
                for i in range(len(nodes))
                for j in range(len(nodes))
            )
            assert value <= 0 and any(expanded)
            return tuple(expanded)
        assert positive_definite(cartan)
    return None


def separated_is_dynkin(edges: frozenset[tuple[str, str]]) -> bool:
    return separated_tits_certificate(edges) is None


def supplementary_edge_census() -> dict[str, object]:
    all_supplementary = tuple(
        edge for edge in product(OBJECTS, repeat=2) if edge not in BASE_EDGES
    )
    candidates = tuple(
        edge
        for edge in all_supplementary
        if separated_is_dynkin(BASE_EDGES | frozenset((edge,)))
    )
    assert candidates == (
        ("t", "t"),
        ("y", "z"),
        ("z", "y"),
        ("z", "z"),
        ("x", "t"),
        ("x", "x"),
    )
    compatible_pairs = tuple(
        pair
        for pair in combinations(candidates, 2)
        if separated_is_dynkin(BASE_EDGES | frozenset(pair))
    )
    assert compatible_pairs == ()
    rejected_single_certificates = tuple(
        separated_tits_certificate(BASE_EDGES | frozenset((edge,)))
        for edge in all_supplementary
        if edge not in candidates
    )
    rejected_pair_certificates = tuple(
        separated_tits_certificate(BASE_EDGES | frozenset(pair))
        for pair in combinations(candidates, 2)
    )
    assert len(rejected_single_certificates) == 4
    assert len(rejected_pair_certificates) == 15
    assert all(item is not None for item in rejected_single_certificates)
    assert all(item is not None for item in rejected_pair_certificates)
    certificates = (*rejected_single_certificates, *rejected_pair_certificates)
    return {
        "single_edge_candidates": candidates,
        "candidate_count": len(candidates),
        "compatible_candidate_pairs": len(compatible_pairs),
        "nonpositive_tits_certificates": len(certificates),
        "certificate_max_coefficient": max(
            max(certificate) for certificate in certificates if certificate
        ),
    }


def presentation_certificate() -> dict[str, int]:
    # This is the completed monic system for lk=0, ab=gd, and bl=ka.
    normalize = completed_normalizer(
        (("l", "k"), ("l", "b", "l")),
        (
            (("g", "d"), ("a", "b")),
            (("k", "a"), ("b", "l")),
        ),
    )
    basis = target_basis(OBJECTS, ARROWS, normalize, 21)
    omega = ("a", "b", "l", "b")
    assert omega in basis["t", "x"]

    # The derived zero relation is the only completion relation.
    assert normalize(("l", "b", "l")) is None
    assert normalize(("a", "b")) == normalize(("g", "d"))
    assert normalize(("b", "l")) == normalize(("k", "a"))

    # Every radical arrow annihilates omega whenever composition is defined.
    radical_annihilation_checks = 0
    for arrow, (source, target) in ARROWS.items():
        if target == "t":
            assert normalize((arrow,) + omega) is None
            radical_annihilation_checks += 1
        if source == "x":
            assert normalize(omega + (arrow,)) is None
            radical_annihilation_checks += 1
    assert radical_annihilation_checks == 2

    # In every Hom slot, multiplication contexts separate the shallow basis
    # ray from its (possible) unique descendant and send each surviving layer
    # to omega.  This proves that every nonzero ideal contains k*omega over
    # every coefficient field.
    slot_checks = 0
    two_dimensional_slots = 0
    for (source, target), words in basis.items():
        if not words:
            continue
        contexts = tuple(product(basis["t", source], basis[target, "x"]))

        def output(context, word):
            left, right = context
            return normalize(left + word + right)

        if len(words) == 1:
            assert any(output(context, words[0]) == omega for context in contexts)
        else:
            assert len(words) == 2
            two_dimensional_slots += 1
            shallow, deep = words
            assert any(
                output(context, shallow) == omega
                and output(context, deep) is None
                for context in contexts
            )
            assert any(output(context, deep) == omega for context in contexts)
        slot_checks += 1
    assert slot_checks == 13
    assert two_dimensional_slots == 8
    return {
        "dimension": sum(map(len, basis.values())),
        "hom_slots": slot_checks,
        "two_dimensional_hom_slots": two_dimensional_slots,
        "radical_annihilation_checks": radical_annihilation_checks,
        "minimal_ideal_dimension": 1,
    }


def qpa_dimension() -> int:
    field = qpa.Field.prime(5)
    parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            list(OBJECTS),
            [
                (source, target, label)
                for label, (source, target) in ARROWS.items()
            ],
        ),
    )
    generator = {label: parent.generator(label) for label in ARROWS}
    quotient = parent.quotient(
        [
            generator["l"] * generator["k"],
            generator["a"] * generator["b"]
            - generator["g"] * generator["d"],
            generator["b"] * generator["l"]
            - generator["k"] * generator["a"],
        ]
    )
    dimension = int(quotient.dimension())
    assert dimension == 21
    return dimension


def main() -> None:
    print("QPA", {"field": "GF(5)", "dimension": qpa_dimension()})
    print("separated-census", supplementary_edge_census())
    print("clean-presentation", presentation_certificate())


if __name__ == "__main__":
    main()
