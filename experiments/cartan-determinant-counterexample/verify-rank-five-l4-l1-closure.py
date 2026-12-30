#!/usr/bin/env python3
"""Symbolic audit for the cap-free L4+L1 first-column classification.

The proof is by inequalities and valuation-lattice unit equations in the
accompanying note.  This program checks its polynomial identities, finite root
lists, residual families, nonpositive inverse rows, and exceptional second-cone
certificate.  It does not mechanically certify every inequality implication.
No coefficient box is used.
"""

from __future__ import annotations

import sympy as sp


def zero(expr: sp.Expr) -> None:
    assert sp.factor(expr) == 0


def main() -> None:
    a, b, c, u, v, w, r, d = sp.symbols(
        "a b c u v w r d", nonnegative=True
    )
    R = sp.Matrix(
        [
            [1, -u, 1, -b, -a],
            [-r, 1, -u, -v, -w],
            [-b, -v, 1, 1, -b],
            [-a, -w, -b, 1, 1],
            [-c, -d, -a, -b, 1],
        ]
    )
    order = (0, 2, 3, 4, 1)
    Rbar = R.extract(order, order)
    B = Rbar[:4, :4]
    x = sp.Matrix([u, v, w, d])
    y = sp.Matrix([r, u, v, w])
    C = B.adjugate()
    Delta = sp.factor(B.det())
    H = a + b**2 - b - 1
    K = a**2 - a * b + a - b * c - 2 * b - c - 1
    zero(Delta - H * K)
    zero(R.det() - (Delta - (y.T * C * x)[0]))

    alpha, beta, gamma, delta, m = sp.symbols(
        "alpha beta gamma delta m", nonnegative=True
    )
    p = sp.Matrix([alpha, beta, gamma, delta])
    expected_Bp = sp.Matrix(
        [
            alpha + beta - b * gamma - a * delta,
            -b * alpha + beta + gamma - b * delta,
            -a * alpha - b * beta + gamma + delta,
            -c * alpha - a * beta - b * gamma + delta,
        ]
    )
    assert (B * p - expected_Bp).applyfunc(sp.factor) == sp.zeros(4, 1)

    special_C = {
        (0, 1): sp.Matrix(
            [
                [2, -1, 1, -2],
                [2 * c + 2, c + 2, c + 1, 1],
                [1, c + 1, c + 2, -1],
                [2 * c + 1, 1, 2 * c + 2, 2],
            ]
        ),
        (0, 0): sp.Matrix(
            [[1, -1, 1, -1], [c, 1, -1, 1], [-c, c, 1, -1], [c, -c, c, 1]]
        ),
    }
    for (aa, bb), expected in special_C.items():
        assert C.subs({a: aa, b: bb}) == expected
    C_a_c0 = sp.Matrix(
        [
            [1 - a, a**2 - 1, 1 - a**2, a - 1],
            [-a, 1, -1, 1 - a**2],
            [a, a**3 - 2 * a, 1, a**2 - 1],
            [-a**2, a, -a, 1 - a],
        ]
    )
    assert C.subs({b: 0, c: 0}) == C_a_c0

    J = R.adjugate()

    gamma_b1 = (1 + (v + w) * m) / 2
    beta_b1 = 1 + (v + d) * m
    delta_b1 = gamma_b1 + d * m
    energy_b1 = (
        2 * u * v + 2 * u * d + v**2 + 2 * v * w + w**2 + 2 * w * d
    )
    zero(
        2 * (u * beta_b1 + v * gamma_b1 + w * delta_b1)
        - (2 * u + v + w + m * energy_b1)
    )

    Phi = 2 * u**2 + u * v + 3 * u * w + v**2 + v * w + 2 * w**2
    zero(J[0, 4].subs({a: 0, b: 1}) - (Phi - 2))
    phi_roots = []
    for U in range(2):
        for V in range(2):
            for W in range(2):
                value = (
                    2 * U * U
                    + U * V
                    + 3 * U * W
                    + V * V
                    + V * W
                    + 2 * W * W
                )
                if value <= 2:
                    phi_roots.append((U, V, W, value))
    assert phi_roots == [
        (0, 0, 0, 0),
        (0, 0, 1, 2),
        (0, 1, 0, 1),
        (1, 0, 0, 2),
    ]

    T = u**2 + v**2 + w**2 - u * v + u * w - v * w
    zero(J[0, 4].subs({a: 0, b: 0}) - (T - 1))
    zero(
        -J[0, 2].subs({a: 0, b: 0})
        - (1 - u**2 - v * w - d * (w - v))
    )
    zero(
        -J[0, 3].subs({a: 0, b: 0})
        - (u**2 + v**2 - u * v + w * d - 1)
    )
    zero(
        -(y.T * C.subs({a: 0, b: 0}))[2]
        - (u - v - r - c * w)
    )
    t_roots = []
    for U in range(3):
        for V in range(3):
            for W in range(3):
                value = U * U + V * V + W * W - U * V + U * W - V * W
                if value <= 1:
                    t_roots.append((U, V, W, value))
    assert t_roots == [
        (0, 0, 0, 0),
        (0, 0, 1, 1),
        (0, 1, 0, 1),
        (0, 1, 1, 1),
        (1, 0, 0, 1),
        (1, 1, 0, 1),
    ]

    zero(R.det().subs({a: 1, b: 0}) + (c - 1) * (u - v + w) ** 2)

    Delta_a = (a - 1) * (a**2 + a - 1)
    L = v - a * u - (a**2 - 1) * d - w
    energy = r * (u + a * d) + v**2 + w * d
    m_t2 = (a**2 - 1) * r + u - v + a * w
    alpha_t2 = (a**2 - 1) * beta + (u + a * d) * m
    gamma_t2 = v * m - beta
    delta_t2 = a * beta + d * m
    pt2 = sp.Matrix([alpha_t2, beta, gamma_t2, delta_t2])
    residual_t2 = (
        B.subs({b: 0, c: 0}) * pt2 - sp.eye(4)[:, 2] - x * m
    ).applyfunc(sp.factor)
    zero(residual_t2[0])
    zero(residual_t2[1])
    zero(residual_t2[3])
    zero(residual_t2[2] - (m * L - 1 - Delta_a * beta))
    zero((y.T * pt2)[0] - m * energy - beta * m_t2)

    alpha_t3 = (a**2 - 1) * beta + a + (u + a * d) * m
    gamma_t3 = v * m - beta
    delta_t3 = a * beta + 1 + d * m
    pt3 = sp.Matrix([alpha_t3, beta, gamma_t3, delta_t3])
    residual_t3 = (
        B.subs({b: 0, c: 0}) * pt3 - sp.eye(4)[:, 3] - x * m
    ).applyfunc(sp.factor)
    zero(residual_t3[0])
    zero(residual_t3[1])
    zero(residual_t3[3])
    zero(residual_t3[2] - (m * L - (a**2 - 1) - Delta_a * beta))

    alpha_t0 = (a**2 - 1) * beta + 1 + (u + a * d) * m
    gamma_t0 = v * m - beta
    delta_t0 = a * beta + d * m
    pt0 = sp.Matrix([alpha_t0, beta, gamma_t0, delta_t0])
    residual_t0 = (
        B.subs({b: 0, c: 0}) * pt0 - sp.eye(4)[:, 0] - x * m
    ).applyfunc(sp.factor)
    zero(residual_t0[0])
    zero(residual_t0[1])
    zero(residual_t0[3])
    zero(residual_t0[2] - (m * L - a - Delta_a * beta))
    n_t0 = (a**2 - 1) * r + u - v + a * w
    zero((y.T * pt0)[0] - (m * energy + beta * n_t0 + r))

    families = [
        ({a: 0, b: 1, u: 0, v: 0, w: 1, r: 2, d: 0}, 0),
        ({a: 0, b: 1, u: 1, v: 0, w: 0, r: 1, d: 0}, 0),
        ({a: 0, b: 0, u: 1, v: 0, w: 0, r: 2, d: 0}, 0),
        ({a: 0, b: 0, c: 0, u: 2, v: 1, w: 0, r: 0, d: 0}, 2),
        ({a: 1, b: 0, c: 2, u: 0, v: 0, w: 1, d: 0}, 0),
        ({a: 1, b: 0, c: 2, u: 0, v: 1, w: 0, d: 0}, 0),
        ({a: 2, b: 0, c: 1, u: 0, v: 1, w: 0, r: 0, d: 0}, 0),
    ]
    for substitutions, row in families:
        matrix = R.subs(substitutions)
        zero(matrix.det() + 1)
        for entry in matrix.adjugate()[row, :]:
            polynomial = sp.Poly(entry, c, r)
            assert all(coefficient >= 0 for coefficient in polynomial.coeffs())

    exceptional = R.subs({a: 0, b: 0, u: 0, v: 0, w: 1, r: 2, d: 0})
    expected_inverse = sp.Matrix(
        [
            [-1, -1, 1, -1, 0],
            [-c - 2, -c - 1, c + 2, -c - 2, 1],
            [2, 1, -1, 1, 0],
            [-2, -1, 2, -1, 0],
            [-c, -c, c, -c, 1],
        ]
    )
    zero(exceptional.det() + 1)
    assert (
        exceptional * expected_inverse - sp.eye(5)
    ).applyfunc(sp.factor) == sp.zeros(5)
    first = expected_inverse[:, 4]
    assert first == sp.Matrix([0, 1, 0, 0, 1])
    for column, witness_rows in {
        0: (0, 3),
        1: (0, 3),
        2: (2,),
        3: (0, 3),
    }.items():
        assert any(expected_inverse[row, column] < 0 for row in witness_rows)
        assert all(first[row] == 0 for row in witness_rows)

    print("rank-five L4+L1 cap-free symbolic closure: PASS")


if __name__ == "__main__":
    main()
