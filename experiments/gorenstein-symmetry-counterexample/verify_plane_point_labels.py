"""Exact singular-fibre witnesses for every plane label, and full sample matrices."""

import argparse
from itertools import combinations_with_replacement
import json
from pathlib import Path

import sympy as sp


def geometry(t, m, periods, z):
    coordinate = [1, 1 / t, 1 / t, 1 / t]
    G = sp.Matrix(
        [
            [
                sum(
                    sp.prod(mons)
                    for mons in combinations_with_replacement(coordinate, j - i)
                )
                if j >= i
                else 0
                for j in range(4)
            ]
            for i in range(4)
        ]
    )
    v = sp.ones(4, 1)

    def point_column(s):
        # Euler coefficients of the Koszul point at the T-fixed first coordinate.
        return sp.Matrix([-1 / s**3, 3 / s**2, -3 / s, 1])

    n = point_column(t)
    assert G * n == v
    q = sp.Matrix([[1] + [2 * t**2 - 1] * m])
    q_dual = sp.Matrix([1] + [2 / t**2 - 1] * m)
    f = 3 * t - 1
    w = 2 / t**2
    H = sp.eye(m + 1)
    H[0, 1:] = f * sp.ones(1, m)
    H[1:, 0] = w * sp.ones(m, 1)
    H[1:, 1:] += f * w * sp.ones(m)
    M = sp.zeros(4 * periods + m + 1)
    nold = 4 * periods
    for i in range(periods):
        j = (i - 1) % periods
        M[4 * i : 4 * i + 4, 4 * i : 4 * i + 4] = G
        M[4 * i : 4 * i + 4, 4 * j : 4 * j + 4] = (z if i == 0 else 1) * G
    M[:4, nold:] = v * q
    M[nold:, nold - 4 : nold] = z * q_dual * point_column(1 / t).T * G
    M[nold:, nold:] = H
    return M


def verify():
    t = sp.Integer(3)
    m = sp.symbols("m", integer=True, positive=True)
    b = 9 - 72 * m
    alpha = (1 - 1 / t) ** 3 / (1 - t) ** 3
    # For rows use the transpose of the action on columns. Transpose after
    # reciprocal weights negates the character and exchanges the off-diagonal pair.
    Hstar_column = sp.Matrix([[1, 18 * m], [0, 1]])
    Hstar_row = sp.Matrix([[1, 18], [0, 1]])
    left_kernel = sp.Matrix([[1 - 2 * m, 9]])
    r = sp.Matrix([1 + 8 * m, -1])
    d = sp.Matrix([[1, 17]])
    dstar = sp.Matrix([1, -sp.Rational(7, 9)])
    column_witness = (left_kernel * Hstar_row + b * alpha * d).applyfunc(sp.factor)
    # Hstar_row has h_0j=18, h_i0=0, and h_ij=delta_ij.
    row_witness = (Hstar_column * r + b * alpha * dstar).applyfunc(sp.factor)
    assert (
        column_witness - sp.Matrix([[2 * (m + 1) / 3, 4 * (7 * m + 16) / 3]])
    ).applyfunc(sp.expand) == sp.zeros(1, 2)
    assert (
        row_witness - sp.Matrix([-2 * (11 * m - 1) / 3, -4 * (14 * m + 5) / 27])
    ).applyfunc(sp.expand) == sp.zeros(2, 1)
    checks = []
    for count, periods in ((1, 4), (2, 6), (3, 4)):
        root = 1 / b.subs(m, count)
        M = geometry(t, count, periods, root)
        N = geometry(1 / t, count, periods, 1 / root).T
        nold = 4 * periods
        a_inv = M[:nold, :nold].inv()
        ll = sp.Matrix([[1 - 2 * count] + [9] * count])
        rr = sp.Matrix([1 + 8 * count] + [-1] * count)
        left = (-ll * M[nold:, :nold] * a_inv).row_join(ll)
        right = (-a_inv * M[:nold, nold:] * rr).col_join(rr)
        assert left * M == sp.zeros(1, M.rows) and M * right == sp.zeros(M.rows, 1)
        expect_left = list(column_witness.subs(m, count))
        expect_right = list(row_witness.subs(m, count))
        assert list((left * N)[:, nold:]) == [expect_left[0]] + [expect_left[1]] * count
        assert (
            list((N * right)[nold:, :]) == [expect_right[0]] + [expect_right[1]] * count
        )
        checks.append(
            dict(plane_count=count, periods=periods, return_character=str(root))
        )
    return dict(
        field="Q",
        tangent_character="3 on all three tangent lines",
        determinant_root=str(1 / b),
        column_witness=list(map(str, column_witness)),
        row_witness=list(map(str, row_witness)),
        full_matrix_checks=checks,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    data = json.dumps(verify(), indent=2) + "\n"
    if args.output:
        args.output.write_text(data)
    else:
        print(data, end="")
