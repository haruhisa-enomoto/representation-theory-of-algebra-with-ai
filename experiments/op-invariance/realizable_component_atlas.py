"""Feasibility atlas on REALIZABLE stable components (Asashiba list).

Continuation of folded_cartan_mobius_verification.py: that experiment
showed the Poisson layer leaves survivors on SYNTHETIC quotients (D4 n=1,
E8 n<=4, ...).  By Riedtmann/Asashiba (asashiba-derived-classification-
rfsi.txt, Theorem 2.2(4) + Table I), the stable AR quiver of a standard
representation-finite self-injective algebra is ZDelta/<zeta tau^{-r}>
with type (Delta, f, t), f = r/m_Delta, m_Delta = h - 1, and the standard
types are exactly:

    (A_n, s/n, 1)            -> r = s               (any r: tubes)
    (A_{2p+1}, s, 2)         -> r = s(2p+1)         (Moebius)
    (D_n, s, 1)              -> r = s(2n-3)
    (D_{3m}, s/3, 1), 3!|s   -> r = s(2m-1)
    (D_n, s, 2)              -> r = s(2n-3)         (tine swap)
    (D_4, s, 3)              -> r = 5s              (triality)
    (E_n, s, 1)              -> r = 11s/17s/29s
    (E_6, s, 2)              -> r = 11s             (flip)
    nonstandard (char 2): (D_{3m}, 1/3, 1) -> r = 2m-1 (same stable quiver)

Untwisted type A is fully closed by the tube exclusion theorem (note
2026-07-16-140215).  This experiment runs the U = 0 atlas + Fredholm on
the smallest realizable representatives of every OTHER family (s = 1,
occasionally s = 2), i.e. on the components where a tau-periodic
violation could actually live over a standard self-injective algebra.

For each case: nonsingular K -> classify all columns of K^{-1}
(integral? nonneg? delta(y) >= 1?) — survivors are the U = 0 candidate
defect profiles; singular K -> Fredholm: sources y with e_y orthogonal
to ker K^T.  Exact arithmetic: small cases by Fraction Gauss; large
cases (>= 90 vertices) by CRT over two primes with exact residual
verification of 25 random columns (K * col == det * e_y), hard-abort on
mismatch.  Small-u search is NOT run here (truncation note: survivors,
if any, go back through the finer layers by hand).

Artifacts:
  data/op-invariance/realizable_component_atlas.json
  results/op-invariance/realizable_component_atlas.md
"""

from __future__ import annotations

import json
import os
import random
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)

from folded_cartan_mobius_verification import (  # noqa: E402
    Quotient, dynkin, det_bareiss, matinv, nullspace, classify_column,
    resonance_predicted)

DATA = os.path.join(ROOT, "data", "op-invariance",
                    "realizable_component_atlas.json")
RESULTS = os.path.join(ROOT, "results", "op-invariance",
                       "realizable_component_atlas.md")

random.seed(20260716)


# D4 triality: center 2 fixed, leaves 1 -> 3 -> 4 -> 1
def install_triality():
    verts, edges, expo, h, autos = dynkin("D4")
    tri = {1: 3, 3: 4, 4: 1, 2: 2}
    return tri


class QuotientT(Quotient):
    """Quotient allowing an explicit phi permutation (for triality)."""

    def __init__(self, delta_name, n, phi_name, phi=None):
        if phi is None:
            super().__init__(delta_name, n, phi_name)
            return
        verts, edges, expo, h, autos = dynkin(delta_name)
        autos = dict(autos)
        autos[phi_name] = phi
        self.delta = delta_name
        self.n = n
        self.phi_name = phi_name
        self.phi = phi
        self.phi_inv = {v: k for k, v in phi.items()}
        self.tree_verts = verts
        from folded_cartan_mobius_verification import orient
        self.omega = orient(edges)
        self.exponents = expo
        self.h = h
        self.vertices = [(i, a) for i in range(n) for a in verts]
        self.index = {v: k for k, v in enumerate(self.vertices)}


# --------------------------------------------------------- mod-p machinery

PRIMES = (2_147_483_647, 2_147_483_629)


def inv_mod(a, p):
    return pow(a % p, p - 2, p)


