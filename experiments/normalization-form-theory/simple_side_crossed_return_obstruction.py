#!/usr/bin/env python3
"""Exact certificate for the crossed second-return obstruction.

The source is a commutative diamond with a two-arrow tail entering its upper
vertex and a two-arrow tail leaving its lower vertex.  Its isotropic vector
is checked by a representation-variety dimension count.  The target skeleton
has relations ``ab=gd`` and ``dl=ma`` and zero paths of length four.
Products are written left-to-right.
"""

from __future__ import annotations

from itertools import product
from pathlib import Path
import sys

import qpa


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.normalization_form.exact_cleaving import (  # noqa: E402
    completed_normalizer,
    target_basis,
    verify_hom_retraction,
)


OBJECTS = ("t", "y", "z", "x")
TARGET_ARROWS = {
    "a": ("t", "y"),
    "b": ("y", "x"),
    "g": ("t", "z"),
    "d": ("z", "x"),
    "l": ("x", "y"),
    "m": ("z", "t"),
}


def composable(word: tuple[str, ...]) -> bool:
    return all(
        TARGET_ARROWS[word[index]][1] == TARGET_ARROWS[word[index + 1]][0]
        for index in range(len(word) - 1)
    )


LENGTH_FOUR = tuple(
    word for word in product(TARGET_ARROWS, repeat=4) if composable(word)
)


def crossed_case() -> dict[str, int]:
    normalize = completed_normalizer(
        LENGTH_FOUR,
        (
            (("a", "b"), ("g", "d")),
            (("d", "l"), ("m", "a")),
        ),
    )
    basis = target_basis(OBJECTS, TARGET_ARROWS, normalize, 22)
    vertices = ("t0", "y0", "z0", "x0", "y1", "x1", "t1", "z1")
    labels = {
        "t0": "t", "y0": "y", "z0": "z", "x0": "x",
        "y1": "y", "x1": "x", "t1": "t", "z1": "z",
    }
    arrows = (
        ("t0", "y0", ("a",)),
        ("y0", "x0", ("b",)),
        ("t0", "z0", ("g",)),
        ("z0", "x0", ("d",)),
        ("y1", "x1", ("b",)),
        ("x1", "y0", ("l",)),
        ("z0", "t1", ("m",)),
        ("t1", "z1", ("g",)),
    )
    equations = verify_hom_retraction(
        vertices, labels, arrows, basis, normalize, 23
    )

    dimension = {
        "t0": 2, "y0": 3, "z0": 3, "x0": 2,
        "y1": 1, "x1": 2, "t1": 2, "z1": 1,
    }
    group_dimension = sum(value * value for value in dimension.values())
    arrow_dimension = sum(
        dimension[source] * dimension[target] for source, target, _ in arrows
    )
    relation_equations = dimension["t0"] * dimension["x0"]
    assert group_dimension == 36
    assert arrow_dimension == 40
    assert arrow_dimension - relation_equations == group_dimension
    return {
        "target_dimension": sum(map(len, basis.values())),
        "source_hom_dimension": 23,
        "naturality_equations": equations,
        "source_vertices": len(vertices),
        "group_dimension": group_dimension,
        "representation_variety_lower_bound": arrow_dimension - relation_equations,
        "orbit_dimension_upper_bound": group_dimension - 1,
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
            generator["d"] * generator["l"]
            - generator["m"] * generator["a"],
            *(path(word) for word in LENGTH_FOUR),
        ]
    )
    dimension = int(quotient.dimension())
    assert dimension == 22
    return dimension


def main() -> None:
    print("QPA", {"field": "GF(5)", "dimension": qpa_dimension()})
    print("crossed-return", crossed_case())


if __name__ == "__main__":
    main()
