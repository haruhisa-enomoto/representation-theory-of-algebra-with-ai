"""Exact symbolic audit for j4-w0-complete.md."""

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
    a, b, d, e, h, k, x, y, z = sp.symbols("a b d e h k x y z")
    H = h * k
    r = mesh(a, b, d, e, h, k, 0, x, y, z)
    adj = r.adjugate()

    # Formula (16).
    b2 = (
        k * z * (a**2 - 1 + H * x * (a * z + x))
        + b * k * (a + 1) * (x + z)
        + y * (a + 1 - H * x**2)
    )
    zero(adj[2, 4] - b2)

    # z=0,a=0 determinant +1 family.
    r_a0 = mesh(0, b, 0, 0, 1, 1, 0, 1, 0, 0)
    assert sp.factor(r_a0.det()) == 1

    # z=0,a=1 determinant +1 family.
    r_a1 = mesh(1, b, 0, 0, 1, 1, 0, 1, 0, 0)
    assert sp.factor(r_a1.det()) == 1

    # z>0,a=0 forced family, formulas (18)--(19).
    r_forced = mesh(0, 0, d, e, 1, 1, 0, 1, y, z)
    zero(r_forced.det() - (e - 1) * (z + 1) * (y + z**2 - z - 1))
    zero(r_forced.adjugate()[4, 4] + (e - 1) * (z + 1))

    print("all j=4,w=0 residual identities verified")


if __name__ == "__main__":
    main()
