"""Finite rational check of the three-layer quantum exterior construction."""

from itertools import combinations, product
from functools import lru_cache
from fractions import Fraction
from importlib.metadata import version
import sympy as sp
import qpa

field = qpa.Field.rational()
quiver = qpa.Quiver(["v"], [("v", "v", n) for n in ["u", "y", "z"]])
free = qpa.PathAlgebra(field, quiver)
arrows = [free.generator(n) for n in ["u", "y", "z"]]
G = [[1, 0, 0], [0, -1, 0], [-1, 0, -1]]
ids = range(3)


def exterior(i, j):
    if set(i) & set(j):
        return (0, ())
    sign = (-1) ** sum(a > b and 0 in (a, b) for a in i for b in j)
    return (sign, tuple(sorted(i + j)))


basis2 = list(combinations(ids, 2))
rows = []
for i, j in product(ids, repeat=2):
    coeffs = [0] * 3
    for l in ids:
        s, h = exterior((i,), (l,))
        if s:
            coeffs[basis2.index(h)] += s * G[l][j]
    rows.append(coeffs)
relations = [
    sum(
        (
            (arrows[i] * arrows[j]).scale_left(field.element(int(c)))
            for c, (i, j) in zip(v, product(ids, repeat=2))
            if c
        ),
        free.zero(),
    )
    for v in sp.Matrix(rows).T.nullspace()
]
relations += [a * b * c for a, b, c in product(arrows, repeat=3)]
A = free.quotient(relations)


@lru_cache(None)
def S(m):
    return [(i, j, m - i - j) for i in range(m + 1) for j in range(m + 1 - i)]


def add_letter(i, s):
    return (
        (-1) ** (s[1] if i == 2 else 0),
        tuple(a + (j == i) for j, a in enumerate(s)),
    )


def amon(j, m):
    return list(product(S(m), combinations(ids, j)))


def exterior_action(m, k, g):
    rows = []
    src, tgt = amon(k, m), amon(k + 1, m)
    for s, ss in src:
        final = [0] * len(tgt)
        for i in ids:
            sign, perm = exterior(ss, (i,))
            if sign:
                final[tgt.index((s, perm))] += g[i] * sign
        rows.append(final)
    return sp.Matrix(rows)


def layer(m, k):
    rows = []
    src, tgt = amon(k, m - 1), amon(k + 1, m)
    for s, ss in src:
        row = [0] * len(tgt)
        for i in ids:
            eps, perm = exterior((i,), ss)
            if not eps:
                continue
            sign, exps = add_letter(i, s)
            row[tgt.index((exps, perm))] += eps * sign
        rows.append(row)
    nonzero, piv = sp.Matrix(rows).rref()
    return nonzero[: len(piv), :], list(piv)


def mk(m):
    lv = [layer(m, k) for k in ids]
    ds = [b.rows for b, inds in lv]
    acts = []
    for j, arr in enumerate(["u", "y", "z"]):
        mat = sp.zeros(sum(ds), sum(ds))
        off = 0
        for k in [0, 1]:
            b, inds = lv[k]
            c, cinds = lv[k + 1]
            vec = [int(i == j) if k == 0 else G[i][j] for i in ids]
            im = b * exterior_action(m, k + 1, vec)
            coeff = im[:, cinds]
            assert coeff * c == im
            mat[off : off + ds[k], off + ds[k] : off + ds[k] + ds[k + 1]] = coeff
            off += ds[k]
        acts.append(
            (arr, [[Fraction(int(a.p), int(a.q)) for a in row] for row in mat.tolist()])
        )
    return A.module_from_matrices([sum(ds)], acts)


def main():
    modules = [mk(m) for m in range(1, 7)]
    dimensions = [module.dimension for module in modules]
    second_extension = modules[1].first_syzygy().ext1_dimension(modules[1])
    first_extensions = [module.ext1_dimensions(modules) for module in modules]
    print("qpa-rust", version("qpa-rust"), "algebra dimension", A.dimension())
    print("module dimensions", dimensions)
    print("ordered Ext1 dimensions", first_extensions)
    print("second self-extension of M2", second_extension)
    assert int(A.dimension()) == 7 and dimensions == [7, 17, 31, 49, 71, 97]
    assert all(value == 0 for row in first_extensions for value in row)
    assert second_extension == 15


if __name__ == "__main__":
    main()
