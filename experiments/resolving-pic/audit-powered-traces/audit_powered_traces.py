#!/usr/bin/env python3
"""Independent exact test of two "powered trace" congruences for bimodules.

Everything is exact arithmetic: linear algebra over F_p (own Gaussian
elimination; BLAS float products are only used where every partial sum is far
below 2^24 resp. 2^53, so they are exact), and integer traces mod p^(r+1).

See README.md in this directory for the statements tested and conventions.
"""
import argparse
import gc
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


# ----------------------------------------------------------------------------
# exact linear algebra mod p
# ----------------------------------------------------------------------------

def to8(x, p):
    return np.mod(x, p).astype(np.int8)


def mm(A, B, m):
    """Exact (A @ B) mod m for integer arrays with entries in [0, m)."""
    A = np.asarray(A)
    B = np.asarray(B)
    K = A.shape[-1]
    bound = (m - 1) * (m - 1) * max(K, 1)
    if bound < 2 ** 24:
        dt = np.float32
    else:
        assert bound < 2 ** 53
        dt = np.float64
    C = A.astype(dt) @ B.astype(dt)
    np.mod(C, m, out=C)
    return C.astype(np.int8)


def lincomb(alpha, mats, p):
    out = np.zeros(mats[0].shape, np.int32)
    for c, co in enumerate(alpha):
        co = int(co) % p
        if co:
            out += co * mats[c].astype(np.int32)
    return to8(out, p)


def inv_mod(M, p):
    k = M.shape[0]
    aug = np.concatenate([np.mod(M, p).astype(np.int64), np.eye(k, dtype=np.int64)], axis=1)
    for j in range(k):
        nzr = np.flatnonzero(aug[j:, j])
        if nzr.size == 0:
            raise ValueError("singular matrix")
        piv = j + nzr[0]
        if piv != j:
            aug[[j, piv]] = aug[[piv, j]]
        aug[j] = aug[j] * pow(int(aug[j, j]), -1, p) % p
        f = aug[:, j].copy()
        f[j] = 0
        aug = (aug - np.outer(f, aug[j])) % p
    return aug[:, k:]


def rref(A, p, block=96):
    """Reduced row echelon form mod p (blocked Gauss-Jordan).

    Returns (pivot_cols increasing, W) with W (rank x c, int8) the reduced
    basis of the row space, row i having its pivot in pivot_cols[i]."""
    A = np.mod(np.asarray(A), p).astype(np.float32)
    r, c = A.shape
    ispiv = np.zeros(r, bool)
    prow_all, pcol_all = [], []
    for j0 in range(0, c, block):
        j1 = min(c, j0 + block)
        free = np.flatnonzero(~ispiv)
        if free.size == 0:
            break
        sub = A[free, j0:j1]
        nzrows = np.flatnonzero(sub.any(axis=1))
        if nzrows.size == 0:
            continue
        sub = sub[nzrows]
        rows_idx = free[nzrows]
        used = np.zeros(len(sub), bool)
        prs, pcs = [], []
        for jj in range(j1 - j0):
            col = sub[:, jj]
            cand = np.flatnonzero((col != 0) & ~used)
            if cand.size == 0:
                continue
            i = cand[0]
            inv = pow(int(col[i]), -1, p)
            sub[i] = (sub[i] * inv) % p
            fcol = sub[:, jj].copy()
            fcol[i] = 0
            nz = np.flatnonzero(fcol)
            if nz.size:
                sub[nz] = (sub[nz] - np.outer(fcol[nz], sub[i])) % p
            used[i] = True
            prs.append(rows_idx[i])
            pcs.append(j0 + jj)
        if not prs:
            continue
        prs = np.array(prs)
        pcs = np.array(pcs)
        G = inv_mod(A[np.ix_(prs, pcs)], p).astype(np.float32)
        newP = (G @ A[prs]) % p
        coeff = A[:, pcs].copy()
        coeff[prs] = 0
        nzr = np.flatnonzero(coeff.any(axis=1))
        if nzr.size:
            A[nzr] = (A[nzr] - coeff[nzr] @ newP) % p
        A[prs] = newP
        ispiv[prs] = True
        prow_all.extend(prs.tolist())
        pcol_all.extend(pcs.tolist())
    pc = np.array(pcol_all, dtype=np.int64)
    W = A[np.array(prow_all, dtype=np.int64)].astype(np.int8) if prow_all else np.zeros((0, c), np.int8)
    return pc, W


def rref_naive(A, p):
    """Slow reference implementation (python ints) used only in the self test."""
    A = [[int(x) % p for x in row] for row in np.asarray(A)]
    r = len(A)
    c = len(A[0]) if r else 0
    piv = []
    row = 0
    for j in range(c):
        pr = None
        for i in range(row, r):
            if A[i][j]:
                pr = i
                break
        if pr is None:
            continue
        A[row], A[pr] = A[pr], A[row]
        inv = pow(A[row][j], -1, p)
        A[row] = [x * inv % p for x in A[row]]
        for i in range(r):
            if i != row and A[i][j]:
                f = A[i][j]
                A[i] = [(x - f * y) % p for x, y in zip(A[i], A[row])]
        piv.append(j)
        row += 1
    return np.array(piv, dtype=np.int64), np.array(A[:row], dtype=np.int8).reshape(row, c)


def nullspace(A, p):
    """Columns form a basis of {x : A x = 0}."""
    c = A.shape[1]
    piv, W = rref(A, p)
    mask = np.ones(c, bool)
    mask[piv] = False
    free = np.flatnonzero(mask)
    Nm = np.zeros((c, len(free)), np.int8)
    Nm[free, np.arange(len(free))] = 1
    if len(piv):
        Nm[piv, :] = to8(-W[:, free].astype(np.int16), p)
    return Nm


def solve(A, B, p):
    """Return (X0, Nul) with A X0 = B and Nul a basis (columns) of ker A."""
    A = np.asarray(A)
    B = np.asarray(B)
    c = A.shape[1]
    piv, W = rref(np.concatenate([to8(A, p), to8(B, p)], axis=1), p)
    if len(piv) and piv.max() >= c:
        raise ValueError("inconsistent linear system")
    X0 = np.zeros((c, B.shape[1]), np.int8)
    X0[piv] = W[:, c:]
    mask = np.ones(c, bool)
    mask[piv] = False
    free = np.flatnonzero(mask)
    Nm = np.zeros((c, len(free)), np.int8)
    Nm[free, np.arange(len(free))] = 1
    if len(piv):
        Nm[piv, :] = to8(-W[:, free].astype(np.int16), p)
    return X0, Nm


def quotient(rows, p, N):
    """Quotient of k^N by the row span.  Returns (pi, Q): pi (q x N) is the
    projection in the basis given by the classes of e_Q[0], e_Q[1], ...;
    the section is e_i -> e_{Q[i]}."""
    piv, W = rref(rows, p)
    mask = np.ones(N, bool)
    mask[piv] = False
    Q = np.flatnonzero(mask)
    pi = np.zeros((len(Q), N), np.int8)
    pi[np.arange(len(Q)), Q] = 1
    if len(piv):
        pi[:, piv] = to8(-W[:, Q].astype(np.int16).T, p)
    return pi, Q


