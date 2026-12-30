#!/usr/bin/env python3
"""Verify the finite Hom-retract obstruction for an external fold.

Paths are multiplied from left to right.  All calculations use only words,
integer coefficients, and Boolean equalities, so the certificate is uniform
over the coefficient field.
"""

from __future__ import annotations

from pathlib import Path
import sys


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.normalization_form.exact_cleaving import (  # noqa: E402
    completed_normalizer,
    source_basis,
    target_basis,
    verify_bound_hom_retraction,
)


TARGET_OBJECTS = ("b", "x", "z")
TARGET_ARROWS = {
    "r": ("b", "b"),
    "e": ("b", "x"),
    "l": ("x", "b"),
    "d": ("z", "x"),
}
NORMALIZE = completed_normalizer(
    zero_words=(
        ("l", "e"),
        ("l", "r", "e"),
        ("l", "r", "r"),
        ("r", "r", "e"),
        ("r", "r", "r"),
        ("d", "l", "r", "r"),
    ),
    rewrites=((("e", "l"), ("r", "r")),),
)
TARGET_BASIS = target_basis(
    TARGET_OBJECTS,
    TARGET_ARROWS,
    NORMALIZE,
    expected_dimension=12,
)


SOURCE_VERTICES = ("1", "2", "3", "4", "5", "6", "7", "8", "9")
SOURCE_LABELS = {
    "1": "b",
    "2": "b",
    "3": "x",
    "4": "b",
    "5": "x",
    "6": "z",
    "7": "z",
    "8": "x",
    "9": "z",
}
SOURCE_ARROWS = (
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
EXPECTED_SOURCE_BASIS = {
    ("1", "1", ()),
    ("1", "2", ("r",)),
    ("1", "3", ("e",)),
    ("1", "4", ("r", "r")),
    ("1", "8", ("r", "e")),
    ("2", "2", ()),
    ("2", "4", ("r",)),
    ("2", "8", ("e",)),
    ("3", "3", ()),
    ("3", "4", ("l",)),
    ("4", "4", ()),
    ("5", "2", ("l",)),
    ("5", "4", ("l", "r")),
    ("5", "5", ()),
    ("6", "2", ("d", "l")),
    ("6", "4", ("d", "l", "r")),
    ("6", "5", ("d",)),
    ("6", "6", ()),
    ("7", "3", ("d",)),
    ("7", "4", ("d", "l")),
    ("7", "7", ()),
    ("8", "8", ()),
    ("9", "8", ("d",)),
    ("9", "9", ()),
}


DIMENSION_VECTOR = {
    "1": 3,
    "2": 5,
    "3": 4,
    "4": 3,
    "5": 2,
    "6": 1,
    "7": 2,
    "8": 2,
    "9": 1,
}
MINIMAL_RELATION_ENDPOINTS = (("1", "4"), ("5", "8"))


def flatten_source_basis(source):
    return {
        (source_vertex, target_vertex, word)
        for (source_vertex, target_vertex), words in source.items()
        for word in words
    }


def tits_value() -> int:
    vertex_term = sum(value * value for value in DIMENSION_VECTOR.values())
    arrow_term = sum(
        DIMENSION_VECTOR[source] * DIMENSION_VECTOR[target]
        for source, target, _ in SOURCE_ARROWS
    )
    relation_term = sum(
        DIMENSION_VECTOR[source] * DIMENSION_VECTOR[target]
        for source, target in MINIMAL_RELATION_ENDPOINTS
    )
    return vertex_term - arrow_term + relation_term


def verify_coordinate_projection(source) -> int:
    """Check that projection onto the displayed source words is bimodule-linear."""

    def selected(source_vertex: str, target_vertex: str, word) -> bool:
        return word in source.get((source_vertex, target_vertex), set())

    checks = 0
    for outer_source, inner_source, arrow_word in SOURCE_ARROWS:
        for target_vertex in SOURCE_VERTICES:
            source_word = next(
                iter(source.get((inner_source, target_vertex), ())), None
            )
            source_composite = (
                None
                if source_word is None
                else NORMALIZE(arrow_word + source_word)
            )
            survives = (
                source_composite is not None
                and source_composite
                in source.get((outer_source, target_vertex), ())
            )
            for word in TARGET_BASIS.get(
                (SOURCE_LABELS[inner_source], SOURCE_LABELS[target_vertex]), ()
            ):
                composite = NORMALIZE(arrow_word + word)
                projected_after = (
                    composite is not None
                    and selected(outer_source, target_vertex, composite)
                )
                multiplied_after_projection = survives and selected(
                    inner_source, target_vertex, word
                )
                assert projected_after == multiplied_after_projection
                checks += 1

    for inner_target, outer_target, arrow_word in SOURCE_ARROWS:
        for source_vertex in SOURCE_VERTICES:
            source_word = next(
                iter(source.get((source_vertex, inner_target), ())), None
            )
            source_composite = (
                None
                if source_word is None
                else NORMALIZE(source_word + arrow_word)
            )
            survives = (
                source_composite is not None
                and source_composite
                in source.get((source_vertex, outer_target), ())
            )
            for word in TARGET_BASIS.get(
                (SOURCE_LABELS[source_vertex], SOURCE_LABELS[inner_target]), ()
            ):
                composite = NORMALIZE(word + arrow_word)
                projected_after = (
                    composite is not None
                    and selected(source_vertex, outer_target, composite)
                )
                multiplied_after_projection = survives and selected(
                    source_vertex, inner_target, word
                )
                assert projected_after == multiplied_after_projection
                checks += 1
    return checks


def main() -> None:
    source = source_basis(SOURCE_VERTICES, SOURCE_ARROWS, NORMALIZE)
    assert flatten_source_basis(source) == EXPECTED_SOURCE_BASIS
    assert len(EXPECTED_SOURCE_BASIS) == 24

    # These are precisely the two defining source relations.
    assert NORMALIZE(("e", "l")) == NORMALIZE(("r", "r"))
    assert NORMALIZE(("l", "e")) is None

    assert DIMENSION_VECTOR == {
        "1": 3,
        "2": 5,
        "3": 4,
        "4": 3,
        "5": 2,
        "6": 1,
        "7": 2,
        "8": 2,
        "9": 1,
    }
    assert tits_value() == 0

    coordinate_checks = verify_coordinate_projection(source)
    solver_checks = verify_bound_hom_retraction(
        SOURCE_VERTICES,
        SOURCE_LABELS,
        SOURCE_ARROWS,
        TARGET_BASIS,
        NORMALIZE,
        expected_source_dimension=24,
    )
    assert coordinate_checks == solver_checks == 222

    print("target_normal_basis_dimension", 12)
    print("source_normal_basis_dimension", 24)
    print("source_minimal_relations", ("epsilon_lambda-rho_squared", "lambda_epsilon"))
    print("dimension_vector", tuple(DIMENSION_VECTOR.values()))
    print("tits_value", tits_value())
    print("coordinate_projection_naturality_checks", coordinate_checks)
    print("hom_bifunctor_retraction", True)


if __name__ == "__main__":
    main()
