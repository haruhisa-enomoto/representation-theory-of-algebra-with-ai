"""Check full graded comparisons for the three pencil configurations over Q."""

import itertools
from math import comb

import sympy as sp


def sections(d):
    return comb(d + 3, 3) if d >= 0 else 0


def euler(d):
    return (d + 1) * (d + 2) * (d + 3) // 6


def pencil(branches):
    labels = [
        (set(ss), t)
        for r in range(1, branches + 1)
        for ss in itertools.combinations(range(branches), r)
        for t in range(r - 1, 3)
    ]
    old = range(4)
    g = sp.Matrix([[sections(j - i) for j in old] for i in old])
    point = g.inv() * sp.ones(4, 1)
    cols = [
        g.inv() * sp.Matrix([euler(t - i) - euler(t - i - len(ss)) for i in old])
        for ss, t in labels
    ]
    j = sp.Matrix.hstack(*cols, point, 2 * point)
    h = sp.zeros(len(labels) + 2)
    for ii, (ss, t) in enumerate(labels):
        for jj, (tt, u) in enumerate(labels):
            v = u - t - len(tt - ss)
            h[ii, jj] = sections(v) - sections(v - len(ss & tt))
        h[ii, -2:] = sp.Matrix([[1, 3]])
    h[-2:, -2:] = sp.Matrix([[1, 2], [3, 7]])
    fh = sp.eye(4) - g * j * h.inv() * j.T
    u = j.T * g.T * g.inv()
    assert h.det() == 1
    z = sp.Symbol("z")
    assert sp.expand((sp.eye(4) - z * fh).det() - (1 - z) ** 4) == 0
    assert u * fh + h.T * h.inv() * j.T == sp.zeros(len(labels) + 2, 4)
    assert all(x.is_Integer for x in u)
    return len(labels) + 18


if __name__ == "__main__":
    for b in range(1, 4):
        print(b, "planes,", pencil(b), "primitive labels: both comparisons integral")
