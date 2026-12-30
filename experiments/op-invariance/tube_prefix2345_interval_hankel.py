"""Prefix-shape tube Delta = {2,3,4,5}: interval interval transfer automaton and
its transpose-duality certificate.

Context (prefix-shape law, note section 20): among all 15 nonempty
difference unions Delta subset {2,3,4,5}, exactly the prefix-closed shapes
Delta = {2..r} have small, quickly-stable interval word-Hankel rank:
{2}: 8, {2,3}: 20, {2,3,4}: 28, {2,3,4,5}: ~31 (still creeping).  All
gappy shapes grow like the d = 3 pattern (30..94 at the same windows).
Reading: Delta = {2..r} has contiguous ladder step sets (-2..-r, +1..+r-1)
with no numerical-semigroup holes, so the occupancy interface stays small.

This artifact runs the claim-34 pipeline for Delta = {2,3,4}:
rank stability (7|7 = 7|8 = 8|7), spectral extraction at rank 28,
out-of-sample exactness on all words of length <= 15, algebra and center
dims, the Sylvester intertwiner space, and the trace-reversal spot check.

Run from repo root (about 10 minutes):
    uv run python experiments/op-invariance/tube_prefix2345_interval_hankel.py
Outputs: data/op-invariance/tube_prefix2345_interval_hankel.json
         results/op-invariance/tube_prefix2345_interval_hankel.md
"""
from __future__ import annotations

import itertools
import json
import random
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
P = 10007
X0 = 3
DIFFS = [2, 3, 4, 5]
MAXL = 17


# ------------------------------------------------------------ tables ----

def interval_occ_all(L, tmask):
    T = [i for i in range(L) if tmask >> i & 1]
    Tset = set(T)
    innT = {}
    for j in T:
        nb = set()
        for d in DIFFS:
            if 0 <= j - d < L and (j - d) in Tset:
                nb.add(j - d)
            if 0 <= j + d - 1 < L and (j + d - 1) in Tset:
                nb.add(j + d - 1)
        innT[j] = sorted(nb)
    cap = 8 * (L + 1) + 16
    occs = []
    for z in T:
        prev2 = {z: 1}
        occ = 1 << z
        prev1 = {}
        for i, cv in prev2.items():
            for u in innT[i]:
                prev1[u] = prev1.get(u, 0) + cv
        for u in prev1:
            occ |= 1 << u
        for _ in range(cap):
            if not prev1:
                break
            th = {}
            for i, cv in prev1.items():
                for u in innT[i]:
                    th[u] = th.get(u, 0) + cv
            tv = {}
            for i, cv in prev2.items():
                ti = i - 1
                if ti >= 0 and ti in Tset and innT[i]:
                    tv[ti] = tv.get(ti, 0) + cv
            cur = {}
            for i in set(th) | set(tv):
                v = th.get(i, 0) - tv.get(i, 0)
                if v > 0:
                    cur[i] = v
            prev2, prev1 = prev1, cur
            for u in cur:
                occ |= 1 << u
        occs.append(occ)
    return occs


def h_table_vec(L):
    SM = np.arange(1 << L, dtype=np.int64)
    xpow = [pow(X0, k, P) for k in range(L + 1)]
    H = np.zeros(1 << L, dtype=np.int64)
    for tm in range(1 << L):
        occs = interval_occ_all(L, tm)
        mask = np.ones(1 << L, dtype=bool)
        for o in occs:
            mask &= (SM & o) != 0
        H[mask] += xpow[bin(tm).count('1')]
        if tm % 4096 == 0:
            H %= P
    return H % P


# ----------------------------------------------------- linear algebra ----

def rref(A):
    A = A.copy() % P
    rows, cols = A.shape
    pivc, r = [], 0
    for c in range(cols):
        nz = np.nonzero(A[r:, c] % P)[0]
        if len(nz) == 0:
            continue
        piv = r + int(nz[0])
        A[[r, piv]] = A[[piv, r]]
        inv = pow(int(A[r, c]), P - 2, P)
        A[r] = (A[r] * inv) % P
        f = A[:, c].copy()
        f[r] = 0
        A = (A - np.outer(f, A[r])) % P
        pivc.append(c)
        r += 1
        if r == rows:
            break
    return r, pivc


