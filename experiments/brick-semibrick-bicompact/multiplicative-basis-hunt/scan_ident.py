"""Exhaustive scan of the nontrivial identifications of parallel paths in monomial algebras.
python scan_ident.py DMIN DMAX NPROC
Monomial covers (three vertices, up to isomorphism and opposition) of dimension in [DMIN, DMAX];
one JSON line per identification up to the symmetries of the cover."""
import sys, json, os, time
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
from multiprocessing import Pool
import enum_mono, enum_ident, engine

DMIN = int(sys.argv[1]); DMAX = int(sys.argv[2]); NP = int(sys.argv[3])


def jobs():
    for qi, q in enumerate(enum_mono.quivers()):
        A = enum_mono.arrows_of(q)
        if 3 + len(A) > DMAX:
            continue
        for key in enum_mono.enumerate_algebras(q, DMAX):
            if 3 + len(A) + len(key) >= DMIN:
                yield (qi, q, key)


def work(job):
    qi, q, key = job
    arrows = enum_mono.arrows_of(q)
    out = []
    for cong in enum_ident.identifications(q, key):
        t0 = time.time()
        classes = {p: c[0] for c in cong for p in c[1:]}
        A = engine.monomial_algebra(arrows, key, classes=classes)
        base = dict(q=qi, arrows=arrows, paths=[list(p) for p in key],
                    merged=[[list(p) for p in c] for c in cong if len(c) > 1],
                    cover_dim=3 + len(arrows) + len(key), dim=A.total_dim(), cartan=A.cartan())
        try:
            res = engine.classify(A)
        except Exception as ex:
            res = dict(status='ERROR', err=repr(ex))
        base.update(res)
        base['calls'] = A.ncalls
        base['sec'] = round(time.time() - t0, 3)
        out.append(base)
    return out


if __name__ == '__main__':
    print(json.dumps(dict(cover_dmin=DMIN, cover_dmax=DMAX, lmax=enum_mono.LMAX,
                          stages=[[x, c] for x, c in engine.STAGES], final_box=engine.FINAL_BOX,
                          prime=engine.PR)), flush=True)
    with Pool(NP) as pool:
        for rows in pool.imap_unordered(work, jobs(), chunksize=4):
            for r in rows:
                print(json.dumps(r), flush=True)
