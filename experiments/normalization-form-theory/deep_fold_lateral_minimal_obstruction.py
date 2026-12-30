#!/usr/bin/env python3
"""Exact occurrence certificate for the minimal lateral fold obstruction.

Products and path words are written left-to-right.  The target is the
twelve-dimensional factor-closed quotient forced by arrows in both lateral
directions at a completed fold.  A nine-occurrence bound category maps to it;
the script verifies an integral two-sided Hom-bifunctor retraction and the
null-vector dimension count proving the source representation-infinite over
every algebraically closed field.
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
    "d": ("z", "x"),
    "a": ("x", "z"),
}
ZERO_WORDS = (
    ("l", "e"),
    ("l", "r", "e"),
    ("l", "r", "r"),
    ("r", "r", "e"),
    ("r", "r", "r"),
    ("d", "l", "r"),
    ("a", "d"),
    ("d", "a"),
    ("e", "a"),
)
REWRITES = ((("e", "l"), ("r", "r")),)


def qpa_dimension() -> int:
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

    def path(word: tuple[str, ...]):
        result = generator[word[0]]
        for label in word[1:]:
            result = result * generator[label]
        return result

    quotient = parent.quotient(
        [
            *(path(word) for word in ZERO_WORDS),
            generator["e"] * generator["l"]
            - generator["r"] * generator["r"],
        ]
    )
    dimension = int(quotient.dimension())
    assert dimension == 12
    return dimension


def occurrence_certificate() -> dict[str, int]:
    normalize = completed_normalizer(ZERO_WORDS, REWRITES)
    basis = target_basis(OBJECTS, TARGET_ARROWS, normalize, 12)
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
    source = source_basis(vertices, arrows, normalize)
    assert sum(map(len, source.values())) == 22
    equations = verify_bound_hom_retraction(
        vertices, labels, arrows, basis, normalize, 22
    )

    null_vector = {
        "1": 3, "2": 5, "3": 3, "4": 4, "5": 2,
        "6": 2, "7": 1, "8": 2, "9": 1,
    }
    group_dimension = sum(null_vector[vertex] ** 2 for vertex in vertices)
    arrow_dimension = sum(
        null_vector[source_vertex] * null_vector[target_vertex]
        for source_vertex, target_vertex, _ in arrows
    )
    relation_equations = (
        null_vector["1"] * null_vector["3"]
        + null_vector["6"] * null_vector["8"]
    )
    assert arrow_dimension - relation_equations == group_dimension == 73
    return {
        "target_dimension": sum(map(len, basis.values())),
        "source_hom_dimension": 22,
        "naturality_equations": equations,
        "group_dimension": group_dimension,
        "representation_variety_lower_bound": arrow_dimension
        - relation_equations,
        "orbit_dimension_upper_bound": group_dimension - 1,
    }


def main() -> None:
    print("QPA", {"field": "GF(5)", "dimension": qpa_dimension()})
    print("lateral-occurrence", occurrence_certificate())


if __name__ == "__main__":
    main()
