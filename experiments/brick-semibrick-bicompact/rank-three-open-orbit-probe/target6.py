"""Random triangular algebras with a common source E and leaves L (scalar), B (nonscalar),
aimed at two-spoke orthants of total dimension six with maps between the leaves.

python target6.py njobs seed0 nproc

Objects (L,B,E) with block sizes (1,dB,dE).  Generators: strictly lower triangular
elements of End(W_E) and End(W_B), row vectors in Hom(W_E,k)=H-part, matrices in
Hom(W_E,W_B)=K-part, and row vectors in Hom(W_B,k)=F-part (maps P_B -> P_L).
Only the orthant O = {g_L,g_B >= 0, g_E <= 0} is tested: coverage of a box of
integral weights and mutation closure inside O.
"""
import sys, json, os, itertools
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
from multiprocessing import Pool
import numpy as np
import gen
from probe import PR, rank

NJ, SEED0, NP = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
TOTALS = set(int(t) for t in sys.argv[4].split(',')) if len(sys.argv) > 4 else {6}
DLMAX = int(sys.argv[5]) if len(sys.argv) > 5 else 1
DEMAX = int(sys.argv[6]) if len(sys.argv) > 6 else 5
SG = (1, 1, -1)


def in_O(g):
    return all(s * t >= 0 for s, t in zip(SG, g))


def close_orthant(A, max_ch=300, K=10, norm_cap=30):
    eL, eB, eE = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    first = None
    for tot in range(0, 2 * K + 1):
        for a in range(tot + 1):
            vp = (a, tot - a, -1)
            if A.rigid(vp) and A.compatible(vp, eL) and A.compatible(vp, eB):
                first = vp
                break
        if first:
            break
    if not first:
        return dict(closed=False, reason='start', chambers=0, rays=[eL, eB], open_walls=[])
    start = frozenset([eL, eB, first])
    seen, queue, rays, open_walls = {start}, [start], set(start), []
    while queue:
        ch = queue.pop(0)
        for v in ch:
            u, w = [x for x in ch if x != v]
            if any(u[c] == 0 and w[c] == 0 for c in range(3)):
                continue
            found = None
            for tot in range(0, K + 1):
                for a in range(tot + 1):
                    b = tot - a
                    vp = tuple(a * u[c] + b * w[c] - v[c] for c in range(3))
                    if vp == v or not any(vp) or not in_O(vp) or max(map(abs, vp)) > norm_cap:
                        continue
                    if not A.rigid(vp):
                        continue
                    if A.compatible(vp, u) and A.compatible(vp, w):
                        found = vp
                        break
                if found:
                    break
            if not found:
                open_walls.append((u, w, v))
                continue
            rays.add(found)
            nch = frozenset([u, w, found])
            if nch not in seen:
                seen.add(nch)
                queue.append(nch)
                if len(seen) >= max_ch:
                    return dict(closed=False, reason='cap', chambers=len(seen), rays=sorted(rays),
                                open_walls=open_walls)
    return dict(closed=not open_walls, reason='done', chambers=len(seen), rays=sorted(rays),
                open_walls=open_walls)


def box_fail(A, X):
    dH, dK = A.dim[0, 2], A.dim[1, 2]
    pts = [(y, z, -x) for x in range(1, X + 1) for y in range(0, dH * x + 1) for z in range(0, dK * x + 1)]
    pts.sort(key=lambda g: (-g[2], g[0] + g[1]))
    for g in pts:
        if gen.primitive(g) and not A.rigid(g):
            return g
    return None


def nil_index(mats):
    """nilpotency index of a random combination of the given square matrices mod PR"""
    if not mats:
        return 1
    rng = np.random.default_rng(1)
    m = np.zeros_like(mats[0])
    for a in mats:
        m = (m + int(rng.integers(1, PR)) * a.astype(object)) % PR
    m = np.array(m, dtype=np.int64)
    p, k = m.copy(), 1
    while p.any():
        p = gen.mulmod(p, m)
        k += 1
    return k


