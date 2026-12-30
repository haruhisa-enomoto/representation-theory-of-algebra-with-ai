#!/usr/bin/env python3
"""Exact affine certificates for the simple-side endpoint-power obstruction.

Products and path words are written left-to-right.  The two target skeletons
are the only residues needed in the proof:

* a three-object corner in which the radical parameter at ``x`` does not
  factor through ``t``; an affine-D4 occurrence works for both possible
  contour residues ``ab=vp`` and ``ab=0``;
* a three-object corner in which the parameter is the two-cycle ``cv``; an
  acyclic affine-D5 occurrence survives after killing ``ab`` and ``vcv``.

For each occurrence functor the script constructs an integral two-sided
retraction of its map on Hom bifunctors.  It also checks the affine null root
and the finite target normal forms.  QPA over GF(5) is used only as an
independent presentation-dimension cross-check.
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


def loop_parameter_case(commutative: bool) -> dict[str, int | bool]:
    objects = ("t", "y", "x")
    target_arrows = {
        "a": ("t", "y"),
        "b": ("y", "x"),
        "v": ("t", "x"),
        "p": ("x", "x"),
    }
    if commutative:
        normalize = completed_normalizer(
            (("p", "p", "p"), ("v", "p", "p"), ("b", "p", "p")),
            ((("a", "b"), ("v", "p")),),
        )
    else:
        normalize = completed_normalizer(
            (
                ("a", "b"),
                ("p", "p", "p"),
                ("v", "p", "p"),
                ("b", "p", "p"),
            )
        )
    basis = target_basis(objects, target_arrows, normalize, 10)
    vertices = ("t0", "y0", "xtop", "xmid", "xbot")
    labels = {"t0": "t", "y0": "y", "xtop": "x", "xmid": "x", "xbot": "x"}
    arrows = (
        ("t0", "xmid", ("v",)),
        ("y0", "xmid", ("b",)),
        ("xtop", "xmid", ("p",)),
        ("xmid", "xbot", ("p",)),
    )
    equations = verify_hom_retraction(vertices, labels, arrows, basis, normalize, 12)
    verify_affine_tree(
        vertices,
        arrows,
        {"t0": 1, "y0": 1, "xtop": 1, "xmid": 2, "xbot": 1},
    )
    conditions = cleaving_conditions(
        (("t0", "xmid", "g"), ("y0", "xmid", "beta"),
         ("xtop", "xmid", "rho"), ("xmid", "xbot", "rho"))
    )
    assert conditions == (
        ("right", ("beta",), "g"),
        ("right", ("beta",), "rho"),
        ("right", ("g",), "beta"),
        ("right", ("g",), "rho"),
        ("right", ("rho",), "beta"),
        ("right", ("rho",), "g"),
    )
    return {
        "commutative_residue": commutative,
        "target_dimension": sum(map(len, basis.values())),
        "source_hom_dimension": 12,
        "naturality_equations": equations,
        "affine_vertices": len(vertices),
        "cleaving_factorization_checks": len(conditions),
    }


def two_cycle_parameter_case() -> dict[str, int]:
    objects = ("t", "y", "x")
    target_arrows = {
        "a": ("t", "y"),
        "b": ("y", "x"),
        "v": ("t", "x"),
        "c": ("x", "t"),
    }
    normalize = completed_normalizer((("a", "b"), ("v", "c", "v")))
    basis = target_basis(objects, target_arrows, normalize, 18)
    vertices = ("xleft", "tmid", "yleft", "yright", "xmid", "tright")
    labels = {
        "xleft": "x",
        "tmid": "t",
        "yleft": "y",
        "yright": "y",
        "xmid": "x",
        "tright": "t",
    }
    arrows = (
        ("xleft", "tmid", ("c",)),
        ("tmid", "yleft", ("a",)),
        ("yright", "xmid", ("b",)),
        ("tmid", "xmid", ("v",)),
        ("xmid", "tright", ("c",)),
    )
    equations = verify_hom_retraction(vertices, labels, arrows, basis, normalize, 16)
    verify_affine_tree(
        vertices,
        arrows,
        {"xleft": 1, "tmid": 2, "yleft": 1,
         "yright": 1, "xmid": 2, "tright": 1},
    )
    conditions = cleaving_conditions(
        (("xleft", "tmid", "c"), ("tmid", "yleft", "a"),
         ("yright", "xmid", "beta"), ("tmid", "xmid", "g"),
         ("xmid", "tright", "c"))
    )
    assert conditions == (
        ("left", ("a",), "g"),
        ("left", ("g", "c"), "a"),
        ("right", ("beta",), "g"),
        ("right", ("c", "g"), "beta"),
    )
    return {
        "target_dimension": sum(map(len, basis.values())),
        "source_hom_dimension": 16,
        "naturality_equations": equations,
        "affine_vertices": len(vertices),
        "cleaving_factorization_checks": len(conditions),
    }


def qpa_dimensions() -> list[int]:
    field = qpa.Field.prime(5)
    dimensions: list[int] = []
    for commutative in (True, False):
        parent = qpa.PathAlgebra(
            field,
            qpa.Quiver(
                ["t", "y", "x"],
                [("t", "y", "a"), ("y", "x", "b"),
                 ("t", "x", "v"), ("x", "x", "p")],
            ),
        )
        g = {name: parent.generator(name) for name in ("a", "b", "v", "p")}
        first_relation = g["a"] * g["b"] - g["v"] * g["p"]
        if not commutative:
            first_relation = g["a"] * g["b"]
        quotient = parent.quotient(
            [first_relation, g["p"] * g["p"] * g["p"],
             g["v"] * g["p"] * g["p"],
             g["b"] * g["p"] * g["p"]]
        )
        dimensions.append(int(quotient.dimension()))

    parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            ["t", "y", "x"],
            [("t", "y", "a"), ("y", "x", "b"),
             ("t", "x", "v"), ("x", "t", "c")],
        ),
    )
    g = {name: parent.generator(name) for name in ("a", "b", "v", "c")}
    quotient = parent.quotient(
        [g["a"] * g["b"], g["v"] * g["c"] * g["v"]]
    )
    dimensions.append(int(quotient.dimension()))
    assert dimensions == [10, 10, 18]
    return dimensions


def main() -> None:
    print("QPA", {"field": "GF(5)", "dimensions": qpa_dimensions()})
    print("loop-r=1", loop_parameter_case(True))
    print("loop-r>=2", loop_parameter_case(False))
    print("two-cycle", two_cycle_parameter_case())


if __name__ == "__main__":
    main()
