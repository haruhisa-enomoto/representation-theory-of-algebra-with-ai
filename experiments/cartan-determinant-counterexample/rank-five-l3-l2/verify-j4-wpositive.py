"""Exact symbolic audit for j4-wpositive-complete.md."""

from __future__ import annotations

import sympy as sp


def mesh(a, b, d, e, h, k, w, x, y, z):
    return sp.Matrix(
        [
            [1, -a, -d, -k * z, -y],
            [1, 1, -a, -k * w, -k * z],
            [-a, 1, 1, -k * x, -k * w],
            [-h * w, -h * x, -e, 1, -b],
            [-h * z, -h * w, -h * x, 1, 1],
        ]
    )


def zero(expr):
    assert sp.expand(expr) == 0


def main() -> None:
    a, b, d, e, h, k, w, x, y, z = sp.symbols(
        "a b d e h k w x y z"
    )
    H = h * k
    r = mesh(a, b, d, e, h, k, w, x, y, z)

    # Formula (17), derived directly from rows one and three.
    v0, v1, v2, v4 = sp.symbols("v0 v1 v2 v4")
    v3 = h * w * v0 + h * x * v1 + e * v2 + b * v4
    row_one_residual = sp.expand(
        v0 + v1 - (k * w * v3 + k * z * v4)
    )
    formula17 = (
        (1 - H * w**2) * v0
        + (1 - H * w * x) * v1
        - k * w * e * v2
        - k * (w * b + z) * v4
    )
    zero(row_one_residual - formula17)

    # Forced determinant +1 matrix in (15)--(16).
    r_positive = mesh(1, 0, 0, 0, 1, 1, 1, 0, 0, 0)
    assert r_positive.det() == 1

    # Singular equality family (22).
    r_singular = mesh(0, 0, d, e, 1, 1, 1, 1, y, 0)
    kernel = sp.Matrix([0, 1, 0, 1, 0])
    assert r_singular * kernel == sp.zeros(5, 1)

    # Diagonal cofactor (27).
    diagonal = r.adjugate()[4, 4].subs({a: 0, x: 0, z: 0})
    zero(diagonal - (d * (H * w**2 - 1) + e * k * w + 1))

    print("all j=4,w>0 residual identities verified")


if __name__ == "__main__":
    main()
