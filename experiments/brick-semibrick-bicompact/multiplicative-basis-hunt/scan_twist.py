"""Scalar twists of the identifications listed in a scan_ident.py output file.
python scan_twist.py IDENTFILE NPROC
For every identification with a positive-dimensional group of essential twists: one random twist
('generic') and one random twist of order two ('sign') and of order three ('cube'), over F_p."""
import sys, json, os, time
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
from multiprocessing import Pool
import numpy as np
import engine, twist

FN = sys.argv[1]; NP = int(sys.argv[2])


def work(args):
    n, r = args
    arrows = [tuple(a) for a in r['arrows']]
    paths, cong = twist.cong_of_row(r)
    td = twist.twist_data(arrows, paths, cong)
    out = []
    if td['e'] <= 0 and not td['torsion']:
        return out
    rng = np.random.default_rng(900000 + n)
    for kind in ('generic', 'sign', 'cube'):
        lam = twist.sample_twist(td, engine.PR, rng, kind)
        if lam is None:
            continue
        t0 = time.time()
        A = twist.twisted_algebra(arrows, paths, cong, lam)
        base = dict(row=n, arrows=arrows, paths=[list(p) for p in paths], merged=r['merged'], kind=kind,
                    e=td['e'], torsion=td['torsion'], lam=[[list(p), int(c)] for p, c in sorted(lam.items())],
                    dim=A.total_dim(), cartan=A.cartan())
        try:
            res = engine.classify(A)
        except Exception as ex:
            res = dict(status='ERROR', err=repr(ex))
        base.update(res)
        base['untwisted'] = r['status']
        base['sec'] = round(time.time() - t0, 3)
        out.append(base)
    return out


if __name__ == '__main__':
    rows = [json.loads(l) for l in open(FN)][1:]
    print(json.dumps(dict(source=os.path.basename(FN), prime=engine.PR, kinds=['generic', 'sign', 'cube'])), flush=True)
    with Pool(NP) as pool:
        for res in pool.imap_unordered(work, list(enumerate(rows)), chunksize=8):
            for r in res:
                print(json.dumps(r), flush=True)