def selftest_linalg(rng):
    for p in (2, 3, 5):
        for _ in range(30):
            r, c = rng.integers(1, 40, size=2)
            A = rng.integers(0, p, size=(r, c))
            if rng.integers(0, 2):  # make it rank deficient
                k = int(rng.integers(1, min(r, c) + 1))
                A = (rng.integers(0, p, size=(r, k)) @ rng.integers(0, p, size=(k, c))) % p
            for blk in (3, 96):
                p1, W1 = rref(A, p, block=blk)
                p2, W2 = rref_naive(A, p)
                assert np.array_equal(p1, p2) and np.array_equal(W1, W2), "rref self-test failed"
            Nm = nullspace(A, p)
            assert not mm(to8(A, p), Nm, p).any()
            assert Nm.shape[1] == c - len(p2)
    return True


# ----------------------------------------------------------------------------
# algebras and bimodules
# ----------------------------------------------------------------------------

class Algebra:
    def __init__(self, name, p):
        self.name = name
        self.p = p
        if name == 'A1':      # F_p[x]/(x^2), basis 1, x
            d = 2
            prods = {(0, 0): 0, (0, 1): 1, (1, 0): 1}
            one = [1, 0]
            gens = [1]
            self.idem = {}
            self.basis_names = ['1', 'x']
        elif name == 'A2':    # e1,e2,a,b with a = e2 a e1, b = e1 b e2, rad^2 = 0
            d = 4
            prods = {(0, 0): 0, (1, 1): 1, (1, 2): 2, (2, 0): 2, (0, 3): 3, (3, 1): 3}
            one = [1, 1, 0, 0]
            gens = [0, 2, 3]
            self.idem = {'e1': 0, 'e2': 1}
            self.basis_names = ['e1', 'e2', 'a', 'b']
        elif name == 'A3':    # upper triangular 2x2: e11, e12, e22
            d = 3
            prods = {(0, 0): 0, (0, 1): 1, (1, 2): 1, (2, 2): 2}
            one = [1, 0, 1]
            gens = [0, 1]
            self.idem = {'e11': 0, 'e22': 2}
            self.basis_names = ['e11', 'e12', 'e22']
        else:
            raise ValueError(name)
        self.d = d
        mult = np.zeros((d, d, d), np.int8)
        for (a, b), c in prods.items():
            mult[a, b, c] = 1
        self.mult = mult
        self.one = np.array(one, np.int8)
        self.gens = gens
        # L[a] e_b = a*b ; R[a] e_b = b*a
        L = [mult[a].T.copy() for a in range(d)]
        R = [mult[:, a, :].T.copy() for a in range(d)]
        # associativity and unit
        for a in range(d):
            for b in range(d):
                for c in range(d):
                    lhs = (mult[a, b].astype(int) @ mult[:, c, :].astype(int)) % p
                    rhs = (mult[b, c].astype(int) @ mult[a, :, :].astype(int)) % p
                    assert np.array_equal(lhs, rhs), "algebra not associative"
        assert np.array_equal(lincomb(self.one, L, p), np.eye(d, dtype=np.int8))
        assert np.array_equal(lincomb(self.one, R, p), np.eye(d, dtype=np.int8))
        # gens generate (together with 1)
        S = [self.one.astype(np.int64)]
        while True:
            new = list(S)
            for s in S:
                for g in gens:
                    new.append((L[g].astype(np.int64) @ s) % p)
                    new.append((R[g].astype(np.int64) @ s) % p)
            _, Wn = rref(np.array(new), p)
            if len(Wn) == len(S):
                break
            S = [w.astype(np.int64) for w in Wn]
        assert len(S) == d, "generators do not generate"
        self.bimod = Bimod(self, L, R, 'A', left_basis=[self.one.copy()])


class Bimod:
    def __init__(self, alg, L, R, name, left_basis=None):
        self.alg = alg
        self.p = alg.p
        self.L = [to8(x, alg.p) for x in L]
        self.R = [to8(x, alg.p) for x in R]
        self.d = self.L[0].shape[0]
        self.name = name
        self.left_basis = left_basis
        self._fc = None

    def Lc(self, alpha):
        return lincomb(alpha, self.L, self.p)

    def Rc(self, alpha):
        return lincomb(alpha, self.R, self.p)

    def fcoord(self):
        """For a left-free bimodule with chosen left basis m_1..m_r: array
        fc (r, dA, d) with m = sum_i fc[i](m) . m_i ."""
        if self._fc is None:
            p = self.p
            dA = self.alg.d
            cols = [mm(self.L[a], m, p) for m in self.left_basis for a in range(dA)]
            Bm = np.array(cols).T
            assert Bm.shape[0] == Bm.shape[1], "left basis is not a free basis"
            inv = inv_mod(Bm, p)
            self._fc = to8(inv, p).reshape(len(self.left_basis), dA, self.d)
        return self._fc


def check_bimodule(B):
    alg = B.alg
    p = alg.p
    d = alg.d
    I = np.eye(B.d, dtype=np.int8)
    assert np.array_equal(B.Lc(alg.one), I) and np.array_equal(B.Rc(alg.one), I)
    for a in range(d):
        for b in range(d):
            assert np.array_equal(mm(B.L[a], B.L[b], p), B.Lc(alg.mult[a, b]))
            assert np.array_equal(mm(B.R[a], B.R[b], p), B.Rc(alg.mult[b, a]))
            assert np.array_equal(mm(B.L[a], B.R[b], p), mm(B.R[b], B.L[a], p))


def free_bimod(alg):
    d = alg.d
    A = alg.bimod
    I = np.eye(d, dtype=np.int8)
    L = [np.kron(A.L[a], I) for a in range(d)]
    R = [np.kron(I, A.R[a]) for a in range(d)]
    lb = [np.kron(alg.one, I[c]) for c in range(d)]
    return Bimod(alg, L, R, 'AA', left_basis=lb)


def sub_bimod(B, vecs, name):
    """Sub-bimodule spanned by the given vectors (rows); must be invariant."""
    p = B.p
    piv, W = rref(np.asarray(vecs), p)
    Wt = W.T  # d x k ; coordinates of v in span = v[piv]
    L = [mm(x, Wt, p)[piv, :] for x in B.L]
    R = [mm(x, Wt, p)[piv, :] for x in B.R]
    for x, y in zip(B.L + B.R, L + R):
        assert np.array_equal(mm(x, Wt, p), mm(Wt, y, p)), "subspace not invariant"
    return Bimod(B.alg, L, R, name)


def proj_bimod(alg, e, e2):
    """A e (x)_k e2 A as a sub-bimodule of A (x)_k A."""
    A = alg.bimod
    K = np.kron(A.R[alg.idem[e]], A.L[alg.idem[e2]])  # s(x)t -> se (x) e2 t
    return sub_bimod(free_bimod(alg), K.T, 'P(%s,%s)' % (e, e2))


def direct_sum(B1, B2, name):
    def bd(x, y):
        out = np.zeros((x.shape[0] + y.shape[0],) * 2, np.int8)
        out[:x.shape[0], :x.shape[0]] = x
        out[x.shape[0]:, x.shape[0]:] = y
        return out
    L = [bd(x, y) for x, y in zip(B1.L, B2.L)]
    R = [bd(x, y) for x, y in zip(B1.R, B2.R)]
    lb = None
    if B1.left_basis is not None and B2.left_basis is not None:
        lb = [np.concatenate([v, np.zeros(B2.d, np.int8)]) for v in B1.left_basis] + \
             [np.concatenate([np.zeros(B1.d, np.int8), v]) for v in B2.left_basis]
    return Bimod(B1.alg, L, R, name, left_basis=lb)


