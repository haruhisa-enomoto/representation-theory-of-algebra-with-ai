#!/usr/bin/env python3
"""Exact affine-D5 certificate excluding a source factor of the target loop.

Products are written left-to-right.  The occurrence is the six-vertex tree
with central arrow ``h:x→t`` and the two diamond arms attached at both ends.
The target skeleton retains every path of length at most three, imposes
``ab=gd``, and kills length four.  This is the coefficient core used after
the four adjacent composites have been proved to be full Hom generators.
"""

from __future__ import annotations

from itertools import product
from pathlib import Path
import sys

import qpa


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.normalization_form.exact_cleaving import (  # noqa: E402
    cleaving_conditions,
    completed_normalizer,
    target_basis,
    verify_affine_tree,
    verify_hom_retraction,
)


OBJECTS = ("t", "y", "z", "x")
TARGET_ARROWS = {
    "a": ("t", "y"),
    "b": ("y", "x"),
    "g": ("t", "z"),
    "d": ("z", "x"),
    "h": ("x", "t"),
}


def composable(word: tuple[str, ...]) -> bool:
    return all(
        TARGET_ARROWS[word[index]][1] == TARGET_ARROWS[word[index + 1]][0]
        for index in range(len(word) - 1)
    )


LENGTH_FOUR = tuple(
    word for word in product(TARGET_ARROWS, repeat=4) if composable(word)
)


def affine_d5_case() -> dict[str, int]:
    normalize = completed_normalizer(
        LENGTH_FOUR,
        ((("a", "b"), ("g", "d")),),
    )
    basis = target_basis(OBJECTS, TARGET_ARROWS, normalize, 20)
    vertices = ("t0", "x0", "ya", "zg", "yb", "zd")
    labels = {
        "t0": "t", "x0": "x", "ya": "y",
        "zg": "z", "yb": "y", "zd": "z",
    }
    arrows = (
        ("x0", "t0", ("h",)),
        ("t0", "ya", ("a",)),
        ("t0", "zg", ("g",)),
        ("yb", "x0", ("b",)),
        ("zd", "x0", ("d",)),
    )
    equations = verify_hom_retraction(
        vertices, labels, arrows, basis, normalize, 19
    )
    verify_affine_tree(
        vertices,
        arrows,
        {"t0": 2, "x0": 2, "ya": 1, "zg": 1, "yb": 1, "zd": 1},
    )
    conditions = cleaving_conditions(
        tuple((source, target, word[0]) for source, target, word in arrows)
    )
    assert conditions == (
        ("left", ("a",), "g"),
        ("left", ("g",), "a"),
        ("right", ("b",), "d"),
        ("right", ("d",), "b"),
    )
    return {
        "target_dimension": sum(map(len, basis.values())),
        "source_hom_dimension": 19,
        "naturality_equations": equations,
        "affine_vertices": len(vertices),
        "branch_factorization_checks": len(conditions),
        "length_four_zero_words": len(LENGTH_FOUR),
    }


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
            generator["a"] * generator["b"]
            - generator["g"] * generator["d"],
            *(path(word) for word in LENGTH_FOUR),
        ]
    )
    dimension = int(quotient.dimension())
    assert dimension == 20
    return dimension


def main() -> None:
    print("QPA", {"field": "GF(5)", "dimension": qpa_dimension()})
    print("source-factor-affine-D5", affine_d5_case())


if __name__ == "__main__":
    main()
