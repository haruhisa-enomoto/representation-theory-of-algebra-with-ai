#!/usr/bin/env python3
"""Exact symbolic certificate for the cap-free C3+L2 rank-five closure."""

from __future__ import annotations

import sympy as s


a, d, h, k, x, y, z = s.symbols(
    "a d h k x y z", integer=True, nonnegative=True
)
H = s.symbols("H", integer=True, positive=True)
Q = x * x + y * y + z * z
P = x * y + x * z + y * z
T = Q - P

R = s.Matrix(
    [
        [1, 1, -k * x, -k * y, -k * z],
        [-d, 1, -k * y, -k * z, -k * x],
        [-h * z, -h * x, 1, -a, 1],
        [-h * x, -h * y, 1, 1, -a],
        [-h * y, -h * z, -a, 1, 1],
    ]
)
U = H * (Q + a * P) + (a - 2) * (a + 1)
V = H * T - (a + 1) * (d + 1)


def reduce_weight(expression: s.Expr) -> s.Expr:
    """Impose hk=H exactly by substituting k=H/h."""
    return s.factor(s.together(expression.subs(k, H / h)))


assert reduce_weight(R.det() - U * V) == 0

adj = R.adjugate()
assert reduce_weight(adj[0, 0] + (a + 1) * U) == 0
assert reduce_weight(adj[0, 1] - (a + 1) * U) == 0
assert reduce_weight(adj[1, 1] + (a + 1) * U) == 0
assert reduce_weight(adj[1, 0] - (a + 1) * (U + (a - 2) * V)) == 0

branches = [
    ("A", 0, 0, 1, (1, 1, 1)),
    ("B", 0, 3, 3, (1, 0, 0)),
    ("C", 1, 0, 1, (1, 1, 0)),
    ("D", 1, 1, 3, (1, 0, 0)),
]

expected = {
    "A": s.Matrix(
        [
            [1, -1, 0, 0, 0],
            [-3, 1, -k, -k, -k],
            [-h, 0, 0, 0, -1],
            [-h, 0, -1, 0, 0],
            [-h, 0, 0, -1, 0],
        ]
    ),
    "B": s.Matrix(
        [
            [1, -1, 0, k, -k],
            [-3, 1, -k, -2 * k, 2 * k],
            [-h, 0, -1, -1, 1],
            [2 * h, -h, 1, 5, -4],
            [-2 * h, h, -1, -5, 5],
        ]
    ),
    "C": s.Matrix(
        [
            [2, -2, -k, k, 0],
            [-4, 2, 0, -3 * k, -k],
            [-3 * h, h, 0, -2, -1],
            [0, -h, -1, 0, 0],
            [-h, 0, 0, -1, 0],
        ]
    ),
    "D": s.Matrix(
        [
            [2, -2, 0, k, -k],
            [-4, 2, -k, -2 * k, k],
            [-h, 0, -1, -1, 0],
            [h, -h, 0, 2, -1],
            [-2 * h, h, -1, -3, 2],
        ]
    ),
}

for name, aa, dd, HH, triple in branches:
    substitutions = {
        a: aa,
        d: dd,
        H: HH,
        x: triple[0],
        y: triple[1],
        z: triple[2],
    }
    concrete_R = R.subs(substitutions)
    concrete_A = expected[name]
    for entry in concrete_R * concrete_A - s.eye(5):
        assert s.factor(s.together(entry.subs(k, HH / h))) == 0

    assert all(
        any(
            entry.is_negative
            or (entry.could_extract_minus_sign() and (-entry).is_positive)
            for entry in concrete_A[:, column]
        )
        for column in range(5)
    )

print("rank-five C3+L2 cap-free symbolic certificate: PASS")
