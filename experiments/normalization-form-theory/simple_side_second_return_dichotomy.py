#!/usr/bin/env python3
"""Exact affine-D5 certificate for the second-return dichotomy.

After the first return ``l:x→y`` has been found, the source has central edge
``l``.  Its upper leaves are ``a`` and ``b`` and its lower incoming leaves are
the second occurrences of ``b`` and ``d``.  The coefficient skeleton imposes
``ab=gd`` and kills paths of length four.  Products are left-to-right.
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
    "l": ("x", "y"),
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
    basis = target_basis(OBJECTS, TARGET_ARROWS, normalize, 17)
    vertices = ("tc", "yc", "xo", "xc", "yb", "zb")
    labels = {
        "tc": "t", "yc": "y", "xo": "x",
        "xc": "x", "yb": "y", "zb": "z",
    }
    arrows = (
        ("tc", "yc", ("a",)),
        ("yc", "xo", ("b",)),
        ("xc", "yc", ("l",)),
        ("yb", "xc", ("b",)),
        ("zb", "xc", ("d",)),
    )
    equations = verify_hom_retraction(
        vertices, labels, arrows, basis, normalize, 17
    )
    verify_affine_tree(
        vertices,
        arrows,
        {"tc": 1, "yc": 2, "xo": 1, "xc": 2, "yb": 1, "zb": 1},
    )
    conditions = cleaving_conditions(
        tuple((source, target, word[0]) for source, target, word in arrows)
    )
    assert conditions == (
        ("right", ("a",), "l"),
        ("right", ("b",), "d"),
        ("right", ("b", "l"), "a"),
        ("right", ("d",), "b"),
        ("right", ("d", "l"), "a"),
    )
    return {
        "target_dimension": sum(map(len, basis.values())),
        "source_hom_dimension": 17,
        "naturality_equations": equations,
        "affine_vertices": len(vertices),
        "cleaving_factorization_checks": len(conditions),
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
    assert dimension == 17
    return dimension


def main() -> None:
    print("QPA", {"field": "GF(5)", "dimension": qpa_dimension()})
    print("second-return-affine-D5", affine_d5_case())


if __name__ == "__main__":
    main()
