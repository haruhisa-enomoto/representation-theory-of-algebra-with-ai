"""Integral equations for the returning-branch coupling along x2."""

from pathlib import Path
import sys, json
from importlib.metadata import version
from itertools import chain
from functools import reduce
from math import gcd
from sympy import Matrix
import qpa

root = next(
    p
    for p in Path(__file__).resolve().parents
    if (p / "lib/four_axis_qpa.py").is_file()
)
sys.path.insert(0, str(root))
from lib.four_axis_integral_qpa import (
    generator_models,
    realize,
    equations,
    integral_rank,
    integer_matrix,
    flattened_product,
)
from lib.four_axis_qpa import four_axis


def drop(model, i):
    d, aa = model
    keep = [j for j in range(len(d)) if j != i]
    return [d[j] for j in keep], [
        {
            (keep.index(j), keep.index(t)): v
            for (j, t), v in a.items()
            if j in keep and t in keep
        }
        for a in aa
    ]


def quotient_line(ms, indices):
    ds = [len(m[0]) for m in ms]
    n = sum(ds)
    eliminate = indices[0]
    top = [b + sum(ds[:t]) for t in range(len(ms)) for b in range(3)]
    keep = top + [i for i in range(n) if i not in top and i != eliminate]
    dest = [{} for _ in range(4)]
    for t, (d, aa) in enumerate(ms):
        off = sum(ds[:t])
        for h, ar in enumerate(aa):
            for (i, j), v in ar.items():
                i += off
                j += off
                assert i != eliminate
                for to, c in (
                    [(j, 1)] if j != eliminate else [(z, -1) for z in indices[1:]]
                ):
                    key = (keep.index(i), keep.index(to))
                    dest[h][key] = dest[h].get(key, 0) + v * c
    return [0] * len(keep), dest


names, models = generator_models()
K = models[13]
y = drop(K, 6)
gy = drop(K, 8)
k = ([0], [{} for _ in range(4)])
E = quotient_line([K, y, gy], [8, 6, 9 + 3, 17 + 3])
T = quotient_line([K], [8, 6])
old = models[:14]
tags = names[:14] + ["Y", "gY", "W2", "W1", "E", "T", "k"]
ms = old + [y, gy] + models[16:] + [E, T, k]


def homdim(s, t):
    d, r = equations(s, t)
    return d - integral_rank(r)


def global_data():
    h = Matrix([[homdim(s, t) for t in ms] for s in ms])

    def det(extra):
        ix = list(range(14)) + extra
        return int(h.extract(ix, ix).det())

    signs = dict(
        E=det([18]),
        T=det([19]),
        E_and_T=det([18, 19]),
        returning_and_E=det([14, 15, 18]),
        plane_and_E=det([16, 17, 18]),
    )
    assert list(signs.values()) == [-1, 0, -1, -1, -9]
    for i in range(18):
        assert h[i, 20] + h[i, 19] == h[i, 13]
        assert h[i, 20] + h[i, 18] == h[i, 13] + h[i, 14] + h[i, 15]
    assert h[18, 20] + h[18, 13] - sum(h[18, j] for j in [3, 4, 5, 6]) == 2
    assert h[18, 20] + h[18, 18] - sum(h[18, j] for j in [13, 14, 15]) == 1
    for j in [14, 15]:
        assert h[20, j] + h[19, j] - h[13, j] == 3
    return dict(
        names=tags,
        dimension_M_E=int(
            sum(h.extract(list(range(14)) + [18], list(range(14)) + [18]))
        ),
        dimensions=h.tolist(),
        determinants=signs,
    )


