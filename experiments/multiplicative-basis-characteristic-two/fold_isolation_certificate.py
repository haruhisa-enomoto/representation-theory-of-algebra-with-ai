#!/usr/bin/env python3
"""Field-independent finite certificate for completed-fold isolation.

Products and path words are written from left to right.  The human proof
reduces every possible contact with a completed order-two fold to the five
occurrences checked here: one affine four-star, two direct-entry tables, one
external-entry table, and one lateral table.

The calculation uses only finite words, integer dimension counts, and
zero/one coefficient equations.  It does not choose a coefficient field.
"""

from __future__ import annotations

from pathlib import Path
import sys


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.normalization_form.exact_cleaving import (  # noqa: E402
    cleaving_conditions,
    completed_normalizer,
    source_basis,
    target_basis,
    verify_affine_tree,
    verify_bound_hom_retraction,
)


Word = tuple[str, ...]
Arrow = tuple[str, str, Word]


def as_words(words: tuple[str, ...]) -> tuple[Word, ...]:
    return tuple(tuple(word) for word in words)


def dimension_gap(
    vertices: tuple[str, ...],
    arrows: tuple[Arrow, ...],
    relation_endpoints: tuple[tuple[str, str], ...],
    vector: dict[str, int],
) -> dict[str, int]:
    """Return the integral fixed-vector orbit-dimension certificate."""

    assert set(vector) == set(vertices)
    assert all(vector[vertex] > 0 for vertex in vertices)
    group = sum(vector[vertex] ** 2 for vertex in vertices)
    arrow_space = sum(
        vector[source] * vector[target] for source, target, _ in arrows
    )
    relation_equations = sum(
        vector[source] * vector[target]
        for source, target in relation_endpoints
    )
    variety_lower_bound = arrow_space - relation_equations
    assert variety_lower_bound >= group
    return {
        "group_dimension": group,
        "representation_variety_lower_bound": variety_lower_bound,
        "orbit_dimension_upper_bound": group - 1,
    }


def occurrence_case(
    *,
    target_objects: tuple[str, ...],
    target_arrows: dict[str, tuple[str, str]],
    zero_words: tuple[Word, ...],
    rewrites: tuple[tuple[Word, Word], ...],
    target_dimension: int,
    source_vertices: tuple[str, ...],
    source_labels: dict[str, str],
    source_arrows: tuple[Arrow, ...],
    source_dimension: int,
    naturality_equations: int,
    relation_endpoints: tuple[tuple[str, str], ...],
    dimension_vector: dict[str, int],
) -> dict[str, object]:
    normalize = completed_normalizer(zero_words, rewrites)
    target = target_basis(
        target_objects,
        target_arrows,
        normalize,
        expected_dimension=target_dimension,
    )
    source = source_basis(source_vertices, source_arrows, normalize)
    assert sum(map(len, source.values())) == source_dimension
    equations = verify_bound_hom_retraction(
        source_vertices,
        source_labels,
        source_arrows,
        target,
        normalize,
        expected_source_dimension=source_dimension,
    )
    assert equations == naturality_equations
    return {
        "target_dimension": sum(map(len, target.values())),
        "target_normal_words": tuple(
            (source, target_object, "".join(word) or "1")
            for (source, target_object), words in sorted(target.items())
            for word in words
        ),
        "source_hom_dimension": source_dimension,
        "naturality_equations": equations,
        **dimension_gap(
            source_vertices,
            source_arrows,
            relation_endpoints,
            dimension_vector,
        ),
    }


def four_star() -> dict[str, object]:
    vertices = ("r0", "base", "r1", "cycle", "outside")
    null_root = {"r0": 1, "base": 2, "r1": 1, "cycle": 1, "outside": 1}
    outgoing = (
        ("r0", "base", ("r",)),
        ("base", "r1", ("r",)),
        ("base", "cycle", ("e",)),
        ("base", "outside", ("g",)),
    )
    incoming = (
        ("r1", "base", ("r",)),
        ("cycle", "base", ("l",)),
        ("outside", "base", ("g",)),
        ("base", "r0", ("r",)),
    )
    verify_affine_tree(vertices, outgoing, null_root)
    verify_affine_tree(vertices, incoming, null_root)

    def labelled(arrows: tuple[Arrow, ...]):
        return tuple((source, target, word[0]) for source, target, word in arrows)

    outgoing_tests = cleaving_conditions(labelled(outgoing))
    incoming_tests = cleaving_conditions(labelled(incoming))
    assert len(outgoing_tests) == len(incoming_tests) == 6
    return {
        "null_root": tuple(null_root[vertex] for vertex in vertices),
        "outgoing_factor_tests": outgoing_tests,
        "incoming_factor_tests": incoming_tests,
    }


FOLD_OBJECTS = ("b", "x", "z")
FOLD_REWRITE = ((('e', 'l'), ('r', 'r')),)


def external_entry() -> dict[str, object]:
    target_arrows = {
        "r": ("b", "b"),
        "e": ("b", "x"),
        "l": ("x", "b"),
        "d": ("z", "x"),
    }
    zeros = as_words(("le", "lre", "lrr", "rre", "rrr", "dlrr"))
    vertices = tuple(str(index) for index in range(1, 10))
    labels = {
        "1": "b", "2": "b", "3": "x", "4": "b", "5": "x",
        "6": "z", "7": "z", "8": "x", "9": "z",
    }
    arrows = (
        ("1", "2", ("r",)),
        ("2", "4", ("r",)),
        ("1", "3", ("e",)),
        ("3", "4", ("l",)),
        ("6", "5", ("d",)),
        ("5", "2", ("l",)),
        ("2", "8", ("e",)),
        ("9", "8", ("d",)),
        ("7", "3", ("d",)),
    )
    return occurrence_case(
        target_objects=FOLD_OBJECTS,
        target_arrows=target_arrows,
        zero_words=zeros,
        rewrites=FOLD_REWRITE,
        target_dimension=12,
        source_vertices=vertices,
        source_labels=labels,
        source_arrows=arrows,
        source_dimension=24,
        naturality_equations=222,
        relation_endpoints=(("1", "4"), ("5", "8")),
        dimension_vector={
            "1": 3, "2": 5, "3": 4, "4": 3, "5": 2,
            "6": 1, "7": 2, "8": 2, "9": 1,
        },
    )


