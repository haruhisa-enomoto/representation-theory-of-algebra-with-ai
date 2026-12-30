from math import prod
from itertools import combinations, combinations_with_replacement
import sympy as s


def test(x, ds):
    def sym(n):
        return (
            sum(
                prod(x[i] for i in t)
                for t in combinations_with_replacement(range(4), n)
            )
            if n >= 0
            else 0
        )

    V = sum(1 / t for t in x[1:])
    W = sum(1 / (a * b) for a, b in combinations(x[1:], 2))
    det = 1 / prod(x[1:])
    WD = sum(a * b for a, b in combinations(x[1:], 2))
    P = 1 - V + W - det
    H = s.Matrix(
        [[sym(j - i) for j in ds] + [V, W + V * W - det - V] for i in ds]
        + [[0] * len(ds) + row for row in [[1, V - 1], [WD, 1 + WD * (V - 1)]]]
    )
    xiO = s.Matrix([[sym(i) - 1 for i in ds] + [1, W - 1]])
    xik = s.Matrix([V - W - 1] * len(ds) + [P, (W - 1) * P])
    return xiO * H.inv(), xik, det


def verify():
    ds = (1, 2, 3, 4)
    x = list(map(s.Integer, (1, 2, 3, 5)))
    c, _, _ = test([1 / i for i in x], ds)
    _, y, det = test(x, ds)
    equivariant_defect = (c * y)[0] + det
    assert equivariant_defect == s.Rational(2534, 75)
    ones = [s.Integer(1)] * 4
    c0, _, _ = test(ones, ds)
    from math import comb

    O = s.Matrix([comb(i + 3, 3) - 1 for i in ds] + [1, 2])
    ordinary_defect = (c0 * O)[0] - 1
    assert c0 == s.Matrix([[3, -3, 1, 0, 4, -2]])
    assert ordinary_defect == 0
    print(equivariant_defect, ordinary_defect)


if __name__ == "__main__":
    verify()
