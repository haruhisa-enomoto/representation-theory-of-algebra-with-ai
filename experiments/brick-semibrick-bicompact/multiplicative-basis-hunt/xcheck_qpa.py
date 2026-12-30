"""Verify engine.e(g,g') against the QPA engine (lib.two_term_complexes_qpa) on monomial algebras
and on their quotients by identifications of parallel paths (rows with a 'merged' field).
python xcheck_qpa.py SCANFILE

The engine's Hom(P_j,P_i) is spanned by the paths from j to i of the quiver Q.  QPA uses
right modules, where Hom(e_v B, e_w B) = e_w B e_v.  So we feed QPA the opposite bound
quiver: then engine's P_j is QPA's e_j B and the path (a_1,...,a_m) of Q from j to i is
the QPA element a_m' * ... * a_1' of e_i B e_j.  The same random points are used on both sides.
"""
import sys, json, random
sys.path.insert(0, '.')
import qpa
from lib.two_term_complexes_qpa import two_term_shifted_hom_dimension
import engine

def qpa_opposite(arrows, paths, field, classes=None):
    na = len(arrows)
    names = ['a%d' % a for a in range(na)]
    Q = qpa.Quiver(['0', '1', '2'], [(str(t), str(s), names[a]) for a, (s, t) in enumerate(arrows)])
    kQ = qpa.PathAlgebra(field, Q)
    gen = [kQ.generator(n) for n in names]
    def elem(p):          # Q-path p (tuple of arrows in order of traversal) as an element of the opposite algebra
        x = gen[p[-1]]
        for a in reversed(p[:-1]):
            x = x * gen[a]
        return x
    nonzero = set((a,) for a in range(na)) | set(paths)
    rels = []
    for p in sorted(nonzero):
        for a in range(na):
            if arrows[p[-1]][1] != arrows[a][0]:
                continue
            q = p + (a,)
            if q not in nonzero and (len(q) == 2 or q[1:] in nonzero):
                rels.append(elem(q))
    for x, rep in sorted((classes or {}).items()):
        rels.append(elem(x) - elem(rep))
    B = kQ.quotient(rels) if rels else kQ
    genB = [B.generator(n) for n in names]
    def elemB(p):
        x = genB[p[-1]]
        for a in reversed(p[:-1]):
            x = x * genB[a]
        return x
    zeroB = genB[0] - genB[0]
    return B, elemB, zeroB

def qpa_presentation(B, zeroB, elem, A, g, field):
    """sum of scaled unit-entry maps: QPA's homomorphism_of_projectives_from_matrix (0.2.1)
    rejects entries with a coefficient other than one, so each basis path enters with
    coefficient one in a matrix that is zero elsewhere, and is scaled as a homomorphism."""
    f = A.point(g)
    src = [j for j in range(3) for _ in range(-g[j])]
    rng = [i for i in range(3) for _ in range(g[i])]
    rowkeys = [(i, p) for i in range(3) for p in range(max(g[i], 0))]
    colkeys = [(j, q) for j in range(3) for q in range(max(-g[j], 0))]
    sv = [j + 1 for j in src]
    rv = [i + 1 for i in rng]
    total = None
    for ri, (i, p) in enumerate(rowkeys):
        for ci, (j, q) in enumerate(colkeys):
            if (i, j) not in f:
                continue
            for t, path in enumerate(A.basis[i, j]):
                c = int(f[i, j][t, p, q])
                if c == 0:
                    continue
                mat = [[zeroB for _ in colkeys] for _ in rowkeys]
                mat[ri][ci] = elem(path)
                h = B.homomorphism_of_projectives_from_matrix(mat, sv, rv).scale(field.element(c))
                total = h if total is None else total + h
    if total is None:
        mat = [[zeroB for _ in colkeys] for _ in rowkeys]
        total = B.homomorphism_of_projectives_from_matrix(mat, sv, rv)
    return total


if __name__ == '__main__':
    field = qpa.Field.prime(engine.PR)
    rows = [json.loads(l) for l in open(sys.argv[1])][1:]
    random.seed(7)
    sample = random.sample([r for r in rows if r['status'] == 'finite'], 6) + random.sample([r for r in rows if r['status'] == 'E-infinite'], 6)
    ws = [g for g in engine.box_weights(3, 2) if any(a > 0 for a in g) and any(a < 0 for a in g)]
    bad = tot = 0
    for r in sample:
        arrows = [tuple(a) for a in r['arrows']]
        paths = [tuple(p) for p in r['paths']]
        classes = {tuple(x): tuple(c[0]) for c in r.get('merged', []) for x in c[1:]}
        A = engine.monomial_algebra(arrows, paths, classes=classes or None)
        B, elem, zeroB = qpa_opposite(arrows, paths, field, classes=classes)
        random.shuffle(ws)
        pres = {}
        for g in ws[:6]:
            pres[g] = qpa_presentation(B, zeroB, elem, A, g, field)
        for g in ws[:6]:
            for gp in ws[:6]:
                e1 = A.e(g, gp)
                e2 = two_term_shifted_hom_dimension(pres[g], pres[gp])
                tot += 1
                if e1 != e2:
                    bad += 1
                    print('MISMATCH', arrows, paths, g, gp, e1, e2)
    print('algebras', len(sample), 'pairs', tot, 'mismatches', bad)
