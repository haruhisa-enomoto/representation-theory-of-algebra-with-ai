"""Parallel driver: python run.py h1 h2 [Xpre] [Xpost] [max_ch] [norm_cap]"""
import sys, json, os
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
from multiprocessing import Pool
import probe

h1, h2 = int(sys.argv[1]), int(sys.argv[2])
Xpre = int(sys.argv[3]) if len(sys.argv) > 3 else 3
Xpost = int(sys.argv[4]) if len(sys.argv) > 4 else 5
MAXCH = int(sys.argv[5]) if len(sys.argv) > 5 else 300
NORM = int(sys.argv[6]) if len(sys.argv) > 6 else 30
FAM = probe.family(h1, h2)


def work(idx):
    info, mats = FAM[idx]
    P = probe.Problem(h1, h2, mats)
    base = dict(idx=idx, dim=info['dim'], partition=str(info['partition']),
                I1=str(info['I1']), I2=str(info['I2']))
    bad = probe.x1_ok(P)
    if bad:
        return dict(base, status='E-infinite', witness=bad)
    f = probe.box_failures(P, Xpre)
    if f:
        return dict(base, status='E-infinite', witness=f[0])
    res = probe.close_chambers(P, max_ch=MAXCH, norm_cap=NORM)
    if res['closed']:
        return dict(base, status='finite', chambers=res['chambers'], nrays=len(res['rays']),
                    maxray=max(res['rays'], key=sum))
    f = probe.box_failures(P, Xpost)
    return dict(base, status='E-infinite' if f else 'CANDIDATE', witness=f[:1],
                reason=res['reason'], chambers=res['chambers'],
                open_walls=res['open_walls'][:3], maxray=max(res['rays'], key=sum))


if __name__ == '__main__':
    print(json.dumps(dict(family=[h1, h2], n=len(FAM), Xpre=Xpre, Xpost=Xpost,
                          max_ch=MAXCH, norm_cap=NORM)), flush=True)
    with Pool(16) as pool:
        for r in pool.imap_unordered(work, range(len(FAM))):
            print(json.dumps(r), flush=True)