def primitive(f):
    a = integer_matrix(f)
    g = reduce(gcd, chain.from_iterable(a), 0)
    return [[v // g for v in row] for row in a] if g > 1 else a


def setup():
    a = four_axis(field=qpa.Field.rational())
    obj = [realize(a, s) for s in old + [E]]
    tgt = [realize(a, s) for s in [y, gy, k]]
    raw = [[m.hom_basis_to(n) for n in obj] for m in obj]
    tops = [m.top().dimension for m in obj]

    def compact(h):
        return [
            [
                [
                    [
                        [(j, c) for j, c in enumerate(row) if c]
                        for row in primitive(f)[: tops[i]]
                    ]
                    for f in fs
                ]
                for fs in line
            ]
            for i, line in enumerate(h)
        ]

    return obj, tgt, raw, compact(raw), tops


def spars(rows):
    return [{i: x for i, x in enumerate(row) if x} for row in rows]


def checktarget(tname, terms, ctx):
    obj, ts, raw, base, tops = ctx
    source = ts[["Y", "gY", "k"].index(tname)]
    u = source
    last = None
    oldd = None
    h0 = [m.hom_dimension_to(source) for m in obj]
    prevdom = []
    result = []
    for d, selected in enumerate(terms):
        dom = qpa.MatrixModule.direct_sum([obj[i] for i, j in selected])
        fs = [
            p.compose(obj[i].hom_basis_to(u)[j])
            for p, (i, j) in zip(dom.direct_sum_projections(), selected)
        ]
        f = fs[0]
        for g in fs[1:]:
            f = f.add(g)
        dd = f if last is None else f.compose(last)
        if oldd is not None:
            assert dd.compose(oldd).is_zero
        c = primitive(dd)
        im = [[] for _ in obj]
        offset = 0
        for j, pos in selected:
            block = c[offset : offset + obj[j].dimension]
            offset += len(block)
            for i in range(len(obj)):
                for v in base[i][j]:
                    im[i] += spars([flattened_product(v, block)])
        ranks = [integral_rank(r) for r in im]
        if d == 0:
            assert ranks == h0
        else:
            assert [r + s for r, s in zip(ranks, rr)] == [
                sum(len(raw[i][j]) for j, pos in prevdom) for i in range(len(obj))
            ]
        last = f.kernel_inclusion()
        u = last.source
        rr = ranks
        prevdom = selected
        oldd = dd
        assert all(
            int(x.denominator) == 1
            for mat in u.arrow_matrices
            for row in mat
            for x in row
        )
        assert (
            integral_rank(spars(primitive(last))) == u.dimension
            and integral_rank(spars(c)) == len(c) - u.dimension
        )
        result.append(
            dict(
                terms=selected,
                ranks=ranks,
                kernel=u.dimension,
                split_lower_bounds=split_ranks(u, ts),
            )
        )
    return result


def split_ranks(u, ts):
    ranks = []
    for t in ts:
        left = [primitive(f) for f in t.hom_basis_to(u)]
        right = [primitive(f) for f in u.hom_basis_to(t)]
        # Modulo the radical, each composite is the scalar in its (0,0) entry.
        matrix = [[sum(v * w[0] for v, w in zip(b[0], a)) for a in right] for b in left]
        ranks.append(integral_rank(spars(matrix)))
    return ranks


def binary_classes():
    a = four_axis(field=qpa.Field.prime(2))
    os = [realize(a, s) for s in old]
    h = Matrix([[m.hom_dimension_to(t) for t in os] for m in os])
    assert h.det() == 1
    inverse = h.inv()
    cells = []
    for p in range(1, 8):
        row = []
        for q in range(1, 8):
            indices = (
                [8, 6]
                + [9 + j for i, j in enumerate([3, 4, 5]) if p >> i & 1]
                + [17 + j for i, j in enumerate([4, 3, 7]) if q >> i & 1]
            )
            e = realize(a, quotient_line([K, y, gy], indices))
            col = Matrix([m.hom_dimension_to(e) for m in os])
            back = Matrix([[e.hom_dimension_to(m) for m in os]])
            row.append(int(e.hom_dimension_to(e) - (back * inverse * col)[0]))
        cells.append(row)
    assert [
        (i + 1, j + 1)
        for i, row in enumerate(cells)
        for j, v in enumerate(row)
        if v == -1
    ] == [(1, 2), (2, 1)]
    return cells


def symmetric_cubic():
    from lib.four_axis_cubic_qpa import integral_hom_dimension
    from sympy.polys.domains import QQ
    from sympy.polys.matrices import DomainMatrix

    top = [0, 1, 2, 8, 9, 10]
    keep = top + [j for j in range(16) if j not in top and j != 5]
    deg = y[0] + [(2 + d) % 3 for d in gy[0]]
    z = ([deg[k] for k in keep], quotient_line([y, gy], [5, 8 + 7])[1])
    reduced = [m for j, m in enumerate(old) if j != 2] + [z]
    field = QQ.cyclotomic_field(3)
    omega = field.unit
    h = [
        [
            sum(
                (integral_hom_dimension(a, b, j) * omega**j for j in range(3)),
                field.zero,
            )
            for b in reduced
        ]
        for a in reduced
    ]
    value = field.to_sympy(DomainMatrix(h, (len(h), len(h)), field).det())
    assert value == 4
    return int(value)


if __name__ == "__main__":
    terms = {
        "Y": [
            [[0, 4], [7, 4], [13, 13]],
            [
                [3, 2],
                [3, 5],
                [4, 2],
                [4, 5],
                [5, 5],
                [6, 2],
                [6, 5],
                [9, 9],
                [9, 10],
                [14, 19],
                [14, 26],
            ],
        ],
        "gY": [
            [[0, 5], [8, 4], [13, 13]],
            [
                [3, 1],
                [3, 5],
                [4, 1],
                [4, 5],
                [5, 1],
                [5, 5],
                [6, 1],
                [10, 9],
                [10, 10],
                [14, 15],
                [14, 22],
            ],
        ],
        "k": [
            [[3, 0], [4, 0], [5, 0], [6, 0], [14, 2], [14, 3]],
            [
                [0, 31],
                [0, 32],
                [0, 36],
                [0, 39],
                [7, 31],
                [7, 32],
                [8, 31],
                [8, 32],
                [13, 86],
                [13, 89],
                [13, 90],
                [13, 91],
                [13, 92],
                [13, 93],
                [13, 94],
            ],
        ],
    }
    ctx = setup()
    results = {n: checktarget(n, series, ctx) for n, series in terms.items()}
    assert results["Y"][1]["split_lower_bounds"] == [1, 0, 1]
    assert results["gY"][1]["split_lower_bounds"] == [0, 1, 1]
    assert results["k"][0]["split_lower_bounds"] == [1, 1, 0]
    assert results["k"][1]["split_lower_bounds"] == [0, 0, 2]
    print(
        json.dumps(
            dict(
                qpa_rust=version("qpa-rust"),
                integral=global_data(),
                returns=results,
                GF2_exterior_classes=binary_classes(),
                symmetric_cubic=symmetric_cubic(),
            ),
            default=int,
            indent=1,
        )
    )