def twist_bimod(alg):
    """Regular bimodule with right action twisted by an automorphism sigma."""
    p = alg.p
    d = alg.d
    A = alg.bimod
    sig = np.zeros((d, d), np.int8)
    if alg.name == 'A1':
        if p == 2:
            return None
        sig[0, 0] = 1
        sig[1, 1] = 2          # x -> 2x
    elif alg.name == 'A2':
        for s, t in ((0, 1), (1, 0), (2, 3), (3, 2)):   # e1<->e2, a<->b
            sig[t, s] = 1
    else:
        return None
    R = [lincomb(sig[:, a], A.R, p) for a in range(d)]
    return Bimod(alg, A.L, R, 'tw', left_basis=[alg.one.copy()])


def make_M(alg, name):
    A = alg.bimod
    if name == 'AA':
        M = free_bimod(alg)
    elif name == 'A+AA':
        M = direct_sum(A, free_bimod(alg), name)
    elif name.startswith('A+P('):
        e, e2 = name[4:-1].split(',')
        M = direct_sum(A, proj_bimod(alg, e, e2), name)
    elif name == 'tw':
        M = twist_bimod(alg)
    elif name == 'tw+AA':
        t = twist_bimod(alg)
        M = None if t is None else direct_sum(t, free_bimod(alg), name)
    else:
        raise ValueError(name)
    if M is not None:
        M.name = name
        check_bimodule(M)
    return M


# ----------------------------------------------------------------------------
# tensor products over A
# ----------------------------------------------------------------------------

class TooBig(Exception):
    pass


class TensLit:
    """Y (x)_A Z built literally as (Y (x)_k Z)/span{ya(x)z - y(x)az}."""
    mode = 'lit'

    def __init__(self, Y, Z):
        alg = Y.alg
        p = alg.p
        self.p = p
        self.Y, self.Z = Y, Z
        dY, dZ = Y.d, Z.d
        N = dY * dZ
        IY = np.eye(dY, dtype=np.int8)
        IZ = np.eye(dZ, dtype=np.int8)
        rows = [(np.kron(Y.R[a], IZ) - np.kron(IY, Z.L[a])).T for a in alg.gens]
        pi, Q = quotient(np.vstack(rows), p, N)
        del rows
        dT = len(Q)
        self.pimat = pi
        self.pi3 = pi.reshape(dT, dY, dZ)
        self.Q = Q
        L, R = [], []
        tr = np.ascontiguousarray(self.pi3.transpose(0, 2, 1)).reshape(dT * dZ, dY)
        fl = self.pi3.reshape(dT * dY, dZ)
        for a in range(alg.d):
            X = mm(tr, Y.L[a], p).reshape(dT, dZ, dY).transpose(0, 2, 1).reshape(dT, N)
            L.append(X[:, Q].copy())
            X = mm(fl, Z.R[a], p).reshape(dT, N)
            R.append(X[:, Q].copy())
        self.T = Bimod(alg, L, R, '(%s)(x)%s' % (Y.name, Z.name))
        bq, cq = np.divmod(Q, dZ)
        self.groups = []
        for c in range(dZ):
            tgt = np.flatnonzero(cq == c)
            if tgt.size:
                self.groups.append((IZ[c].copy(), tgt, bq[tgt]))

    def app(self, v):
        """matrix of Y -> T, y |-> y (x) v"""
        v = np.asarray(v)
        out = np.zeros(self.pi3.shape[:2], np.int16)
        for c in np.flatnonzero(v):
            out += int(v[c]) * self.pi3[:, :, c]
        return to8(out, self.p)

    def pi(self):
        return self.pimat

    def S(self):
        N = self.Y.d * self.Z.d
        S = np.zeros((N, len(self.Q)), np.int8)
        S[self.Q, np.arange(len(self.Q))] = 1
        return S


class TensFree:
    """Y (x)_A Z for Z left-free with left basis m_1..m_r, realised as Y^r via
    y (x) z |-> (y f_i(z))_i ; no elimination.  Validated against the literal
    quotient definition by validate_tensor() on every case that is small enough."""
    mode = 'free'

    def __init__(self, Y, Z):
        alg = Y.alg
        p = alg.p
        self.p = p
        self.Y, self.Z = Y, Z
        self.fc = Z.fcoord()
        r = len(Z.left_basis)
        self.r = r
        dY = Y.d
        Ir = np.eye(r, dtype=np.int8)
        L = [np.kron(Ir, Y.L[a]) for a in range(alg.d)]
        R = []
        for a in range(alg.d):
            blocks = [[Y.Rc(mm(self.fc[i], mm(Z.R[a], Z.left_basis[j], p), p)) for j in range(r)]
                      for i in range(r)]
            R.append(np.block(blocks))
        self.T = Bimod(alg, L, R, '(%s)(x)%s' % (Y.name, Z.name))
        ar = np.arange(dY)
        self.groups = [(np.asarray(Z.left_basis[j]).copy(), j * dY + ar, ar.copy()) for j in range(r)]

    def app(self, v):
        v = to8(np.asarray(v), self.p)
        return np.vstack([self.Y.Rc(mm(self.fc[i], v, self.p)) for i in range(self.r)])

    def pi(self):
        dZ = self.Z.d
        I = np.eye(dZ, dtype=np.int8)
        pi3 = np.stack([self.app(I[c]) for c in range(dZ)], axis=2)
        return pi3.reshape(pi3.shape[0], -1)

    def S(self):
        dY, dZ = self.Y.d, self.Z.d
        S = np.zeros((dY * dZ, self.T.d), np.int8)
        for zvec, tgt, yidx in self.groups:
            for t, y in zip(tgt, yidx):
                S[y * dZ:(y + 1) * dZ, t] = zvec
        return S


def validate_tensor(t, full_rank_check=True):
    """Check that t really is Y (x)_A Z: pi kills exactly the balancing
    relations, S is a section, and the bimodule structure is the induced one."""
    Y, Z = t.Y, t.Z
    alg = Y.alg
    p = alg.p
    N = Y.d * Z.d
    P = t.pi()
    S = t.S()
    IY = np.eye(Y.d, dtype=np.int8)
    IZ = np.eye(Z.d, dtype=np.int8)
    assert np.array_equal(mm(P, S, p), np.eye(t.T.d, dtype=np.int8)), "pi S != id"
    rels = []
    for a in alg.gens:
        C = to8(np.kron(Y.R[a], IZ).astype(np.int16) - np.kron(IY, Z.L[a]), p)
        assert not mm(P, C, p).any(), "pi does not kill balancing relations"
        rels.append(C.T)
    if full_rank_check:
        piv, _ = rref(np.vstack(rels), p)
        assert len(piv) == N - t.T.d, "dimension of tensor product is wrong"
    for a in range(alg.d):
        assert np.array_equal(mm(t.T.L[a], P, p), mm(P, np.kron(Y.L[a], IZ), p))
        assert np.array_equal(mm(t.T.R[a], P, p), mm(P, np.kron(IY, Z.R[a]), p))
    return True


# ----------------------------------------------------------------------------
# homs
# ----------------------------------------------------------------------------

