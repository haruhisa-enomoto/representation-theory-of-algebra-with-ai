#!/usr/bin/env python3
"""Verify determinant and adjugate identities in the rank-five analytic gate."""

from __future__ import annotations

import sympy as s


def check(matrix: s.Matrix, expected: s.Expr) -> None:
    assert s.expand(matrix.det() - expected) == 0


# Closed restricted-tau patterns.
a, b, u, v, w = s.symbols("a b u v w")
r_c5 = s.Matrix(
    [
        [1, -b, -a, -b, 1],
        [1, 1, -b, -a, -b],
        [-b, 1, 1, -b, -a],
        [-a, -b, 1, 1, -b],
        [-b, -a, -b, 1, 1],
    ]
)
check(
    r_c5,
    -(a + 2 * b - 2) * (a**2 - a * b + a - b**2 - 3 * b - 1) ** 2,
)

r_c3_c1_c1 = s.Matrix(
    [
        [1, -a, 1, -u, -v],
        [1, 1, -a, -u, -v],
        [-a, 1, 1, -u, -v],
        [-u, -u, -u, 2, -w],
        [-v, -v, -v, -w, 2],
    ]
)
check(
    r_c3_c1_c1,
    (a + 1) ** 2
    * (
        a * w**2
        - 4 * a
        - 6 * u**2
        - 6 * u * v * w
        - 6 * v**2
        - 2 * w**2
        + 8
    ),
)

x, y = s.symbols("x y")
r_c2_c2_c1 = s.Matrix(
    [
        [1, 1, -y, -x, -u],
        [1, 1, -x, -y, -u],
        [-x, -y, 1, 1, -v],
        [-y, -x, 1, 1, -v],
        [-u, -u, -v, -v, 2],
    ]
)
check(
    r_c2_c2_c1,
    -2
    * (x - y) ** 2
    * ((x + y) ** 2 + 2 * (x + y) * u * v + 2 * u**2 + 2 * v**2 - 4),
)

# Partial patterns excluded at determinant level.
l0, l1, l2, l3 = s.symbols("l0 l1 l2 l3")
r_c4_l1 = s.Matrix(
    [
        [1, -a, -a, 1, -l0],
        [1, 1, -a, -a, -l1],
        [-a, 1, 1, -a, -l2],
        [-a, -a, 1, 1, -l3],
        [-l1, -l2, -l3, -l0, 1],
    ]
)
check(r_c4_l1, -(a - 1) * (a + 1) ** 2 * (l0 - l1 + l2 - l3) ** 2)

d = s.symbols("d")
r_l3_c2 = s.Matrix(
    [
        [1, -a, -d, -y, -x],
        [1, 1, -a, -x, -y],
        [-a, 1, 1, -y, -x],
        [-x, -y, -x, 1, 1],
        [-y, -x, -y, 1, 1],
    ]
)
check(r_l3_c2, -(x - y) ** 2 * (d + a + 2) * (a + (x + y) ** 2 - 3))

# C2+C2+L1 and its normal form after det=-1.
u0, u1, v0, v1 = s.symbols("u0 u1 v0 v1")
r_c2_c2_l1 = s.Matrix(
    [
        [1, 1, -y, -x, -u0],
        [1, 1, -x, -y, -u1],
        [-x, -y, 1, 1, -v0],
        [-y, -x, 1, 1, -v1],
        [-u1, -u0, -v1, -v0, 1],
    ]
)
uu, vv = u0 + u1, v0 + v1
check(
    r_c2_c2_l1,
    -(x - y) ** 2
    * ((x + y) ** 2 + (x + y) * uu * vv + uu**2 + vv**2 - 4),
)
t = s.symbols("t")
r_c2_c2_l1_normal = s.Matrix(
    [
        [1, 1, 0, -1, 0],
        [1, 1, -1, 0, 0],
        [-1, 0, 1, 1, -t],
        [0, -1, 1, 1, -(2 - t)],
        [0, 0, -(2 - t), -t, 1],
    ]
)
assert r_c2_c2_l1_normal.det() == -1
expected_inverse = s.Matrix(
    [
        [
            -(t - 1) * (3 * t - 5),
            3 * (t - 1) ** 2,
            2 * t - 3,
            2 * (t - 1),
            3 * t - 4,
        ],
        [
            3 * (t - 1) ** 2,
            -(t - 1) * (3 * t - 1),
            -2 * (t - 1),
            1 - 2 * t,
            2 - 3 * t,
        ],
        [2 * (t - 1), 1 - 2 * t, -1, -1, -2],
        [2 * t - 3, -2 * (t - 1), -1, -1, -2],
        [3 * t - 4, 2 - 3 * t, -2, -2, -3],
    ]
)
assert s.simplify(r_c2_c2_l1_normal.inv() - expected_inverse) == s.zeros(5)

# C2+C1+C1+L1.
p, q = s.symbols("p q")
r_c2_c1_c1_l1 = s.Matrix(
    [
        [1, 1, -x, -y, -p],
        [1, 1, -x, -y, -q],
        [-x, -x, 2, -w, -u],
        [-y, -y, -w, 2, -v],
        [-q, -p, -u, -v, 1],
    ]
)
check(
    r_c2_c1_c1_l1,
    -(p - q) ** 2 * (2 * x**2 + 2 * x * y * w + 2 * y**2 + w**2 - 4),
)

# L3+C1+C1.
r_l3_c1_c1 = s.Matrix(
    [
        [1, -a, -d, -u, -v],
        [1, 1, -a, -u, -v],
        [-a, 1, 1, -u, -v],
        [-u, -u, -u, 2, -w],
        [-v, -v, -v, -w, 2],
    ]
)
expected_l3_c1_c1 = (a + 1) * (
    2 * d * u**2
    + 2 * d * u * v * w
    + 2 * d * v**2
    + d * w**2
    - 4 * d
    + a**2 * w**2
    - 4 * a**2
    - 6 * a * u**2
    - 6 * a * u * v * w
    - 6 * a * v**2
    - a * w**2
    + 4 * a
    - 4 * u**2
    - 4 * u * v * w
    - 4 * v**2
    - w**2
    + 4
)
check(r_l3_c1_c1, expected_l3_c1_c1)

# Selected adjugate entries used in the L3+C1+C1 column analysis.
adj = r_l3_c1_c1.subs(a, 0).adjugate()
tt = u**2 + u * v * w + v**2
h = 2 * tt + w**2 - 4
ell = 2 * u + v * w
emm = u * w + 2 * v
assert s.expand(adj[0, 0] + h) == 0
assert s.expand(adj[1, 0] - (4 * tt + w**2 - 4)) == 0
assert s.expand(adj[3, 0] - ell) == 0
assert s.expand(adj[4, 0] - emm) == 0
assert s.expand(adj[0, 1] - d * h) == 0
assert s.expand(adj[1, 1] - (4 - w**2 - (2 * d + 4) * tt)) == 0
assert s.expand(adj[2, 1] - (4 * tt + w**2 - 4)) == 0
assert s.expand(adj[2, 2] + h) == 0
assert s.expand(adj[3, 2] - ell) == 0
assert s.expand(adj[4, 2] - emm) == 0
assert s.expand(adj[0, 3] - ell) == 0
assert s.expand(adj[3, 3] - (d * v**2 - 2 * d - 2 * v**2 + 2)) == 0

print("rank-five analytic-gate identities: OK")
