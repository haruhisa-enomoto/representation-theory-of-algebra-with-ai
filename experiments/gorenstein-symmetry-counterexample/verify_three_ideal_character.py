from itertools import combinations, combinations_with_replacement
from math import prod

import sympy as s


def source_coefficients(x):
    def sym_power(n):
        if n < 0:
            return 0
        return sum(
            prod(x[i] for i in t) for t in combinations_with_replacement(range(4), n)
        )

    v = sum(1 / t for t in x[1:])
    w = sum(1 / (a * b) for a, b in combinations(x[1:], 2))
    w_dual = sum(a * b for a, b in combinations(x[1:], 2))
    det = 1 / prod(x[1:])
    lower = [
        [0] + [sym_power(j - i) for j in [1, 2, 3]] + [v, w + v * w - det - v]
        for i in [1, 2, 3]
    ]
    H = s.Matrix(
        [[1] + [sym_power(i) - 1 for i in [1, 2, 3]] + [1, w - 1]]
        + lower
        + [[0] * 4 + row for row in [[1, v - 1], [w_dual, 1 + w_dual * (v - 1)]]]
    )
    xi = s.Matrix(
        [[sym_power(1)] + [sym_power(i + 1) - 1 for i in [1, 2, 3]] + [1, w - 1]]
    )
    return xi * H.inv()


def test(x):
    a, b, c = x[1:]
    det = 1 / (a * b * c)
    w = sum(1 / (y * z) for y, z in combinations(x[1:], 2))
    xi = s.Matrix([0] + [-1 + det * a**i for i in [1, 2, 3]] + [1, w - 1])
    geometric_pair = -det * (1 + 1 / b + 1 / c)
    coefficients = source_coefficients([1 / t for t in x])
    return (coefficients * xi)[0] - geometric_pair


if __name__ == "__main__":
    x = list(map(s.Integer, (1, 2, 3, 5)))
    equivariant = test(x)
    ordinary = test([s.Integer(1)] * 4)
    assert equivariant == s.Rational(-418438, 3375)
    assert ordinary == 0
    print(equivariant, ordinary)
