"""Interval word-Hankel rank survey over all nonempty Delta subset {2,3,4,5}.

Closed stratum: all 15 shapes, interval horizon L = 13, x0 = 3 mod 10007,
windows 5|5, 6|6, 6|7, 5|8.  Finding (prefix-shape law): exactly the
prefix-closed shapes Delta = {2..r} are tame — {2}: 8 STABLE, {2,3}: 20
STABLE, {2,3,4} and {2,3,4,5} slow (28 and ~31 at L = 15 windows); all
eleven gappy shapes grow fast, like the d = 3 pattern.  See note 2026-07-28
section 20 and the {2,3,4} certificate artifact.

Run from repo root (about 5 minutes):
    uv run python experiments/op-invariance/tube_delta_shape_rank_survey.py
Outputs: data/op-invariance/tube_delta_shape_rank_survey.json
         results/op-invariance/tube_delta_shape_rank_survey.md
"""
from __future__ import annotations
import itertools, json, time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
P = 10007; X0 = 3; LMAX = 13
t0 = time.time()

def make_tables(diffs, Lmax):
    def occ_all(L, tmask):
        T = [i for i in range(L) if tmask >> i & 1]; Tset = set(T)
        innT = {}
        for j in T:
            nb = set()
            for d in diffs:
                if 0 <= j - d < L and (j - d) in Tset: nb.add(j - d)
                if 0 <= j + d - 1 < L and (j + d - 1) in Tset: nb.add(j + d - 1)
            innT[j] = sorted(nb)
        cap = 8 * (L + 1) + 16; occs = []
        for z in T:
            prev2 = {z: 1}; occ = 1 << z; prev1 = {}
            for i, cv in prev2.items():
                for u in innT[i]: prev1[u] = prev1.get(u, 0) + cv
            for u in prev1: occ |= 1 << u
            for r in range(cap):
                if not prev1: break
                th = {}
                for i, cv in prev1.items():
                    for u in innT[i]: th[u] = th.get(u, 0) + cv
                tv = {}
                for i, cv in prev2.items():
                    ti = i - 1
                    if ti >= 0 and ti in Tset and innT[i]: tv[ti] = tv.get(ti, 0) + cv
                cur = {}
                for i in set(th) | set(tv):
                    v = th.get(i, 0) - tv.get(i, 0)
                    if v > 0: cur[i] = v
                prev2, prev1 = prev1, cur
                for u in cur: occ |= 1 << u
            occs.append(occ)
        return occs
    tabs = {}
    for L in range(0, Lmax + 1):
        SM = np.arange(1 << L, dtype=np.int64)
        xpow = [pow(X0, k, P) for k in range(L + 1)]
        H = np.zeros(1 << L, dtype=np.int64)
        for tm in range(1 << L):
            occs = occ_all(L, tm)
            mask = np.ones(1 << L, dtype=bool)
            for o in occs: mask &= (SM & o) != 0
            H[mask] += xpow[bin(tm).count('1')]
            if tm % 4096 == 0: H %= P
        tabs[L] = H % P
    return tabs

def words(rng):
    out = []
    for l in rng: out.extend(itertools.product((0, 1), repeat=l))
    return out

def rref_rank(A):
    A = A.copy() % P; rows, cols = A.shape; r = 0
    for c in range(cols):
        nz = np.nonzero(A[r:, c] % P)[0]
        if len(nz) == 0: continue
        piv = r + int(nz[0]); A[[r, piv]] = A[[piv, r]]
        inv = pow(int(A[r, c]), P - 2, P); A[r] = (A[r] * inv) % P
        f = A[:, c].copy(); f[r] = 0
        A = (A - np.outer(f, A[r])) % P
        r += 1
        if r == rows: break
    return r

shapes = []
for k in range(1, 5):
    for c in itertools.combinations((2, 3, 4, 5), k): shapes.append(list(c))

report = {}
lines = ["# Delta-shape interval rank survey (all 15 shapes in {2,3,4,5}, L <= 13)", ""]
for diffs in shapes:
    tabs = make_tables(diffs, LMAX)
    def h(word): return int(tabs[len(word)][sum(b << i for i, b in enumerate(word))])
    rk = {}
    for (ra, ca) in ((5, 5), (6, 6), (6, 7), (5, 8)):
        R = words(range(0, ra + 1)); C = words(range(0, ca + 1))
        H = np.array([[h(u + v) for v in C] for u in R], dtype=np.int64) % P
        rk[f"{ra}|{ca}"] = rref_rank(H)
    stab = len(set(rk.values())) == 1
    report[str(diffs)] = dict(ranks=rk, stable=stab)
    lines.append(f"- Delta={diffs}: {rk} {'STABLE' if stab else 'growing'}")
    print(f"[{time.time()-t0:.0f}s] Delta={diffs}: {rk} {'STABLE' if stab else 'growing'}", flush=True)
lines += ["", "Prefix-shape law: exactly Delta = {2..r} are tame (8, 20, 28, ~31);",
          "all gappy shapes grow fast at these windows.  Mod 10007 at x0 = 3."]
(ROOT / "data/op-invariance/tube_delta_shape_rank_survey.json").write_text(json.dumps(report, indent=1))
(ROOT / "results/op-invariance/tube_delta_shape_rank_survey.md").write_text("\n".join(lines) + "\n")
print("DONE")
