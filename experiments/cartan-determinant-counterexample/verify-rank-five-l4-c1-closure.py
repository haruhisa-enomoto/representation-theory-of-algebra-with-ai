#!/usr/bin/env python3
"""Exact symbolic audit and bounded sanity check for the L4+C1 closure."""

import sympy as sp


a, b, c, s = sp.symbols("a b c s", nonnegative=True)

R = sp.Matrix(
    [
        [1, -c, -b, -a, -s],
        [1, 1, -c, -b, -s],
        [-c, 1, 1, -c, -s],
        [-b, -c, 1, 1, -s],
        [-s, -s, -s, -s, 2],
    ]
)

U = a * (c + 1) - b**2 + b * c - b + 2 * c + 1
V_s = (b - 3 * c - 2) * s**2 - 2 * b - 2 * c**2 + 2 * c + 2

assert sp.factor(R.det() - U * V_s) == 0

J = R.adjugate()
identities = {
    (0, 0): (c + 1) * V_s,
    (3, 0): -(c + 1) * V_s,
    (3, 1): (b + 1) * V_s,
    (4, 1): s * (c + 1) * U,
    (3, 2): -(b + 1) * V_s,
    (4, 2): -s * (b - c) * U,
    (3, 3): (c + 1) * V_s,
    (4, 3): s * (c + 1) * U,
    (0, 4): s * (c + 1) * U,
    (1, 4): -s * (b - c) * U,
}
for (row, column), expected in identities.items():
    assert sp.factor(J[row, column] - expected) == 0


def selected_column_rejected(av: int, bv: int, cv: int, tv: int, column: int) -> bool:
    """Return whether the displayed cofactors obstruct this first column."""

    uv = av * (cv + 1) - bv * bv + bv * cv - bv + 2 * cv + 1
    vv = (bv - 3 * cv - 2) * tv - 2 * bv - 2 * cv * cv + 2 * cv + 2
    assert uv * vv == -1 and tv > 0
    if column == 0:
        selected = ((cv + 1) * vv, -(cv + 1) * vv)
    elif column == 1:
        # The omitted common factor s is strictly positive.
        selected = ((bv + 1) * vv, (cv + 1) * uv)
    elif column == 2:
        selected = (-(bv + 1) * vv, -(bv - cv) * uv)
    elif column == 3:
        selected = ((cv + 1) * vv, (cv + 1) * uv)
    elif column == 4:
        selected = ((cv + 1) * uv, -(bv - cv) * uv)
    else:
        raise ValueError(column)
    return any(value > 0 for value in selected)


cap = 30
unit_tuples = 0
for av in range(cap + 1):
    for bv in range(cap + 1):
        for cv in range(cap + 1):
            uv = av * (cv + 1) - bv * bv + bv * cv - bv + 2 * cv + 1
            for tv in range(cap + 1):
                vv = (
                    (bv - 3 * cv - 2) * tv
                    - 2 * bv
                    - 2 * cv * cv
                    + 2 * cv
                    + 2
                )
                if uv * vv != -1:
                    continue
                unit_tuples += 1
                assert tv > 0
                assert all(
                    selected_column_rejected(av, bv, cv, tv, column)
                    for column in range(5)
                )

print(f"rank-five L4+C1 symbolic verifier: PASS ({unit_tuples} cap-{cap} checks)")