def hom_space(Y, Z, left=True, right=True):
    """Basis (h, dZ, dY) of the space of k-linear maps Y -> Z commuting with
    the left and/or right action."""
    alg = Y.alg
    p = alg.p
    dY, dZ = Y.d, Z.d
    IY = np.eye(dY, dtype=np.int16)
    IZ = np.eye(dZ, dtype=np.int16)
    Nb = None
    for a in alg.gens:
        for side in ('L', 'R'):
            if side == 'L' and not left:
                continue
            if side == 'R' and not right:
                continue
            Ya = Y.L[a] if side == 'L' else Y.R[a]
            Za = Z.L[a] if side == 'L' else Z.R[a]
            C = to8(np.kron(IZ, Ya.T.astype(np.int16)) - np.kron(Za.astype(np.int16), IY), p)
            CN = C if Nb is None else mm(C, Nb, p)
            nul = nullspace(CN, p)
            Nb = nul if Nb is None else mm(Nb, nul, p)
    return Nb.T.reshape(-1, dZ, dY).copy()


def left_coords(M, rng=None):
    """Left coordinates (m_i, f_i) of M: returns ms (h, dM), G (h, dA, dM) with
    m = sum_i G[i](m) . ms[i] for all m.  The f_i run over a basis of
    Hom_A(M, A); with rng, a random solution for the m_i is chosen."""
    alg = M.alg
    p = alg.p
    A = alg.bimod
    G = hom_space(M, A, left=True, right=False)
    h = len(G)
    dM = M.d
    rows = []
    for b in range(dM):
        rows.append(np.hstack([M.Lc(G[j][:, b]) for j in range(h)]))
    Amat = np.vstack(rows)
    Bv = np.eye(dM, dtype=np.int8).reshape(dM * dM, 1)
    X0, Nul = solve(Amat, Bv, p)   # raises if M is not left projective
    x = X0[:, 0].astype(np.int64)
    if rng is not None and Nul.shape[1]:
        x = (x + Nul.astype(np.int64) @ rng.integers(0, p, size=Nul.shape[1])) % p
    ms = to8(x, p).reshape(h, dM)
    # verify
    for b in range(dM):
        acc = np.zeros(dM, np.int64)
        for j in range(h):
            acc += M.Lc(G[j][:, b]).astype(np.int64) @ ms[j]
        assert np.array_equal(acc % p, np.eye(dM, dtype=np.int64)[b]), "left coordinates wrong"
    return ms, G


def coords_from_left_basis(M):
    fc = M.fcoord()
    return np.array(M.left_basis, dtype=np.int8), fc


# ----------------------------------------------------------------------------
# powered traces
# ----------------------------------------------------------------------------

def tpow(F, p, r, rng=None, conj=None):
    """trace(Fhat^(p^r)) mod p^(r+1) for an integer lift Fhat of F.
    rng: use a random lift instead of the 0..p-1 lift."""
    m = p ** (r + 1)
    n = p ** r
    Fh = np.asarray(F).astype(np.int64)
    if Fh.shape[0] == 0:
        return 0
    if rng is not None:
        Fh = Fh + p * rng.integers(0, m, size=Fh.shape)
    Fh %= m
    assert (m - 1) ** 2 * Fh.shape[0] < 2 ** 53
    Ff = Fh.astype(np.float64)

    def mul(A, B):
        C = A @ B
        np.mod(C, m, out=C)
        return C

    if n == 1:
        return int(np.trace(Fh)) % m
    if n == 2:
        return int((Fh * Fh.T).sum() % m)
    if n == 3:
        F2 = mul(Ff, Ff).astype(np.int64)
        return int((F2 * Fh.T).sum() % m)
    if n == 4:
        F2 = mul(Ff, Ff).astype(np.int64)
        return int((F2 * F2.T).sum() % m)
    if n == 5:
        F2 = mul(Ff, Ff)
        F4 = mul(F2, F2).astype(np.int64)
        return int((F4 * Fh.T).sum() % m)
    raise ValueError(n)


def tpow_python(F, p, r):
    """Same with Python integers and naive matrix products (self test only)."""
    m = p ** (r + 1)
    n = p ** r
    A = [[int(x) for x in row] for row in np.asarray(F)]
    d = len(A)
    P = [[int(i == j) for j in range(d)] for i in range(d)]
    for _ in range(n):
        P = [[sum(P[i][k] * A[k][j] for k in range(d)) % m for j in range(d)] for i in range(d)]
    return sum(P[i][i] for i in range(d)) % m


def random_invertible(d, p, rng):
    while True:
        G = rng.integers(0, p, size=(d, d))
        try:
            Gi = inv_mod(G, p)
            return to8(G, p), to8(Gi, p)
        except ValueError:
            continue


# ----------------------------------------------------------------------------
# context: words in M and X, prepend maps, rotations, partial traces
# ----------------------------------------------------------------------------

