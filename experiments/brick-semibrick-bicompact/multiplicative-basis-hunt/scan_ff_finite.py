"""Small-characteristic rerun of the algebras that a large-prime scan found finite.
python scan_ff_finite.py FILE P K NPROC
FILE: output of scan_mono.py or scan_ident.py.  Every row with status 'finite' is decided again over
GF(P^K) by engine_ff.classify.  (An uncovered weight with a certificate over the integers is not rigid
in any characteristic, so the other rows need no rerun.)"""
import sys, json, os, time
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
from multiprocessing import Pool
import engine, engine_ff

FN = sys.argv[1]; P = int(sys.argv[2]); K = int(sys.argv[3]); NP = int(sys.argv[4])
FIELD = engine_ff.ZechField(P, K)


def work(r):
    t0 = time.time()
    arrows = [tuple(a) for a in r['arrows']]
    paths = [tuple(p) for p in r['paths']]
    classes = {tuple(p): tuple(c[0]) for c in r['merged'] for p in c[1:]} if 'merged' in r else None
    A = engine_ff.Algebra(engine.monomial_algebra(arrows, paths, classes=classes), FIELD)
    out = {k: r[k] for k in ('q', 'arrows', 'paths', 'merged', 'cover_dim', 'dim', 'cartan') if k in r}
    assert A.cartan() == r['cartan']
    try:
        res = engine_ff.classify(A)
    except Exception as ex:
        res = dict(status='ERROR', err=repr(ex))
    out.update(res)
    out['large_prime_chambers'] = r['chambers']
    out['sec'] = round(time.time() - t0, 3)
    return out


if __name__ == '__main__':
    rows = []
    with open(FN) as fh:
        for l in fh:
            r = json.loads(l)
            if r.get('status') == 'finite':
                rows.append(r)
    print(json.dumps(dict(source=os.path.basename(FN), field=[P, K], finite_rows=len(rows),
                          stages=[[x, c] for x, c in engine.STAGES], final_box=engine.FINAL_BOX)), flush=True)
    with Pool(NP) as pool:
        for r in pool.imap_unordered(work, rows, chunksize=16):
            print(json.dumps(r), flush=True)
