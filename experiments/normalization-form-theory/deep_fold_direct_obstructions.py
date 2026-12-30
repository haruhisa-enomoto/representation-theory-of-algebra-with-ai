#!/usr/bin/env python3
"""Exact certificates for the two direct-arrow fold obstructions.

Products and path words are written left-to-right.  Each target is an
eleven-dimensional quotient of a three-object fold corner.  The two bound
occurrence sources are representation-infinite by an integral null-vector
dimension count.  The certificate constructs a two-sided Hom-bifunctor
retraction for each occurrence functor, uniformly in the coefficient field.
"""

from __future__ import annotations

from pathlib import Path
import sys

import qpa


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.normalization_form.exact_cleaving import (  # noqa: E402
    completed_normalizer,
    source_basis,
    target_basis,
    verify_bound_hom_retraction,
)


OBJECTS = ("b", "x", "z")
TARGET_ARROWS = {
    "r": ("b", "b"),
    "e": ("b", "x"),
    "l": ("x", "b"),
    "a": ("x", "z"),
    "g": ("z", "b"),
}
FOLD_ZEROS = ("le", "lre", "lrr", "rre", "rrr", "gr")
FOLD_REWRITE = ((("e", "l"), ("r", "r")),)


def words(items: tuple[str, ...]) -> tuple[tuple[str, ...], ...]:
    return tuple(tuple(item) for item in items)


def normalizer(extra_zeros: tuple[str, ...]):
    return completed_normalizer(words(FOLD_ZEROS + extra_zeros), FOLD_REWRITE)


def qpa_dimension(extra_zeros: tuple[str, ...]) -> int:
    field = qpa.Field.prime(5)
    parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            list(OBJECTS),
            [
                (source, target, label)
                for label, (source, target) in TARGET_ARROWS.items()
            ],
        ),
    )
    generator = {label: parent.generator(label) for label in TARGET_ARROWS}

    def path(word: str):
        result = generator[word[0]]
        for label in word[1:]:
            result = result * generator[label]
        return result

    quotient = parent.quotient(
        [
            *(path(word) for word in FOLD_ZEROS + extra_zeros),
            generator["e"] * generator["l"]
            - generator["r"] * generator["r"],
        ]
    )
    dimension = int(quotient.dimension())
    assert dimension == 11
    return dimension


def dimension_certificate(
    vertices: tuple[str, ...],
    arrows: tuple[tuple[str, str, tuple[str, ...]], ...],
    relations: tuple[tuple[str, str], ...],
    null_vector: dict[str, int],
) -> dict[str, int]:
    group_dimension = sum(null_vector[vertex] ** 2 for vertex in vertices)
    arrow_dimension = sum(
        null_vector[source] * null_vector[target]
        for source, target, _ in arrows
    )
    relation_equations = sum(
        null_vector[source] * null_vector[target]
        for source, target in relations
    )
    assert arrow_dimension - relation_equations == group_dimension
    return {
        "group_dimension": group_dimension,
        "representation_variety_lower_bound": arrow_dimension
        - relation_equations,
        "orbit_dimension_upper_bound": group_dimension - 1,
    }


def nonzero_seam_case() -> dict[str, int]:
    """The seven-occurrence source used when ``ea`` survives."""

    normalize = normalizer(("lr", "ag", "ge", "rea"))
    basis = target_basis(OBJECTS, TARGET_ARROWS, normalize, 11)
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
    source = source_basis(vertices, arrows, normalize)
    assert sum(map(len, source.values())) == 17
    equations = verify_bound_hom_retraction(
        vertices, labels, arrows, basis, normalize, 17
    )
    dimensions = dimension_certificate(
        vertices,
        arrows,
        (("1", "4"),),
        {"1": 1, "2": 2, "3": 2, "4": 2, "5": 1, "6": 1, "7": 1},
    )
    return {
        "target_dimension": sum(map(len, basis.values())),
        "source_hom_dimension": 17,
        "naturality_equations": equations,
        **dimensions,
    }


def zero_seam_case() -> dict[str, int]:
    """The nine-occurrence source used when ``ea=0``."""

    normalize = normalizer(("ea", "ag", "ge"))
    basis = target_basis(OBJECTS, TARGET_ARROWS, normalize, 11)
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
    source = source_basis(vertices, arrows, normalize)
    assert sum(map(len, source.values())) == 21
    equations = verify_bound_hom_retraction(
        vertices, labels, arrows, basis, normalize, 21
    )
    dimensions = dimension_certificate(
        vertices,
        arrows,
        (("1", "4"), ("5", "7"), ("1", "8")),
        {
            "1": 1, "2": 4, "3": 3, "4": 4, "5": 2,
            "6": 1, "7": 1, "8": 1, "9": 2,
        },
    )
    return {
        "target_dimension": sum(map(len, basis.values())),
        "source_hom_dimension": 21,
        "naturality_equations": equations,
        **dimensions,
    }


def main() -> None:
    print(
        "QPA",
        {
            "field": "GF(5)",
            "dimensions": (
                qpa_dimension(("lr", "ag", "ge", "rea")),
                qpa_dimension(("ea", "ag", "ge")),
            ),
        },
    )
    print("nonzero-seam", nonzero_seam_case())
    print("zero-seam", zero_seam_case())


if __name__ == "__main__":
    main()
