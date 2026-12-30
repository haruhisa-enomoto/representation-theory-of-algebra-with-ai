"""Verify the engine on algebras with general structure constants (deformations and twists)
against the QPA engine at identical points.
python xcheck_bridge.py DEFORMFILE BASEFILE [COUNT]
DEFORMFILE: output of deform.py; BASEFILE: the file of base algebras it was run on.
The engine algebra comes from qpa_bridge.build (bound quiver Q); the QPA side uses the opposite
bound quiver with every relation reversed, as in xcheck_qpa.py."""
import sys, json, random
sys.path.insert(0, '.')
import qpa
from lib.two_term_complexes_qpa import two_term_shifted_hom_dimension
import engine, qpa_bridge, xcheck_qpa


def opposite(arrows, relations, field):
    na = len(arrows)
    names = ['a%d' % a for a in range(na)]
    Q = qpa.Quiver(['0', '1', '2'], [(str(t), str(s), names[a]) for a, (s, t) in enumerate(arrows)])
    kQ = qpa.PathAlgebra(field, Q)
    gen = [kQ.generator(n) for n in names]

    def rev(p, G):
        x = G[p[-1]]
        for a in reversed(p[:-1]):
            x = x * G[a]
        return x

    rels = []
    for rel in relations:
        tot = None
        for c, p in rel:
            term = rev(p, gen)
            if c % engine.PR != 1:
                term = term.scale_left(field.element(int(c) % engine.PR))
            tot = term if tot is None else tot + term
        rels.append(tot)
    B = kQ.quotient(rels)
    genB = [B.generator(n) for n in names]
    return B, (lambda p: rev(p, genB)), genB[0] - genB[0], genB


def presentation(B, zeroB, elem, genB, A, g, field):
    """the engine's point at g as a QPA map.  Each matrix entry is first reduced to QPA's normal form in
    the opposite algebra; every normal-form monomial then enters as a unit-entry map scaled as a
    homomorphism (QPA 0.2.1 rejects matrix entries with a coefficient other than one)."""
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
            x = None
            for t, path in enumerate(A.basis[i, j]):
                c = int(f[i, j][t, p, q])
                if c:
                    term = elem(path).scale_left(field.element(c))
                    x = term if x is None else x + term
            if x is None:
                continue
            er = x.external_representation
            for mon, coef in (er() if callable(er) else er):
                m = genB[mon[0] - 4]
                for idx in mon[1:]:
                    m = m * genB[idx - 4]
                mat = [[zeroB for _ in colkeys] for _ in rowkeys]
                mat[ri][ci] = m
                h = B.homomorphism_of_projectives_from_matrix(mat, sv, rv).scale(coef)
                total = h if total is None else total + h
    if total is None:
        mat = [[zeroB for _ in colkeys] for _ in rowkeys]
        total = B.homomorphism_of_projectives_from_matrix(mat, sv, rv)
    return total


if __name__ == '__main__':
    field = qpa.Field.prime(engine.PR)
    rows = [json.loads(l) for l in open(sys.argv[1])][1:]
    bases = [json.loads(l) for l in open(sys.argv[2])]
    count = int(sys.argv[3]) if len(sys.argv) > 3 else 10
    flat = [r for r in rows if not r.get('header') and r.get('flat') and len(r['terms']) >= 2]
    random.seed(5)
    sample = random.sample(flat, min(count, len(flat)))
    ws = [g for g in engine.box_weights(3, 2) if any(a > 0 for a in g) and any(a < 0 for a in g)]
    bad = tot = 0
    for r in sample:
        b = bases[r['base']]
        arrows = [tuple(a) for a in b['arrows']]
        paths = [tuple(p) for p in b['paths']]
        rels = qpa_bridge.monomial_relations(arrows, paths)
        relations = [[(1, rr)] + [(-c, tuple(p)) for (r0, p, c) in r['terms'] if tuple(r0) == rr] for rr in rels]
        A, info = qpa_bridge.build(arrows, relations)
        if A is None:
            continue
        B, elem, zeroB, genB = opposite(arrows, relations, field)
        random.shuffle(ws)
        pres = {g: presentation(B, zeroB, elem, genB, A, g, field) for g in ws[:5]}
        for g in ws[:5]:
            for gp in ws[:5]:
                e1 = A.e(g, gp)
                e2 = two_term_shifted_hom_dimension(pres[g], pres[gp])
                tot += 1
                if e1 != e2:
                    bad += 1
                    print('MISMATCH', r['terms'], g, gp, e1, e2)
    print('deformed algebras', len(sample), 'pairs', tot, 'mismatches', bad)