def invariants(A):
    L, B, E = 0, 1, 2
    out = dict(dH=A.dim[L, E], dK=A.dim[B, E], dC=A.dim[E, E], dRB=A.dim[B, B], dRL=A.dim[L, L],
               dF=A.dim[L, B])
    # right action of rad C on K and H; left action of rad R_B on K; F.K inside H
    def right(i):          # matrices of basis of A_EE acting on A_iE (skip identity = echelon-first? use all, nil test handles)
        M = A.M[i, E, E]   # (t in A_iE, c in A_EE, u in A_iE)
        return [M[:, c, :] for c in range(M.shape[1])]
    def left(i, j):        # A_ii acting on A_ij
        M = A.M[i, i, j]
        return [M[b] for b in range(M.shape[0])]
    def radical(mats):
        # remove the scalar part: subtract trace/n multiples (identity acts as identity)
        res = []
        for m in mats:
            n = m.shape[0]
            if n == 0:
                continue
            tr = int(np.trace(m)) % PR
            lam = tr * pow(n, PR - 2, PR) % PR
            res.append((m - lam * np.eye(n, dtype=np.int64)) % PR)
        return res
    out['C_on_K'] = nil_index(radical(right(B)))
    out['C_on_H'] = nil_index(radical(right(L)))
    out['RB_on_K'] = nil_index(radical(left(B, E)))
    out['RL_on_H'] = nil_index(radical(left(L, E)))
    MF = A.M[L, B, E]
    out['FK'] = int(rank(MF.reshape(-1, MF.shape[2]).copy())) if MF.size else 0
    return out


def build(seed):
    rng = np.random.default_rng(seed)
    dL = int(rng.integers(1, DLMAX + 1))
    dB = int(rng.integers(2, 4)); dE = int(rng.integers(3, DEMAX + 1))
    n = dL + dB + dE
    oB, oE = dL, dL + dB
    gens = []
    def sparse(shape, lower=False, dens=0.5):
        m = np.zeros(shape, dtype=np.int64)
        for r in range(shape[0]):
            for c in range(shape[1]):
                if lower and r <= c:
                    continue
                if rng.random() < dens:
                    m[r, c] = rng.integers(1, PR) if rng.random() < 0.5 else 1
        return m
    def put(block, r0, c0):
        g = np.zeros((n, n), dtype=np.int64)
        g[r0:r0 + block.shape[0], c0:c0 + block.shape[1]] = block
        return g
    for _ in range(int(rng.integers(1, 4))):
        gens.append(put(sparse((dE, dE), True, rng.uniform(0.3, 0.8)), oE, oE))
    for _ in range(int(rng.integers(1, 3))):
        gens.append(put(sparse((dB, dB), True, 0.8), oB, oB))
    if dL > 1 and rng.random() < 0.8:
        gens.append(put(sparse((dL, dL), True, 0.9), 0, 0))
    for _ in range(int(rng.integers(1, 3))):
        gens.append(put(sparse((dL, dE), False, 0.5 if dL == 1 else 0.3), 0, oE))
    for _ in range(int(rng.integers(1, 3))):
        gens.append(put(sparse((dB, dE), False, 0.35), oB, oE))
    if rng.random() < 0.85:
        gens.append(put(sparse((dL, dB), False, 0.7 if dL == 1 else 0.4), 0, oB))
    gens = [g for g in gens if g.any()]
    return (dL, dB, dE), gens


def work(seed):
    d, gens = build(seed)
    A = gen.Algebra(d, gens)
    inv = invariants(A)
    base = dict(seed=seed, d=d, **inv)
    if inv['dH'] + inv['dK'] not in TOTALS or min(inv['dH'], inv['dK']) < 2:
        return dict(base, status='skip')
    f = box_fail(A, 2)
    if f:
        return dict(base, status='E-infinite', witness=f)
    res = close_orthant(A)
    if res['closed']:
        return dict(base, status='finite', chambers=res['chambers'],
                    maxray=max(res['rays'], key=lambda t: sum(map(abs, t))))
    f = box_fail(A, 4)
    return dict(base, status='E-infinite' if f else 'CANDIDATE', witness=f, reason=res['reason'],
                chambers=res['chambers'], open_walls=res['open_walls'][:3],
                maxray=max(res['rays'], key=lambda t: sum(map(abs, t))))


if __name__ == '__main__':
    print(json.dumps(dict(jobs=NJ, seed0=SEED0)), flush=True)
    with Pool(NP) as pool:
        for r in pool.imap_unordered(work, range(SEED0, SEED0 + NJ), chunksize=4):
            if r['status'] != 'skip':
                print(json.dumps(r), flush=True)