def minv(A):
    n = A.shape[0]
    M = np.concatenate([A % P, np.eye(n, dtype=np.int64)], axis=1)
    for c in range(n):
        nz = np.nonzero(M[c:, c] % P)[0]
        piv = c + int(nz[0])
        M[[c, piv]] = M[[piv, c]]
        inv = pow(int(M[c, c]), P - 2, P)
        M[c] = (M[c] * inv) % P
        f = M[:, c].copy()
        f[c] = 0
        M = (M - np.outer(f, M[c])) % P
    return M[:, n:] % P


def kernel_basis(A):
    rows, cols = A.shape
    M = A.copy() % P
    pivl, rr = [], 0
    for c in range(cols):
        nz = np.nonzero(M[rr:, c] % P)[0]
        if len(nz) == 0:
            continue
        piv = rr + int(nz[0])
        M[[rr, piv]] = M[[piv, rr]]
        inv = pow(int(M[rr, c]), P - 2, P)
        M[rr] = (M[rr] * inv) % P
        f = M[:, c].copy()
        f[rr] = 0
        M = (M - np.outer(f, M[rr])) % P
        pivl.append(c)
        rr += 1
        if rr == rows:
            break
    out = []
    for fc in [c for c in range(cols) if c not in set(pivl)]:
        v = np.zeros(cols, dtype=np.int64)
        v[fc] = 1
        for i, c in enumerate(pivl):
            v[c] = (-M[i, fc]) % P
        out.append(v % P)
    return out


# --------------------------------------------------------------- main ----

def words(rng):
    out = []
    for l in rng:
        out.extend(itertools.product((0, 1), repeat=l))
    return out


