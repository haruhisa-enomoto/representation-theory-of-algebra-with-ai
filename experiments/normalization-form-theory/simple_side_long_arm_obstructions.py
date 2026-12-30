#!/usr/bin/env python3
"""Exact certificates for the two long-arm simple-contour obstructions.

The human reduction produces one of two five-object bound-category skeletons.
For the directed arm, the source is an eight-occurrence commutative-square
category with two length-two tails.  For the returning arm, the source is an
acyclic affine-D5 tree.  This program verifies:

* integral normal forms for both target skeletons, including the one
  supplementary reverse layer invisible in the directed overlapping windows;
* a complete two-sided Hom-bifunctor retraction for both occurrence functors;
* the isotropic representation-variety dimension vector for the first source;
* the affine Cartan null root for the second source.

Products and path words are written left-to-right.
"""

from __future__ import annotations

from pathlib import Path
import sys

import qpa

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.normalization_form.exact_cleaving import (  # noqa: E402
    completed_normalizer,
    target_basis,
    verify_affine_tree,
    verify_hom_retraction,
)


def first_obstruction() -> dict[str, int]:
    """Directed arm of length at least three: the Figure-43 residue."""

    objects = ("t", "y", "x", "z1", "z2")
    target_arrows = {
        "a": ("t", "y"),
        "k": ("y", "t"),
        "b": ("y", "x"),
        "l": ("x", "y"),
        "g": ("t", "z1"),
        "r": ("z1", "z2"),
        "d": ("z2", "x"),
    }
    normalize = completed_normalizer(
        (("a", "b"), ("l", "k"), ("a", "k", "a"),
         ("k", "a", "k"), ("g", "r", "d")),
        ((("b", "l"), ("k", "a")),),
    )
    basis = target_basis(objects, target_arrows, normalize, 25)

    vertices = ("m", "t0", "y0", "x0", "z1l", "z2l", "z1r", "z2r")
    labels = {
        "m": "y", "t0": "t", "y0": "y", "x0": "x",
        "z1l": "z1", "z2l": "z2", "z1r": "z1", "z2r": "z2",
    }
    arrows = (
        ("m", "t0", ("k",)),
        ("t0", "y0", ("a",)),
        ("m", "x0", ("b",)),
        ("x0", "y0", ("l",)),
        ("t0", "z1l", ("g",)),
        ("z1l", "z2l", ("r",)),
        ("z1r", "z2r", ("r",)),
        ("z2r", "x0", ("d",)),
    )
    equation_count = verify_hom_retraction(
        vertices, labels, arrows, basis, normalize, 23
    )

    # The two overlapping four-object windows do not simultaneously contain
    # z1 and z2.  They therefore allow one supplementary reverse ray
    # s:z2->z1.  Their exact corner tables force rs=sr=0, so this new ray is
    # isolated.  Coefficient projection kills its Hom slot; the full
    # naturality table below verifies that the same source retraction survives.
    extended_arrows = {**target_arrows, "s": ("z2", "z1")}
    extended_normalize = completed_normalizer(
        (
            ("a", "b"), ("l", "k"), ("a", "k", "a"),
            ("k", "a", "k"), ("g", "r", "d"),
            ("r", "s"), ("s", "r"),
        ),
        ((("b", "l"), ("k", "a")),),
    )
    extended_basis = target_basis(
        objects, extended_arrows, extended_normalize, 26
    )
    extended_equation_count = verify_hom_retraction(
        vertices, labels, arrows, extended_basis, extended_normalize, 23
    )

    dimension = {
        "m": 2, "t0": 3, "y0": 2, "x0": 3,
        "z1l": 2, "z2l": 1, "z1r": 1, "z2r": 2,
    }
    group_dimension = sum(value * value for value in dimension.values())
    arrow_dimension = sum(
        dimension[source] * dimension[target] for source, target, _ in arrows
    )
    relation_equations = dimension["m"] * dimension["y0"]
    assert group_dimension - arrow_dimension + relation_equations == 0
    assert arrow_dimension - relation_equations == group_dimension
    return {
        "target_dimension": sum(map(len, basis.values())),
        "extended_target_dimension": sum(map(len, extended_basis.values())),
        "source_hom_dimension": 23,
        "naturality_equations": equation_count,
        "extended_naturality_equations": extended_equation_count,
        "group_dimension": group_dimension,
        "representation_variety_lower_bound": arrow_dimension - relation_equations,
        "orbit_dimension_upper_bound": group_dimension - 1,
    }


