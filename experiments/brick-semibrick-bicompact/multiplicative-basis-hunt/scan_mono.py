"""Exhaustive scan of monomial algebras with three vertices.
python scan_mono.py DMIN DMAX NPROC [QUIVERS]
QUIVERS: optional comma-separated indices into enum_mono.quivers() restricting the scan
One JSON line per algebra (up to isomorphism and opposition) of dimension in [DMIN, DMAX]."""
import sys, json, os, time
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
from multiprocessing import Pool
import enum_mono, engine

DMIN = int(sys.argv[1]); DMAX = int(sys.argv[2]); NP = int(sys.argv[3])
ONLY = set(int(t) for t in sys.argv[4].split(',')) if len(sys.argv) > 4 else None
# HUNT_LMAX=3 HUNT_ONLY_TOP=1 scans the quivers having a vertex with exactly three loops (not covered at LMAX=2)
enum_mono.LMAX = int(os.environ.get('HUNT_LMAX', enum_mono.LMAX))
ONLY_TOP = os.environ.get('HUNT_ONLY_TOP') == '1'


def jobs():
    for qi, q in enumerate(enum_mono.quivers()):
        if ONLY is not None and qi not in ONLY:
            continue
        if ONLY_TOP and max(q[0]) < enum_mono.LMAX:
            continue
        A = enum_mono.arrows_of(q)
        if 3 + len(A) > DMAX:
            continue
        for key in enum_mono.enumerate_algebras(q, DMAX):
            d = 3 + len(A) + len(key)
            if d >= DMIN:
                yield (qi, q, key)


def work(job):
    qi, q, key = job
    arrows = enum_mono.arrows_of(q)
    t0 = time.time()
    A = engine.monomial_algebra(arrows, key)
    base = dict(q=qi, arrows=arrows, paths=[list(p) for p in key], dim=A.total_dim(), cartan=A.cartan(),
                maxlen=max([len(p) for p in key], default=1))
    try:
        res = engine.classify(A)
    except Exception as ex:
        res = dict(status='ERROR', err=repr(ex))
    base.update(res)
    base['calls'] = A.ncalls
    base['sec'] = round(time.time() - t0, 3)
    return base


if __name__ == '__main__':
    print(json.dumps(dict(dmin=DMIN, dmax=DMAX, quivers=sorted(ONLY) if ONLY else 'all', lmax=enum_mono.LMAX, only_top=ONLY_TOP, stages=[[x, c] for x, c in engine.STAGES],
                          final_box=engine.FINAL_BOX, prime=engine.PR)), flush=True)
    with Pool(NP) as pool:
        for r in pool.imap_unordered(work, jobs(), chunksize=4):
            print(json.dumps(r), flush=True)
