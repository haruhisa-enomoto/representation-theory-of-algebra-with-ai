"""Verify engine_ff against the QPA engine over GF(2^16), GF(3^10), GF(5^7) at identical points.
Same conventions as xcheck_qpa.py (opposite bound quiver on the QPA side)."""
import sys, json, random
sys.path.insert(0, '.')
import qpa
from lib.two_term_complexes_qpa import two_term_shifted_hom_dimension
import engine, engine_ff, xcheck_qpa


def presentation(B, zeroB, elem, A, g, K):
    f = A.point(g)
    rowkeys = [(i, p) for i in range(3) for p in range(max(g[i], 0))]
    colkeys = [(j, q) for j in range(3) for q in range(max(-g[j], 0))]
    sv = [j + 1 for j, _ in colkeys]
    rv = [i + 1 for i, _ in rowkeys]
    total = None
    for ri, (i, p) in enumerate(rowkeys):
        for ci, (j, q) in enumerate(colkeys):
            if (i, j) not in f:
                continue
            for t, path in enumerate(A.basis[i, j]):
                c = int(f[i, j][t, p, q])
                if c == A.F.Z:
                    continue
                mat = [[zeroB for _ in colkeys] for _ in rowkeys]
                mat[ri][ci] = elem(path)
                h = B.homomorphism_of_projectives_from_matrix(mat, sv, rv).scale(
                    K.element_from_coefficients(A.F.coefficients(c)))
                total = h if total is None else total + h
    if total is None:
        mat = [[zeroB for _ in colkeys] for _ in rowkeys]
        total = B.homomorphism_of_projectives_from_matrix(mat, sv, rv)
    return total


if __name__ == '__main__':
    rows = [json.loads(l) for l in open(sys.argv[1])][1:]
    for (p, k) in ((2, 16), (3, 10), (5, 7)):
        K = qpa.Field.extension(p, k)
        assert list(K.conway_polynomial) == engine_ff.CONWAY[p, k], (p, k, K.conway_polynomial)
        Fd = engine_ff.ZechField(p, k)
        random.seed(11 + p)
        sample = random.sample([r for r in rows if r['status'] == 'finite'], 4) + random.sample(
            [r for r in rows if r['status'] == 'E-infinite'], 4)
        ws = [g for g in engine.box_weights(3, 2) if any(a > 0 for a in g) and any(a < 0 for a in g)]
        bad = tot = 0
        for r in sample:
            arrows = [tuple(a) for a in r['arrows']]
            paths = [tuple(q) for q in r['paths']]
            classes = {tuple(x): tuple(c[0]) for c in r.get('merged', []) for x in c[1:]}
            base = engine.monomial_algebra(arrows, paths, classes=classes or None)
            A = engine_ff.Algebra(base, Fd)
            B, elem, zeroB = xcheck_qpa.qpa_opposite(arrows, paths, K, classes=classes)
            random.shuffle(ws)
            pres = {g: presentation(B, zeroB, elem, A, g, K) for g in ws[:5]}
            for g in ws[:5]:
                for gp in ws[:5]:
                    e1 = A.corank_at(g, gp)
                    e2 = two_term_shifted_hom_dimension(pres[g], pres[gp])
                    tot += 1
                    if e1 != e2:
                        bad += 1
                        print('MISMATCH', (p, k), arrows, paths, g, gp, e1, e2)
        print('GF(%d^%d)' % (p, k), 'algebras', len(sample), 'pairs', tot, 'mismatches', bad)
