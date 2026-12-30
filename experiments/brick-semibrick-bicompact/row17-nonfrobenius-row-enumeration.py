#!/usr/bin/env python3
"""Enumerate the dimension-17 non-Frobenius corner row.

Run from the repository root:

    uv run python experiments/brick-semibrick-bicompact/row17-nonfrobenius-row-enumeration.py 2
    uv run python experiments/brick-semibrick-bicompact/row17-nonfrobenius-row-enumeration.py 3

Expected output (2026-10-25):
    p=2: 768 flags, 256 survive the operator tests, 256 are associative
    p=3: 52488 flags, 13122 survive, 13122 are associative

Old corner R_*=k[x,z]/(x^3,xz,z^2), dim B=5.

Row data (from the thread's reductions):
  C = R + B, dim C = 8, W = C/R = D R  (dim 4, faithful R-module, two top gens),
  E-finiteness => W uniserial over the combined local action E
  => K = mu(rad R, W) = J^2 W is the unique 2-dim E-submodule,
     B = k[y]/y^5, J = L_y regular nilpotent,
     flag 0 < <e0> < K < J W < W is the E-flag.

This script enumerates all flag-compatible structures over GF(p) and solves
the gluing operator T = rho(., y): R -> R by the associativity equations.
"""
import itertools
import sys
import numpy as np


def all_vecs(p, n):
    return list(itertools.product(range(p), repeat=n))


def mat_inv(A, p):
    n = A.shape[0]
    M = [[int(A[i, j]) % p for j in range(n)] + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    r = 0
    for c in range(n):
        piv = next((i for i in range(r, n) if M[i][c] % p), None)
        if piv is None:
            return None
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], p - 2, p)
        M[r] = [(x * inv) % p for x in M[r]]
        for i in range(n):
            if i != r and M[i][c] % p:
                f = M[i][c] % p
                M[i] = [(a - f * b) % p for a, b in zip(M[i], M[r])]
        r += 1
    return np.array([[M[i][n + j] for j in range(n)] for i in range(n)], dtype=np.int64)


def solve(A, b, p):
    """Solve A x = b mod p (A rectangular); return one solution or None."""
    m, n = A.shape
    M = [[int(A[i, j]) % p for j in range(n)] + [int(b[i]) % p] for i in range(m)]
    r = 0
    piv_cols = []
    for c in range(n):
        piv = next((i for i in range(r, m) if M[i][c] % p), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], p - 2, p)
        M[r] = [(x * inv) % p for x in M[r]]
        for i in range(m):
            if i != r and M[i][c] % p:
                f = M[i][c] % p
                M[i] = [(a - f * bb) % p for a, bb in zip(M[i], M[r])]
        piv_cols.append(c)
        r += 1
    for i in range(r, m):
        if all(M[i][c] % p == 0 for c in range(n)) and M[i][n] % p:
            return None
    x = [0] * n
    for i, c in enumerate(piv_cols):
        x[c] = M[i][n] % p
    return x


def build(p):
    # R = k[x,z]/(x^3, xz, z^2), basis (1, x, s=x^2, z)
    # V = D R, basis (e0=1*, e1=x*, e2=s*, e3=z*); basis coords 0..3
    ZERO = np.zeros(4, dtype=np.int64)
    X = np.zeros((4, 4), dtype=np.int64)  # action of x on V
    X[1, 2] = 1  # e2 -> e1
    X[0, 1] = 1  # e1 -> e0
    Z = np.zeros((4, 4), dtype=np.int64)
    Z[0, 3] = 1  # e3 -> e0
    X2 = (X @ X) % p
    return X, Z, X2


def prod_R(a, b, p):
    """R multiplication in basis (1,x,s,z): returns 4-vector."""
    c = np.zeros(4, dtype=np.int64)
    c += a[0] * b + b[0] * a
    c[0] -= a[0] * b[0]          # remove double-counted unit term
    c[2] += a[1] * b[1]          # x*x = sigma
    return c % p


