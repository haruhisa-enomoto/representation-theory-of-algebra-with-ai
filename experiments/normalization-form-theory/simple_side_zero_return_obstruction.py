#!/usr/bin/env python3
"""Exact affine-D4 certificate forcing the second-return composite to zero.

If ``lk`` is nonzero, one occurrence of ``y`` has incoming arrows ``a,l``
and outgoing arrows ``b,k``.  All four cross-composites survive, giving an
affine-D4 star.  The target skeleton has ``ab=gd`` and ``bl=ka`` and kills
all paths of length three.  Products are written left-to-right.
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
    "k": ("y", "t"),
}


def composable(word: tuple[str, ...]) -> bool:
    return all(
        TARGET_ARROWS[word[index]][1] == TARGET_ARROWS[word[index + 1]][0]
        for index in range(len(word) - 1)
    )


LENGTH_THREE = tuple(
    word for word in product(TARGET_ARROWS, repeat=3) if composable(word)
)


def affine_d4_case() -> dict[str, int]:
    normalize = completed_normalizer(
        LENGTH_THREE,
        (
            (("a", "b"), ("g", "d")),
            (("b", "l"), ("k", "a")),
        ),
    )
    basis = target_basis(OBJECTS, TARGET_ARROWS, normalize, 17)
    vertices = ("yc", "ta", "xb", "tk", "xl")
    labels = {"yc": "y", "ta": "t", "xb": "x", "tk": "t", "xl": "x"}
    arrows = (
        ("ta", "yc", ("a",)),
        ("yc", "xb", ("b",)),
        ("yc", "tk", ("k",)),
        ("xl", "yc", ("l",)),
    )
    equations = verify_hom_retraction(
        vertices, labels, arrows, basis, normalize, 13
    )
    verify_affine_tree(
        vertices,
        arrows,
        {"yc": 2, "ta": 1, "xb": 1, "tk": 1, "xl": 1},
    )
    conditions = cleaving_conditions(
        tuple((source, target, word[0]) for source, target, word in arrows)
    )
    assert conditions == (
        ("left", ("b",), "k"),
        ("left", ("k",), "b"),
        ("right", ("a",), "l"),
        ("right", ("l",), "a"),
    )
    return {
        "target_dimension": sum(map(len, basis.values())),
        "source_hom_dimension": 13,
        "naturality_equations": equations,
        "affine_vertices": len(vertices),
        "cleaving_factorization_checks": len(conditions),
        "length_three_zero_words": len(LENGTH_THREE),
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
            generator["b"] * generator["l"]
            - generator["k"] * generator["a"],
            *(path(word) for word in LENGTH_THREE),
        ]
    )
    dimension = int(quotient.dimension())
    assert dimension == 17
    return dimension


def main() -> None:
    print("QPA", {"field": "GF(5)", "dimension": qpa_dimension()})
    print("zero-return-affine-D4", affine_d4_case())


if __name__ == "__main__":
    main()
