"""Skeleton test on covered two-spoke orthants of random triangular algebras (nonscalar leaves,
maps between leaves).  For each closed orthant fan: S = {(y,z): (y,z,-1) is a ray}.  For every ray
(y,z,-x), x>=2, record whether the corners of its unit square lie in S, and for each full square
the Ext dimensions between corners.   python skeleton.py njobs seed0 nproc totals dLmax dEmax"""
import sys, json, os, collections
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
from multiprocessing import Pool
NJ, SEED0, NP = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
import target6, gen


def work(seed):
    d, gens = target6.build(seed)
    A = gen.Algebra(d, gens)
    inv = target6.invariants(A)
    if inv['dH'] + inv['dK'] not in target6.TOTALS or min(inv['dH'], inv['dK']) < 2:
        return None
    if target6.box_fail(A, 2):
        return None
    res = target6.close_orthant(A)
    if not res['closed']:
        return dict(seed=seed, closed=False)
    rays = set(res['rays'])
    S = set((g[0], g[1]) for g in rays if g[2] == -1)
    S.add((0, 0))
    out = dict(seed=seed, closed=True, dH=inv['dH'], dK=inv['dK'], RL=inv['RL_on_H'], RB=inv['RB_on_K'],
               FK=inv['FK'], nrays=len(rays), maxx=max(-g[2] for g in rays), S=sorted(S))
    bad = []
    squares = set()
    for g in rays:
        x = -g[2]
        if x < 2:
            continue
        a = (g[0] // x, g[1] // x)
        # if on the upper boundary of a square, also allow the lower neighbour
        cands = [a]
        if g[0] % x == 0 and a[0] > 0: cands.append((a[0] - 1, a[1]))
        if g[1] % x == 0 and a[1] > 0: cands.append((a[0], a[1] - 1))
        ok = False
        for c in cands:
            # corners actually needed: those spanning a triangle containing the point
            corners = [(c[0] + e1, c[1] + e2) for e1 in (0, 1) for e2 in (0, 1)]
            if all(p in S for p in corners):
                ok = True; squares.add(c); break
        if not ok:
            bad.append(g)
    out['rays_outside_full_squares'] = bad
    sq = []
    for c in sorted(squares):
        co = {(e1, e2): (c[0] + e1, c[1] + e2, -1) for e1 in (0, 1) for e2 in (0, 1)}
        E = {(u, v): A.e(co[u], co[v]) for u in co for v in co if u != v}
        tot_minus = E[(0,0),(1,0)] + E[(1,0),(0,0)] + E[(0,0),(0,1)] + E[(0,1),(0,0)] + E[(1,0),(0,1)] + E[(0,1),(1,0)]
        tot_plus = E[(1,1),(1,0)] + E[(1,0),(1,1)] + E[(1,1),(0,1)] + E[(0,1),(1,1)] + E[(1,0),(0,1)] + E[(0,1),(1,0)]
        sq.append(dict(c=c, e0011=E[(0,0),(1,1)], e1100=E[(1,1),(0,0)], tot_minus=tot_minus, tot_plus=tot_plus,
                       backward=E[(1,0),(0,0)] + E[(0,1),(0,0)] + E[(1,1),(1,0)] + E[(1,1),(0,1)]))
    out['squares'] = sq
    return out


if __name__ == '__main__':
    with Pool(NP) as pool:
        for r in pool.imap_unordered(work, range(SEED0, SEED0 + NJ), chunksize=8):
            if r:
                print(json.dumps(r), flush=True)