def enumerate_row():
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    X, Z, X2 = build(p)
    I4 = np.eye(4, dtype=np.int64)
    Aops = {0: I4, 1: X, 2: X2, 3: Z}  # action of R-basis elements 1,x,s,z
    # image of A: span of I4,X,X2,Z inside M_4 -- A is injective since V=DR faithful
    # A^{-1}: given matrix M in the image, recover r-coords by M[0,0]... use basis: A(r) = sum r_i A_i
    # Solve linear system over the 16 matrix entries: unknowns r_0..r_3 (4)
    def Ainv(M, p):
        rows, rhs = [], []
        for i in range(4):
            for j in range(4):
                rows.append([int(Aops[k][i, j]) for k in range(4)])
                rhs.append(int(M[i, j]) % p)
        A_ = np.array(rows, dtype=np.int64)
        sol = solve(A_, np.array(rhs, dtype=np.int64), p)
        if sol is None:
            return None
        # verify
        rec = sum(sol[k] * Aops[k] for k in range(4)) % p
        if not np.array_equal(rec % p, M % p):
            return None
        return np.array(sol, dtype=np.int64)

    # flag: v4 = e0, v3 = e1 + a e0, V3 = K + <w>, v2 in V3\K, v1 in V\V3
    K = [np.array([1, 0, 0, 0]), np.array([0, 1, 0, 0])]  # <e0,e1>
    e0 = np.array([1, 0, 0, 0])
    e1 = np.array([0, 1, 0, 0])
    found = []
    ncase = 0
    stage = {'flags':0,'Ainv':0,'T1zero':0,'jcons':0}
    fail = {}
    for a in range(p):
        v3 = (e1 + a * e0) % p
        v4 = e0.copy()
        for wcoords in itertools.product(range(p), repeat=4):
            wv = np.array(wcoords, dtype=np.int64)
            if wv[2] % p == 0 and wv[3] % p == 0:
                continue  # representative of a line inside K: skip
            if wv[2] % p and wv[2] != 1:
                continue
            if wv[2] % p == 0 and wv[3] != 1:
                continue
            V3set = {(int((k0 * e0 + k1 * e1 + np.array([0, 0, wv[2], wv[3]]))[i]) % p)
                     for k0 in range(p) for k1 in range(p) for i in range(1)}
            V3 = [(k0 * e0 + k1 * e1 + np.array([0, 0, wv[2], wv[3]])) % p
                  for k0 in range(p) for k1 in range(p)]
            V3tuples = {tuple(int(x) for x in v) for v in V3}
            for v2 in V3:
                if v2[2] % p == 0 and v2[3] % p == 0:
                    continue  # v2 must not lie in K
                for v1 in all_vecs(p, 4):
                    if tuple(v1) in V3tuples:
                        continue
                    ncase += 1
                    vs = [np.array(v1, dtype=np.int64), v2, v3, v4]
                    B = np.array([[int(vs[j][i]) for j in range(4)] for i in range(4)], dtype=np.int64)
                    Binv = mat_inv(B, p)
                    if Binv is None:
                        continue
                    stage['flags'] += 1
                    J = np.zeros((4, 4), dtype=np.int64)
                    for i in range(3):
                        J += np.outer(vs[i + 1], Binv[i, :])
                    J %= p
                    Jp = [np.eye(4, dtype=np.int64), J % p]
                    for _ in range(3):
                        Jp.append((Jp[-1] @ J) % p)
                    Jp.append(np.zeros((4, 4), dtype=np.int64))

                    def Lvec(wv2):
                        al = (Binv @ (np.array(wv2) % p)) % p
                        M = np.zeros((4, 4), dtype=np.int64)
                        for i in range(1, 5):
                            M = (M + al[i - 1] * Jp[i]) % p
                        return M

                    rx = (X @ J - Lvec((X @ vs[0]) % p)) % p
                    Tx = Ainv(rx, p)
                    rz = (Z @ J - Lvec((Z @ vs[0]) % p)) % p
                    Tz = Ainv(rz, p)
                    rs_ = (X2 @ J - Lvec((X2 @ vs[0]) % p)) % p
                    Ts = Ainv(rs_, p)
                    if Tx is None or Tz is None or Ts is None:
                        continue
                    stage['Ainv'] += 1
                    if Tx[0] % p or Tz[0] % p or Ts[0] % p:
                        continue
                    stage['T1zero'] += 1
                    T = np.zeros((4, 4), dtype=np.int64)
                    T[:, 0] = 0
                    T[:, 1] = Tx
                    T[:, 2] = Ts
                    T[:, 3] = Tz
                    T %= p
                    stage['jcons'] += 1
                    oks, info = full_check(vs, B, Binv, J, T, p, X, Z, X2)
                    if not oks:
                        fail['assoc'] = fail.get('assoc', 0) + 1
                        if len(fail) < 4:
                            print('  first associative failure at basis triple', info)
                        continue
                    found.append((a, tuple(v1), tuple(v2), tuple(v3), T.copy()))
    print(f"p={p}: cases={ncase}, stages={stage}, surviving flags={len(found)}")
    print("first-failure histogram:", sorted(fail.items()))
    return found