def matinv_mod(K, p):
    """(K^{-1} mod p, det mod p) or (None, 0) if singular mod p."""
    n = len(K)
    A = [[K[i][j] % p for j in range(n)] + [1 if j == i else 0
         for j in range(n)] for i in range(n)]
    det = 1
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r][c]), None)
        if piv is None:
            return None, 0
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            det = (-det) % p
        pv = A[c][c]
        det = det * pv % p
        ipv = inv_mod(pv, p)
        A[c] = [x * ipv % p for x in A[c]]
        for r in range(n):
            if r != c and A[r][c]:
                f = A[r][c]
                row_c = A[c]
                row_r = A[r]
                A[r] = [(x - f * y) % p for x, y in zip(row_r, row_c)]
    return [row[n:] for row in A], det


def crt_pair(r1, r2, p1, p2):
    m = p1 * p2
    x = (r1 * p2 * inv_mod(p2, p1) + r2 * p1 * inv_mod(p1, p2)) % m
    return x if x <= m // 2 else x - m


def big_inverse(K):
    """Exact K^{-1} as Fractions via 2-prime CRT of adjugate; verifies 25
    random columns exactly.  Returns (inv, det) or (None, 0)."""
    p1, p2 = PRIMES
    I1, d1 = matinv_mod(K, p1)
    I2, d2 = matinv_mod(K, p2)
    if I1 is None or I2 is None:
        return None, 0
    det = crt_pair(d1, d2, p1, p2)
    n = len(K)
    # adjugate residues: inv * det mod p
    adj = [[crt_pair(I1[i][j] * d1 % p1, I2[i][j] * d2 % p2, p1, p2)
            for j in range(n)] for i in range(n)]
    for j in random.sample(range(n), min(25, n)):
        col = [adj[i][j] for i in range(n)]
        for i in range(n):
            s = sum(K[i][k] * col[k] for k in range(n))
            if s != (det if i == j else 0):
                raise SystemExit(f"CRT verification FAILED at col {j}")
    inv = [[Fraction(adj[i][j], det) for j in range(n)] for i in range(n)]
    return inv, det


def run_case(delta_name, n, phi_name, phi=None, family=""):
    q = QuotientT(delta_name, n, phi_name, phi)
    K = q.mesh_matrix()
    N = len(q.vertices)
    entry = {"case": [delta_name, n, phi_name], "family": family,
             "vertices": N}
    if phi_name == "id":
        entry["singular_predicted"] = resonance_predicted(
            q.exponents, q.h, n)

    if N < 90:
        det = det_bareiss(K)
        entry["detK"] = det
        Kinv = matinv(K) if det != 0 else None
    else:
        Kinv, det = big_inverse(K)
        entry["detK"] = det

    if det == 0:
        KT = [[K[j][i] for j in range(N)] for i in range(N)]
        ker = nullspace(KT)
        passing = [list(q.vertices[j]) for j in range(N)
                   if all(v[j] == 0 for v in ker)]
        entry["fredholm"] = {"dim_ker": len(ker),
                             "passing_sources_U0": passing}
        # Folded pincer: the folded (valued-Cartan) system is nonsingular
        # even at resonance; orbit sums d = Kbar^{-1} chi_orbit(y) must be
        # integral and nonneg.  A U=0 source must pass BOTH this and
        # Fredholm.
        from folded_cartan_mobius_verification import folded_matrix
        orbits, Kbar = folded_matrix(q, K)
        owner = {}
        for oi, orb in enumerate(orbits):
            for v in orb:
                owner[v] = oi
        Kbar_inv = matinv(Kbar)
        entry["folded"] = {"Kbar": Kbar, "orbit_reps":
                           [list(o[0]) for o in orbits]}
        if Kbar_inv is None:
            entry["folded"]["singular"] = True
            entry["pincer_survivors"] = [list(p) for p in passing]
        else:
            orbit_ok = []
            for oi in range(len(orbits)):
                col = [Kbar_inv[i][oi] for i in range(len(orbits))]
                integral, nonneg = classify_column(col)
                orbit_ok.append(integral and nonneg and col[oi] >= 1)
            entry["folded"]["orbit_col_ok"] = orbit_ok
            surv = [p for p in passing if orbit_ok[owner[tuple(p)]]]
            entry["pincer_survivors"] = surv
        return entry

    n_int = n_nonneg = 0
    survivors = []
    for j in range(N):
        col = [Kinv[i][j] for i in range(N)]
        integral, nonneg = classify_column(col)
        n_int += integral
        n_nonneg += nonneg
        if integral and nonneg and col[j] >= 1:
            survivors.append({"y": list(q.vertices[j]),
                              "delta": [str(x) for x in col]})
    entry["integral_cols"] = n_int
    entry["nonneg_cols"] = n_nonneg
    entry["survivors"] = survivors
    return entry


