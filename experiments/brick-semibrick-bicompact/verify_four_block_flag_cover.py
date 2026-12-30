"""Check an integral four-block flag cover directly from its coefficient matrices."""

import argparse
import itertools
import json
import math
from collections import Counter
from fractions import Fraction
from pathlib import Path
import numpy as np


def determinant(rows):
    return sum(
        (-1) ** sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4))
        * math.prod(row[p[i]] for i, row in enumerate(rows))
        for p in itertools.permutations(range(4))
    )


def signed_facet(face):
    order = sorted(face)
    return tuple(order), (-1) ** sum(
        x > y for i, x in enumerate(face) for y in face[i + 1 :]
    )


def geometric_cover(rays, cells):
    boundary = Counter()
    volume = 0
    for cell in cells:
        assert len(set(cell)) == 4
        cell = list(cell)
        det = determinant([rays[k] for k in cell])
        assert det != 0
        volume += Fraction(abs(det), math.prod(sum(rays[i]) for i in cell))
        if det < 0:
            cell[0], cell[1] = cell[1], cell[0]
        for j in range(4):
            face, sgn = signed_facet(cell[:j] + cell[j + 1 :])
            boundary[face] += (-1) ** j * sgn
    assert volume == 1, volume
    for face, coeff in boundary.items():
        if coeff:
            assert abs(coeff) == 1 and any(
                all(rays[r][j] == 0 for r in face) for j in range(4)
            ), (face, coeff)
    return sum(1 for v in boundary.values() if v)


def matrices(d, x):
    rem = list(d)
    groups = []
    while sum(rem):
        i = next(j for j, n in enumerate(rem) if n)
        j = next(j for j, n in reversed(list(enumerate(rem))) if n)
        count = min(rem[i], rem[j])
        groups.extend([[i, j] if i < j else [i]] * count)
        rem[i] -= count
        if i < j:
            rem[j] -= count
    labs = [l for g in groups for l in g]
    n = len(labs)
    x0 = np.zeros((n, n), dtype=int)
    x1 = np.zeros_like(x0)
    k = 0
    h = 0
    for group in groups:
        if len(group) == 2:
            x0[h + 1, h] = 1
        h += len(group)
    so = 0
    for source in groups:
        to = 0
        for target in groups:
            for i in range(len(target)):
                for j in range(len(source)):
                    if source[j] < target[0]:
                        x1[to + i, so + j] = x[k]
                        k += 1
            to += len(target)
        so += len(source)
    assert k == len(x)
    return labs, x0, x1


def tangent(first, second):
    sl, X0, X1 = first
    tl, Y0, Y1 = second
    lower = [(i, j) for i, b in enumerate(tl) for j, a in enumerate(sl) if b > a]
    upper = [(i, j) for i, b in enumerate(tl) for j, a in enumerate(sl) if b <= a]
    mat = np.zeros((2 * len(lower), 2 * len(upper)), dtype=np.int64)
    for k, (i, j) in enumerate(upper):
        for l, (r, s) in enumerate(lower):
            post0 = int(s == j) * Y0[r, i]
            pre0 = int(r == i) * X0[j, s]
            post1 = int(s == j) * Y1[r, i]
            pre1 = int(r == i) * X1[j, s]
            mat[l, k] = post0 - pre0
            mat[l + len(lower), k] = post1 - pre1
            mat[l + len(lower), k + len(upper)] = post0
    return mat


def unit_eliminate(mat):
    while mat.shape[0]:
        r, c = np.where(np.abs(mat) == 1)
        if not len(r):
            return mat
        costs = np.count_nonzero(mat, axis=1)[r] * np.count_nonzero(mat, axis=0)[c]
        idx = int(np.argmin(costs))
        i, j = r[idx], c[idx]
        pivot = mat[i, j]
        assert np.max(np.abs(mat)) < 1000000
        mat = mat - np.outer(mat[:, j], mat[i, :]) * pivot
        mat = np.delete(np.delete(mat, i, 0), j, 1)
    return mat


def rank_mod(mat, p):
    mat = mat.copy() % p
    for i in range(len(mat)):
        z = np.argwhere(mat[i:, i:] != 0)
        if not len(z):
            return i
        u, v = z[0] + i
        mat[[i, u]] = mat[[u, i]]
        mat[:, [i, v]] = mat[:, [v, i]]
        mat[i] = mat[i] * pow(int(mat[i, i]), -1, p) % p
        mat[i + 1 :] = (mat[i + 1 :] - np.outer(mat[i + 1 :, i], mat[i])) % p
    return len(mat)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--prime", type=int, default=1009)
    parser.add_argument(
        "--require-integral",
        action="store_true",
        help="require surjectivity by ±1 pivots over the integers",
    )
    args = parser.parse_args()
    result = json.loads(args.certificate.read_text())
    rays = [r["d"] for r in result["rays"]]
    cells = result["cones"]
    assert len({tuple(d) for d in rays}) == len(rays)
    assert all(len(d) == 4 and min(d) >= 0 and sum(d) > 0 for d in rays)
    facets = geometric_cover(rays, cells)
    reps = [matrices(d, rep["x"]) for d, rep in zip(rays, result["rays"])]
    pairs = sorted({tuple(v) for c in cells for v in itertools.product(c, repeat=2)})
    exceptions = []
    for i, j in pairs:
        residual = unit_eliminate(tangent(reps[i], reps[j]))
        if len(residual):
            assert rank_mod(residual, args.prime) == len(residual), (i, j)
            exceptions.append((i, j, residual.shape))
    print(
        f"{len(rays)} rays, {len(cells)} tetrahedra, {facets} exterior faces, volume 1, {len(pairs)} ordered tangents."
    )
    print("Tangents still requiring a field after unit pivots:", exceptions)
    if args.require_integral:
        assert not exceptions