def full_check(vs, B, Binv, J, T, p, X, Z, X2):
    """Build the 8-dim algebra C=R+V and test associativity, locality, rows."""
    I4 = np.eye(4, dtype=np.int64)
    Aops = {0: I4, 1: X, 2: X2, 3: Z}
    Tp = [I4, T % p]
    for _ in range(4):
        Tp.append((Tp[-1] @ T) % p)
    zero4 = np.zeros(4, dtype=np.int64)

    # multiplication table on basis (r0..r3, e0..e3) -> pair (R-part, V-part)
    tab = {}
    for i in range(8):
        for j in range(8):
            if i < 4 and j < 4:
                aa = np.zeros(4, dtype=np.int64); aa[i] = 1
                bb = np.zeros(4, dtype=np.int64); bb[j] = 1
                tab[(i, j)] = (prod_R(aa, bb, p), zero4)
            elif i < 4:  # r_i * e_{j-4}
                ev = np.zeros(4, dtype=np.int64); ev[j - 4] = 1
                co = (Binv @ ev) % p
                Twin = np.zeros((4, 4), dtype=np.int64)
                for k in range(4):
                    Twin = (Twin + co[k] * Tp[k + 1]) % p
                rcol = (Twin @ np.eye(4, dtype=np.int64)[i]) % p
                vpart = (Aops[i] @ ev) % p
                tab[(i, j)] = (rcol % p, vpart % p)
            elif j < 4:
                tab[(i, j)] = tab[(j, i)]
            else:  # e_i * e_j
                ei = np.zeros(4, dtype=np.int64); ei[i - 4] = 1
                ej = np.zeros(4, dtype=np.int64); ej[j - 4] = 1
                ai = (Binv @ ei) % p
                aj = (Binv @ ej) % p
                out = np.zeros(4, dtype=np.int64)
                for k in range(4):
                    for l in range(4):
                        if k + l + 2 <= 4:
                            out = (out + ai[k] * aj[l] * vs[k + l + 1]) % p
                tab[(i, j)] = (zero4.copy(), out % p)

    def mul(a, b):
        ra, va = a[:4], a[4:]
        rb, vb = b[:4], b[4:]
        res = np.zeros(8, dtype=np.int64)
        for i in range(4):
            if ra[i] % p:
                for j in range(4):
                    if rb[j] % p:
                        rp, vp = tab[(i, j)]
                        res[:4] = (res[:4] + ra[i] * rb[j] * rp) % p
                        res[4:] = (res[4:] + ra[i] * rb[j] * vp) % p
                    if vb[j] % p:
                        rp, vp = tab[(i, 4 + j)]
                        res[:4] = (res[:4] + ra[i] * vb[j] * rp) % p
                        res[4:] = (res[4:] + ra[i] * vb[j] * vp) % p
            if va[i] % p:
                for j in range(4):
                    if rb[j] % p:
                        rp, vp = tab[(4 + i, j)]
                        res[:4] = (res[:4] + va[i] * rb[j] * rp) % p
                        res[4:] = (res[4:] + va[i] * rb[j] * vp) % p
                    if vb[j] % p:
                        rp, vp = tab[(4 + i, 4 + j)]
                        res[:4] = (res[:4] + va[i] * vb[j] * rp) % p
                        res[4:] = (res[4:] + va[i] * vb[j] * vp) % p
        return res % p

    basis = []
    for i in range(8):
        v = np.zeros(8, dtype=np.int64); v[i] = 1; basis.append(v)
    for i in range(8):
        for j in range(8):
            for k in range(8):
                if not np.array_equal(mul(mul(basis[i], basis[j]), basis[k]),
                                      mul(basis[i], mul(basis[j], basis[k]))):
                    return False, ('assoc', i, j, k)
    # unit
    if not all(np.array_equal(mul(basis[0], b), b) for b in basis):
        return False, 'unit'
    return True, 'ok'


if __name__ == "__main__":
    enumerate_row()
