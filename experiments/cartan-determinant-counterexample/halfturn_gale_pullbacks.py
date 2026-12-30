"""Certify the fixed null vectors and the five exceptional Gale splittings."""

import json

import qpa
from sympy.polys.domains import QQ
from sympy.polys.matrices import DomainMatrix
import sys

from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.four_axis_cubic_qpa import (
    integral_hom_dimension,
    modules as all_models,
    spaces,
)


def modules():
    return all_models()[:13]


def component(blocks, active):
    # Four first-arrow blocks: x2, x4, x1-x2, x3-x4. Normalize the unique top relation.
    blocks = tuple(blocks)
    n = len(blocks)
    branch_weight = {1: 1, 2: 2, 3: 1, 4: 2}
    degree = (
        [0] * (n - 1)
        + [branch_weight[i] for i in blocks]
        + [2 * branch_weight[i] % 3 for i in active]
    )
    actions = [{} for _ in range(4)]
    for top in range(n - 1):
        for s, sign in [(top, 1), (n - 1, -1)]:
            i = blocks[s]
            for arrow in {1: (0, 1), 2: (2, 3), 3: (0,), 4: (2,)}[i]:
                actions[arrow][top, n - 1 + s] = sign
    for j, i in enumerate(active):
        actions[{3: 0, 4: 2}[i]][n - 1 + blocks.index(i), 2 * n - 1 + j] = 1
    return degree, actions


def sector(matrix, groups, typ):
    import sympy as sym

    if typ == "full":
        return int(sym.Matrix(matrix).det())
    if typ == "fixed":
        return int(
            sym.Matrix(
                [[sum(matrix[g[0]][i] for i in h) for h in groups] for g in groups]
            ).det()
        )
    pairs = [g for g in groups if len(g) == 2]
    return int(
        sym.Matrix(
            [[matrix[g[0]][h[0]] - matrix[g[0]][h[1]] for h in pairs] for g in pairs]
        ).det()
    )


def main():
    old = modules()
    test = {
        "100": [([2, 3, 4], [4]), ([1, 3, 4], [3]), ([1, 2], [])],
        "010": [([1, 3, 4], [4]), ([2, 3, 4], [3]), ([1, 2], [])],
        "001": [([1, 2, 3], []), ([1, 2, 4], []), ([3, 4], [3, 4])],
        "101": [([2, 3], []), ([1, 4], [])],
        "011": [([1, 3], []), ([2, 4], [])],
    }
    H = lambda x, y: [integral_hom_dimension(x, y, d) for d in range(3)]
    E = QQ.cyclotomic_field(3)
    z = E.unit
    out = {}
    nulls = [
        [1, 0, 0, 0, 3, 2, 2, 3, 0, 0, 1, 1, 0, 0],
        [2, 0, 1, 1, 2, 1, 2, 0, 0, 0, 1, 0, 1, 0],
    ]
    with_u = old + [component([1, 2], [])]
    for source in with_u:
        row = []
        for target in with_u:
            c0, c1, c2 = H(source, target)
            row.append((c0 % 2) ^ (2 * (c1 % 2)) ^ (3 * (c2 % 2)))
        for vector in nulls:
            result = 0
            for a, b in zip(row, vector):
                # Bit encodings 0,1,omega,1+omega; omega²=1+omega.
                times_omega = (a << 1) ^ (7 if a & 2 else 0)
                result ^= (a if b & 1 else 0) ^ (times_omega if b & 2 else 0)
            assert result == 0
    for name, data in test.items():
        items = old + [component(bl, ac) for bl, ac in data]
        groups = [[0], [1], [2, 3], [4, 5], [6, 7], [8, 9], [10, 11], [12], [13, 14]]
        if len(items) == 16:
            groups.append([15])
        hs = [[H(m, n) for n in items] for m in items]
        ordinary = [[sum(a) for a in row] for row in hs]
        ev = [
            [sum((v * z**i for i, v in enumerate(a)), E.zero) for a in row]
            for row in hs
        ]
        cub = E.to_sympy(DomainMatrix(ev, (len(items), len(items)), E).det())
        out[name] = [sector(ordinary, groups, k) for k in ("full", "fixed", "anti")] + [
            str(cub)
        ]
        if len(sys.argv) > 1:
            field = qpa.Field.prime(2) if sys.argv[1] == "gf2" else qpa.Field.rational()
            vectors = spaces(field, items)
            assert hs == [
                [
                    [source[0].hom_dimension_to(shift) for shift in target]
                    for target in vectors
                ]
                for source in vectors
            ]
    assert out == {
        "100": [-1, -1, 1, "2"],
        "010": [-1, -1, 1, "2"],
        "001": [0, 2, 0, "3"],
        "101": [0, 0, 0, "3"],
        "011": [1, 1, 1, "1"],
    }
    print(
        json.dumps(
            {"null_vectors_tested": len(nulls), "exceptional": out}, sort_keys=True
        )
    )


if __name__ == "__main__":
    main()
