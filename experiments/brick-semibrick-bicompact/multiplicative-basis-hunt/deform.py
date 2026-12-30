"""Flat deformations of monomial algebras by adding parallel nonzero paths to the zero relations.
python deform.py FILE NPROC [NRANDOM]
FILE: JSON lines with 'arrows' and 'paths' (for instance the output of minimal.py).
For a monomial algebra with minimal zero paths r_1..r_s, a deformation replaces r_i = 0 by
r_i = sum_p c_{i,p} p over a chosen set of nonzero paths p of length >= 2 parallel to r_i, with
random coefficients in F_p.  It is kept when the quotient (computed by QPA) has the dimension
of the monomial algebra.  Tested: every single term, every pair of terms, and NRANDOM random
subsets (each term with probability 1/2), plus all terms at once."""
import sys, json, os, itertools, time
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
from multiprocessing import Pool
import numpy as np
import engine, qpa_bridge

FN = sys.argv[1]; NP = int(sys.argv[2]); NRANDOM = int(sys.argv[3]) if len(sys.argv) > 3 else 60


def plans(arrows, paths, seed):
    rels = qpa_bridge.monomial_relations(arrows, paths)
    ends = lambda p: (arrows[p[0]][0], arrows[p[-1]][1])
    terms = [(ri, p) for ri, r in enumerate(rels) for p in paths if ends(p) == ends(r)]
    rng = np.random.default_rng(seed)
    out = [('single', (t,)) for t in terms]
    out += [('pair', c) for c in itertools.combinations(terms, 2)]
    for _ in range(NRANDOM):
        sub = tuple(t for t in terms if rng.random() < 0.5)
        if len(sub) > 2:
            out.append(('random', sub))
    if len(terms) > 2:
        out.append(('all', tuple(terms)))
    return rels, terms, out


def work(args):
    n, r = args
    arrows = [tuple(a) for a in r['arrows']]
    paths = [tuple(p) for p in r['paths']]
    d0 = 3 + len(arrows) + len(paths)
    rels, terms, pl = plans(arrows, paths, 7000 + n)
    rng = np.random.default_rng(8000 + n)
    res = []
    for kind, sub in pl:
        coef = {t: int(rng.integers(2, engine.PR - 1)) for t in sub}
        relations = []
        for ri, rr in enumerate(rels):
            rel = [(1, rr)] + [(-coef[t], t[1]) for t in sub if t[0] == ri]
            relations.append(rel)
        t0 = time.time()
        A, info = qpa_bridge.build(arrows, relations, max_dim=d0)
        row = dict(base=n, kind=kind, terms=[[list(rels[ri]), list(p), coef[(ri, p)]] for ri, p in sub],
                   dim=info['dim'], flat=bool(A is not None and info['dim'] == d0))
        if row['flat']:
            row['cartan'] = info['cartan']
            try:
                row.update(engine.classify(A))
            except Exception as ex:
                row.update(status='ERROR', err=repr(ex))
        row['sec'] = round(time.time() - t0, 3)
        res.append(row)
    return n, len(terms), res


if __name__ == '__main__':
    rows = [json.loads(l) for l in open(FN)]
    print(json.dumps(dict(source=os.path.basename(FN), nrandom=NRANDOM, prime=engine.PR)), flush=True)
    with Pool(NP) as pool:
        for n, nt, res in pool.imap_unordered(work, list(enumerate(rows))):
            r = rows[n]
            print(json.dumps(dict(base=n, header=True, arrows=r['arrows'], paths=r['paths'], dim=r['dim'],
                                  base_status=r['status'], base_witness=r.get('witness'), nterms=nt)), flush=True)
            for x in res:
                print(json.dumps(x), flush=True)
