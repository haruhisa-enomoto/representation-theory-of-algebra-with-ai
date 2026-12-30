"""Question from antigravity-664cbd6d: for B(C;k,H) with a one-dimensional second spoke,
does coverage of (2,1,2a+1) force rel(R_a)<=1?   python rel_test.py h nsamples nproc
Coordinates here are (x, m1, m2) with spokes (1,h): the weight tested is (2,1,2a+1)."""
import sys, json, os, collections
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
from multiprocessing import Pool
h, NS, NP = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
import numpy as np, probe
from probe import PR, rank
H = 1 + h
POS = [(1 + a + 1, 1 + a) for a in range(h - 1)]
DEEP = [(1 + r, 1 + c) for r in range(h) for c in range(h) if r - c >= 2]


def ext(mats, m, mp):
    rows = []
    for b in mats:
        v = [b[0 + m[0]:1, 0:mp[0]].flatten(), b[1 + m[1]:1 + h, 1:1 + mp[1]].flatten()]
        rows.append(np.concatenate(v) % PR)
    M = np.array(rows, dtype=np.int64)
    tgt = mp[0] * (1 - m[0]) + mp[1] * (h - m[1])
    return tgt - (rank(M.copy()) if M.size else 0)


def work(job):
    mode, seed = job
    rng = np.random.default_rng(seed)
    gens = []
    w = int(rng.integers(1, 4))
    for j in range(w):
        m = np.zeros((H, H), dtype=np.int64)
        for (r, c) in POS:
            if mode == 'int':
                m[r, c] = 1 if j == 0 else rng.integers(-1, 3)
            else:
                m[r, c] = rng.integers(1, PR) if (j == 0 or rng.random() < 0.6) else 0
        if mode == 'deep':
            for (r, c) in DEEP:
                if rng.random() < 0.5:
                    m[r, c] = rng.integers(1, PR)
        gens.append(m)
    for (r, c) in DEEP:                         # some deep units or deep combinations
        u = rng.random()
        if u < 0.25:
            gens.append(probe.unit(H, r, c))
        elif u < 0.35:
            (r2, c2) = DEEP[rng.integers(len(DEEP))]
            gens.append(probe.unit(H, r, c) + int(rng.integers(1, PR)) * probe.unit(H, r2, c2))
    gens = [g for g in gens if g.any()]
    N = probe.generated_algebra(gens, H)
    mats = [np.eye(H, dtype=np.int64)] + [b.reshape(H, H) for b in N]
    for m1 in range(2):
        for m2 in range(h + 1):
            if (m1, m2) != (0, 0) and ext(mats, (m1, m2), (m1, m2)):
                return None
    rels = [ext(mats, (0, a), (1, a + 1)) - 1 for a in range(h)]
    if max(rels) < 2:
        return dict(status='rel<=1')
    P = probe.Problem(1, h, mats)
    out = dict(status='rel>=2', dimN=len(mats) - 1, rels=rels, seed=seed, mode=mode, res=[])
    for a, r in enumerate(rels):
        if r >= 2:
            out['res'].append((a, r, P.e((2, 0, 2 * a + 1), (2, 0, 2 * a + 1)), P.e((2, 1, 2 * a + 1), (2, 1, 2 * a + 1))))
    return out


if __name__ == '__main__':
    jobs = [(mode, 7000000 + k) for mode in ('gen', 'int', 'deep') for k in range(NS)]
    c = collections.Counter(); hits = []
    with Pool(NP) as pool:
        for r in pool.imap_unordered(work, jobs, chunksize=16):
            if r is None:
                c['x1-fail'] += 1; continue
            c[r['status']] += 1
            if r['status'] == 'rel>=2':
                for (a, rr, e20, e21) in r['res']:
                    c[('rel', rr, 'e(2,0,2a+1)=0' if e20 == 0 else 'e(2,0,2a+1)>0', 'e(2,1,2a+1)=0' if e21 == 0 else 'e(2,1,2a+1)>0')] += 1
                    if e21 == 0:
                        hits.append(r)
    print(h, dict((str(k), v) for k, v in c.items()))
    for r in hits[:5]:
        print('COVERED (2,1,2a+1) with rel>=2:', r)