def main():
    tri = install_triality()
    cases = [
        # family, delta, n, phi_name, phi
        ("A-Moebius (A3, s, 2), r=3s", "A3", 3, "flip", None),
        ("A-Moebius (A3, s, 2), r=3s", "A3", 6, "flip", None),
        ("A-Moebius (A3, s, 2), r=3s", "A3", 9, "flip", None),
        ("A-Moebius (A5, s, 2), r=5s", "A5", 5, "flip", None),
        ("A-Moebius (A5, s, 2), r=5s", "A5", 10, "flip", None),
        ("A-Moebius (A7, s, 2), r=7s", "A7", 7, "flip", None),
        ("(D4, s, 1), r=5s", "D4", 5, "id", None),
        ("(D4, s, 1), r=5s", "D4", 10, "id", None),
        ("(D4, s, 2), r=5s", "D4", 5, "swap", None),
        ("(D4, s, 2), r=5s", "D4", 10, "swap", None),
        ("(D4, s, 3), r=5s", "D4", 5, "tri", tri),
        ("(D4, s, 3), r=5s", "D4", 10, "tri", tri),
        ("(D5, s, 1), r=7s", "D5", 7, "id", None),
        ("(D5, s, 1), r=7s", "D5", 14, "id", None),
        ("(D5, s, 2), r=7s", "D5", 7, "swap", None),
        ("(D6, s/3, 1) 3!|s + nonstd, r=3s", "D6", 3, "id", None),
        ("(D6, s/3, 1) 3!|s + nonstd, r=3s", "D6", 6, "id", None),
        ("(D6, s, 1), r=9s", "D6", 9, "id", None),
        ("(E6, s, 1), r=11s", "E6", 11, "id", None),
        ("(E6, s, 2), r=11s", "E6", 11, "flip", None),
        ("(E7, s, 1), r=17s", "E7", 17, "id", None),
        ("(E8, s, 1), r=29s", "E8", 29, "id", None),
    ]
    results = []
    for family, dn, n, pn, phi in cases:
        entry = run_case(dn, n, pn, phi, family)
        results.append(entry)
        print(f"done {entry['case']}: det={entry.get('detK')}, "
              f"survivors={len(entry.get('survivors', []))}"
              if "survivors" in entry else
              f"done {entry['case']}: SINGULAR, passing="
              f"{len(entry['fredholm']['passing_sources_U0'])}")

    os.makedirs(os.path.dirname(DATA), exist_ok=True)
    os.makedirs(os.path.dirname(RESULTS), exist_ok=True)
    with open(DATA, "w") as fh:
        json.dump({"results": results}, fh, indent=1)

    lines = ["# Realizable-component feasibility atlas", ""]
    lines.append("U = 0 atlas + Fredholm on the smallest realizable "
                 "representatives of every Asashiba family other than "
                 "untwisted type A (closed by the tube exclusion "
                 "theorem).  Small-u search NOT run (truncation).")
    lines.append("")
    total_surv = 0
    for e in results:
        c = e["case"]
        if "fredholm" in e:
            p = e["fredholm"]["passing_sources_U0"]
            ps = e.get("pincer_survivors", p)
            lines.append(f"- {c} [{e['family']}] ({e['vertices']} verts): "
                         f"SINGULAR (dim ker {e['fredholm']['dim_ker']}); "
                         f"Fredholm-passing: {len(p)}; folded-x-Fredholm "
                         f"PINCER survivors: {len(ps)} -> {ps or 'NONE'}")
            total_surv += len(ps)
        else:
            s = e["survivors"]
            total_surv += len(s)
            lines.append(f"- {c} [{e['family']}] ({e['vertices']} verts): "
                         f"det {e['detK']}; integral cols "
                         f"{e['integral_cols']}, nonneg {e['nonneg_cols']}; "
                         f"U=0 survivors: {len(s)}")
            for sv in s:
                lines.append(f"    - y={sv['y']} delta={sv['delta']}")
    lines.append("")
    lines.append(f"TOTAL U=0 survivors/passing across all realizable "
                 f"non-tube families tested: {total_surv}")
    with open(RESULTS, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines[-30:]))


if __name__ == "__main__":
    main()
