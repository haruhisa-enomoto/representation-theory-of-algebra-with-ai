"""Class B with W spanned by small-integer subdiagonal vectors (special, non-generic members).
python smallint.py h1 h2 njobs nproc"""
import sys, json, os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
from multiprocessing import Pool
import numpy as np, probe
h1, h2, NJ, NP = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
h = h1 + h2
POS = [(a + 1, a) for a in range(h1 - 1)] + [(h1 + a + 1, h1 + a) for a in range(h2 - 1)]
ST1, ST2 = probe.staircases(h1), probe.staircases(h2)

def work(seed):
    rng = np.random.default_rng(seed)
    w = int(rng.integers(1, len(POS) + 1))
    vecs = [np.ones(len(POS), dtype=np.int64)] if rng.random() < 0.5 else []
    while len(vecs) < w:
        vecs.append(rng.integers(-1, 3, size=len(POS)))
    I1 = ST1[rng.integers(len(ST1))]; I2 = ST2[rng.integers(len(ST2))]
    gens = []
    for v in vecs:
        m = np.zeros((h, h), dtype=np.int64)
        for (r, c), val in zip(POS, v):
            m[r, c] = val
        if m.any(): gens.append(m)
    gens += [probe.unit(h, r, c) for (r, c) in I1] + [probe.unit(h, h1 + r, h1 + c) for (r, c) in I2]
    N = probe.generated_algebra(gens, h)
    mats = [np.eye(h, dtype=np.int64)] + [b.reshape(h, h) for b in N]
    P = probe.Problem(h1, h2, mats)
    base = dict(seed=seed, dim=len(mats), W=[[int(t) for t in v] for v in vecs], I1=str(sorted(I1)), I2=str(sorted(I2)))
    bad = probe.x1_ok(P)
    if bad: return dict(status='E-infinite', witness=bad, dim=len(mats))
    f = probe.box_failures(P, 3)
    if f: return dict(status='E-infinite', witness=f[0], dim=len(mats))
    res = probe.close_chambers(P, max_ch=300, norm_cap=30)
    if res['closed']:
        return dict(base, status='finite', chambers=res['chambers'], maxray=max(res['rays'], key=sum))
    f = probe.box_failures(P, 5)
    return dict(base, status='E-infinite' if f else 'CANDIDATE', witness=f[:1], reason=res['reason'],
                chambers=res['chambers'], open_walls=res['open_walls'][:3], maxray=max(res['rays'], key=sum))

if __name__ == '__main__':
    print(json.dumps(dict(family=[h1, h2], jobs=NJ)), flush=True)
    with Pool(NP) as pool:
        for r in pool.imap_unordered(work, range(NJ), chunksize=8):
            print(json.dumps(r), flush=True)
