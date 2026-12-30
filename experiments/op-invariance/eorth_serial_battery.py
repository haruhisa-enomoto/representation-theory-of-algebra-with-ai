"""E-orthogonality battery on serial (Nakayama) algebras.

For every Nakayama algebra in the zoo (cyclic and linear, arbitrary
admissible Kupisch series) and every subset E of ind A:

  gates (quotient side, claim 92 conventions):
    G0: |det H_EE| = 1
    G1: u(W) = H_EE^{-1} ([X,W])_{X in E} >= 0 for every W not in E
    G2: Schur H_FF - H_FE H_EE^{-1} H_EF >= 0 entrywise
  ground truth:
    closed: E quotient-closed  <=>  no W not in E with t_E(W) = W
    (serial: trace of add E in uniserial W is the unique submodule of
    its dimension, computed as the joint image of all maps E -> W)

  E-ORTHOGONALITY at (E, W): the kernel K_W of the minimal right
  add-E-approximation T_0 -> W satisfies Hom(add E, K_W) = 0.

  Recorded:
   - criterion exactness: full gates vs closed (claim 93 converse test)
   - E-orthogonality over the G0+G1 population (lemma as stated in note
     2026-07-16-200649) and whether failures are G2-filtered
   - End-dominance data at minimal missing quotients Q of non-closed
     G0+G1 subsets: [K,K], Ext^1(K,K), delta_K(K)

All linear algebra is exact: integer Bareiss determinants, Fraction
Gaussian elimination, GF(P) nullspaces with P = 32003 for Hom spaces
(entries of all matrices are 0/1 structure constants; a second prime
1000003 re-run is available via --prime).  Self-checks hard-abort on:
  - [X',K] != [X',T_0] - [X',W] for X' in E (cover exactness)
  - closed E with an E-orthogonality failure (trace identification)
  - sum_E [X',K] != dim P(F_W) - dim F_W (functor-level consistency)
"""
from __future__ import annotations

import argparse
import itertools
import json
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "<local-path>"

P = 32003


def set_prime(p):
    global P
    P = p


def inv_mod(a):
    return pow(a % P, P - 2, P)


# ------------------------------------------------------------ GF(P) LA

def rank_gfp(M):
    """Rank of a dense matrix (list of rows) over GF(P). Destroys M."""
    if not M or not M[0]:
        return 0
    rows, cols = len(M), len(M[0])
    r = 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i][c] % P), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = inv_mod(M[r][c])
        M[r] = [(x * pv) % P for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c] % P:
                f = M[i][c]
                M[i] = [(x - f * y) % P for x, y in zip(M[i], M[r])]
        r += 1
        if r == rows:
            break
    return r


def nullspace_gfp(M, cols):
    """Nullspace basis of M x = 0; M given as list of rows (len cols).
    Returns list of column vectors (each a list of length cols)."""
    mat = [row[:] for row in M if any(x % P for x in row)]
    r = 0
    pivcols = []
    for c in range(cols):
        piv = next((i for i in range(r, len(mat)) if mat[i][c] % P), None)
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        pv = inv_mod(mat[r][c])
        mat[r] = [(x * pv) % P for x in mat[r]]
        for i in range(len(mat)):
            if i != r and mat[i][c] % P:
                f = mat[i][c]
                mat[i] = [(x - f * y) % P for x, y in zip(mat[i], mat[r])]
        pivcols.append(c)
        r += 1
    basis = []
    free = [c for c in range(cols) if c not in pivcols]
    for fc in free:
        v = [0] * cols
        v[fc] = 1
        for i, pc in enumerate(pivcols):
            v[pc] = (-mat[i][fc]) % P
        basis.append(v)
    return basis


