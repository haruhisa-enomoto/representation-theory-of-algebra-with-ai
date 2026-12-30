"""Exact symbolic audit for j3-complete.md."""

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
    adj = r.adjugate()

    # Formula (5).
    c4_w0 = (
        a**3
        - 2 * a
        - 1
        + d * (a + 1 + H * x * z)
        + H
        * ((a + 1) * (x**2 + z**2) + (a**2 + a + 1) * x * z)
    )
    zero(adj[4, 3].subs(w, 0) - c4_w0)

    # Four cases in (7).
    cases = [
        ("i", mesh(1, b, 1, e, h, k, 0, 0, y, 0), 2 * e * y),
        ("ii", mesh(1, b, 0, e, h, k, 0, 0, y, 0), 2 * (b + e * y + 1)),
        (
            "iii",
            mesh(1, b, 0, e, 1, 1, 0, 1, y, 0),
            (2 * e - 1) * (y - 1),
        ),
        (
            "iv",
            mesh(1, b, 0, e, 1, 1, 0, 0, y, 1),
            (e - 1) * (2 * y - 1),
        ),
    ]
    for _, rc, determinant in cases:
        zero(rc.det() - determinant)

    r3 = cases[2][1]
    zero(r3.adjugate()[3, 3] + 2 * (y - 1))
    assert list(r3.adjugate().subs({e: 0, y: 2})[4, :]) == [1, 0, 1, 0, 1]

    r4 = cases[3][1]
    zero(r4.adjugate()[3, 3] - (1 - 2 * y))
    assert list(r4.adjugate().subs({e: 0, y: 1})[4, :]) == [2, 1, 1, 0, 2]

    # Formula (13).
    zero(adj[1, 3].subs({a: 0, x: 0, z: 0}) - (k * w * (d + 1) + y))

    # Formula (15).
    c2_z0 = (
        k * (H * w**3 + w * (a**2 - a - 2) + (a + 1) * x)
        + y * (H * w * (a * w + x) - (a + 1))
    )
    zero(adj[2, 3].subs(z, 0) - c2_z0)

    # Singular equality case (20).
    rsing = mesh(0, b, d, e, 1, 1, 1, 1, y, 0)
    kernel = sp.Matrix([0, 1, 0, 1, 0])
    assert rsing * kernel == sp.zeros(5, 1)
    assert rsing.det() == 0

    print("all j=3 residual identities verified")


if __name__ == "__main__":
    main()