class Ctx:
    def __init__(self, alg, M, mode, cap):
        self.alg = alg
        self.p = alg.p
        self.M = M
        self.mode = mode
        self.cap = cap
        self.fac = {'A': alg.bimod, 'M': M}
        self.tens = {}
        self.lpc = {}
        self.cq = {}
        self.cache = {}
        self.validated = {}

    def mod(self, word):
        if len(word) == 1:
            return self.fac[word[0]]
        return self.tp(word).T

    def tp(self, word):
        if word in self.tens:
            t = self.tens[word]
            if t is None:
                raise TooBig(word)
            return t
        Y = self.mod(word[:-1])
        Z = self.fac[word[-1]]
        if self.mode == 'lit':
            if Y.d * Z.d > self.cap:
                self.tens[word] = None
                raise TooBig(word)
            t = TensLit(Y, Z)
        else:
            if Y.d * len(Z.left_basis) > self.cap:
                self.tens[word] = None
                raise TooBig(word)
            t = TensFree(Y, Z)
        self.tens[word] = t
        N = Y.d * Z.d
        if N <= VALIDATE_CAP:
            validate_tensor(t, full_rank_check=True)
            self.validated[word] = 'full'
        else:
            self.validated[word] = 'not validated (k-level dim %d)' % N
        return t

    def commq(self, word):
        """([B] projection, section indices) for B = mod(word); [B] = B/span{ab - ba}."""
        if word not in self.cq:
            B = self.mod(word)
            p = self.p
            rows = [to8(B.L[a].astype(np.int16) - B.R[a], p).T for a in self.alg.gens]
            self.cq[word] = quotient(np.vstack(rows), p, B.d)
        return self.cq[word]

    def Lp(self, j, m):
        """matrix of M^j -> M^(j+1), u |-> m (x) u (left-nested words)."""
        m = to8(np.asarray(m), self.p)
        key = (j, tuple(int(x) for x in m))
        if key in self.lpc:
            return self.lpc[key]
        p = self.p
        dM = self.M.d
        T1 = self.tp(('M',) * (j + 1))
        if j == 1:
            I = np.eye(dM, dtype=np.int8)
            out = np.stack([mm(T1.app(I[i]), m, p) for i in range(dM)], axis=1)
        else:
            Tj = self.tp(('M',) * j)
            prev = self.Lp(j - 1, m)
            out = np.zeros((T1.T.d, Tj.T.d), np.int8)
            for zvec, tgt, yidx in Tj.groups:
                out[:, tgt] = mm(T1.app(zvec), prev[:, yidx], p)
        self.lpc[key] = out
        return out

    def rho(self, j):
        """rotation of the last factor of M^j to the front (representative on M^j)."""
        if j == 1:
            return np.eye(self.M.d, dtype=np.int8)
        Tj = self.tp(('M',) * j)
        out = np.zeros((Tj.T.d, Tj.T.d), np.int8)
        for zvec, tgt, yidx in Tj.groups:
            out[:, tgt] = self.Lp(j - 1, zvec)[:, yidx]
        return out

    def bar(self, word, Ft, rng=None, full=True):
        """Induced map on [mod(word)] plus the well-definedness check
        pi_c Ft (L_a - R_a) = 0."""
        p = self.p
        pi_c, Q = self.commq(word)
        B = self.mod(word)
        PF = mm(pi_c, Ft, p)
        ok = True
        for a in self.alg.gens:
            Dm = to8(B.L[a].astype(np.int16) - B.R[a], p)
            if full:
                ok = ok and not mm(PF, Dm, p).any()
            else:
                V = to8(rng.integers(0, p, size=(B.d, 8)), p)
                ok = ok and not mm(PF, mm(Dm, V, p), p).any()
        return PF[:, Q].copy(), ok

    # ---- canonical iso M (x)_A A -> A (x)_A M ----
    def can(self):
        if 'can' not in self.cache:
            p = self.p
            M = self.M
            MA = self.tp(('M', 'A'))
            AM = self.tp(('A', 'M'))
            I = np.eye(M.d, dtype=np.int8)
            J = np.stack([mm(AM.app(I[d]), self.alg.one, p) for d in range(M.d)], axis=1)  # v -> 1 (x) v
            out = np.zeros((AM.T.d, MA.T.d), np.int8)
            for avec, tgt, midx in MA.groups:
                out[:, tgt] = mm(J, M.Rc(avec)[:, midx], p)   # m (x) a -> 1 (x) ma
            self.cache['can'] = out
        return self.cache['can']

    # ---- partial trace ----
    def coords(self, which):
        key = ('coords', which)
        if key not in self.cache:
            if which == 'hom':
                self.cache[key] = left_coords(self.M)
            elif which == 'hom-random':
                self.cache[key] = left_coords(self.M, rng=np.random.default_rng(12345))
            elif which == 'free':
                self.cache[key] = coords_from_left_basis(self.M)
        return self.cache[key]

    def Tsetup(self, X, which='hom'):
        key = ('T', X, which)
        if key in self.cache:
            return self.cache[key]
        p = self.p
        M = self.M
        Xb = self.fac[X]
        MX = self.tp(('M', X))
        XM = self.tp((X, 'M'))
        ms, G = self.coords(which)
        I = np.eye(Xb.d, dtype=np.int8)
        apps = [MX.app(I[c]) for c in range(Xb.d)]
        Xi, ci = [], []
        for i in range(len(ms)):
            Xi.append(np.stack([mm(apps[c], ms[i], p) for c in range(Xb.d)], axis=1))  # x -> m_i (x) x
            cm = np.zeros((Xb.d, XM.T.d), np.int8)
            for mvec, tgt, xidx in XM.groups:
                cm[:, tgt] = Xb.Rc(mm(G[i], mvec, p))[:, xidx]     # x' (x) m' -> x' f_i(m')
            ci.append(cm)
        # c_i is balanced: compare with the k-level bilinear map
        if Xb.d * M.d <= 3000:
            P = XM.pi()
            IM = np.eye(M.d, dtype=np.int8)
            for i in range(len(ms)):
                kl = np.zeros((Xb.d, Xb.d, M.d), np.int8)
                for d in range(M.d):
                    kl[:, :, d] = Xb.Rc(mm(G[i], IM[d], p))
                assert np.array_equal(mm(ci[i], P, p), kl.reshape(Xb.d, -1)), "c_i not well defined on (x)_A"
        self.cache[key] = (Xi, ci)
        return self.cache[key]

    def Ttilde(self, X, f, which='hom'):
        p = self.p
        Xi, ci = self.Tsetup(X, which)
        acc = np.zeros((self.fac[X].d,) * 2, np.int32)
        for a, c in zip(Xi, ci):
            acc += mm(c, mm(f, a, p), p)
        return to8(acc, p)

    # ---- tau_n ----
    def tausetup(self, X, n):
        key = ('tau', X, n)
        if key in self.cache:
            return self.cache[key]
        p = self.p
        M = self.M
        Xb = self.fac[X]
        MX = self.tp(('M', X))
        XM = self.tp((X, 'M'))
        IX = np.eye(Xb.d, dtype=np.int8)
        if n == 1:
            Sw = np.zeros((MX.T.d, XM.T.d), np.int8)   # x' (x) m' -> m' (x) x'
            for mvec, tgt, xidx in XM.groups:
                for beta, c in zip(tgt, xidx):
                    Sw[:, beta] = mm(MX.app(IX[c]), mvec, p)
            res = ('n1', Sw)
        else:
            wordW = ('M',) * n + (X,)
            W = self.tp(wordW)
            Mn = self.tp(('M',) * n)
            dW = W.T.d
            dMn = Mn.T.d
            dMn1 = self.mod(('M',) * (n - 1)).d
            grp_c = np.empty(dMn, np.int64)
            b_c = np.empty(dMn, np.int64)
            for gi, (zvec, tgt, yidx) in enumerate(Mn.groups):
                grp_c[tgt] = gi
                b_c[tgt] = yidx
            Psi = np.zeros((MX.T.d, dW), np.int8)
            bp = np.zeros(dW, np.int64)
            for xvec, tgtw, cidx in W.groups:
                Ax = MX.app(xvec)
                for gi, (mvec, _, _) in enumerate(Mn.groups):
                    sel = np.flatnonzero(grp_c[cidx] == gi)
                    if sel.size:
                        Psi[:, tgtw[sel]] = mm(Ax, mvec, p)[:, None]
                bp[tgtw] = b_c[cidx]
            if dMn1 * dW * XM.T.d > 4e8:
                raise TooBig(wordW)
            Hb = np.zeros((dMn1, dW, XM.T.d), np.int8)
            appW = {}
            for mvec, tgtb, xidx in XM.groups:
                Lpm = self.Lp(n - 1, mvec)
                for beta, c in zip(tgtb, xidx):
                    c = int(c)
                    if c not in appW:
                        appW[c] = W.app(IX[c])
                    Hb[:, :, beta] = mm(appW[c], Lpm, p).T
            del appW
            idx_by_b = [np.flatnonzero(bp == b) for b in range(dMn1)]
            res = ('n', Psi, Hb, idx_by_b, dW)
        self.cache[key] = res
        return res

    def tautilde(self, X, n, f):
        p = self.p
        st = self.tausetup(X, n)
        if st[0] == 'n1':
            return mm(st[1], f, p)
        _, Psi, Hb, idx_by_b, dW = st
        coef = mm(f, Psi, p)
        tau = np.zeros((dW, dW), np.int8)
        for b, ws in enumerate(idx_by_b):
            if ws.size:
                tau[:, ws] = mm(Hb[b], coef[:, ws], p)
        return tau

    # ---- brute force k-level reference (literal definitions) ----
    def Ek(self, word):
        """evaluation matrix: k-level tensor product of the factors -> mod(word)"""
        key = ('Ek', word)
        if key not in self.cache:
            if len(word) == 1:
                self.cache[key] = np.eye(self.fac[word[0]].d, dtype=np.int8)
            else:
                Ep = self.Ek(word[:-1])
                dZ = self.fac[word[-1]].d
                self.cache[key] = mm(self.tp(word).pi(), np.kron(Ep, np.eye(dZ, dtype=np.int8)), self.p)
        return self.cache[key]

    def brute_tau_check(self, X, n, f, taubar):
        p = self.p
        dM = self.M.d
        dX = self.fac[X].d
        wordW = ('M',) * n + (X,)
        MX = self.tp(('M', X))
        XM = self.tp((X, 'M'))
        E = self.Ek(wordW)
        g = mm(XM.S(), mm(f, MX.pi(), p), p)          # k-level (m,x) -> (x',m')
        pre = dM ** (n - 1)
        Kf = np.kron(np.eye(pre, dtype=np.int8), g)
        q, c, d = np.unravel_index(np.arange(pre * dX * dM), (pre, dX, dM))
        dst = np.ravel_multi_index((d, q, c), (dM, pre, dX))
        Ktau = mm(E[:, dst], Kf, p)
        pi_c, _ = self.commq(wordW)
        return np.array_equal(mm(pi_c, Ktau, p), mm(taubar, mm(pi_c, E, p), p))

    def brute_rho_check(self, j, rhobar):
        p = self.p
        dM = self.M.d
        word = ('M',) * j
        E = self.Ek(word)
        pre = dM ** (j - 1)
        q, d = np.unravel_index(np.arange(pre * dM), (pre, dM))
        dst = np.ravel_multi_index((d, q), (dM, pre))
        pi_c, _ = self.commq(word)
        return np.array_equal(mm(pi_c, E[:, dst], p), mm(rhobar, mm(pi_c, E, p), p))

    # ---- generators of test maps ----
    def fgen(self, X):
        key = ('fgen', X)
        if key not in self.cache:
            p = self.p
            alg = self.alg
            MX = self.tp(('M', X)).T
            XM = self.tp((X, 'M')).T
            AA = free_bimod(alg)
            HA = hom_space(MX, AA)                          # (h, dAA, dMX)
            Bt = np.stack([mm(XM.L[s], XM.R[t], p) for s in range(alg.d) for t in range(alg.d)])
            self.cache[key] = (HA, Bt)
        return self.cache[key]

    def random_proj_f(self, X, rng, d):
        """sum of d composites MX -> A(x)A -> XM of bimodule maps"""
        p = self.p
        HA, Bt = self.fgen(X)
        dXM = Bt.shape[1]
        dMX = HA.shape[2]
        acc = np.zeros((dXM, dMX), np.int32)
        if len(HA) == 0:
            return to8(acc, p)
        if d == 0:
            # uniformly random element of the whole space of maps factoring through a
            # projective bimodule: image of a uniformly random element of
            # Hom(A(x)A, XM) (x) Hom(MX, A(x)A), i.e. sum over the basis w of XM of
            # (1(x)1 -> w) o alpha_w with independent uniform alpha_w.
            co = rng.integers(0, p, size=(dXM, len(HA)))
            Cw = np.tensordot(co, HA.astype(np.int64), axes=1) % p            # (w, s, y)
            f = np.einsum('sxw,wsy->xy', Bt.astype(np.int64), Cw)
            return to8(f, p)
        for _ in range(d):
            co = rng.integers(0, p, size=len(HA))
            if rng.integers(0, 3) == 0:          # sometimes a sparse combination
                mask = rng.integers(0, len(HA), size=len(HA)) < 2
                co = co * mask
            alpha = to8(np.tensordot(co, HA.astype(np.int64), axes=1), p)
            w = to8(rng.integers(0, p, size=dXM), p)
            beta = mm(Bt, w, p).T                 # column (s,t) = s.w.t
            acc += mm(beta, alpha, p)
        return to8(acc, p)

    def bimod_homs(self, X):
        key = ('bh', X)
        if key not in self.cache:
            MX = self.tp(('M', X)).T
            XM = self.tp((X, 'M')).T
            if MX.d * XM.d > 4500:
                self.cache[key] = None
            else:
                self.cache[key] = hom_space(MX, XM)
        return self.cache[key]

    def is_bimod_map(self, X, f):
        p = self.p
        MX = self.tp(('M', X)).T
        XM = self.tp((X, 'M')).T
        for a in self.alg.gens:
            if not np.array_equal(mm(f, MX.L[a], p), mm(XM.L[a], f, p)):
                return False
            if not np.array_equal(mm(f, MX.R[a], p), mm(XM.R[a], f, p)):
                return False
        return True