DIRECT_ARROWS = {
    "r": ("b", "b"),
    "e": ("b", "x"),
    "l": ("x", "b"),
    "a": ("x", "z"),
    "g": ("z", "b"),
}
DIRECT_FOLD_ZEROS = ("le", "lre", "lrr", "rre", "rrr", "gr")


def direct_entry_ea_nonzero() -> dict[str, object]:
    zeros = as_words(DIRECT_FOLD_ZEROS + ("lr", "ag", "ge", "rea"))
    vertices = tuple(str(index) for index in range(1, 8))
    labels = {
        "1": "b", "2": "b", "3": "x", "4": "b",
        "5": "z", "6": "x", "7": "z",
    }
    arrows = (
        ("1", "2", ("r",)),
        ("1", "3", ("e",)),
        ("2", "4", ("r",)),
        ("3", "4", ("l",)),
        ("2", "6", ("e",)),
        ("3", "7", ("a",)),
        ("5", "4", ("g",)),
    )
    return occurrence_case(
        target_objects=FOLD_OBJECTS,
        target_arrows=DIRECT_ARROWS,
        zero_words=zeros,
        rewrites=FOLD_REWRITE,
        target_dimension=11,
        source_vertices=vertices,
        source_labels=labels,
        source_arrows=arrows,
        source_dimension=17,
        naturality_equations=154,
        relation_endpoints=(("1", "4"),),
        dimension_vector={
            "1": 1, "2": 2, "3": 2, "4": 2,
            "5": 1, "6": 1, "7": 1,
        },
    )


def direct_entry_ea_zero() -> dict[str, object]:
    zeros = as_words(DIRECT_FOLD_ZEROS + ("ea", "ag", "ge"))
    vertices = tuple(str(index) for index in range(1, 10))
    labels = {
        "1": "b", "2": "b", "3": "x", "4": "b", "5": "x",
        "6": "z", "7": "x", "8": "z", "9": "z",
    }
    arrows = (
        ("1", "2", ("r",)),
        ("1", "3", ("e",)),
        ("2", "4", ("r",)),
        ("3", "4", ("l",)),
        ("5", "2", ("l",)),
        ("5", "6", ("a",)),
        ("2", "7", ("e",)),
        ("3", "8", ("a",)),
        ("9", "4", ("g",)),
    )
    return occurrence_case(
        target_objects=FOLD_OBJECTS,
        target_arrows=DIRECT_ARROWS,
        zero_words=zeros,
        rewrites=FOLD_REWRITE,
        target_dimension=11,
        source_vertices=vertices,
        source_labels=labels,
        source_arrows=arrows,
        source_dimension=21,
        naturality_equations=225,
        relation_endpoints=(("1", "4"), ("5", "7"), ("1", "8")),
        dimension_vector={
            "1": 1, "2": 4, "3": 3, "4": 4, "5": 2,
            "6": 1, "7": 1, "8": 1, "9": 2,
        },
    )


def lateral_entry() -> dict[str, object]:
    target_arrows = {
        "r": ("b", "b"),
        "e": ("b", "x"),
        "l": ("x", "b"),
        "d": ("z", "x"),
        "a": ("x", "z"),
    }
    zeros = as_words(
        ("le", "lre", "lrr", "rre", "rrr", "dlr", "ad", "da", "ea")
    )
    vertices = tuple(str(index) for index in range(1, 10))
    labels = {
        "1": "b", "2": "b", "3": "b", "4": "x", "5": "z",
        "6": "x", "7": "z", "8": "x", "9": "z",
    }
    arrows = (
        ("1", "2", ("r",)),
        ("2", "3", ("r",)),
        ("1", "4", ("e",)),
        ("4", "3", ("l",)),
        ("5", "4", ("d",)),
        ("6", "2", ("l",)),
        ("6", "7", ("a",)),
        ("9", "8", ("d",)),
        ("2", "8", ("e",)),
    )
    return occurrence_case(
        target_objects=FOLD_OBJECTS,
        target_arrows=target_arrows,
        zero_words=zeros,
        rewrites=FOLD_REWRITE,
        target_dimension=12,
        source_vertices=vertices,
        source_labels=labels,
        source_arrows=arrows,
        source_dimension=22,
        naturality_equations=237,
        relation_endpoints=(("1", "3"), ("6", "8")),
        dimension_vector={
            "1": 3, "2": 5, "3": 3, "4": 4, "5": 2,
            "6": 2, "7": 1, "8": 2, "9": 1,
        },
    )


def compact(result: dict[str, object]) -> dict[str, object]:
    return {key: value for key, value in result.items() if key != "target_normal_words"}


def main() -> None:
    results = {
        "four_star": four_star(),
        "direct_ea_nonzero": direct_entry_ea_nonzero(),
        "direct_ea_zero": direct_entry_ea_zero(),
        "external_entry": external_entry(),
        "lateral_entry": lateral_entry(),
    }
    for name, result in results.items():
        print(name, compact(result))
    print("fold_isolation_certificate", "PASS")


if __name__ == "__main__":
    main()
