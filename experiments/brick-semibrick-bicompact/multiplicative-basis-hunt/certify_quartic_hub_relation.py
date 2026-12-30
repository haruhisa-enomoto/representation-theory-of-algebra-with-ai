"""Uniform rational fans attached to U²=UV+λV² on a one-turn doubled line."""

from functools import lru_cache
from collections import defaultdict
import numpy as np
import sympy as sp
import flint
import qpa_bridge
import engine
import certify

certify.LOOPLESS_FLINT = flint
arrows = [(1, 0), (0, 1), (0, 2), (2, 0)]
a, b, c, d = range(4)
u = (b, a)
v = (c, d)
L = sp.symbols("l")


def family(resonant=False):
    rules = {(d, b): [], u * 2: [(1, u + v), ((-1 if resonant else L), v * 2)]}
    if resonant:
        rules[(d, c) * 2] = []
    else:
        rules[(d,) + v * 2] = []
        rules[u + v * 2] = []

    @lru_cache(None)
    def normal(w):
        for pat in rules:
            for i in range(len(w) - len(pat) + 1):
                if w[i : i + len(pat)] == pat:
                    return tuple(sorted(reduce_at(w, pat, i).items()))
        return ((w, 1),)

    def reduce_at(w, pat, i):
        D = defaultdict(lambda: 0)
        for q, rep in rules[pat]:
            for word, coef in normal(w[:i] + rep + w[i + len(pat) :]):
                D[word] += q * coef
        return {k: sp.expand(v) for k, v in D.items() if sp.expand(v) != 0}

    for h in rules:
        for k in rules:
            for j in range(len(h)):
                n = min(len(h) - j, len(k))
                if h[j : j + n] != k[:n]:
                    continue
                w = h + k[n:]
                assert reduce_at(w, h, 0) == reduce_at(w, k, j), (w, h, k, j)
    basis = {(i, j): [] for i in range(3) for j in range(3)}
    for i in range(3):
        basis[i, i].append(("e", i))
    frontier = []
    for i in range(4):
        frontier.append((i,))
    for level in range(20):
        new = []
        for w in frontier:
            if normal(w) != ((w, 1),):
                continue
            i, j = arrows[w[-1]][1], arrows[w[0]][0]
            basis[i, j].append(w)
            for q in range(4):
                if arrows[q][0] == i:
                    new.append(w + (q,))
        frontier = new
        if not frontier:
            break
    assert not frontier
    blocks = [[len(basis[i, j]) for j in range(3)] for i in range(3)]
    assert sum(map(sum, blocks)) == (29 if resonant else 30)
    out = [engine.Algebra(3, blocks, {}, seed=20261125) for q in (1, -1, 0)]
    for key in out[0].M:
        z, y, x = key
        for i, P in enumerate(basis[z, y]):
            for j, Q in enumerate(basis[y, x]):
                result = (
                    ((Q, 1),)
                    if P[0] == "e"
                    else ((P, 1),)
                    if Q[0] == "e"
                    else normal(Q + P)
                )
                for w, coef in result:
                    assert sp.degree(coef, L) in (0, 1)
                    pos = basis[z, x].index(w)
                    coef = sp.sympify(coef)
                    for M, lam in zip(out, (1, -1, 0)):
                        M.M[key][i, j, pos] = int(coef.subs(L, lam)) % engine.PR
    for lam in (1, -1, 0):
        relations = [
            [(1, pat)]
            + [
                (-int(sp.sympify(coef).subs(L, lam)), word)
                for coef, word in rhs
                if sp.sympify(coef).subs(L, lam) != 0
            ]
            for pat, rhs in rules.items()
        ]
        _, info = qpa_bridge.build(arrows, relations)
        assert info["cartan"] == blocks
    return out


def check_resonant_quotient():
    from certify_residual_endpoint_tables import verify_rational_table

    rel = [[(1, (d, b))], [(1, u * 2), (-1, u + v), (1, v * 2)]]
    A, info = qpa_bridge.build(arrows, rel)
    assert info["dim"] == 34
    verify_rational_table(A, rel)
    soc = []
    for i in range(3):
        for j in range(3):
            words = A.basis[i, j]
            if not words:
                continue
            mats = []
            for arrow, (p, q) in enumerate(arrows):
                idx = A.basis[q, p].index((arrow,))
                if p == i:
                    mats.append(A.M[q, i, j][idx, :, :].T)
                if q == j:
                    mats.append(A.M[i, j, p][:, idx, :].T)
            m = np.vstack(mats)
            m = sp.Matrix(np.where(m > engine.PR // 2, m - engine.PR, m).tolist())
            for col in m.nullspace():
                soc.append([(int(x), words[n]) for n, x in enumerate(col) if x])
    assert soc == [[(1, (a,) + u * 2 + v + (c,))]], soc
    proof = certify.pencil(A, (0, -1, 1), np.random.default_rng(732), 0)
    assert proof["ok"]
    rel = rel + soc
    B, sub = qpa_bridge.build(arrows, rel)
    assert sub["dim"] == 33
    verify_rational_table(B, rel)
    from certify_residual_endpoint_tables import classify_table

    finite = classify_table(B, 20310700)
    assert finite["result"] == "finite"
    return [
        {
            "label": "unrestricted resonance",
            "dimension": 34,
            "result": "missing",
            "weight": [0, -1, 1],
            "pencil_seed": 732,
            "pencil": proof,
            "socle": soc,
        },
        {"label": "resonance modulo socle", "dimension": 33, **finite},
    ]


def run():
    from certify_endpoint_overlap_parameter import parameter_cover
    from certify_residual_endpoint_tables import emit

    records = []
    for resonant, label, dimension in [
        (False, "completed coefficient family", 30),
        (True, "resonance with square-zero z corner", 29),
    ]:
        cover = parameter_cover(*family(resonant))
        records.append({"label": label, "dimension": dimension, **cover})
    emit("one-turn-quartic-hub-relation", records + check_resonant_quotient())


if __name__ == "__main__":
    run()
