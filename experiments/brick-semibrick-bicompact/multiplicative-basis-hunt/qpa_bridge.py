"""Bound quiver algebras with arbitrary relations, through the QPA engine.

The quotient kQ/I is built by QPA over F_p (p = engine.PR); its canonical basis of normal-form
paths and the normal forms of all products of two basis paths give the structure constants
used by engine.Algebra.  Paths are tuples of arrow indices in order of traversal, and QPA's
product a*b is "a then b", so no opposite is involved here: the engine's block A[i][j] is
spanned by the basis paths from j to i, and its product of b in A[i2][i] with t in A[i][j]
is the QPA product t*b.
"""
import sys
sys.path.insert(0, '.')
import numpy as np
import qpa
import engine

_FIELD = qpa.Field.prime(engine.PR)


def build(arrows, relations, r=3, seed=20261125, max_dim=None, *, characteristic=None):
    """relations: list of relations, each a list of (coefficient, path) with path a tuple of arrow indices.
    Returns (engine.Algebra, info) or (None, info) when the quotient is not finite-dimensional,
    the ideal is not admissible (QPA's test; then the vertices are not the full set of primitive
    idempotents and the engine's conventions do not apply), or the dimension exceeds max_dim."""
    prime = engine.PR if characteristic is None else characteristic
    field = _FIELD if prime == engine.PR else qpa.Field.prime(prime)
    names = ['a%d' % a for a in range(len(arrows))]
    Q = qpa.Quiver([str(v) for v in range(r)], [(str(s), str(t), names[a]) for a, (s, t) in enumerate(arrows)])
    kQ = qpa.PathAlgebra(field, Q)
    gen = [kQ.generator(n) for n in names]

    def elem(p, G):
        x = G[p[0]]
        for a in p[1:]:
            x = x * G[a]
        return x

    rels = []
    for rel in relations:
        tot = None
        for c, p in rel:
            term = elem(p, gen)
            if c % prime != 1:
                term = term.scale_left(field.element(int(c) % prime))
            tot = term if tot is None else tot + term
        rels.append(tot)
    B = kQ.quotient(rels)
    fd = B.is_finite_dimensional
    fd = fd() if callable(fd) else fd
    if not fd:
        return None, dict(dim=None)
    adm = B.is_admissible
    if not (adm() if callable(adm) else adm):
        return None, dict(dim=None, admissible=False)
    d = B.dimension
    d = int(d() if callable(d) else d)
    if max_dim is not None and d > max_dim:
        return None, dict(dim=d)
    cb = B.canonical_basis()
    basis = {(i, j): [] for i in range(r) for j in range(r)}
    index = {}
    label = {}
    qel = {}
    for b in cb:
        er = b.external_representation
        er = er() if callable(er) else er
        (mon, coef), = er
        assert coef.representative == 1
        mon = tuple(mon)
        if len(mon) == 1 and mon[0] <= r:
            s = t = mon[0] - 1
            lab = ('e', s)
        else:
            lab = tuple(m - r - 1 for m in mon)
            s, t = arrows[lab[0]][0], arrows[lab[-1]][1]
        index[mon] = (t, s, len(basis[t, s]))
        basis[t, s].append(lab)
        qel[mon] = b
    blocks = [[len(basis[i, j]) for j in range(r)] for i in range(r)]
    A = engine.Algebra(r, blocks, {}, seed=seed)
    mons = {(i, j): [None] * blocks[i][j] for i in range(r) for j in range(r)}
    for mon, (t, s, n) in index.items():
        mons[t, s][n] = mon
    for i2 in range(r):
        for i in range(r):
            for j in range(r):
                M = A.M[i2, i, j]
                for bi, bm in enumerate(mons[i2, i]):
                    for ti, tm in enumerate(mons[i, j]):
                        prod = qel[tm] * qel[bm]
                        er = prod.external_representation
                        for mon, coef in (er() if callable(er) else er):
                            tt, ss, u = index[tuple(mon)]
                            assert (tt, ss) == (i2, j)
                            M[bi, ti, u] = coef.representative % prime
    A.basis = basis
    return A, dict(dim=d, cartan=A.cartan())


def monomial_relations(arrows, paths):
    """the minimal zero paths of the monomial algebra with the given nonzero paths of length >= 2"""
    na = len(arrows)
    nonzero = set((a,) for a in range(na)) | set(tuple(p) for p in paths)
    out = []
    for p in sorted(nonzero):
        for a in range(na):
            if arrows[p[-1]][1] != arrows[a][0]:
                continue
            q = p + (a,)
            if q not in nonzero and (len(q) == 2 or q[1:] in nonzero):
                out.append(q)
    return out


if __name__ == '__main__':
    # preprojective algebra of type A3 (24 chambers) and a monomial cross-check against engine.monomial_algebra
    arrows = [(0, 1), (1, 0), (1, 2), (2, 1)]
    rel = [[(1, (0, 1))], [(1, (3, 2))], [(1, (1, 0)), (-1, (2, 3))]]
    A, info = build(arrows, rel)
    print('preprojective A3', info, engine.classify(A))
    arrows = [(1, 1), (2, 2), (0, 1), (2, 1)]
    paths = [(0, 0), (1, 3), (2, 0), (2, 0, 0)]
    A, info = build(arrows, [[(1, q)] for q in monomial_relations(arrows, paths)])
    A0 = engine.monomial_algebra(arrows, paths)
    print('dimension-11 deep example via QPA', info, engine.classify(A))
    print('                       via paths', A0.total_dim(), engine.classify(A0))
