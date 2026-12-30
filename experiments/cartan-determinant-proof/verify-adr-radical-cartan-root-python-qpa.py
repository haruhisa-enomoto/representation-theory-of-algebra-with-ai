"""Verify the ADR radical-Cartan unit-disk-root certificate.

QPA works with right modules.  In standard function-composition notation,
the computed basic quiver algebra is

    End_{mod-B}(B + B/J^3 + B/J^2 + B/J)^op,

where B = Q<x,y>/(x^2,y^3,yx-xy^2).  In the proof thread's left-module
convention this is the ADR algebra of

    B^op = Q<x,y>/(x^2,y^3,xy-y^2x),

again with the displayed opposite.  Passing to the ordinary endomorphism
ring transposes all radical Cartan matrices and changes no determinant.

If its entries are written as

    R_ij(t) = sum_p dim e_i(J^p/J^(p+1))e_j t^p,

the right-projective-row matrix returned by QPA is numerically already the
thread's left simple-row/projective-column matrix.
"""

from __future__ import annotations

import json
from pathlib import Path

import qpa
import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
CERTIFICATE = (
    ROOT
    / "data"
    / "cartan-determinant-proof"
    / "adr-radical-cartan-unit-disk-root.json"
)


def compute_payload() -> dict[str, object]:
    """Compute the exact algebra, radical layers, and determinant."""

    t = sp.symbols("t")
    field = qpa.Field.rational()
    quiver = qpa.Quiver(
        ["v"],
        [
            ("v", "v", "x"),
            ("v", "v", "y"),
        ],
    )
    path_algebra = qpa.PathAlgebra(field, quiver)
    x = path_algebra.generator("x")
    y = path_algebra.generator("y")
    base = path_algebra.quotient([x * x, y * y * y, y * x - x * y * y])

    assert base.dimension() == "6"
    assert base.loewy_length == 4

    adr = base.adr_algebra()
    assert adr.is_finite_global_dimension_algebra
    algebra = adr.algebra.quotient_algebra
    assert algebra is not None
    assert algebra.dimension() == "48"
    assert algebra.loewy_length == 9
    assert algebra.global_dimension_bounded(4) == "4"

    radical_series = [
        module.radical_series()
        for module in algebra.indecomposable_projectives()
    ]
    projective_rows = [
        [
            sum(
                layer[simple] * t**degree
                for degree, layer in enumerate(layers)
            )
            for simple in range(len(layers[0]))
        ]
        for layers in radical_series
    ]
    graded_cartan = sp.Matrix(projective_rows)
    determinant = sp.expand(graded_cartan.det())
    ordinary_cartan = graded_cartan.subs(t, 1)

    assert determinant == 1 - t**2 + t**3
    assert ordinary_cartan.det() == 1
    assert ordinary_cartan == sp.Matrix(adr.algebra.cartan_matrix())
    assert determinant.subs(t, -1) == -1
    assert determinant.subs(t, 0) == 1
    assert determinant.subs(t, 1) == 1

    return {
        "base_presentation": {
            "quiver": "one vertex with loops x,y",
            "relations": ["x^2", "y^3", "yx-xy^2"],
            "dimension": int(base.dimension()),
            "Loewy_length": base.loewy_length,
        },
        "ADR_algebra": {
            "construction": (
                "End_{mod-B}(B + B/J^3 + B/J^2 + B/J)^op"
            ),
            "finite_global_dimension_flag": (
                adr.is_finite_global_dimension_algebra
            ),
            "dimension": int(algebra.dimension()),
            "Loewy_length": algebra.loewy_length,
            "global_dimension": int(algebra.global_dimension_bounded(4)),
        },
        "projective_radical_series": radical_series,
        "graded_Cartan_projective_rows": [
            [str(entry) for entry in row] for row in graded_cartan.tolist()
        ],
        "ordinary_Cartan_projective_rows": [
            [int(entry) for entry in row] for row in ordinary_cartan.tolist()
        ],
        "ordinary_Cartan_determinant": int(ordinary_cartan.det()),
        "graded_Cartan_determinant": str(determinant),
        "determinant_values": {
            "-1": int(determinant.subs(t, -1)),
            "0": int(determinant.subs(t, 0)),
            "1": int(determinant.subs(t, 1)),
        },
        "exact_consequence": (
            "D(-1)<0<D(0), so D has a real root in (-1,0)"
        ),
    }


def main() -> None:
    certificate = json.loads(CERTIFICATE.read_text(encoding="utf-8"))
    actual = compute_payload()
    expected = certificate["computed"]
    if actual != expected:
        raise AssertionError(
            "computed payload differs from the checked certificate"
        )
    print(
        json.dumps(
            {
                "certificate": str(CERTIFICATE.relative_to(ROOT)),
                "graded_Cartan_determinant": actual[
                    "graded_Cartan_determinant"
                ],
                "global_dimension": actual["ADR_algebra"][
                    "global_dimension"
                ],
                "ordinary_Cartan_determinant": actual[
                    "ordinary_Cartan_determinant"
                ],
                "verified": True,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
