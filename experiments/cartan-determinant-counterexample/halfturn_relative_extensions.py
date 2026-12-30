"""Relative extension classes, ordinary matrices and cubic covers over GF(2)."""

from pathlib import Path
import qpa, sys
from sympy import Matrix

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.four_axis_qpa import (
    BinarySpan,
    bit_vector,
    cyclic_module,
    get_modules,
    make_cover_function,
)
from lib.four_axis_cubic_qpa import modules as graded_modules, spaces as graded_spaces

names, mods = get_modules()
k = mods[2].top()


def onto(M):
    return next(f for f in M.hom_basis_to(k) if f.is_surjective)


def map_sum(selected, morphisms):
    S = qpa.MatrixModule.direct_sum(selected)
    fs = [p.compose(f) for p, f in zip(S.direct_sum_projections(), morphisms)]
    u = fs[0]
    for z in fs[1:]:
        u = u.add(z)
    return u


core = [mods[i] for i in [3, 4, 5, 6]]
f = map_sum(core, [onto(M) for M in core])
K = f.kernel()
names += ["K"]
mods += [K]


def split(M, old):
    news = []
    for V in M.decompose():
        if not any(
            X.dimension == V.dimension and X.isomorphic_to(V) for X in old + news
        ):
            news.append(V)
    return news


def twist(M):
    return M.right_acting_algebra.module_from_integer_matrices(
        [M.dimension],
        [
            (
                f"x{i + 1}",
                [
                    [int(not a.is_zero) for a in row]
                    for row in M.arrow_matrices[(i + 2) % 4]
                ],
            )
            for i in range(4)
        ],
    )


def profile(ms):
    h = Matrix([[x.hom_dimension_to(y) for y in ms] for x in ms])
    tw = [twist(x) for x in ms]
    g = [
        next(
            j
            for j, y in enumerate(ms)
            if y.dimension == z.dimension and y.isomorphic_to(z)
        )
        for z in tw
    ]
    rep = [i for i, j in enumerate(g) if i <= j]
    moving = [i for i, j in enumerate(g) if i < j]
    inv = Matrix([[sum(h[i, a] for a in {j, g[j]}) for j in rep] for i in rep])
    anti = Matrix([[h[i, j] - h[i, g[j]] for j in moving] for i in moving])
    return [h.det(), inv.det(), anti.det()], g


def line(m):
    return cyclic_module(k.right_acting_algebra, [m], [])


def pullback(source, phi):
    return map_sum(core + [source], [onto(M) for M in core] + [phi]).kernel()


def branch_objects():
    cc = make_cover_function(names, mods)
    ypair = []
    for i in (7, 8):
        w, _ = cc(mods[i], radical_index=i)
        v = next(
            v
            for v in w.hom_basis_to(k)
            if any(u.compose(v).is_injective for u in k.hom_basis_to(w))
        )
        ypair.append(v.kernel())
    return ypair


def relinfo(source, target):
    cc = make_cover_function(names, mods)
    omega, cert = cc(source)
    proj = [mods[names.index(l)] for l in cert["cover_summands"]]
    d = (
        omega.hom_dimension_to(target)
        - sum(x.hom_dimension_to(target) for x in proj)
        + source.hom_dimension_to(target)
    )
    return d


def build_extensions():
    N = line(2)
    proj = [mods[i] for i in (0, 7, 11)]
    q = map_sum(
        proj, [next(u for u in m.hom_basis_to(N) if u.is_surjective) for m in proj]
    )
    Q = q.source
    inc = q.kernel_inclusion()
    X = inc.source
    assert all(
        m.hom_dimension_to(Q) - m.hom_dimension_to(X) == m.hom_dimension_to(N)
        for m in mods
    )
    span = BinarySpan()
    bits = bit_vector
    for h in Q.hom_basis_to(K):
        span.add(bits(inc.compose(h)))
    base = []
    for i, u in enumerate(X.hom_basis_to(K)):
        if span.reduce(bits(u)):
            span.add(bits(u))
            base.append(u)
    assert len(base) == 3
    out = []
    for mask in range(1, 1 << len(base)):
        fs = [v for i, v in enumerate(base) if mask >> i & 1]
        u = fs[0]
        for z in fs[1:]:
            u = u.add(z)
        middle = qpa.MatrixModule.direct_sum([Q, K])
        l, r = middle.direct_sum_inclusions()
        W = inc.compose(l).add(u.compose(r)).cokernel()
        new = split(W, mods)
        allnew = new.copy()
        for v in new:
            rv = twist(v)
            if not any(
                rv.dimension == t.dimension and rv.isomorphic_to(t)
                for t in mods + allnew
            ):
                allnew.append(rv)
        single = Matrix(
            [[a.hom_dimension_to(b) for b in mods + new] for a in mods + new]
        ).det()
        dets, g = profile(mods + allnew)
        assert [v.dimension for v in W.decompose()] == [11]
        out.append((mask, W, new, allnew, single, dets))
    return out