# ----------------------------------------------------------------------------
# drivers
# ----------------------------------------------------------------------------

VALIDATE_CAP = 2600
BRUTE_CAP = 4200
LOG = []


def log(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True)
    LOG.append(s)


class Sanity:
    def __init__(self):
        self.c = {}

    def add(self, name, ok):
        t = self.c.setdefault(name, [0, 0])
        t[0] += 1
        t[1] += 0 if ok else 1

    def as_dict(self):
        return {k: {'checks': v[0], 'violations': v[1]} for k, v in self.c.items()}


def ntrials(dW, scale):
    if dW <= 200:
        n = 40
    elif dW <= 800:
        n = 20
    elif dW <= 1600:
        n = 8
    else:
        n = 5
    return max(1, int(round(n * scale)))


def eval_id1(ctx, X, n, r, f, rng, san, first, extra_checks=True):
    """returns (t_n(T(f)), t_n(tau_n(f)), info)"""
    p = ctx.p
    alg = ctx.alg
    Xb = ctx.fac[X]
    wordW = ('M',) * n + (X,)
    dW = ctx.mod(wordW).d
    # T(f)
    Tt = ctx.Ttilde(X, f)
    strict = True
    for a in alg.gens:
        strict = strict and not mm(Tt, to8(Xb.L[a].astype(np.int16) - Xb.R[a], p), p).any()
    Tb, okT = ctx.bar((X,), Tt)
    san.add('T(f) well defined on [X]', okT)
    san.add('[informative only, NOT required] chosen representative of T(f) on X kills ax-xa before passing to [X]', strict)
    tT = tpow(Tb, p, r)
    # tau_n(f)
    tau = ctx.tautilde(X, n, f)
    full = first or dW <= 1200
    tb, okt = ctx.bar(wordW, tau, rng=rng, full=full)
    san.add('tau_n(f) well defined on [M^n X]' + ('' if full else ' (Freivalds, 8 random vectors)'), okt)
    ttau = tpow(tb, p, r)
    info = {'dimX_': int(Tb.shape[0]), 'dimW_': int(tb.shape[0])}
    if extra_checks:
        # lift independence
        if r >= 1 and (first or tb.shape[0] <= 400):
            san.add('t_n independent of integer lift', tpow(Tb, p, r, rng=rng) == tT)
            san.add('t_n independent of integer lift', tpow(tb, p, r, rng=rng) == ttau)
        # basis independence (small dims)
        if tb.shape[0] <= 150 and tb.shape[0] > 0:
            G, Gi = random_invertible(tb.shape[0], p, rng)
            san.add('t_n independent of basis', tpow(mm(G, mm(tb, Gi, p), p), p, r, rng=rng) == ttau)
        if Tb.shape[0] > 0:
            G, Gi = random_invertible(Tb.shape[0], p, rng)
            san.add('t_n independent of basis', tpow(mm(G, mm(Tb, Gi, p), p), p, r, rng=rng) == tT)
        if first:
            # coordinate independence of T
            T2 = ctx.Ttilde(X, f, which='hom-random')
            T2b, _ = ctx.bar((X,), T2)
            san.add('T(f) independent of the choice of left coordinates', np.array_equal(T2b, Tb))
            if ctx.M.left_basis is not None:
                T3 = ctx.Ttilde(X, f, which='free')
                T3b, _ = ctx.bar((X,), T3)
                san.add('T(f) independent of the choice of left coordinates', np.array_equal(T3b, Tb))
            # brute force k-level definition of tau_n
            if ctx.M.d ** n * Xb.d <= BRUTE_CAP:
                san.add('tau_n(f) agrees with brute-force k-level definition (incl. well-definedness)',
                        ctx.brute_tau_check(X, n, f, tb))
    return tT, ttau, info


