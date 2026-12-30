"""Corner lemma scan for two-leaf algebras at larger spokes.
For members with x=1 coverage, compute the Ext quivers of the two corner triples of every region
by the exact formula.  A triple is tame if its three undirected multiplicities are <=(1,1,1) or a
permutation of (2,0,0).  Members with a wild corner triple are then tested for coverage (box x<=3)
and, if covered there, for closure of the fan.     python corner_scan.py h1 h2 nsamples nproc"""
import sys, json, os, collections
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
from multiprocessing import Pool
h1, h2, NS, NP = (int(a) for a in sys.argv[1:5])
import numpy as np, probe
from probe import PR, rank
sys.argv = ['rand.py', str(h1), str(h2), '1', 'g', '1']
import rand
HS = (h1, h2)


def ext(mats, m, mp):
    rows = []
    for b in mats:
        v = [b[off + m[i]:off + h, off:off + mp[i]].flatten() for i, (h, off) in enumerate(((h1, 0), (h2, h1)))]
        rows.append(np.concatenate(v) % PR)
    M = np.array(rows, dtype=np.int64)
    tgt = sum(mp[i] * (HS[i] - m[i]) for i in range(2))
    return tgt - (rank(M.copy()) if M.size else 0)


def tame(p, q, r):
    """admissible: Dynkin or extended Dynkin on three vertices, or total three with a double edge
    (finite after one bisection of the double edge; the double edge must be one-sided)"""
    t = sorted((p, q, r))
    return t[2] <= 1 or t == [0, 0, 2] or t == [0, 1, 2]


def build(job):
    mode, seed = job
    rng = np.random.default_rng(seed)
    w = int(rng.integers(2, len(rand.POS) + 1))
    st1, st2 = probe.staircases(h1), probe.staircases(h2)
    I1 = st1[rng.integers(len(st1))]; I2 = st2[rng.integers(len(st2))]
    h = h1 + h2
    gens = []
    for j in range(w):
        if mode == 'int':
            v = rng.integers(-1, 3, size=len(rand.POS)) if j else np.ones(len(rand.POS), dtype=np.int64)
        else:
            v = rng.integers(1, PR, size=len(rand.POS), dtype=np.int64)
            if mode == 'mask' and j:
                v = v * (rng.random(len(rand.POS)) < 0.5)
        m = np.zeros((h, h), dtype=np.int64)
        for (r, c), val in zip(rand.POS, v):
            m[r, c] = val
        if m.any():
            gens.append(m)
    gens += [probe.unit(h, r, c) for (r, c) in I1] + [probe.unit(h, h1 + r, h1 + c) for (r, c) in I2]
    N = probe.generated_algebra(gens, h)
    return [np.eye(h, dtype=np.int64)] + [b.reshape(h, h) for b in N]


def work(job):
    mats = build(job)
    for m1 in range(h1 + 1):
        for m2 in range(h2 + 1):
            if (m1, m2) != (0, 0) and ext(mats, (m1, m2), (m1, m2)):
                return dict(job=job, status='x1-fail')
    worst = None
    pats = collections.Counter()
    for a1 in range(h1):
        for a2 in range(h2):
            c = {(e1, e2): (a1 + e1, a2 + e2) for e1 in (0, 1) for e2 in (0, 1)}
            E = lambda u, v: ext(mats, c[u], c[v])
            m1, m2 = E((1, 0), (0, 1)), E((0, 1), (1, 0))
            mid = m1 + m2
            if m1 and m2:
                mid = 99                      # two-sided Ext between the middle corners: not admissible
            low = (E((0, 0), (1, 0)), E((0, 0), (0, 1)), mid)
            up = (E((1, 0), (1, 1)), E((0, 1), (1, 1)), mid)
            back = E((1, 0), (0, 0)) + E((0, 1), (0, 0)) + E((1, 1), (1, 0)) + E((1, 1), (0, 1)) + E((1, 1), (0, 0))
            pats[low + up + (E((0, 0), (1, 1)), back)] += 1
            if not (tame(*low) and tame(*up)):
                worst = (a1, a2, low, up)
    out = dict(job=job, status='x1-ok', dim=len(mats), wild=worst, pats={str(k): v for k, v in pats.items()})
    if worst:
        P = probe.Problem(h1, h2, mats)
        f = probe.box_failures(P, 3)
        if f:
            out['wild_outcome'] = 'not covered at %s' % (f[0],)
        else:
            res = probe.close_chambers(P, max_ch=400, norm_cap=40)
            out['wild_outcome'] = 'COVERED, closed=%s chambers=%d' % (res['closed'], res['chambers'])
    return out


if __name__ == '__main__':
    jobs = [(mode, 31000 + k) for mode in ('int', 'gen', 'mask') for k in range(NS)]
    tot = collections.Counter(); pats = collections.Counter(); wild = []
    with Pool(NP) as pool:
        for r in pool.imap_unordered(work, jobs, chunksize=4):
            tot[r['status']] += 1
            if r['status'] == 'x1-ok':
                for k, v in r['pats'].items(): pats[k] += v
                if r['wild']:
                    wild.append(r); tot['wild-corner'] += 1
                    tot[r['wild_outcome'].split(',')[0].split(' at ')[0]] += 1
    print(json.dumps(dict(spokes=[h1, h2], totals=dict(tot))))
    print('patterns (lower p,q,r | upper p,q,r | e(00,11) | backward): regions')
    for k, v in sorted(pats.items(), key=lambda t: -t[1])[:40]:
        print('  ', k, v)
    for r in wild[:8]:
        print('WILD', r['job'], r['dim'], r['wild'], r['wild_outcome'])