def main():
    t0 = time.time()
    report = {}
    tables = {L: h_table_vec(L) for L in range(0, MAXL + 1)}
    print(f"tables to L={MAXL} [{time.time()-t0:.0f}s]", flush=True)

    def h(word):
        return int(tables[len(word)][sum(b << i for i, b in enumerate(word))])

    ranks = {}
    for (ra, ca) in ((8, 8), (8, 9), (9, 8)):
        R = words(range(0, ra + 1))
        C = words(range(0, ca + 1))
        Hm = np.array([[h(u + v) for v in C] for u in R], dtype=np.int64) % P
        r, _ = rref(Hm)
        ranks[f"{ra}|{ca}"] = r
        print(f"Hankel {ra}|{ca}: rank {r}", flush=True)
    report["ranks"] = ranks
    if len(set(ranks.values())) != 1:
        (ROOT / "data/op-invariance/tube_prefix2345_interval_hankel.json"
         ).write_text(json.dumps(report, indent=1))
        (ROOT / "results/op-invariance/tube_prefix2345_interval_hankel.md"
         ).write_text(
            "# Delta={2,3,4,5} interval automaton\n\n"
            f"- Hankel ranks NOT stabilized at L=17: {ranks}\n\n"
            "Verdict: NOT STABILIZED\n")
        print("verdict: NOT STABILIZED", ranks)
        return
    n = next(iter(ranks.values()))

    R8, C8 = words(range(0, 9)), words(range(0, 9))
    H88 = np.array([[h(u + v) for v in C8] for u in R8], dtype=np.int64) % P
    _, pc = rref(H88)
    _, pr = rref(H88.T % P)
    Bp = [R8[i] for i in pr[:n]]
    Bs = [C8[j] for j in pc[:n]]
    HB = np.array([[h(u + v) for v in Bs] for u in Bp], dtype=np.int64) % P
    HBi = minv(HB)
    A_ = {}
    for s in (0, 1):
        Hs = np.array([[h(u + (s,) + v) for v in Bs] for u in Bp],
                      dtype=np.int64) % P
        A_[s] = (Hs @ HBi) % P
    sig0 = (np.array([h(v) for v in Bs], dtype=np.int64) @ HBi) % P
    fin = np.array([h(u) for u in Bp], dtype=np.int64) % P

    mism = tot = 0
    stack = [((), sig0)]
    while stack:
        w, sig = stack.pop()
        tot += 1
        if int(sig @ fin % P) != h(w):
            mism += 1
        if len(w) < MAXL:
            for s in (0, 1):
                stack.append((w + (s,), (sig @ A_[s]) % P))
    report["verify"] = dict(total=tot, mismatches=mism)
    print(f"verification: {mism}/{tot} mismatches [{time.time()-t0:.0f}s]",
          flush=True)

    # algebra with identity
    basis_vecs, piv_of, mats = [], [], []

    def add_mat(M):
        v = (M % P).reshape(-1).copy()
        for bv, pv in zip(basis_vecs, piv_of):
            c = int(v[pv])
            if c:
                v = (v - c * bv) % P
        nz = np.nonzero(v)[0]
        if len(nz) == 0:
            return False
        pv = int(nz[0])
        v = (v * pow(int(v[pv]), P - 2, P)) % P
        basis_vecs.append(v)
        piv_of.append(pv)
        mats.append(M % P)
        return True

    add_mat(np.eye(n, dtype=np.int64))
    frontier = [A_[s] for s in (0, 1) if add_mat(A_[s])]
    while frontier:
        nf = []
        for M in frontier:
            for s in (0, 1):
                Mn = (M @ A_[s]) % P
                if add_mat(Mn):
                    nf.append(Mn)
        frontier = nf
    ad = len(basis_vecs)
    Bstack = np.stack(mats)
    eqs = []
    for s in (0, 1):
        comm = (np.matmul(Bstack, A_[s]) - np.matmul(A_[s], Bstack)) % P
        eqs.append(comm.reshape(ad, n * n))
    Eq = np.concatenate(eqs, axis=1).T % P
    rk, _ = rref(Eq)
    report["algebra_dim"] = ad
    report["center_dim"] = ad - rk
    print(f"algebra dim {ad}, center dim {ad - rk}", flush=True)

    # intertwiner space
    rows_eq = []
    for s in (0, 1):
        As = A_[s]
        for i in range(n):
            for j in range(n):
                row = np.zeros(n * n, dtype=np.int64)
                for k in range(n):
                    row[k * n + j] += As[k, i]
                    row[i * n + k] -= As[k, j]
                rows_eq.append(row % P)
    kb = kernel_basis(np.array(rows_eq, dtype=np.int64) % P)
    report["intertwiner_dim"] = len(kb)
    U = kb[0].reshape(n, n) % P if kb else None
    if len(kb) == 1:
        rU, _ = rref(U.copy())
        report["U_rank"] = int(rU)
        report["U_symmetric"] = bool(np.array_equal(U % P, U.T % P))
        kerU = kernel_basis(U.copy())
        zero_action = all(
            int(np.count_nonzero((A_[s] @ kv) % P)) == 0
            for kv in kerU for s in (0, 1))
        report["kerU_zero_action"] = bool(zero_action)
        print(f"intertwiner: dim 1, U rank {rU}, symmetric "
              f"{report['U_symmetric']}, ker zero-action {zero_action}",
              flush=True)
    else:
        rU = -1
        zero_action = False
        print(f"intertwiner: dim {len(kb)} (structure differs from claim 34)",
              flush=True)

    random.seed(11)
    bad = 0
    for _ in range(3000):
        L = random.randint(1, 19)
        w = [random.randint(0, 1) for _ in range(L)]
        M1 = np.eye(n, dtype=np.int64)
        M2 = np.eye(n, dtype=np.int64)
        for s in w:
            M1 = (M1 @ A_[s]) % P
        for s in reversed(w):
            M2 = (M2 @ A_[s]) % P
        if int(np.trace(M1) % P) != int(np.trace(M2) % P):
            bad += 1
    report["trace_reversal_violations"] = bad
    print(f"trace reversal: {bad}/3000 violations [{time.time()-t0:.0f}s]",
          flush=True)

    (ROOT / "data/op-invariance/tube_prefix2345_interval_hankel.json"
     ).write_text(json.dumps(report, indent=1))
    ok = (mism == 0 and len(kb) == 1 and U is not None
          and report.get("U_symmetric") and zero_action and bad == 0)
    lines = [
        f"# Delta={{2,3,4}} interval transfer automaton: {n}-dim",
        "",
        f"- Hankel rank stable at {n}: {ranks}",
        f"- automaton exact on all {tot} words <= {MAXL}: {mism} mismatches",
        f"- algebra dim {ad}, center dim {report['center_dim']}",
        f"- intertwiner space dim {report['intertwiner_dim']}"
        + (f"; U symmetric {report.get('U_symmetric')}, rank {rU}/{n}, "
           f"ker zero-action {zero_action}" if len(kb) == 1 else ""),
        f"- trace reversal tr A_w = tr A_w^R: {bad}/3000 violations",
        "",
        f"Verdict: {'CERTIFIED (mod 10007 at x0=3)' if ok else 'FAILED'}",
    ]
    (ROOT / "results/op-invariance/tube_prefix2345_interval_hankel.md"
     ).write_text("\n".join(lines) + "\n")
    print("verdict:", "CERTIFIED" if ok else "FAILED")


if __name__ == "__main__":
    main()