def det_bareiss_int(M):
    """Exact integer determinant (Bareiss). M destroyed."""
    n = len(M)
    if n == 0:
        return 1
    sign = 1
    prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            piv = next((i for i in range(k + 1, n) if M[i][k] != 0), None)
            if piv is None:
                return 0
            M[k], M[piv] = M[piv], M[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
            M[i][k] = 0
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


def solve_frac(A, B):
    """Solve A X = B exactly (A square invertible, integer entries;
    B list of columns).  Returns X as list of columns of Fractions."""
    n = len(A)
    m = len(B)
    aug = [[Fraction(A[i][j]) for j in range(n)] +
           [Fraction(B[c][i]) for c in range(m)] for i in range(n)]
    for c in range(n):
        piv = next(i for i in range(c, n) if aug[i][c] != 0)
        aug[c], aug[piv] = aug[piv], aug[c]
        pv = aug[c][c]
        aug[c] = [x / pv for x in aug[c]]
        for i in range(n):
            if i != c and aug[i][c] != 0:
                f = aug[i][c]
                aug[i] = [x - f * y for x, y in zip(aug[i], aug[c])]
    return [[aug[i][n + c] for i in range(n)] for c in range(m)]


# ------------------------------------------------------------------ reps

class Rep:
    __slots__ = ("dims", "mats")

    def __init__(self, dims, mats):
        self.dims = list(dims)
        self.mats = mats  # arrow index a (source v -> target w) -> matrix

    def dim(self):
        return sum(self.dims)


class Nakayama:
    """Nakayama algebra on n vertices; cyclic (arrows i -> i+1 mod n)
    or linear (arrows i -> i+1, i < n-1).  Kupisch series c[i] = length
    of P_i (dim of projective at i).  Admissibility is asserted."""

    def __init__(self, kupisch, cyclic, name):
        self.c = list(kupisch)
        self.n = len(kupisch)
        self.cyclic = cyclic
        self.name = name
        n = self.n
        if cyclic:
            assert all(self.c[i] >= 2 for i in range(n)), name
            assert all(self.c[(i + 1) % n] >= self.c[i] - 1
                       for i in range(n)), name
        else:
            assert self.c[n - 1] == 1, name
            assert all(self.c[i + 1] >= self.c[i] - 1
                       for i in range(n - 1)), name
            assert all(self.c[i] <= n - i for i in range(n)), name
        self.arrows = [(i, (i + 1) % n) for i in range(n)] if cyclic \
            else [(i, i + 1) for i in range(n - 1)]
        # indecomposables: labels (i, l), 1 <= l <= c[i]
        self.labels = [(i, l) for i in range(n) for l in range(1, self.c[i] + 1)]
        self.index = {lab: k for k, lab in enumerate(self.labels)}
        self.reps = [self._make(i, l) for (i, l) in self.labels]
        self.projectives = {self.index[(i, self.c[i])] for i in range(n)}

    def vertex_of(self, i, t):
        v = i + t
        return v % self.n if self.cyclic else v

    def _make(self, i, l):
        n = self.n
        dims = [0] * n
        pos = []  # basis index t -> (vertex, slot at that vertex)
        for t in range(l):
            v = self.vertex_of(i, t)
            pos.append((v, dims[v]))
            dims[v] += 1
        mats = {}
        for a, (v, w) in enumerate(self.arrows):
            M = [[0] * dims[v] for _ in range(dims[w])]
            for t in range(l - 1):
                pv, ps = pos[t]
                if pv != v:
                    continue
                qv, qs = pos[t + 1]
                if qv == w:
                    M[qs][ps] = 1
            mats[a] = M
        return Rep(dims, mats)

    def sub_label(self, w_idx, d):
        """Label of the unique d-dimensional submodule of W = labels[w_idx]."""
        (i, l) = self.labels[w_idx]
        assert 0 < d <= l
        return (self.vertex_of(i, l - d) if self.cyclic else i + (l - d), d)


def hom_basis(alg, X, Y):
    """Basis of Hom(X, Y): list of dicts v -> matrix (Y.dims[v] x
    X.dims[v]) over GF(P)."""
    n = alg.n
    offs, total = {}, 0
    for v in range(n):
        offs[v] = total
        total += Y.dims[v] * X.dims[v]
    if total == 0:
        return []
    rows = []
    for a, (i, j) in enumerate(alg.arrows):
        A = X.mats[a]
        B = Y.mats[a]
        for r in range(Y.dims[j]):
            for c in range(X.dims[i]):
                row = [0] * total
                for k in range(X.dims[j]):
                    row[offs[j] + r * X.dims[j] + k] += A[k][c]
                for k in range(Y.dims[i]):
                    row[offs[i] + k * X.dims[i] + c] -= B[r][k]
                if any(row):
                    rows.append([x % P for x in row])
    basis_vecs = nullspace_gfp(rows, total)
    out = []
    for vec in basis_vecs:
        f = {}
        for v in range(n):
            f[v] = [[vec[offs[v] + r * X.dims[v] + c] for c in range(X.dims[v])]
                    for r in range(Y.dims[v])]
        out.append(f)
    return out


def matmul_gfp(A, B):
    if not A or not B or not B[0]:
        return [[0] * (len(B[0]) if B else 0) for _ in range(len(A))]
    n, m, l = len(A), len(B), len(B[0])
    return [[sum(A[i][k] * B[k][j] for k in range(m)) % P
             for j in range(l)] for i in range(n)]


def compose(alg, f, g, X, Z):
    """g after f, f: X -> Y, g: Y -> Z, as vertex dicts.  Zero blocks
    keep the correct Z.dims[v] x X.dims[v] shape."""
    out = {}
    for v in range(alg.n):
        rows, cols = Z.dims[v], X.dims[v]
        inner = len(f[v])  # = Y.dims[v]
        if rows == 0 or cols == 0 or inner == 0:
            out[v] = [[0] * cols for _ in range(rows)]
        else:
            out[v] = matmul_gfp(g[v], f[v])
    return out


def flatten_map(alg, f, X, Z):
    out = []
    for v in range(alg.n):
        for row in f[v]:
            out.extend(row)
    return out


def rad_end_basis(alg, X, endb):
    """Basis of rad End(X) (X indec): radical of the trace form of the
    left regular representation (valid since P >> dim End)."""
    d = len(endb)
    if d <= 1:
        return []
    # structure constants: endb[i] o endb[j] = sum c^k_{ij} endb[k]
    flat = [flatten_map(alg, f, X, X) for f in endb]
    # solve for coordinates: matrix with columns flat[k]
    cols = len(flat[0])
    struct = [[None] * d for _ in range(d)]
    # precompute row-reduction solver for the basis matrix
    M = [[flat[k][r] for k in range(d)] for r in range(cols)]

    def coords(vec):
        aug = [M[r][:] + [vec[r]] for r in range(cols)]
        rr = 0
        piv = []
        for c in range(d):
            pr = next((i for i in range(rr, cols) if aug[i][c] % P), None)
            if pr is None:
                continue
            aug[rr], aug[pr] = aug[pr], aug[rr]
            pv = inv_mod(aug[rr][c])
            aug[rr] = [(x * pv) % P for x in aug[rr]]
            for i in range(cols):
                if i != rr and aug[i][c] % P:
                    fq = aug[i][c]
                    aug[i] = [(x - fq * y) % P for x, y in zip(aug[i], aug[rr])]
            piv.append(c)
            rr += 1
        out = [0] * d
        for i, c in enumerate(piv):
            out[c] = aug[i][-1] % P
        return out

    for i in range(d):
        for j in range(d):
            comp = compose(alg, endb[j], endb[i], X, X)  # endb[i] after endb[j]
            struct[i][j] = coords(flatten_map(alg, comp, X, X))
    # left multiplication matrices L_i[k][j] = c^k_{ij}
    L = [[[struct[i][j][k] for j in range(d)] for k in range(d)]
         for i in range(d)]
    # trace form B[i][j] = tr(L_i L_j)
    B = [[sum(sum(L[i][r][s] * L[j][s][r] for s in range(d)) for r in range(d)) % P
          for j in range(d)] for i in range(d)]
    return nullspace_gfp(B, d)  # coordinates of radical elements


# -------------------------------------------------------------- algebra data

class AlgebraData:
    def __init__(self, alg):
        self.alg = alg
        N = len(alg.reps)
        self.N = N
        self.homs = [[None] * N for _ in range(N)]
        for i in range(N):
            for j in range(N):
                self.homs[i][j] = hom_basis(alg, alg.reps[i], alg.reps[j])
        self.H = [[len(self.homs[i][j]) for j in range(N)] for i in range(N)]
        # radical of End for each indec (as list of vertex-dict maps)
        self.radend = []
        for i in range(N):
            endb = self.homs[i][i]
            radcoords = rad_end_basis(alg, alg.reps[i], endb)
            rad = []
            for co in radcoords:
                f = {v: [[sum(co[k] * endb[k][v][r][c] for k in range(len(endb))) % P
                          for c in range(len(endb[0][v][0]) if endb[0][v] else 0)]
                         for r in range(len(endb[0][v]))]
                     for v in range(alg.n)}
                rad.append(f)
            self.radend.append(rad)
        # sanity: End(X)/rad = k for all X (algebraically closed shape)
        for i in range(N):
            assert len(self.radend[i]) == self.H[i][i] - 1, \
                (alg.name, alg.labels[i], self.H[i][i], len(self.radend[i]))

    def trace_dim(self, E, w):
        """dim of trace t_E(W), W = reps[w]: joint image of all maps."""
        alg = self.alg
        W = alg.reps[w]
        vecs = []  # columns, flattened over vertex blocks
        offs, total = {}, 0
        for v in range(alg.n):
            offs[v] = total
            total += W.dims[v]
        for x in E:
            X = alg.reps[x]
            for f in self.homs[x][w]:
                for v in range(alg.n):
                    for c in range(X.dims[v]):
                        col = [0] * total
                        for r in range(W.dims[v]):
                            col[offs[v] + r] = f[v][r][c]
                        if any(col):
                            vecs.append(col)
        return rank_gfp(vecs)


# ------------------------------------------------- covers and kernels

def top_multiplicities(ad, E, w):
    """Multiplicities m_X of the minimal right add-E-approximation of
    W = reps[w], plus chosen lifting maps: returns dict x -> list of
    hom maps (vertex dicts)."""
    alg = ad.alg
    W = alg.reps[w]
    chosen = {}
    for x in E:
        hb = ad.homs[x][w]
        if not hb:
            continue
        dimh = len(hb)
        # radical part: span of g o f, f in rad(X,Y) [all of Hom if Y != X,
        # rad End if Y = X], g in Hom(Y, W), over Y in E
        radvecs = []
        for y in E:
            if y == x:
                fs = ad.radend[x]
            else:
                fs = ad.homs[x][y]
            if not fs or not ad.homs[y][w]:
                continue
            for f in fs:
                for g in ad.homs[y][w]:
                    comp = compose(alg, f, g, alg.reps[x], W)
                    radvecs.append(flatten_map(alg, comp, alg.reps[x], W))
        # coordinates in hom basis: solve span; work directly with
        # flattened vectors: rank of rad part, then extend to full
        flat_basis = [flatten_map(alg, f, alg.reps[x], W) for f in hb]
        # express everything in coordinates of flat_basis via Gaussian
        # elimination on [flat_basis | radvec]
        cols = len(flat_basis[0])
        Mb = [[flat_basis[k][r] for k in range(dimh)] for r in range(cols)]

    # (re-do properly below)
        # row reduce Mb to get solver
        aug_rows = cols
        # coordinates of each radvec
        coords_list = []
        for vec in radvecs:
            aug = [Mb[r][:] + [vec[r]] for r in range(aug_rows)]
            rr = 0
            piv = []
            for c in range(dimh):
                pr = next((i for i in range(rr, aug_rows) if aug[i][c] % P), None)
                if pr is None:
                    continue
                aug[rr], aug[pr] = aug[pr], aug[rr]
                pv = inv_mod(aug[rr][c])
                aug[rr] = [(z * pv) % P for z in aug[rr]]
                for i in range(aug_rows):
                    if i != rr and aug[i][c] % P:
                        fq = aug[i][c]
                        aug[i] = [(z - fq * y) % P for z, y in zip(aug[i], aug[rr])]
                piv.append(c)
                rr += 1
            co = [0] * dimh
            for i, c in enumerate(piv):
                co[c] = aug[i][-1] % P
            coords_list.append(co)
        # rank of radical subspace and complement pivots
        rad_rank = rank_gfp([c[:] for c in coords_list]) if coords_list else 0
        m_x = dimh - rad_rank
        if m_x == 0:
            continue
        # pick complement: greedily add unit-coordinate hom basis elements
        # keeping combined rank growing
        base = [c[:] for c in coords_list]
        cur = rank_gfp([c[:] for c in base])
        picks = []
        for k in range(dimh):
            cand = [0] * dimh
            cand[k] = 1
            test = base + [cand]
            r2 = rank_gfp([c[:] for c in test])
            if r2 > cur:
                base = test
                cur = r2
                picks.append(k)
            if len(picks) == m_x:
                break
        assert len(picks) == m_x
        chosen[x] = [hb[k] for k in picks]
    return chosen


def cover_and_kernel(ad, E, w, chosen):
    """Explicit map T_0 -> W from chosen lifts; returns kernel as a Rep
    plus bookkeeping (T_0 multiplicities)."""
    alg = ad.alg
    W = alg.reps[w]
    n = alg.n
    # T_0 = direct sum of sources; build block structure
    blocks = []  # (x, map)
    for x, maps in chosen.items():
        for f in maps:
            blocks.append((x, f))
    t0dims = [sum(alg.reps[x].dims[v] for (x, f) in blocks) for v in range(n)]
    # map matrix at v: W.dims[v] x t0dims[v]
    gmat = {}
    for v in range(n):
        M = [[0] * t0dims[v] for _ in range(W.dims[v])]
        off = 0
        for (x, f) in blocks:
            X = alg.reps[x]
            for r in range(W.dims[v]):
                for c in range(X.dims[v]):
                    M[r][off + c] = f[v][r][c]
            off += X.dims[v]
        gmat[v] = M
    # T_0 arrow matrices
    t0mats = {}
    for a, (sv, tv) in enumerate(alg.arrows):
        M = [[0] * t0dims[sv] for _ in range(t0dims[tv])]
        roff = 0
        coff = 0
        for (x, f) in blocks:
            X = alg.reps[x]
            for r in range(X.dims[tv]):
                for c in range(X.dims[sv]):
                    M[roff + r][coff + c] = X.mats[a][r][c]
            roff += X.dims[tv]
            coff += X.dims[sv]
        t0mats[a] = M
    T0 = Rep(t0dims, t0mats)
    # kernel basis at each vertex
    kbasis = {}
    for v in range(n):
        if t0dims[v] == 0:
            kbasis[v] = []
            continue
        kbasis[v] = nullspace_gfp([row[:] for row in gmat[v]], t0dims[v])
    kdims = [len(kbasis[v]) for v in range(n)]
    # kernel arrow matrices: solve B_w X = T0_a B_v
    kmats = {}
    for a, (sv, tv) in enumerate(alg.arrows):
        img = matmul_gfp(t0mats[a],
                         [[kbasis[sv][k][r] for k in range(kdims[sv])]
                          for r in range(t0dims[sv])]) if kdims[sv] else \
            [[] for _ in range(t0dims[tv])]
        # express img columns in kbasis[tv]
        if kdims[sv] == 0 or kdims[tv] == 0:
            kmats[a] = [[0] * kdims[sv] for _ in range(kdims[tv])]
            continue
        Bw = [[kbasis[tv][k][r] for k in range(kdims[tv])]
              for r in range(t0dims[tv])]
        aug = [Bw[r][:] + [img[r][c] for c in range(kdims[sv])]
               for r in range(t0dims[tv])]
        rr = 0
        piv = []
        for c in range(kdims[tv]):
            pr = next((i for i in range(rr, t0dims[tv]) if aug[i][c] % P), None)
            assert pr is not None
            aug[rr], aug[pr] = aug[pr], aug[rr]
            pv = inv_mod(aug[rr][c])
            aug[rr] = [(z * pv) % P for z in aug[rr]]
            for i in range(t0dims[tv]):
                if i != rr and aug[i][c] % P:
                    fq = aug[i][c]
                    aug[i] = [(z - fq * y) % P for z, y in zip(aug[i], aug[rr])]
            piv.append(c)
            rr += 1
        # consistency: rows beyond rank must be zero
        for i in range(rr, t0dims[tv]):
            assert all(x % P == 0 for x in aug[i][kdims[tv]:]), "kernel not invariant"
        Xm = [[0] * kdims[sv] for _ in range(kdims[tv])]
        for i, c in enumerate(piv):
            for cc in range(kdims[sv]):
                Xm[c][cc] = aug[i][kdims[tv] + cc] % P
        kmats[a] = Xm
    K = Rep(kdims, kmats)
    mults = {x: len(maps) for x, maps in chosen.items()}
    return T0, K, mults


def proj_cover_and_syzygy(ad, K):
    """Projective cover P(K) -> K and its kernel Omega K, generically:
    top K via rad K = sum of arrow images; P(K) = sum P_v^{t_v}."""
    alg = ad.alg
    n = alg.n
    # rad K at each vertex: span of images of arrow matrices
    radv = {}
    for v in range(n):
        vecs = []
        for a, (sv, tv) in enumerate(alg.arrows):
            if tv != v or K.dims[sv] == 0 or K.dims[v] == 0:
                continue
            for c in range(K.dims[sv]):
                col = [K.mats[a][r][c] for r in range(K.dims[v])]
                if any(x % P for x in col):
                    vecs.append(col)
        radv[v] = vecs
    # top lifts: complement basis of rad in K_v
    gens = []  # (vertex, vector in K_v coords)
    for v in range(n):
        if K.dims[v] == 0:
            continue
        base = [x[:] for x in radv[v]]
        cur = rank_gfp([x[:] for x in base]) if base else 0
        for k in range(K.dims[v]):
            cand = [0] * K.dims[v]
            cand[k] = 1
            test = base + [cand]
            r2 = rank_gfp([x[:] for x in test])
            if r2 > cur:
                base = test
                cur = r2
                gens.append((v, cand))
    # cover map from sum of P_v: P_v basis = paths of length t from v,
    # image of path-t basis vector = (arrows composite)(gen vector)
    blocks = []
    for (v, vec) in gens:
        l = alg.c[v]
        # images of the l basis elements of P_v
        imgs = []
        cur = vec[:]
        curv = v
        imgs.append((curv, cur[:]))
        ok = True
        for t in range(1, l):
            # apply arrow curv -> curv+1
            a = None
            for ai, (sv, tv) in enumerate(alg.arrows):
                if sv == curv:
                    a = ai
                    break
            if a is None or K.dims[alg.arrows[a][1]] == 0:
                nxt = [0] * (K.dims[alg.arrows[a][1]] if a is not None else 0)
                curv = alg.arrows[a][1] if a is not None else None
                cur = nxt
                imgs.append((curv, cur[:]))
                continue
            sv, tv = alg.arrows[a]
            nxt = [sum(K.mats[a][r][c] * cur[c] for c in range(K.dims[sv])) % P
                   for r in range(K.dims[tv])]
            curv = tv
            cur = nxt
            imgs.append((curv, cur[:]))
        blocks.append((v, imgs))
    # build P(K) rep and map like in cover_and_kernel
    pdims = [0] * n
    for (v, imgs) in blocks:
        lab = (v, alg.c[v])
        R = ad.alg.reps[ad.alg.index[lab]]
        for u in range(n):
            pdims[u] += R.dims[u]
    pmats = {}
    for a, (sv, tv) in enumerate(alg.arrows):
        M = [[0] * pdims[sv] for _ in range(pdims[tv])]
        roff = coff = 0
        for (v, imgs) in blocks:
            R = ad.alg.reps[ad.alg.index[(v, alg.c[v])]]
            for r in range(R.dims[tv]):
                for c in range(R.dims[sv]):
                    M[roff + r][coff + c] = R.mats[a][r][c]
            roff += R.dims[tv]
            coff += R.dims[sv]
        pmats[a] = M
    PK = Rep(pdims, pmats)
    # map matrix at each vertex
    gmat = {}
    for u in range(n):
        M = [[0] * pdims[u] for _ in range(K.dims[u])]
        off = 0
        for (v, imgs) in blocks:
            R = ad.alg.reps[ad.alg.index[(v, alg.c[v])]]
            # basis of R at vertex u corresponds to path indices t with
            # vertex_of(v,t) = u, in slot order
            slots = [t for t in range(R.dim()) if alg.vertex_of(v, t) == u] \
                if alg.cyclic else [t for t in range(R.dim()) if v + t == u]
            for si, t in enumerate(slots):
                uv, vec = imgs[t]
                assert uv == u
                for r in range(K.dims[u]):
                    M[r][off + si] = vec[r]
            off += R.dims[u]
        gmat[u] = M
    # kernel of PK -> K = Omega K
    kb = {}
    for u in range(n):
        kb[u] = nullspace_gfp([row[:] for row in gmat[u]], pdims[u]) \
            if pdims[u] else []
    odims = [len(kb[u]) for u in range(n)]
    omats = {}
    for a, (sv, tv) in enumerate(alg.arrows):
        if odims[sv] == 0 or odims[tv] == 0:
            omats[a] = [[0] * odims[sv] for _ in range(odims[tv])]
            continue
        img = matmul_gfp(pmats[a], [[kb[sv][k][r] for k in range(odims[sv])]
                                    for r in range(pdims[sv])])
        Bw = [[kb[tv][k][r] for k in range(odims[tv])] for r in range(pdims[tv])]
        aug = [Bw[r][:] + [img[r][c] for c in range(odims[sv])]
               for r in range(pdims[tv])]
        rr = 0
        piv = []
        for c in range(odims[tv]):
            pr = next((i for i in range(rr, pdims[tv]) if aug[i][c] % P), None)
            assert pr is not None
            aug[rr], aug[pr] = aug[pr], aug[rr]
            pv = inv_mod(aug[rr][c])
            aug[rr] = [(z * pv) % P for z in aug[rr]]
            for i in range(pdims[tv]):
                if i != rr and aug[i][c] % P:
                    fq = aug[i][c]
                    aug[i] = [(z - fq * y) % P for z, y in zip(aug[i], aug[rr])]
            piv.append(c)
            rr += 1
        for i in range(rr, pdims[tv]):
            assert all(x % P == 0 for x in aug[i][odims[tv]:])
        Xm = [[0] * odims[sv] for _ in range(odims[tv])]
        for i, c in enumerate(piv):
            for cc in range(odims[sv]):
                Xm[c][cc] = aug[i][odims[tv] + cc] % P
        omats[a] = Xm
    OK = Rep(odims, omats)
    return PK, OK


def hom_dim_reps(ad, X, Y):
    return len(hom_basis(ad.alg, X, Y))


# ------------------------------------------------------------------ battery

def run_algebra(alg, max_subsets=None, eorth_full=True):
    ad = AlgebraData(alg)
    N = ad.N
    H = ad.H
    labels = alg.labels
    res = {
        "name": alg.name,
        "N": N,
        "labels": [list(l) for l in labels],
        "H": H,
        "counts": {"subsets": 0, "G0": 0, "G0G1": 0, "G0G1G2": 0,
                   "closed": 0},
        "criterion_mismatches": [],
        "eorth": {"instances": 0, "failures": []},
        "eorth_g2_breakdown": {"g0g1_pass_g2_fail_tested": 0,
                               "g0g1_pass_g2_fail_eorth_fail": 0},
        "end_dominance": [],
    }
    # closure ground truth per subset requires trace dims; cache per (E,w)
    idx_all = list(range(N))
    n_sub = 0
    for size in range(1, N + 1):
        for E in itertools.combinations(idx_all, size):
            n_sub += 1
            if max_subsets and n_sub > max_subsets:
                break
            Eset = set(E)
            F = [i for i in idx_all if i not in Eset]
            res["counts"]["subsets"] += 1
            # ground truth closure
            closed = True
            for w in F:
                d = ad.trace_dim(E, w)
                if d == alg.reps[w].dim():
                    closed = False
                    break
            if closed:
                res["counts"]["closed"] += 1
            if not F:
                continue
            # G0
            HEE = [[H[i][j] for j in E] for i in E]
            det = det_bareiss_int([row[:] for row in HEE])
            if det not in (1, -1):
                if closed:
                    res["criterion_mismatches"].append(
                        {"E": list(E), "why": "closed but det != +-1",
                         "det": det})
                continue
            res["counts"]["G0"] += 1
            # u(W) for all W in F
            Bcols = [[H[i][w] for i in E] for w in F]
            U = solve_frac(HEE, Bcols)
            g1 = all(all(x >= 0 for x in u) for u in U)
            uints = None
            if g1:
                uints = [[int(x) for x in u] for u in U]
                assert all(Fraction(int(x)) == x for u in U for x in u), \
                    "u not integral with unimodular det?"
            if not g1:
                if closed:
                    res["criterion_mismatches"].append(
                        {"E": list(E), "why": "closed but G1 fails"})
                continue
            res["counts"]["G0G1"] += 1
            # G2 Schur
            g2 = True
            uw = {w: uints[k] for k, w in enumerate(F)}
            for v in F:
                for w in F:
                    s = H[v][w] - sum(uw[w][k] * H[v][E[k]]
                                      for k in range(size))
                    if s < 0:
                        g2 = False
                        break
                if not g2:
                    break
            if g2:
                res["counts"]["G0G1G2"] += 1
            # criterion exactness (full gates vs closed)
            if g2 != closed:
                res["criterion_mismatches"].append(
                    {"E": list(E), "why": "gates pass but not closed"
                     if g2 else "closed but G2 fails", "closed": closed})
            # E-orthogonality over G0+G1 population
            if eorth_full or not g2:
                pass
            miss = []
            for w in F:
                chosen = top_multiplicities(ad, E, w)
                T0, K, mults = cover_and_kernel(ad, E, w, chosen)
                res["eorth"]["instances"] += 1
                # cover exactness self-check on E
                homK = {}
                for x in E:
                    hK = len(hom_basis(alg, alg.reps[x], K))
                    homK[x] = hK
                    hT0 = sum(mults.get(xx, 0) * H[x][xx] for xx in E)
                    if hK != hT0 - H[x][w]:
                        raise AssertionError(
                            f"cover exactness fails {alg.name} E={E} w={w} x={x}")
                eorth_ok = all(v == 0 for v in homK.values())
                # functor-level consistency
                dimPF = sum(mults.get(xx, 0) *
                            sum(H[y][xx] for y in E) for xx in E)
                dimF = sum(H[y][w] for y in E)
                assert sum(homK.values()) == dimPF - dimF
                if closed and not eorth_ok:
                    raise AssertionError(
                        f"closed E fails E-orth! {alg.name} E={E} w={w}")
                if not eorth_ok:
                    res["eorth"]["failures"].append(
                        {"E": list(E), "W": list(labels[w]),
                         "g2": g2, "closed": closed,
                         "homEK": {str(labels[x]): v
                                   for x, v in homK.items() if v}})
                if not g2:
                    res["eorth_g2_breakdown"]["g0g1_pass_g2_fail_tested"] += 1
                    if not eorth_ok:
                        res["eorth_g2_breakdown"][
                            "g0g1_pass_g2_fail_eorth_fail"] += 1
                # missing quotient bookkeeping
                d = ad.trace_dim(E, w)
                if d == alg.reps[w].dim():
                    miss.append((alg.reps[w].dim(), w, K, mults))
            # End-dominance data at minimal missing quotient (G0+G1 pop)
            if miss:
                miss.sort(key=lambda t: t[0])
                mindim = miss[0][0]
                for (dm, w, K, mults) in miss:
                    if dm != mindim:
                        break
                    if K.dim() == 0:
                        res["end_dominance"].append(
                            {"E": list(E), "Q": list(labels[w]), "K": 0,
                             "note": "kernel zero"})
                        continue
                    KK = hom_dim_reps(ad, K, K)
                    PK, OK = proj_cover_and_syzygy(ad, K)
                    ext1 = hom_dim_reps(ad, OK, K) - hom_dim_reps(ad, PK, K) + KK
                    # kernel structure: decompose K by matching Hom-vectors
                    # against indecomposables (Auslander uniqueness):
                    # solve H^T c = ([K, X])_X? use FROM-side vectors:
                    # [X, K] for all X in ind A determines K: c = H^{-1} h.
                    hfull = [len(hom_basis(alg, alg.reps[x], K))
                             for x in range(len(alg.reps))]
                    cvec = solve_frac([[H[i][j] for j in range(len(alg.reps))]
                                       for i in range(len(alg.reps))],
                                      [hfull])[0]
                    assert all(x == int(x) and x >= 0 for x in cvec), \
                        ("K decomposition not nonneg integral", alg.name, E, w)
                    ksummands = {str(labels[i]): int(cvec[i])
                                 for i in range(len(cvec)) if cvec[i]}
                    n_summ = sum(int(x) for x in cvec)
                    # delta_K(K) = [K,K] - sum_X u(K)_X [K,X]
                    hEK = [len(hom_basis(alg, alg.reps[x], K)) for x in E]
                    uK = solve_frac(HEE, [hEK])[0]
                    dKK = KK - sum(int(uK[k]) * len(hom_basis(alg, K, alg.reps[E[k]]))
                                   for k in range(size))
                    res["end_dominance"].append(
                        {"E": list(E), "Q": list(labels[w]),
                         "dimK": K.dim(), "KK": KK, "Ext1KK": ext1,
                         "deltaKK": dKK, "g2": g2,
                         "homEK_total": sum(hEK),
                         "K_summands": ksummands, "K_nsumm": n_summ})
    return res


ZOO = []


def add_selfinj(l, n):
    ZOO.append(Nakayama([l] * n, True, f"SI({l},{n})"))


def add_cyc(kup):
    ZOO.append(Nakayama(list(kup), True, "Cyc" + str(tuple(kup))))


def add_lin(kup):
    ZOO.append(Nakayama(list(kup), False, "Lin" + str(tuple(kup))))


def build_zoo(big=False):
    ZOO.clear()
    for (l, n) in [(2, 2), (2, 3), (3, 2), (2, 4), (3, 3), (4, 2),
                   (2, 5), (5, 2), (2, 6), (3, 4), (4, 3), (6, 2)]:
        add_selfinj(l, n)
    for kup in [(2, 3), (3, 4), (4, 5), (2, 2, 3), (2, 3, 3), (3, 3, 4),
                (3, 4, 4), (2, 2, 2, 3), (2, 2, 3, 3), (2, 3, 2, 3),
                (2, 3, 3, 3), (3, 3, 3, 4)]:
        add_cyc(kup)
    for kup in [(3, 2, 1), (4, 3, 2, 1), (2, 2, 1), (3, 2, 2, 1),
                (2, 3, 2, 1)]:
        add_lin(kup)
    if big:
        for (l, n) in [(2, 7), (3, 5), (5, 3), (4, 4), (7, 2)]:
            add_selfinj(l, n)
        for kup in [(4, 4, 5), (2, 2, 2, 2, 3), (2, 3, 3, 2, 3)]:
            add_cyc(kup)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--big", action="store_true")
    ap.add_argument("--prime", type=int, default=32003)
    ap.add_argument("--only", type=str, default=None)
    ap.add_argument("--out", type=str, default=os.path.join(
        ROOT, "data", "op-invariance", "eorth_serial_battery.json"))
    args = ap.parse_args()
    set_prime(args.prime)
    build_zoo(args.big)
    out = []
    for alg in ZOO:
        if args.only and alg.name != args.only:
            continue
        print(f"== {alg.name}  N={len(alg.reps)}", flush=True)
        r = run_algebra(alg)
        out.append(r)
        c = r["counts"]
        print(f"   subsets={c['subsets']} G0={c['G0']} G0G1={c['G0G1']} "
              f"G0G1G2={c['G0G1G2']} closed={c['closed']}")
        print(f"   criterion mismatches: {len(r['criterion_mismatches'])}")
        print(f"   eorth instances={r['eorth']['instances']} "
              f"failures={len(r['eorth']['failures'])}")
        if r["eorth"]["failures"]:
            for f in r["eorth"]["failures"][:6]:
                print("     FAIL", f)
        bd = r["eorth_g2_breakdown"]
        print(f"   g2-fail stratum: tested={bd['g0g1_pass_g2_fail_tested']} "
              f"eorth-fail={bd['g0g1_pass_g2_fail_eorth_fail']}")
        ed = r["end_dominance"]
        gaps = [(x["KK"] - x["Ext1KK"]) for x in ed if "KK" in x]
        dgaps = [(x["deltaKK"] - x["Ext1KK"]) for x in ed if "KK" in x]
        print(f"   end-dominance instances={len(ed)} "
              f"KK-Ext1 range={sorted(set(gaps))[:8] if gaps else []} "
              f"delta-Ext1 range={sorted(set(dgaps))[:8] if dgaps else []}")
        sys.stdout.flush()
    path = args.out
    with open(path, "w") as fh:
        json.dump(out, fh, indent=1)
    print("wrote", path)


if __name__ == "__main__":
    main()
