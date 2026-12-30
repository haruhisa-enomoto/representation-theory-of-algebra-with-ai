"""Integral four-axis module models and exact rank tests for their QPA maps."""

from collections import defaultdict
from functools import reduce
from math import gcd, lcm
from lib.four_axis_cubic_qpa import modules, quotient, swap


def regular():
    arrows = []
    for i in range(4):
        arrows.append(
            {
                (0, 1 + i): 1,
                (1 + i, 5 + i): 1,
                (5 + i, 9 + i): 1,
                (1 + (i - 1) % 4, 9 + (i + 1) % 4): 1,
                (1 + (i + 1) % 4, 9 + (i + 2) % 4): 1,
            }
        )
    return [0] * 13, arrows


def generator_models():
    """Return independent integral models in the source-row Hom order (W = W2)."""
    names = "T2 T3 T4 L gL A gA B gB C gC D gD K Y gY W gW".split()
    specs = modules()
    specs.insert(2, regular())
    w = quotient([0, 1, None, None], [])
    specs.extend([w, swap(w)])
    assert len(specs) == len(names)
    return names, specs


def equations(source, target):
    da, a = source
    db, b = target
    n, m = len(da), len(db)
    eq = defaultdict(lambda: defaultdict(int))
    for h in range(4):
        for (i, k), v in a[h].items():
            for j in range(m):
                eq[h, i, j][k * m + j] += v
        for (k, j), v in b[h].items():
            for i in range(n):
                eq[h, i, j][i * m + k] -= v
    return n * m, [
        {k: v for k, v in r.items() if v} for r in eq.values() if any(r.values())
    ]


def realize(algebra, model):
    deg, arrows = model
    n = len(deg)
    return algebra.module_from_integer_matrices(
        [n],
        [
            (f"x{h + 1}", [[arr.get((i, j), 0) for j in range(n)] for i in range(n)])
            for h, arr in enumerate(arrows)
        ],
    )


def integral_rank(rows):
    """Prove that every nonzero invariant factor is 1 and return the rank."""
    pending = sorted((dict(r) for r in rows if r), key=len)
    pivots = {}
    while pending:
        old_rank = len(pivots)
        again = []
        for row in pending:
            while row:
                old = min(
                    (pivots[k] for k in row if k in pivots),
                    default=None,
                    key=lambda v: v[0],
                )
                if old is None:
                    break
                _, pivot, r = old
                a = row[pivot]
                for k, x in r.items():
                    new = row.get(k, 0) - a * x
                    if new:
                        row[k] = new
                    else:
                        row.pop(k, None)
            if not row:
                continue
            pivot = next((k for k, v in row.items() if abs(v) == 1), None)
            if pivot is None:
                again.append(row)
                continue
            if row[pivot] == -1:
                row = {k: -v for k, v in row.items()}
            pivots[pivot] = (len(pivots), pivot, row)
        if old_rank == len(pivots) and again:
            from sympy import ZZ, Matrix
            from sympy.matrices.normalforms import smith_normal_form

            columns = sorted({j for r in again for j in r})
            smith = smith_normal_form(
                Matrix([[r.get(j, 0) for j in columns] for r in again]), domain=ZZ
            )
            elementary = [abs(v) for v in smith.diagonal() if v]
            assert all(v == 1 for v in elementary), (
                "nonunit Smith factors",
                elementary,
            )
            return len(pivots) + len(elementary)
        pending = again
    return len(pivots)


def primitive(v):
    factor = reduce(gcd, v, 0)
    if factor > 1:
        return tuple(x // factor for x in v)
    return tuple(v)


def integer_matrix(mapping):
    a = mapping.underlying_linear_matrix()
    factor = lcm(*(int(v.denominator) for row in a for v in row))
    return [
        [int(v.numerator) * (factor // int(v.denominator)) for v in row] for row in a
    ]


class Span:
    def __init__(self):
        self.pivots = {}

    def add(self, v):
        v = primitive(v)
        while any(v):
            k = next(i for i, t in enumerate(v) if t)
            w = self.pivots.get(k)
            if w is None:
                self.pivots[k] = v
                return True
            a, b = v[k], w[k]
            v = primitive([b * c - a * d for c, d in zip(v, w)])
        return False


def flattened_product(rows, b):
    return [sum(v * b[k][j] for k, v in r) for r in rows for j in range(len(b[0]))]