def choose_ctx(ctxs, words, extra=None):
    """first context (literal preferred) in which all words can be built"""
    for ctx in ctxs:
        try:
            for w in words:
                if len(w) > 1:
                    ctx.tp(w)
            if extra is not None:
                extra(ctx)
            return ctx
        except TooBig:
            continue
    return None


def run_group(alg, Mname, p, ns, args, rng, rows, san, failures, id2rows):
    M = make_M(alg, Mname)
    if M is None:
        return
    ctxs = [Ctx(alg, M, 'lit', args.litcap)]
    if M.left_basis is not None:
        ctxs.append(Ctx(alg, M, 'free', args.dcap))
    is_AplusP = Mname.startswith('A+')
    for (n, r) in ns:
        m = p ** (r + 1)
        # ------------- Identity 1 -------------
        if not args.skip_id1:
            for X in ('A', 'M'):
                t0 = time.time()
                wordW = ('M',) * n + (X,)
                base = {'identity': 1, 'alg': alg.name, 'M': Mname, 'X': X, 'p': p, 'n': n}
                ctx = choose_ctx(ctxs, [('M', X), (X, 'M'), wordW], extra=lambda c: c.tausetup(X, n))
                if ctx is None:
                    rows.append(dict(base, status='SKIPPED (size)'))
                    log('ID1 %s M=%s X=%s p=%d n=%d: SKIPPED (size)' % (alg.name, Mname, X, p, n))
                    continue
                dW = ctx.mod(wordW).d
                HA, _ = ctx.fgen(X)
                nt = ntrials(dW, args.scale)
                fails = 0
                nonzero_f = 0
                vals = set()
                prev_tau = None
                shuffled = [0, 0]
                for t in range(nt):
                    # d = 0: uniform over ALL maps factoring through a projective (a sum of
                    # dim(XM) composites); otherwise a sum of d random composites
                    d = 0 if t % 2 == 0 else (1 if t % 8 == 7 else int(rng.integers(2, 5)))
                    f = ctx.random_proj_f(X, rng, d)
                    if t < 3:
                        san.add('generated f is a bimodule map', ctx.is_bimod_map(X, f))
                    nonzero_f += int(f.any())
                    tT, ttau, info = eval_id1(ctx, X, n, r, f, rng, san, first=(t == 0))
                    vals.add(tT)
                    if prev_tau is not None:      # sensitivity control: T(f) against tau_n(f') for another f'
                        shuffled[0] += 1
                        shuffled[1] += int(tT != prev_tau)
                    prev_tau = ttau
                    if tT != ttau:
                        fails += 1
                        rec = dict(base, kind='proj-factoring', d=d, tT=tT, ttau=ttau, modulus=m,
                                   mode=ctx.mode, f=f.tolist() if f.size <= 4000 else 'too large')
                        failures.append(rec)
                        log('  FAILURE Identity 1:', {k: v for k, v in rec.items() if k != 'f'})
                row = dict(base, status='ran', mode=ctx.mode, dimW=int(dW), dimWbar=info['dimW_'],
                           dimXbar=info['dimX_'], dimHomToAA=int(len(HA)), trials=nt, failures=fails,
                           nonzero_f=nonzero_f, distinct_values_tT=sorted(vals), modulus=m,
                           shuffled_pairs=shuffled[0], shuffled_pair_disagreements=shuffled[1])
                # ---- negative controls ----
                neg = {}
                if X == 'A':
                    f = ctx.can()
                    tT, ttau, _ = eval_id1(ctx, X, n, r, f, rng, san, first=True)
                    neg['identity'] = {'tT': tT, 'ttau': ttau, 'congruence_holds': tT == ttau}
                    # consistency of tau_n(can) with the rotation rho_n
                    rb, okr = ctx.bar(('M',) * n, ctx.rho(n))
                    san.add('rho_n well defined on [M^n]', okr)
                    san.add('t_n(tau_n(id)) == t_n(rho_n) (two code paths)', tpow(rb, p, r) == ttau)
                HB = ctx.bimod_homs(X)
                if HB is None:
                    neg['random_bimodule_maps'] = 'skipped (Hom space linear system too large)'
                elif len(HB) == 0:
                    neg['random_bimodule_maps'] = 'Hom_bimod(MX,XM)=0'
                else:
                    nt2 = max(1, nt // 2)
                    nf = 0
                    for t in range(nt2):
                        co = rng.integers(0, p, size=len(HB))
                        f = to8(np.tensordot(co, HB.astype(np.int64), axes=1), p)
                        tT, ttau, _ = eval_id1(ctx, X, n, r, f, rng, san, first=False, extra_checks=False)
                        nf += int(tT != ttau)
                    neg['random_bimodule_maps'] = {'trials': nt2, 'congruence_fails': nf,
                                                   'dimHom': int(len(HB))}
                row['negative_control'] = neg
                row['seconds'] = round(time.time() - t0, 1)
                rows.append(row)
                log('ID1 %s M=%s X=%s p=%d n=%d [%s dimW=%d [W]=%d]: trials=%d failures=%d values=%s shuffled-disagree=%d/%d neg=%s  (%.1fs)' % (
                    alg.name, Mname, X, p, n, ctx.mode, dW, info['dimW_'], nt, fails, sorted(vals),
                    shuffled[1], shuffled[0], json.dumps(neg), time.time() - t0))
        # ------------- Identity 2 -------------
        if not args.skip_id2 and (is_AplusP or args.id2_all):
            t0 = time.time()
            base = {'identity': 2, 'alg': alg.name, 'M': Mname, 'p': p, 'n': n,
                    'hypothesis_M=A+P': is_AplusP}
            vals_by_mode = {}
            for ctx in ctxs:
                try:
                    ctx.tp(('M', 'A'))
                    ctx.tp(('A', 'M'))
                    for j in range(2, n + 2):
                        ctx.tp(('M',) * j)
                except TooBig:
                    continue
                A = alg.bimod
                Lt = ctx.Ttilde('A', ctx.can())
                # direct formula [x] -> sum_i [f_i(m_i x)]
                ms, G = ctx.coords('hom')
                Ld = np.zeros((A.d, A.d), np.int32)
                I = np.eye(A.d, dtype=np.int8)
                for i in range(len(ms)):
                    for c in range(A.d):
                        Ld[:, c] += mm(G[i], mm(M.R[c], ms[i], p), p)
                san.add('L = T(id_M) agrees with direct formula sum_i f_i(m_i x)', np.array_equal(to8(Ld, p), Lt))
                Lb, okL = ctx.bar(('A',), Lt)
                san.add('L well defined on [A]', okL)
                dimMbar = len(ctx.commq(('M',))[1])
                rn, ok1 = ctx.bar(('M',) * n, ctx.rho(n))
                rn1, ok2 = ctx.bar(('M',) * (n + 1), ctx.rho(n + 1))
                san.add('rho_j well defined on [M^j]', ok1)
                san.add('rho_j well defined on [M^j]', ok2)
                for j, rb in ((n, rn), (n + 1, rn1)):
                    if j >= 2 and M.d ** j <= BRUTE_CAP:
                        san.add('rho_j agrees with brute-force k-level definition', ctx.brute_rho_check(j, rb))
                tL = tpow(Lb, p, r)
                trn = tpow(rn, p, r)
                trn1 = tpow(rn1, p, r)
                if r >= 1:
                    san.add('t_n independent of integer lift', tpow(rn, p, r, rng=rng) == trn)
                    san.add('t_n independent of integer lift', tpow(rn1, p, r, rng=rng) == trn1)
                    san.add('t_n independent of integer lift', tpow(Lb, p, r, rng=rng) == tL)
                rhs = (dimMbar + trn - trn1) % m
                vals_by_mode[ctx.mode] = dict(tL=tL, dimMbar=int(dimMbar), t_rho_n=trn, t_rho_n1=trn1,
                                              rhs=rhs, holds=(tL == rhs), dim_Mn=int(ctx.mod(('M',) * n).d),
                                              dim_Mn1=int(ctx.mod(('M',) * (n + 1)).d),
                                              dim_Mn_bar=int(rn.shape[0]), dim_Mn1_bar=int(rn1.shape[0]))
                if ctx.mode == 'lit' and len(ctxs) > 1 and ctxs[1].cap >= ctx.mod(('M',) * (n + 1)).d \
                        and ctx.mod(('M',) * (n + 1)).d <= args.crosscap:
                    continue      # also run free mode as a cross-check
                break
            if not vals_by_mode:
                id2rows.append(dict(base, status='SKIPPED (size)'))
                log('ID2 %s M=%s p=%d n=%d: SKIPPED (size)' % (alg.name, Mname, p, n))
            else:
                if len(vals_by_mode) == 2:
                    a, b = vals_by_mode['lit'], vals_by_mode['free']
                    san.add('Identity-2 quantities agree between literal and free tensor constructions',
                            all(a[k] == b[k] for k in ('tL', 'dimMbar', 't_rho_n', 't_rho_n1', 'dim_Mn_bar', 'dim_Mn1_bar')))
                mode = 'lit' if 'lit' in vals_by_mode else 'free'
                v = vals_by_mode[mode]
                row = dict(base, status='ran', mode='+'.join(vals_by_mode.keys()), modulus=m, **v,
                           seconds=round(time.time() - t0, 1))
                id2rows.append(row)
                if is_AplusP and not v['holds']:
                    failures.append(dict(row, kind='identity2'))
                log('ID2 %s M=%s p=%d n=%d [%s]: t(L)=%d dim[M]=%d t(rho_n)=%d t(rho_n+1)=%d rhs=%d mod %d -> %s  (%.1fs)' % (
                    alg.name, Mname, p, n, row['mode'], v['tL'], v['dimMbar'], v['t_rho_n'], v['t_rho_n1'],
                    v['rhs'], m, 'HOLDS' if v['holds'] else 'FAILS', time.time() - t0))
    # record which tensor products were validated against the definition
    for ctx in ctxs:
        for w, s in ctx.validated.items():
            san.add('tensor product (%s mode) validated against the quotient definition' % ctx.mode
                    if s == 'full' else 'tensor product (%s mode) too large to validate [count only]' % ctx.mode, True)
    del ctxs
    gc.collect()


M_LISTS = {
    'A1': ['AA', 'A+AA', 'tw', 'tw+AA'],
    'A2': ['AA', 'A+AA', 'A+P(e1,e1)', 'A+P(e1,e2)', 'tw', 'tw+AA'],
    'A3': ['AA', 'A+AA', 'A+P(e11,e11)', 'A+P(e11,e22)', 'A+P(e22,e11)', 'A+P(e22,e22)'],
}
NS = {2: [(1, 0), (2, 1), (4, 2)], 3: [(1, 0), (3, 1)], 5: [(1, 0), (5, 1)]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--p', type=int, nargs='+', default=[2, 3, 5])
    ap.add_argument('--alg', nargs='+', default=['A1', 'A2', 'A3'])
    ap.add_argument('--M', nargs='+', default=None)
    ap.add_argument('--n', type=int, nargs='+', default=None)
    ap.add_argument('--seed', type=int, default=20261227)
    ap.add_argument('--scale', type=float, default=1.0, help='multiplier for the number of trials')
    ap.add_argument('--litcap', type=int, default=3000, help='max k-level dim of one literal tensor step')
    ap.add_argument('--dcap', type=int, default=4100, help='max dim of a tensor product in free mode')
    ap.add_argument('--crosscap', type=int, default=800)
    ap.add_argument('--skip-id1', action='store_true')
    ap.add_argument('--skip-id2', action='store_true')
    ap.add_argument('--no-id2-extra', dest='id2_all', action='store_false',
                    help='do not evaluate Identity 2 for M outside its hypothesis (M not of the form A+P)')
    ap.add_argument('--tag', default=None)
    args = ap.parse_args()
    rng = np.random.default_rng(args.seed)
    t0 = time.time()
    selftest_linalg(np.random.default_rng(1))
    # self test of tpow against Python integers
    for p, r in ((2, 1), (2, 2), (3, 1), (5, 1)):
        for _ in range(5):
            F = rng.integers(0, p ** (r + 1), size=(6, 6))
            assert tpow(F, p, r) == tpow_python(F, p, r)
    log('self tests of linear algebra and t_n passed')
    rows, id2rows, failures = [], [], []
    san = Sanity()
    for p in args.p:
        for an in args.alg:
            alg = Algebra(an, p)
            for Mname in (args.M or M_LISTS[an]):
                ns = [x for x in NS[p] if args.n is None or x[0] in args.n]
                run_group(alg, Mname, p, ns, args, rng, rows, san, failures, id2rows)
    log('')
    log('==== SUMMARY ====')
    log('Identity 1 (proj-factoring f): cases run = %d, skipped = %d, total trials = %d, total failures = %d' % (
        sum(r['status'] == 'ran' for r in rows), sum(r['status'] != 'ran' for r in rows),
        sum(r.get('trials', 0) for r in rows), sum(r.get('failures', 0) for r in rows)))
    hyp = [r for r in id2rows if r['hypothesis_M=A+P']]
    log('Identity 2 (M = A+P): cases run = %d, skipped = %d, failures = %d' % (
        sum(r['status'] == 'ran' for r in hyp), sum(r['status'] != 'ran' for r in hyp),
        sum(r['status'] == 'ran' and not r['holds'] for r in hyp)))
    ext = [r for r in id2rows if not r['hypothesis_M=A+P'] and r['status'] == 'ran']
    log('Identity 2 formula evaluated OUTSIDE its hypothesis (M = AA, tw, tw+AA; informative): cases = %d, formula fails in %d' % (
        len(ext), sum(not r['holds'] for r in ext)))
    log('sanity checks:')
    for k, v in sorted(san.as_dict().items()):
        log('   %-95s checks=%d violations=%d' % (k, v['checks'], v['violations']))
    log('total time %.1fs' % (time.time() - t0))
    tag = args.tag or ('p' + '_'.join(str(x) for x in args.p))
    out = {'args': vars(args), 'identity1': rows, 'identity2': id2rows, 'failures': failures,
           'sanity': san.as_dict(), 'seconds': round(time.time() - t0, 1)}
    os.makedirs(os.path.join(HERE, 'results'), exist_ok=True)
    with open(os.path.join(HERE, 'results', 'results_%s.json' % tag), 'w') as fh:
        json.dump(out, fh, indent=1)
    with open(os.path.join(HERE, 'results', 'log_%s.txt' % tag), 'w') as fh:
        fh.write('\n'.join(LOG) + '\n')


if __name__ == '__main__':
    main()