from sympy.polys.matrices import DomainMatrix

weights = [1, 1, 2, 2]
models = graded_modules()[:13]
oldg = graded_spaces(qpa.Field.prime(2), models)
algebra = oldg[0][0].right_acting_algebra


def gradables(W):
    mats = [(f"x{i}_{v}", W.arrow_matrices[i]) for v in range(3) for i in range(4)]
    lift = algebra.right_module_over_path_algebra_with_dimensions(
        [W.dimension] * 3, mats
    )
    dec = lift.decompose()
    return dec


def determ(gws):
    objs = oldg + gws
    hom = [
        Matrix([[R[0].hom_dimension_to(S[s]) for S in objs] for R in objs])
        for s in range(3)
    ]

    n = len(objs)
    a, b, c = hom
    a = a - c
    b = b - c
    big = a.row_join(-b).col_join(b.row_join(a - b))
    return [int(sum(hom[1:], hom[0]).det()), int(DomainMatrix.from_Matrix(big).det())]


if __name__ == "__main__":
    import json

    Y, gY = branch_objects()
    largest = [
        (T.ext1_dimension(K), relinfo(T, K), relinfo(T, line(2))) for T in [Y, gY]
    ]
    assert largest == [(27, 0, 0), (27, 0, 0)]
    outcomes = build_extensions()
    output = []
    ref_singles = [0, 1, 1, 1, 1, 2, 2]
    ref_pairs = [
        [0, 0, 0],
        [0, -2, 0],
        [0, -2, 0],
        [1, -1, -1],
        [1, -1, -1],
        [3, -3, -1],
        [3, -3, -1],
    ]
    assert line(2).ext1_dimension(K) == 13
    assert relinfo(line(2), K) == 3
    for mask, W, ws, allnew, sing, dets in outcomes:
        assert (sing, dets) == (ref_singles[mask - 1], ref_pairs[mask - 1])
        rec = dict(
            mask=mask,
            radical_layers=[v[0] for v in W.radical_series()],
            single_determinant=int(sing),
            paired_determinants=list(map(int, dets)),
        )
        output.append(rec)
        if dets != [1, -1, -1]:
            continue
        gws = []
        for Z in allnew:
            dec = gradables(Z)
            assert [t.dimension for t in dec] == [11] * 3
            assert len(dec) == 3
            # Recover actual cyclic shift by rotating vertex coordinates and labels, as opposed
            # to relying on the order of decomposition.
            M = dec[0]
            new = []
            for t in range(3):
                dims = M.dimension_vector
                Mats = M.arrow_matrices
                nD = [dims[(v + t) % 3] for v in range(3)]
                muts = [
                    (f"x{i}_{v}", Mats[((v + t) % 3) * 4 + i])
                    for v in range(3)
                    for i in range(4)
                    if nD[v] and nD[(v + weights[i]) % 3]
                ]
                N = algebra.right_module_over_path_algebra_with_dimensions(nD, muts)
                new.append(N)
            assert all(sum(v.isomorphic_to(w) for v in dec) == 1 for w in new)
            # Forget the grading explicitly and compare with the intended extension.
            actions = []
            dd = list(M.dimension_vector)
            offsets = [0, dd[0], dd[0] + dd[1]]
            for i, w in enumerate(weights):
                mat = [[0] * sum(dd) for _ in range(sum(dd))]
                for v in range(3):
                    target = (v + w) % 3
                    for h, row in enumerate(M.arrow_matrices[4 * v + i]):
                        for j, c in enumerate(row):
                            mat[offsets[v] + h][offsets[target] + j] = int(
                                not c.is_zero
                            )
                actions.append((f"x{i + 1}", mat))
            forgotten = Z.right_acting_algebra.module_from_integer_matrices(
                [sum(dd)], actions
            )
            assert Z.isomorphic_to(forgotten)
            gws.append(new)
        assert len(gws) == len(allnew)
        rec["reduced_ordinary_and_cubic_norm"] = determ(gws)
        assert rec["reduced_ordinary_and_cubic_norm"] == [1, 169]
    naive = pullback(line(2), onto(line(2)))
    matches = [
        mask for mask, W, ws, allnew, sing, dets in outcomes if W.isomorphic_to(naive)
    ]
    assert matches == [1]
    print(
        json.dumps(
            dict(
                convention="QPA GF(2) right modules, source rows",
                branches=largest,
                ordinary_ext_line_by_K=13,
                relative_ext_line_by_K=3,
                standard_top_pullback_mask=matches,
                classes=output,
            ),
            indent=2,
        )
    )
