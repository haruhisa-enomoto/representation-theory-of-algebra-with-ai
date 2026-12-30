"""The scans of scan_mono.py and scan_ident.py over GF(p^k), p small.
python scan_ff.py KIND P K DMIN DMAX NPROC     KIND = mono | ident
For 'ident', DMIN and DMAX bound the dimension of the monomial cover."""
import sys, json, os, time
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
from multiprocessing import Pool
import enum_mono, enum_ident, engine, engine_ff

KIND = sys.argv[1]; P = int(sys.argv[2]); K = int(sys.argv[3])
DMIN = int(sys.argv[4]); DMAX = int(sys.argv[5]); NP = int(sys.argv[6])
FIELD = engine_ff.ZechField(P, K)


def jobs():
    for qi, q in enumerate(enum_mono.quivers()):
        A = enum_mono.arrows_of(q)
        if 3 + len(A) > DMAX:
            continue
        for key in enum_mono.enumerate_algebras(q, DMAX):
            if 3 + len(A) + len(key) >= DMIN:
                yield (qi, q, key)


def one(arrows, key, cong, qi):
    t0 = time.time()
    classes = {p: c[0] for c in cong for p in c[1:]} if cong else None
    base_alg = engine.monomial_algebra(arrows, key, classes=classes)
    A = engine_ff.Algebra(base_alg, FIELD)
    base = dict(q=qi, arrows=arrows, paths=[list(p) for p in key], dim=A.total_dim(), cartan=A.cartan())
    if cong:
        base['merged'] = [[list(p) for p in c] for c in cong if len(c) > 1]
        base['cover_dim'] = 3 + len(arrows) + len(key)
    try:
        res = engine_ff.classify(A)
    except Exception as ex:
        res = dict(status='ERROR', err=repr(ex))
    base.update(res)
    base['calls'] = A.ncalls
    base['sec'] = round(time.time() - t0, 3)
    return base


def work(job):
    qi, q, key = job
    arrows = enum_mono.arrows_of(q)
    if KIND == 'mono':
        return [one(arrows, key, None, qi)]
    return [one(arrows, key, cong, qi) for cong in enum_ident.identifications(q, key)]


if __name__ == '__main__':
    print(json.dumps(dict(kind=KIND, field=[P, K], dmin=DMIN, dmax=DMAX, lmax=enum_mono.LMAX,
                          stages=[[x, c] for x, c in engine.STAGES], final_box=engine.FINAL_BOX)), flush=True)
    with Pool(NP) as pool:
        for rows in pool.imap_unordered(work, jobs(), chunksize=4):
            for r in rows:
                print(json.dumps(r), flush=True)