def second_obstruction() -> dict[str, int]:
    """Returning arm of length at least three: the Figure-45 residue."""

    objects = ("t", "y1", "y2", "x", "z")
    target_arrows = {
        "a": ("t", "y1"),
        "r": ("y1", "y2"),
        "b": ("y2", "x"),
        "g": ("t", "z"),
        "d": ("z", "x"),
        "k": ("y2", "t"),
        "l": ("x", "y1"),
    }
    normalize = completed_normalizer(
        (("g", "d"), ("a", "r", "b"), ("l", "r", "k"),
         ("b", "l", "r", "b"), ("l", "r", "b", "l")),
        ((("k", "a"), ("b", "l")),),
    )
    basis = target_basis(objects, target_arrows, normalize, 28)

    vertices = ("y1l", "y2", "zout", "x", "y1r", "zin")
    labels = {
        "y1l": "y1", "y2": "y2", "zout": "z",
        "x": "x", "y1r": "y1", "zin": "z",
    }
    arrows = (
        ("y1l", "y2", ("r",)),
        ("y2", "zout", ("k", "g")),
        ("y2", "x", ("b",)),
        ("x", "y1r", ("l",)),
        ("zin", "x", ("d",)),
    )
    equation_count = verify_hom_retraction(
        vertices, labels, arrows, basis, normalize, 16
    )
    verify_affine_tree(
        vertices,
        arrows,
        {"y1l": 1, "y2": 2, "zout": 1, "x": 2, "y1r": 1, "zin": 1},
    )
    return {
        "target_dimension": sum(map(len, basis.values())),
        "source_hom_dimension": 16,
        "naturality_equations": equation_count,
        "affine_vertices": len(vertices),
    }


def main() -> None:
    field = qpa.Field.prime(5)

    first_parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            ["t", "y", "x", "z1", "z2"],
            [
                ("t", "y", "a"), ("y", "t", "k"),
                ("y", "x", "b"), ("x", "y", "l"),
                ("t", "z1", "g"), ("z1", "z2", "r"),
                ("z2", "x", "d"),
            ],
        ),
    )
    first_generator = {
        name: first_parent.generator(name)
        for name in ("a", "k", "b", "l", "g", "r", "d")
    }
    first_quotient = first_parent.quotient([
        first_generator["a"] * first_generator["b"],
        first_generator["g"] * first_generator["r"] * first_generator["d"],
        first_generator["l"] * first_generator["k"],
        first_generator["b"] * first_generator["l"]
        - first_generator["k"] * first_generator["a"],
    ])
    assert int(first_quotient.dimension()) == 25

    first_extended_parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            ["t", "y", "x", "z1", "z2"],
            [
                ("t", "y", "a"), ("y", "t", "k"),
                ("y", "x", "b"), ("x", "y", "l"),
                ("t", "z1", "g"), ("z1", "z2", "r"),
                ("z2", "x", "d"), ("z2", "z1", "s"),
            ],
        ),
    )
    first_extended_generator = {
        name: first_extended_parent.generator(name)
        for name in ("a", "k", "b", "l", "g", "r", "d", "s")
    }
    first_extended_quotient = first_extended_parent.quotient([
        first_extended_generator["a"] * first_extended_generator["b"],
        first_extended_generator["g"]
        * first_extended_generator["r"]
        * first_extended_generator["d"],
        first_extended_generator["l"] * first_extended_generator["k"],
        first_extended_generator["b"] * first_extended_generator["l"]
        - first_extended_generator["k"] * first_extended_generator["a"],
        first_extended_generator["r"] * first_extended_generator["s"],
        first_extended_generator["s"] * first_extended_generator["r"],
    ])
    assert int(first_extended_quotient.dimension()) == 26

    second_parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            ["t", "y1", "y2", "x", "z"],
            [
                ("t", "y1", "a"), ("y1", "y2", "r"),
                ("y2", "x", "b"), ("t", "z", "g"),
                ("z", "x", "d"), ("y2", "t", "k"),
                ("x", "y1", "l"),
            ],
        ),
    )
    second_generator = {
        name: second_parent.generator(name)
        for name in ("a", "r", "b", "g", "d", "k", "l")
    }
    second_quotient = second_parent.quotient([
        second_generator["g"] * second_generator["d"],
        second_generator["a"] * second_generator["r"] * second_generator["b"],
        second_generator["b"] * second_generator["l"]
        - second_generator["k"] * second_generator["a"],
        second_generator["l"] * second_generator["r"] * second_generator["k"],
    ])
    assert int(second_quotient.dimension()) == 28

    first = first_obstruction()
    second = second_obstruction()
    print("QPA", {"field": "GF(5)", "dimensions": [25, 26, 28]})
    print("directed-long-arm", first)
    print("returning-long-arm", second)


if __name__ == "__main__":
    main()
