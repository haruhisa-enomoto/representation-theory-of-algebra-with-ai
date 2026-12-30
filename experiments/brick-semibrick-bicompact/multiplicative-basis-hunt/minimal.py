"""python minimal.py NPROC FILE...   Among the monomial algebras of scan_mono.py output files that are
not 'finite', select those all of whose quotients by one maximal nonzero path are 'finite'
(a necessary condition for all proper quotients to be brick-finite).  One JSON line each."""
import sys, json, os
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
from multiprocessing import Pool
import engine


def quotients(arrows, paths):
    na = len(arrows)
    allp = [(a,) for a in range(na)] + paths
    pset = set(allp)
    out = []
    for p in allp:
        if any((p + (a,)) in pset or ((a,) + p) in pset for a in range(na)):
            continue
        if len(p) > 1:
            out.append((arrows, [q for q in paths if q != p]))
        else:
            keep = [a for a in range(na) if a != p[0]]
            ren = {a: n for n, a in enumerate(keep)}
            out.append(([arrows[a] for a in keep], [tuple(ren[a] for a in q) for q in paths]))
    return out


def work(r):
    arrows = [tuple(a) for a in r['arrows']]
    paths = [tuple(p) for p in r['paths']]
    for qa, qp in quotients(arrows, paths):
        res = engine.classify(engine.monomial_algebra(qa, qp))
        if res['status'] != 'finite':
            return None
    return r


if __name__ == '__main__':
    NP = int(sys.argv[1])
    rows = []
    for fn in sys.argv[2:]:
        for l in open(fn):
            r = json.loads(l)
            if r.get('status') in ('E-infinite', 'CANDIDATE'):
                rows.append(r)
    with Pool(NP) as pool:
        for r in pool.imap_unordered(work, rows, chunksize=16):
            if r is not None:
                print(json.dumps({k: r[k] for k in ('dim', 'arrows', 'paths', 'cartan', 'status', 'witness', 'coranks', 'tits', 'chambers') if k in r}), flush=True)
