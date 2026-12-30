#!/usr/bin/env python3
"""Exact affine certificates for the simple-diamond bitransit lemma.

Products and path words are written left-to-right.  The three occurrence
categories are the only residues in the transport trichotomy:

* affine D5 when neither terminal arm transports back and there is no cross
  transport;
* affine D4 when one arm has both its self and cross transports;
* affine E7 when one arm has only its self transport.

For each source the script checks its affine null root, enumerates the full
source/sink factorization table, and constructs an integral two-sided
retraction of the Hom-bifunctor map into a finite coefficient skeleton.  QPA
over GF(5) independently cross-checks the three skeleton dimensions.
"""

from __future__ import annotations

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


def affine_d5_case() -> dict[str, int]:
    """Figure 30: the doubled terminal fork."""

    objects = ("y", "z", "x")
    target_arrows = {
        "b": ("y", "x"),
        "d": ("z", "x"),
        "p": ("x", "x"),
    }
    normalize = completed_normalizer((("p", "p"),))
    basis = target_basis(objects, target_arrows, normalize, 8)
    vertices = ("yt", "zt", "xt", "yb", "zb", "xb")
    labels = {
        "yt": "y", "zt": "z", "xt": "x",
        "yb": "y", "zb": "z", "xb": "x",
    }
    arrows = (
        ("yt", "xt", ("b",)),
        ("zt", "xt", ("d",)),
        ("xt", "xb", ("p",)),
        ("yb", "xb", ("b",)),
        ("zb", "xb", ("d",)),
    )
    equations = verify_hom_retraction(
        vertices, labels, arrows, basis, normalize, 13
    )
    verify_affine_tree(
        vertices,
        arrows,
        {"yt": 1, "zt": 1, "xt": 2, "yb": 1, "zb": 1, "xb": 2},
    )
    conditions = cleaving_conditions(
        tuple((source, target, word[0]) for source, target, word in arrows)
    )
    assert conditions == (
        ("right", ("b",), "d"),
        ("right", ("b",), "p"),
        ("right", ("b", "p"), "b"),
        ("right", ("b", "p"), "d"),
        ("right", ("d",), "b"),
        ("right", ("d",), "p"),
        ("right", ("d", "p"), "b"),
        ("right", ("d", "p"), "d"),
    )
    return {
        "target_dimension": sum(map(len, basis.values())),
        "source_hom_dimension": 13,
        "naturality_equations": equations,
        "affine_vertices": len(vertices),
        "cleaving_factorization_checks": len(conditions),
    }


def affine_d4_case() -> dict[str, int]:
    """Figure 31: simultaneous self and cross transport."""

    objects = ("t", "y", "z", "x")
    target_arrows = {
        "a": ("t", "y"),
        "b": ("y", "x"),
        "g": ("t", "z"),
        "d": ("z", "x"),
        "p": ("x", "x"),
        "q": ("y", "y"),
        "e": ("z", "y"),
    }
    normalize = completed_normalizer(
        (("p", "p"), ("q", "q"), ("g", "d", "p"), ("e", "q")),
        (
            (("a", "b"), ("g", "d")),
            (("q", "b"), ("b", "p")),
            (("e", "b"), ("d", "p")),
        ),
    )
    basis = target_basis(objects, target_arrows, normalize, 16)
    vertices = ("tl", "zl", "yt", "yc", "xl")
    labels = {"tl": "t", "zl": "z", "yt": "y", "yc": "y", "xl": "x"}
    arrows = (
        ("tl", "yc", ("a",)),
        ("zl", "yc", ("e",)),
        ("yt", "yc", ("q",)),
        ("yc", "xl", ("b",)),
    )
    equations = verify_hom_retraction(
        vertices, labels, arrows, basis, normalize, 12
    )
    verify_affine_tree(
        vertices,
        arrows,
        {"tl": 1, "zl": 1, "yt": 1, "yc": 2, "xl": 1},
    )
    conditions = cleaving_conditions(
        tuple((source, target, word[0]) for source, target, word in arrows)
    )
    assert conditions == (
        ("right", ("a",), "e"),
        ("right", ("a",), "q"),
        ("right", ("e",), "a"),
        ("right", ("e",), "q"),
        ("right", ("q",), "a"),
        ("right", ("q",), "e"),
    )
    return {
        "target_dimension": sum(map(len, basis.values())),
        "source_hom_dimension": 12,
        "naturality_equations": equations,
        "affine_vertices": len(vertices),
        "cleaving_factorization_checks": len(conditions),
    }


