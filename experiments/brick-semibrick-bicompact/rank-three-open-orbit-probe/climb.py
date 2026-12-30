"""Local search toward the boundary between brick-finite and E-infinite rank-3 algebras.

python climb.py n nchains nsteps seed0 nproc

State: a colouring of n ordered basis vectors into 3 classes, a set of strictly
lower matrix units, and a set of two-unit links with coefficient one.
Score: smallest max-norm of a non-rigid primitive g (searched up to 5) for an
E-infinite algebra; 2 + chambers/200 (capped at 3) for a closed fan; 100 for a
candidate (no non-rigid g up to norm 5 and the fan does not close).
A move toggles one unit or one link; moves that do not lower the score are kept.
"""
import sys, json, os
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
from multiprocessing import Pool
import numpy as np
import gen

n, NCH, NST, SEED0, NP = (int(a) for a in sys.argv[1:6])
PAIRS = [(p, q) for p in range(n) for q in range(p)]


def algebra(col, units, links):
    order = sorted(range(n), key=lambda t: (col[t], t))
    new = {o: i for i, o in enumerate(order)}
    d = tuple(sum(1 for c in col if c == k) for k in range(3))
    gens = [gen.unit(n, new[p], new[q]) for (p, q) in sorted(units)]
    for (a, b) in sorted(links):
        m = gen.unit(n, new[a[0]], new[a[1]]) + gen.unit(n, new[b[0]], new[b[1]])
        gens.append(m)
    return gen.Algebra(d, gens)


def score(col, units, links):
    A = algebra(col, units, links)
    f = gen.box_failures(A, 2)
    if f:
        return float(max(map(abs, f[0]))), dict(status='E-infinite', witness=f[0])
    res = gen.close_fan(A, max_ch=200, norm_cap=20)
    if res['closed']:
        return 2 + min(res['chambers'], 200) / 200.0, dict(status='finite', chambers=res['chambers'])
    f = gen.box_failures(A, 5)
    if f:
        return float(max(map(abs, f[0]))), dict(status='E-infinite', witness=f[0], chambers=res['chambers'])
    return 100.0, dict(status='CANDIDATE', chambers=res['chambers'], reason=res['reason'])


def chain(seed):
    rng = np.random.default_rng(seed)
    while True:
        col = [int(c) for c in rng.integers(0, 3, size=n)]
        if len(set(col)) == 3:
            break
    units = set(pq for pq in PAIRS if rng.random() < 0.6)
    links = set()
    cur, info = score(col, units, links)
    best = (cur, info, sorted(units), sorted(links))
    for step in range(NST):
        u2, l2 = set(units), set(links)
        if rng.random() < 0.75:
            pq = PAIRS[rng.integers(len(PAIRS))]
            u2 ^= {pq}
        else:
            a = PAIRS[rng.integers(len(PAIRS))]
            same = [b for b in PAIRS if b != a and col[b[0]] == col[a[0]] and col[b[1]] == col[a[1]]]
            if not same:
                continue
            b = same[rng.integers(len(same))]
            l2 ^= {tuple(sorted((a, b)))}
        s, inf = score(col, u2, l2)
        if s >= cur:
            units, links, cur, info = u2, l2, s, inf
            if s > best[0]:
                best = (s, inf, sorted(units), sorted(links))
        if cur >= 100:
            break
    return dict(seed=seed, col=col, best=best[0], info=best[1], units=best[2], links=best[3],
                final=cur)


if __name__ == '__main__':
    print(json.dumps(dict(n=n, chains=NCH, steps=NST, seed0=SEED0)), flush=True)
    with Pool(NP) as pool:
        for r in pool.imap_unordered(chain, range(SEED0, SEED0 + NCH)):
            print(json.dumps(r), flush=True)
