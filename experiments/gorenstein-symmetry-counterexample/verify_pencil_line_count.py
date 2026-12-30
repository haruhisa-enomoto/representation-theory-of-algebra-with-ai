"""Check the nine line counts and the graded Euler coefficients at two exact rational weights."""

from itertools import accumulate

import sympy as sp


def cartan(h, m, z):
    b = sp.Matrix([[1, 3, 6], [0, 1, 3], [0, 0, 1]])
    a = sp.Matrix([[1, 2], [0, 1]])
    v = sp.ones(3, 1)
    line_dimension = sp.Matrix([2, 1, 0])
    d = [0, *accumulate(range(1, h + 1))]
    ps = sp.Matrix(h, h, lambda i, j: d[i + 1] - d[max(i - j, 0)])
    hs = sp.diag(*([a] * m + [ps]))
    for k in range(2 * m):
        for j in range(h):
            hs[k, 2 * m + j] = j + 1
    u = sp.Matrix.hstack(
        *([line_dimension, line_dimension + v] * m + [n * v for n in d[1:]])
    )
    return (b + z * b.T).row_join(u).col_join((z * u.T).row_join(hs))


def check():
    for h in range(1, 4):
        for m in range(h, h + 3):
            for z in [sp.Integer(2), sp.Rational(-3, 2)]:
                c = cartan(h, m, z)
                assert c.det(method="domain-ge") == (1 + z) ** 3
                x = cartan(h, m, 1 / z).T * c.inv()
                assert x[:3, :3] == sp.eye(3) / z
                n = sp.Matrix([[1, -2, 1]])
                lp = sp.Matrix([[(m - 1) * z + 2, -(2 * m - 1) * z - 5, m * z + 3]]) / (
                    1 + z
                ) - z * (h - 2) * n / (1 + z)
                for k in range(m):
                    assert x[3 + 2 * k, :3] == lp
                    assert x[4 + 2 * k, :3] == lp + n
                for i in range(1, h + 1):
                    d = i * (i + 1) // 2
                    g = i * (2 * h - i + 1) // 2
                    pp = (d - z * (g - m * i)) * n / (1 + z)
                    assert x[3 + 2 * m + i - 1, :3] == pp
                if m == h + 1:
                    assert all(q.is_Integer for q in x[3:, :])
                    c3 = cartan(h, m, sp.Integer(3))
                    assert (
                        x[3:, :]
                        == (cartan(h, m, sp.Rational(1, 3)).T * c3.inv())[3:, :]
                    )
    print("Verified nine height/line counts at z = 2 and -3/2.")


if __name__ == "__main__":
    check()
