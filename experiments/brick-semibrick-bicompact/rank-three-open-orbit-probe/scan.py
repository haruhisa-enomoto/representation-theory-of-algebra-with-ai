"""Random rank-3 'glued triangular' matrix algebras.
python scan.py n njobs seed0 nproc [dens]
Each job: random colouring of n ordered basis vectors into 3 nonempty classes,
random set of strictly-lower matrix units (density dens), plus a few linked
generators (random combinations of 2-3 units of one block).  A = k^3 + <gens>.
"""
import sys, json, os
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
from multiprocessing import Pool
import numpy as np
import gen

n = int(sys.argv[1]); NJ = int(sys.argv[2]); SEED0 = int(sys.argv[3]); NP = int(sys.argv[4])
DENS = float(sys.argv[5]) if len(sys.argv) > 5 else -1


def build(seed):
    rng = np.random.default_rng(seed)
    while True:
        col = rng.integers(0, 3, size=n)
        if len(set(col)) == 3:
            break
    # positions: reorder so that blocks are contiguous; order within global order kept
    order = sorted(range(n), key=lambda t: (col[t], t))      # new index -> old (global) index
    d = tuple(int((col == c).sum()) for c in range(3))
    new_of_old = {o: i for i, o in enumerate(order)}
    dens = DENS if DENS >= 0 else rng.uniform(0.2, 0.9)
    pairs = [(p, q) for p in range(n) for q in range(p)]      # old indices, p>q: strictly lower globally
    gens = []
    desc = []
    for (p, q) in pairs:
        if rng.random() < dens:
            gens.append(gen.unit(n, new_of_old[p], new_of_old[q]))
            desc.append((int(p), int(q)))
    nl = int(rng.integers(0, 4))
    links = []
    for _ in range(nl):
        (p0, q0) = pairs[rng.integers(len(pairs))]
        same = [(p, q) for (p, q) in pairs if col[p] == col[p0] and col[q] == col[q0]]
        k = int(min(len(same), rng.integers(2, 4)))
        pick = [same[t] for t in rng.choice(len(same), k, replace=False)]
        m = np.zeros((n, n), dtype=np.int64)
        for (p, q) in pick:
            m[new_of_old[p], new_of_old[q]] = rng.integers(1, gen.PR)
        gens.append(m)
        links.append([(int(p), int(q)) for (p, q) in pick])
    return d, gens, dict(col=[int(c) for c in col], units=desc, links=links, dens=round(float(dens), 2))


def work(seed):
    d, gens, info = build(seed)
    A = gen.Algebra(d, gens)
    base = dict(seed=seed, d=d, dimA=sum(A.dim.values()),
                cartan=[[A.dim[i, j] for j in range(3)] for i in range(3)])
    try:
        res = gen.classify(A, Xpre=2, Xpost=4, max_ch=300, norm_cap=24)
    except Exception as ex:                      # keep the batch alive, report
        res = dict(status='ERROR', err=repr(ex))
    out = dict(base, **res)
    if res['status'] in ('CANDIDATE', 'ERROR'):
        out['info'] = info
    return out


if __name__ == '__main__':
    print(json.dumps(dict(n=n, jobs=NJ, seed0=SEED0, dens=DENS)), flush=True)
    with Pool(NP) as pool:
        for r in pool.imap_unordered(work, range(SEED0, SEED0 + NJ)):
            print(json.dumps(r), flush=True)
