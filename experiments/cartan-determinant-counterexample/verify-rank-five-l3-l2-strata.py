#!/usr/bin/env python3
"""Verify the cap-free L3+L2 first-column stratum identities."""

from __future__ import annotations

import sympy as sp


def matrix(a, b, d, e, h, k, w, x, y, z):
    return sp.Matrix(
        [
            [1, -a, -d, -k * z, -y],
            [1, 1, -a, -k * w, -k * z],
            [-a, 1, 1, -k * x, -k * w],
            [-h * w, -h * x, -e, 1, -b],
            [-h * z, -h * w, -h * x, 1, 1],
        ]
    )


def main() -> None:
    a, b, d, e, h, k, w, x, y, z = sp.symbols("a b d e h k w x y z")
    r = matrix(a, b, d, e, h, k, w, x, y, z)

    # Terminal L2, w=x=0.
    rt = r.subs({w: 0, x: 0})
    adjt = rt.adjugate()
    assert sp.expand(
        adjt[2, 4] - (a + 1) * (k * z * (a + b - 1) + y)
    ) == 0
    assert sp.expand(adjt[1, 4].subs({a: 0, b: 0}) - (k * z - y)) == 0

    t = sp.symbols("T")
    det_00 = sp.factor(
        rt.det().subs({a: 0, b: 0, y: k * z, d: t - e * k * z})
    )
    assert det_00 == (t - 1) * (h * k * z**2 - 1)
    for av, bv in [(0, 1), (1, 0)]:
        determinant = sp.factor(
            rt.det().subs({a: av, b: bv, y: 0, d: t - e * k * z})
        )
        assert determinant == (t - 1) * (h * k * z**2 - 2)

    # The two unit inverse families.
    r0 = matrix(0, 1, d, 2 - d, 1, 1, 0, 0, 0, 1)
    a0 = sp.Matrix(
        [
            [-d, d + 2, -d - 2, -d - 1, 1],
            [1, -1, 2, 1, 0],
            [-1, 1, -1, -1, 0],
            [-1, 2, -2, -1, 1],
            [1 - d, d, -d, -d, 1],
        ]
    )
    assert sp.simplify(r0.det() + 1) == 0
    assert (r0 * a0 - sp.eye(5)).applyfunc(sp.simplify) == sp.zeros(5)

    r1 = matrix(1, 0, d, 2 - d, 1, 1, 0, 0, 0, 1)
    a1 = sp.Matrix(
        [
            [-d, 1, -d - 1, -d - 1, 1],
            [1 - d, 1, 1 - d, -d, 1],
            [-1, 0, -1, -1, 0],
            [d - 2, 0, d - 2, d - 1, 0],
            [2 - 2 * d, 1, 1 - 2 * d, -2 * d, 2],
        ]
    )
    assert sp.simplify(r1.det() + 1) == 0
    assert (r1 * a1 - sp.eye(5)).applyfunc(sp.simplify) == sp.zeros(5)

    # Internal L2, a=w=0.
    ri = r.subs({a: 0, w: 0})
    assert sp.expand(
        ri.adjugate()[4, 3]
        - (d * h * k * x * z + d + h * k * (x**2 + x * z + z**2) - 1)
    ) == 0
    assert sp.factor(ri.det().subs({d: 1, x: 0, z: 0})) == e * y
    assert (
        sp.factor(ri.det().subs({d: 0, h: 1, k: 1, x: 1, z: 0}))
        == (e - 1) * (y - 1)
    )

    rinfty = matrix(0, b, 0, 0, 1, 1, 0, 1, 2, 0)
    ainfty = sp.Matrix(
        [
            [-1, 2, -2, 0, -2],
            [1, -1, 2, 0, 2],
            [-b, b, 1 - b, 1, -b],
            [1 - b, b - 1, 2 - b, 1, 2 - b],
            [-1, 1, -1, 0, -1],
        ]
    )
    assert sp.simplify(rinfty.det() + 1) == 0
    assert (rinfty * ainfty - sp.eye(5)).applyfunc(sp.simplify) == sp.zeros(5)

    # A second positive-dimensional row-obstructed family.
    rrow = matrix(1, b, 0, 0, 1, 1, 0, 0, 1, 1)
    arow = sp.simplify(rrow.inv())
    assert rrow.det() == -1
    assert arow[:, 3] == sp.Matrix([1, 0, 1, 1, 0])
    assert list(arow[1, :]) == [-1, 0, 0, 0, -1]

    # Full cofactor decomposition at the residual gate.
    c43 = sp.expand(r.adjugate()[4, 3])
    c0 = sp.expand(c43.subs(d, 0))
    dcoef = (a + 1) - h * k * (a * w**2 + w * (x + z) - x * z)
    assert sp.expand(c43 - c0 - d * dcoef) == 0

    print("rank-five L3+L2 stratum identities: OK")


if __name__ == "__main__":
    main()