def affine_e7_case() -> dict[str, int]:
    """Figure 32: self transport without the corresponding cross transport."""

    objects = ("t", "y", "z", "x")
    target_arrows = {
        "a": ("t", "y"),
        "b": ("y", "x"),
        "g": ("t", "z"),
        "d": ("z", "x"),
        "q": ("y", "y"),
        "p": ("x", "x"),
    }
    normalize = completed_normalizer(
        (("q", "q"), ("p", "p"), ("g", "d", "p")),
        ((("a", "b"), ("g", "d")), (("q", "b"), ("b", "p"))),
    )
    basis = target_basis(objects, target_arrows, normalize, 14)
    vertices = ("t1", "y1", "x1", "y2", "t2", "zl", "zr", "x2")
    labels = {
        "t1": "t", "y1": "y", "x1": "x", "y2": "y",
        "t2": "t", "zl": "z", "zr": "z", "x2": "x",
    }
    arrows = (
        ("t1", "y1", ("a",)),
        ("y1", "x1", ("b",)),
        ("y1", "y2", ("q",)),
        ("t2", "y2", ("a",)),
        ("t2", "zl", ("g",)),
        ("zr", "x2", ("d",)),
        ("x2", "x1", ("p",)),
    )
    equations = verify_hom_retraction(
        vertices, labels, arrows, basis, normalize, 18
    )
    verify_affine_tree(
        vertices,
        arrows,
        {
            "t1": 2, "y1": 4, "x1": 3, "y2": 3,
            "t2": 2, "zl": 1, "zr": 1, "x2": 2,
        },
    )
    conditions = cleaving_conditions(
        tuple((source, target, word[0]) for source, target, word in arrows)
    )
    assert conditions == (
        ("left", ("a",), "g"),
        ("left", ("b",), "q"),
        ("left", ("g",), "a"),
        ("left", ("q",), "b"),
        ("right", ("a",), "q"),
        ("right", ("a", "b"), "p"),
        ("right", ("a", "q"), "a"),
        ("right", ("d", "p"), "b"),
    )
    return {
        "target_dimension": sum(map(len, basis.values())),
        "source_hom_dimension": 18,
        "naturality_equations": equations,
        "affine_vertices": len(vertices),
        "cleaving_factorization_checks": len(conditions),
    }


def qpa_dimensions() -> list[int]:
    field = qpa.Field.prime(5)
    dimensions: list[int] = []

    first = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            ["y", "z", "x"],
            [("y", "x", "b"), ("z", "x", "d"), ("x", "x", "p")],
        ),
    )
    p = first.generator("p")
    dimensions.append(int(first.quotient([p * p]).dimension()))

    second = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            ["t", "y", "z", "x"],
            [
                ("t", "y", "a"), ("y", "x", "b"),
                ("t", "z", "g"), ("z", "x", "d"),
                ("x", "x", "p"), ("y", "y", "q"),
                ("z", "y", "e"),
            ],
        ),
    )
    s = {name: second.generator(name) for name in ("a", "b", "g", "d", "p", "q", "e")}
    dimensions.append(
        int(
            second.quotient(
                [
                    s["p"] * s["p"],
                    s["q"] * s["q"],
                    s["g"] * s["d"] * s["p"],
                    s["e"] * s["q"],
                    s["a"] * s["b"] - s["g"] * s["d"],
                    s["q"] * s["b"] - s["b"] * s["p"],
                    s["e"] * s["b"] - s["d"] * s["p"],
                ]
            ).dimension()
        )
    )

    third = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            ["t", "y", "z", "x"],
            [
                ("t", "y", "a"), ("y", "x", "b"),
                ("t", "z", "g"), ("z", "x", "d"),
                ("y", "y", "q"), ("x", "x", "p"),
            ],
        ),
    )
    u = {name: third.generator(name) for name in ("a", "b", "g", "d", "q", "p")}
    dimensions.append(
        int(
            third.quotient(
                [
                    u["q"] * u["q"],
                    u["p"] * u["p"],
                    u["g"] * u["d"] * u["p"],
                    u["a"] * u["b"] - u["g"] * u["d"],
                    u["q"] * u["b"] - u["b"] * u["p"],
                ]
            ).dimension()
        )
    )
    assert dimensions == [8, 16, 14]
    return dimensions


def main() -> None:
    print("QPA", {"field": "GF(5)", "dimensions": qpa_dimensions()})
    print("affine-D5", affine_d5_case())
    print("affine-D4", affine_d4_case())
    print("affine-E7", affine_e7_case())


if __name__ == "__main__":
    main()
