"""Endomorphism dimensions of indecomposable two-term presilting complexes in closed fans.
python endo.py scan <n> <scan-jsonl> nproc     (re-derives the finite algebras of a scan file)
dim End_K(U) = chi(U,U) + dim Hom(U,U[-1]), with Hom(U,U[-1]) = {h: P^+ -> P^- | fh=0=hf}.
"""
import sys, json, os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
from multiprocessing import Pool
import numpy as np
import gen
from probe import PR, rank


def hom_minus1(A, g):
    r = A.r
    f = A.point(g)
    plus = [i for i in range(r) if g[i] > 0]
    minus = [j for j in range(r) if g[j] < 0]
    cols = {}
    nc = 0
    for i2 in plus:
        for i in plus:
            cols['a', i2, i] = nc; nc += A.dim[i2, i] * g[i2] * g[i]
    for j in minus:
        for j2 in minus:
            cols['b', j, j2] = nc; nc += A.dim[j, j2] * g[j] * g[j2]
    rows = []
    for j in minus:
        for i in plus:
            dh = A.dim[j, i]
            if not dh:
                continue
            nj, ni = -g[j], g[i]
            blk = np.zeros((dh, nj, ni, nc), dtype=np.int64)        # h = beta (x) E_{q0,p0}
            for i2 in plus:                                          # (f h)[i2,i][u,p2,p0]
                if (i2, j) not in f or not A.dim[i2, i]:
                    continue
                M = A.M[i2, j, i]                                    # (t,beta,u)
                F = f[i2, j]                                         # (t,p2,q)
                G = np.zeros((dh, A.dim[i2, i], g[i2], nj), dtype=np.int64)
                for t in range(F.shape[0]):
                    G = (G + M[t][:, :, None, None] * F[t][None, None]) % PR    # (beta,u,p2,q0)
                st = cols['a', i2, i]
                view = blk[:, :, :, st:st + A.dim[i2, i] * g[i2] * ni].reshape(dh, nj, ni, A.dim[i2, i], g[i2], ni)
                for p0 in range(ni):
                    view[:, :, p0, :, :, p0] = np.transpose(G, (0, 3, 1, 2))     # (beta,q0,u,p2)
            for j2 in minus:                                         # (h f)[j,j2][u,q0,q2]
                if (i, j2) not in f or not A.dim[j, j2]:
                    continue
                M = A.M[j, i, j2]                                    # (beta,t,u)
                F = f[i, j2]                                         # (t,p0,q2)
                G = np.zeros((dh, A.dim[j, j2], ni, -g[j2]), dtype=np.int64)
                for t in range(F.shape[0]):
                    G = (G + M[:, t, :, None, None] * F[t][None, None]) % PR    # (beta,u,p0,q2)
                st = cols['b', j, j2]
                view = blk[:, :, :, st:st + A.dim[j, j2] * nj * (-g[j2])].reshape(dh, nj, ni, A.dim[j, j2], nj, -g[j2])
                for q0 in range(nj):
                    view[:, q0, :, :, q0, :] = np.transpose(G, (0, 2, 1, 3))     # (beta,p0,u,q2)
            rows.append(blk.reshape(-1, nc))
    if not rows:
        return 0
    R = np.concatenate(rows, axis=0)
    return R.shape[0] - rank(R)


def chi(A, g):
    return sum(g[a] * g[b] * A.dim[b, a] for a in range(A.r) for b in range(A.r))


def end_dim(A, g):
    return chi(A, g) + hom_minus1(A, g)


def work(args):
    n, seed = args
    sys.argv = ['scan.py', str(n), '1', '0', '1']
    import scan
    d, gens, info = scan.build(seed)
    A = gen.Algebra(d, gens)
    res = gen.close_fan(A, max_ch=300, norm_cap=24)
    if not res['closed']:
        return dict(seed=seed, closed=False)
    ends = {g: end_dim(A, g) for g in res['rays']}
    gmax = max(ends, key=ends.get)
    dimA = sum(A.dim.values())
    return dict(seed=seed, closed=True, dimA=dimA, chambers=res['chambers'], maxEnd=ends[gmax], at=gmax,
                cartan_diag=[A.dim[i, i] for i in range(3)],
                maxEnd_nonproj=max((v for g, v in ends.items() if sum(map(abs, g)) > 1), default=0))


if __name__ == '__main__':
    n, path, NP = int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
    seeds = [json.loads(l)['seed'] for l in open(path) if '"finite"' in l]
    with Pool(NP) as pool:
        for r in pool.imap_unordered(work, [(n, s) for s in seeds], chunksize=4):
            print(json.dumps(r), flush=True)
