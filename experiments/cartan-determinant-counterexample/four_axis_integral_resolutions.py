"""All-field simple resolutions of two four-axis endomorphism algebras.

Run with uv from the repository; --host Y (or W) restricts to one algebra.
QPA uses right modules and row vectors.
"""

from pathlib import Path
from functools import reduce
from math import gcd
from importlib.metadata import version
import argparse
import json
import sys

import qpa

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.four_axis_qpa import four_axis
from lib.four_axis_integral_qpa import (
    generator_models,
    equations,
    realize,
    integral_rank,
    integer_matrix,
    flattened_product,
    Span,
)

names, specs = generator_models()


def compute(host, simple, steps, relative=False):
    base = (
        [s for s in names[:14] if s != "B"] + ["gW"]
        if host == "W-corner"
        else names[:14]
        + {"Y": ["Y", "gY"], "W": ["W", "gW"], "mixed": ["Y", "gW"]}[host]
    )
    labels = base + ([s for s in names if s not in base] if relative else [])
    cover_count = len(base)
    testing = list(
        range(len(base) if host in ("mixed", "W-corner") and relative else len(labels))
    )
    data = [specs[names.index(s)] for s in labels]
    algebra = four_axis(qpa.Field.rational())
    mods = [realize(algebra, s) for s in data]
    tops = [int(m.top().dimension) for m in mods]
    # For every indecomposable model the first t rows form a minimal system
    # of generators. On its top each endomorphism is scalar.
    raw = [[m.hom_basis_to(n) for n in mods] for m in mods]
    rad = [[list(maps) for maps in rs] for rs in raw]
    for i, m in enumerate(mods):
        fs = []
        for f in raw[i][i]:
            mat = f.underlying_linear_matrix()
            t = tops[i]
            c = mat[0][0]
            assert all(
                (mat[u][v].is_zero if u != v else mat[u][v] == c)
                for u in range(t)
                for v in range(t)
            )
            g = f if c.is_zero else f.add(m.identity().scale(-c))
            if not g.is_zero:
                fs.append(g)
        rad[i][i] = fs

    # Coordinates of radical maps on generators, used only to compute the
    # ordinary rational span of composites of the QPA Hom bases.
    def source_coordinates(blocks):
        return [
            [
                [
                    [
                        [(k, v) for k, v in enumerate(row) if v]
                        for row in integer_matrix(f)[: tops[i]]
                    ]
                    for f in maps
                ]
                for maps in rs
            ]
            for i, rs in enumerate(blocks)
        ]

    sparse = source_coordinates(rad)
    source_homs = source_coordinates(raw)
    simple_id = labels.index(simple)
    u = mods[simple_id]
    result = []
    prev_ker_inc = None
    last_differential = None
    previous = [simple_id]
    previous_ranks = [int(i == simple_id) for i in testing]
    for n in range(1, steps + 1):
        hs = [m.hom_basis_to(u) for m in mods] if n > 1 else [x[simple_id] for x in raw]
        hs = hs[:cover_count]
        if n == 1 and not relative:
            hs[simple_id] = rad[simple_id][simple_id]
        mat = [[integer_matrix(f) for f in maps] for maps in hs]
        selected = []
        for i in range(cover_count):
            span = Span()
            for j, bs in enumerate(mat):
                for a in sparse[i][j]:
                    for b in bs:
                        span.add(flattened_product(a, b))
            for f, b in zip(hs[i], mat[i], strict=True):
                if span.add([v for row in b[: tops[i]] for v in row]):
                    selected.append((i, f))
        domain = qpa.MatrixModule.direct_sum([mods[i] for i, f in selected])
        parts = [
            p.compose(f)
            for p, (i, f) in zip(domain.direct_sum_projections(), selected, strict=True)
        ]
        a = parts[0]
        for piece in parts[1:]:
            a = a.add(piece)
        inc = a.kernel_inclusion()
        ker = inc.source
        differential = a if prev_ker_inc is None else a.compose(prev_ker_inc)
        if last_differential is not None:
            assert differential.compose(last_differential).is_zero
        last_differential = differential
        d = integer_matrix(differential)
        common = reduce(gcd, (v for row in d for v in row), 0)
        d = [[v // common for v in row] for row in d]
        images = [[] for m in mods]
        offset = 0
        for j, _ in selected:
            block = d[offset : offset + mods[j].dimension]
            # Each block between copies of the same indecomposable kills its top.
            # This check survives integral rescaling and every specialization.
            column_offset = 0
            for j0 in previous:
                if j0 == j:
                    assert not any(
                        v
                        for row in block[: tops[j]]
                        for v in row[column_offset : column_offset + tops[j]]
                    )
                column_offset += mods[j0].dimension
            assert column_offset == len(d[0])
            for i in testing:
                for rows in source_homs[i][j]:
                    vec = flattened_product(rows, block)
                    images[i].append({k: v for k, v in enumerate(vec) if v})
            offset += mods[j].dimension
        assert offset == len(d)
        ranks = [integral_rank(images[i]) for i in testing]
        assert [r + s for r, s in zip(ranks, previous_ranks)] == [
            sum(len(raw[i][j]) for j in previous) for i in testing
        ]
        previous_ranks = ranks
        previous = [j for j, _ in selected]
        prev_ker_inc = inc
        # Exactness is checked with actual QPA Hom dimensions. A right
        # approximation of a radical target need not surject onto the target.
        expected = [
            m.hom_dimension_to(u) - int(not relative and n == 1 and i == simple_id)
            for i, m in enumerate(mods[:cover_count])
        ]
        assert expected == [
            sum(len(raw[i][j]) for j, f in selected) - m.hom_dimension_to(ker)
            for i, m in enumerate(mods[:cover_count])
        ]
        row = dict(
            degree=n,
            projectives=[labels[i] for i, f in selected],
            kernel_dimension=ker.dimension,
            integral_ranks=ranks,
        )
        result.append(row)
        u = ker
        if not u.dimension:
            break
    assert not u.dimension
    assert previous_ranks == [sum(len(raw[i][j]) for j in previous) for i in testing]
    return dict(
        host=host,
        target=simple,
        evaluation_order=[labels[i] for i in testing],
        steps=result,
    )


def certify_models():
    hom = []
    linear_signatures = []
    for src in specs:
        n = len(src[0])
        arr = src[1]
        actions = [
            [[a.get((i, j), 0) for j in range(n)] for i in range(n)] for a in arr
        ]

        def rank_rows(rows):
            return integral_rank(
                [{i: v for i, v in enumerate(row) if v} for row in rows]
            )

        radical_rows = [r for mat in actions for r in mat]
        t = n - rank_rows(radical_rows)
        assert all(not any(r[:t]) for r in radical_rows)
        square_ranks = []
        for mat in actions:
            square = [
                [sum(mat[i][k] * mat[k][j] for k in range(n)) for j in range(n)]
                for i in range(n)
            ]
            square_ranks.append(rank_rows(square))
        linear_signatures.append(
            (n, t, tuple(rank_rows(mat) for mat in actions), tuple(square_ranks))
        )
        row = []
        for target in specs:
            d, eq = equations(src, target)
            row.append(d - integral_rank(eq))
        hom.append(row)
    assert len(set(linear_signatures)) == len(specs)
    a = four_axis(qpa.Field.prime(2))
    mods = [realize(a, s) for s in specs]
    assert mods[2].isomorphic_to(a.indecomposable_projectives()[0])
    assert [[m.hom_dimension_to(n) for n in mods] for m in mods] == hom
    return hom


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--host",
        choices=["Y", "W", "both", "relative", "all", "W-corner"],
        default="both",
    )
    args = parser.parse_args()
    hom = certify_models()
    if args.host == "W-corner":
        kept = [s for s in names[:14] if s != "B"] + ["gW"]
        restricted = {s: compute("W-corner", s, 7, relative=True) for s in ("B", "W")}
        simples = {s: compute("W-corner", s, 9) for s in kept}
        assert [len(r["steps"]) - 1 for r in restricted.values()] == [5, 1]
        assert [len(r["steps"]) for r in simples.values()] == [
            2,
            7,
            6,
            5,
            8,
            8,
            8,
            6,
            6,
            6,
            3,
            3,
            7,
            7,
        ]
        print(
            json.dumps(
                {"restricted": restricted, "simples": simples}, separators=(",", ":")
            )
        )
        return
    expected = {
        "Y": [2, 6, 5, 5, 5, 5, 5, 3, 3, 5, 5, 3, 3, 5, 6, 6],
        "W": [2, 5, 4, 8, 8, 8, 8, 6, 6, 6, 6, 3, 3, 7, 7, 7],
    }
    out = dict(
        qpa_rust=version("qpa-rust"), hom_order=names, hom_dimensions=hom, hosts={}
    )
    for h in (
        ["Y", "W"]
        if args.host in ("both", "all")
        else ([] if args.host == "relative" else [args.host])
    ):
        labels = names[:14] + [h, "g" + h]
        resolutions = [compute(h, s, 8) for s in labels]
        dimensions = [len(r["steps"]) for r in resolutions]
        assert dimensions == expected[h]
        out["hosts"][h] = dict(
            simple_order=labels,
            projective_dimensions=dimensions,
            global_dimension=max(dimensions),
            resolutions=resolutions,
        )
    if args.host in ("relative", "all"):
        out["relative"] = {}
        for h, missing in [
            ("Y", ["W", "gW"]),
            ("W", ["Y", "gY"]),
            ("mixed", ["gY", "W"]),
        ]:
            rows = [compute(h, s, 8, relative=True) for s in missing]
            assert [len(row["steps"]) - 1 for row in rows] == {
                "Y": [3, 3],
                "W": [4, 4],
                "mixed": [4, 3],
            }[h]
            out["relative"][h] = rows
    print(json.dumps(out, separators=(",", ":")))


if __name__ == "__main__":
    main()
