"""Exact four-axis relative-extension calculations for the common finite-pd connector."""

from importlib.metadata import version
from pathlib import Path
import json
import sys
import qpa
from sympy import Matrix
from sympy.polys.domains import QQ
from sympy.polys.matrices import DomainMatrix

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.four_axis_qpa import (
    prepare_pullbacks,
    exceptional_pullback_pair,
    make_cover_function,
    BinarySpan,
    bit_vector,
    conjugate,
    truncation,
    split_multiplicity,
)
from lib.four_axis_cubic_qpa import modules, integral_hom_dimension, quotient, swap


def remove(source, absent):
    degree, actions = source
    keep = [i for i in range(len(degree)) if i not in absent]
    return (
        [degree[i] for i in keep],
        [
            {
                (keep.index(i), keep.index(j)): v
                for (i, j), v in a.items()
                if i in keep and j in keep
            }
            for a in actions
        ],
    )


def universal():
    old = modules()[:13]
    kmodel = old[-1]
    y, gy, z = [remove(kmodel, inds) for inds in [[6], [8], [6, 8]]]
    w = quotient([0, 1, None, None], [])
    simple = quotient([None] * 4, [])
    ms = old + [y, gy, w, swap(w), z, simple]
    names = "T2 T3 L gL A gA B gB C gC D gD K Y gY W2 W1 Z k".split()
    hk = [[[integral_hom_dimension(a, b, d) for d in range(3)] for b in ms] for a in ms]
    h = Matrix([[sum(c) for c in row] for row in hk])
    aug = {
        n: int(h[i, 17] + h[i, 12] - h[i, 13] - h[i, 14])
        for i, n in enumerate(names[:-1])
    }
    assert [i for i, n in enumerate(names[:-1]) if aug[n]] == [17] and aug["Z"] == 1
    ext = [
        int(h[12, j] - sum(h[i, j] for i in [2, 3, 4, 5]) + h[18, j])
        for j in [13, 14, 15, 16]
    ]
    assert ext == [1, 1, 0, 0]
    groups = [[0], [1], [2, 3], [4, 5], [6, 7], [8, 9], [10, 11], [12], [17]]
    plus = Matrix([[sum(h[g[0], j] for j in f) for f in groups] for g in groups])
    pairs = [g for g in groups if len(g) == 2]
    minus = Matrix([[h[g[0], f[0]] - h[g[0], f[1]] for f in pairs] for g in pairs])

    def det(extra):
        ix = list(range(13)) + extra
        return int(h.extract(ix, ix).det())

    values = [
        det([17]),
        int(plus.det()),
        int(minus.det()),
        det([13, 14, 17]),
        det([15, 16, 17]),
    ]
    assert values == [1, -1, -1, 1, -3]
    F = QQ.cyclotomic_field(3)
    omega = F.unit
    ix = list(range(13)) + [17]
    ev = [
        [sum((v * omega**n for n, v in enumerate(hk[i][j])), F.zero) for j in ix]
        for i in ix
    ]
    cubic = F.to_sympy(DomainMatrix(ev, (14, 14), F).det())
    assert cubic == 10
    return dict(
        Mayer_Vietoris_defects=aug,
        Ext1_M_from_k=ext,
        determinants=values,
        cubic_evaluation=int(cubic),
    )


def binary():
    names, old, k, y, gy, _ = prepare_pullbacks()
    w1, w2 = exceptional_pullback_pair(old, k, y, gy)
    branches = [y, gy, w1, w2]
    nbranch = ["Y", "gY", "W1", "W2"]
    lookup = dict(zip(names, old))
    cover = make_cover_function(names, old)
    for b in branches:
        kernel, data = cover(b)
        for v in branches + [k]:
            assert kernel.hom_dimension_to(v) + b.hom_dimension_to(v) == sum(
                lookup[s].hom_dimension_to(v) for s in data["cover_summands"]
            )
    p = qpa.MatrixModule.direct_sum(old[3:7])
    maps = [
        s.compose(next(f for f in m.hom_basis_to(k) if f.is_surjective))
        for s, m in zip(p.direct_sum_projections(), old[3:7])
    ]
    a = maps[0]
    for f in maps[1:]:
        a = a.add(f)
    inc = a.kernel_inclusion()

    def nontrivial(v):
        span = BinarySpan()
        for f in p.hom_basis_to(v):
            span.add(bit_vector(inc.compose(f)))
        choices = []
        for f in inc.source.hom_basis_to(v):
            if span.reduce(bit_vector(f)):
                span.add(bit_vector(f))
                choices.append(f)
        assert len(choices) == 1
        return choices[0]

    large = qpa.MatrixModule.direct_sum([p, y, gy])
    i, j, mirror_inclusion = large.direct_sum_inclusions()
    extension = (
        inc.compose(i)
        .add(nontrivial(y).compose(j))
        .add(nontrivial(gy).compose(mirror_inclusion))
        .cokernel()
    )
    z = truncation(old[13], 2)
    assert extension.isomorphic_to(qpa.MatrixModule.direct_sum([p, z]))
    assert len(z.decompose()) == 1 and z.isomorphic_to(conjugate(z))
    cv = make_cover_function(names + ["Z"], old + [z])
    returns = {}
    for label, b in zip(nbranch[:2], branches[:2]):
        first, p1 = cv(b)
        second, p2 = cv(first)
        spl = split_multiplicity(b, second)
        assert spl["multiplicity"] == 1
        returns[label] = dict(
            first=p1["cover_summands"], second=p2["cover_summands"], retraction=spl
        )
    compatibility = {}
    for tag, labels, objs, want in [
        ("returning", ["Y", "gY"], [y, gy], [1, 0]),
        ("plane", ["W1", "W2"], [w1, w2], [1, 2, 0, 2, 0]),
    ]:
        n = names + labels
        ms = old + objs
        lookup = dict(zip(n, ms))
        cv = make_cover_function(n, ms)
        u = z
        result = []
        while u.dimension:
            prev = u
            u, pr = cv(u)
            labels = pr["cover_summands"]
            defect = (
                z.hom_dimension_to(prev)
                + z.hom_dimension_to(u)
                - sum(z.hom_dimension_to(lookup[s]) for s in labels)
            )
            result.append(dict(summands=labels, defect=defect))
            assert len(result) <= 5
        assert [a["defect"] for a in result] == want
        compatibility[tag] = result
    return dict(relative_returns=returns, extended_evaluations=compatibility)


if __name__ == "__main__":
    print(
        json.dumps(
            dict(qpa_rust=version("qpa-rust"), integral=universal(), gf2=binary()),
            indent=1,
        )
    )
