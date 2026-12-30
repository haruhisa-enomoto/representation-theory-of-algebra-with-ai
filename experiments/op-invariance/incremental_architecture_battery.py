#!/usr/bin/env python3
"""Incremental-architecture battery for the representation-directed graded
OP proof (proof-followability simplification campaign, 2026-07-20).

For each of thirteen representation-directed control algebras (defined by
quiver + monomial/binomial relations below; QPA over GF(2)), this script
checks every statement of the incremental proof architecture on every
sorted increment (D0, m):

  T0: Armstrong-sorted position sets == deleted sets of quotient-closed
      complements (claim 124 sanity);
  T1: per-position characterization of quotient-closed complements
      (claim 128 / Lemma A);
  T2: increment equivalence: D0+{m} sorted <=> X_m not covered by the
      earlier kept modules;
  T3: the NAIVE full-theta knitting criterion -- recorded as statistics
      only; it is REFUTED (mismatches are expected and reported);
  T4: Lemma E sign + exact trace formula: for reduced D', the
      original-projective row sum of K_{D'D'}^{-1} at column m equals
      dim X_m - dim t_{E'}(X_m) and is positive iff D' is sorted
      (claims 127 + 129 + 130E);
  T5: Lemma F: nonreduced increments are always covered (claim 130F);
  T7: the full orbit word is reduced;
  T8: first occurrence of an orbit letter <=> projective module;
  T9: the one-step formula (R1) (claim 129);
  TW: the module mesh matrix K equals the combinatorial word mesh of the
      orbit word (claim 121/122 interface);
  and a GF(3) re-run of T2 on three of the algebras.

Scope: exactly these finite algebras over GF(2) (GF(3) where stated).
The checks are convention checks for the proofs recorded in
threads/op-invariance/notes/, not evidence of generality.

Run from repo root:  bash tools/uv-run python \
  experiments/op-invariance/incremental_architecture_battery.py
Output: data/op-invariance/incremental_architecture_battery.json
"""
from __future__ import annotations

import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path

from subcat.qpa_closure import gap_program, parse_gap, closure_families
from subcat.qpa_pipeline_lib import run_gap_program

ROOT = Path(__file__).absolute().parents[2]
DATA_PATH = ROOT / "data/op-invariance/incremental_architecture_battery.json"

ALGEBRAS = {
    "A2": dict(nv=2, arrows=[("a", 1, 2)], mono=[], bi=[]),
    "A3lin": dict(nv=3, arrows=[("a", 1, 2), ("b", 2, 3)], mono=[], bi=[]),
    "A3fork_in": dict(nv=3, arrows=[("a", 1, 3), ("b", 2, 3)], mono=[], bi=[]),
    "A3fork_out": dict(nv=3, arrows=[("a", 3, 1), ("b", 3, 2)], mono=[], bi=[]),
    "A3rad2": dict(nv=3, arrows=[("a", 1, 2), ("b", 2, 3)], mono=[["a", "b"]], bi=[]),
    "A4lin": dict(nv=4, arrows=[("a", 1, 2), ("b", 2, 3), ("c", 3, 4)], mono=[], bi=[]),
    "A4rad2": dict(nv=4, arrows=[("a", 1, 2), ("b", 2, 3), ("c", 3, 4)],
                   mono=[["a", "b"], ["b", "c"]], bi=[]),
    "A4ab": dict(nv=4, arrows=[("a", 1, 2), ("b", 2, 3), ("c", 3, 4)],
                 mono=[["a", "b"]], bi=[]),
    "D4in": dict(nv=4, arrows=[("a", 1, 4), ("b", 2, 4), ("c", 3, 4)], mono=[], bi=[]),
    "D4out": dict(nv=4, arrows=[("a", 4, 1), ("b", 4, 2), ("c", 4, 3)], mono=[], bi=[]),
    "square": dict(nv=4, arrows=[("a", 1, 2), ("b", 2, 4), ("c", 1, 3), ("d", 3, 4)],
                   mono=[], bi=[(["a", "b"], ["c", "d"])]),
    "A5rad2": dict(nv=5, arrows=[("a", 1, 2), ("b", 2, 3), ("c", 3, 4), ("d", 4, 5)],
                   mono=[["a", "b"], ["b", "c"], ["c", "d"]], bi=[]),
    "D5binom": dict(nv=5,
                    arrows=[("a", 1, 2), ("b", 3, 2), ("c", 4, 3), ("d", 4, 1),
                            ("e", 5, 1)],
                    mono=[["e", "a"]], bi=[(["c", "b"], ["d", "a"])]),
}


def run_algebra(name, spec, p=2):
    prog = gap_program(spec["nv"], spec["arrows"], spec["mono"], want_ar=True,
                       p=p, bi=spec["bi"], cap=60)
    status, out = run_gap_program(prog, timeout_seconds=600)
    if status != "ok":
        raise RuntimeError(f"{name}: gap {status}: {out[-2000:]}")
    if "CAPPED" in out:
        raise RuntimeError(f"{name}: knitting capped")
    return out


# ------------------------------------------------------------------ helpers

def mat_inv_int(M):
    """Exact inverse of an integer matrix via Fraction Gauss; returns int matrix
    (asserts integrality)."""
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] + [Fraction(int(i == j)) for j in range(n)]
         for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [x / pv for x in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [a - f * b for a, b in zip(A[r], A[col])]
    out = [[A[i][n + j] for j in range(n)] for i in range(n)]
    assert all(x.denominator == 1 for row in out for x in row)
    return [[int(x) for x in row] for row in out]


class Cox:
    """Simply-laced root walk over labels 0..L-1 with adjacency sets adj."""

    def __init__(self, L, adj):
        self.L = L
        self.adj = adj  # list of frozensets

    def refl(self, j, v):
        w = list(v)
        w[j] = -v[j] + sum(v[i] for i in self.adj[j])
        return tuple(w)

    def is_reduced(self, letters):
        # word reduced iff every prefix inversion root is positive
        st = []  # current partial products applied to later alphas... do direct
        for t in range(len(letters)):
            v = [0] * self.L
            v[letters[t]] = 1
            v = tuple(v)
            for s in range(t - 1, -1, -1):
                v = self.refl(letters[s], v)
            if all(x <= 0 for x in v):
                return False
            assert all(x >= 0 for x in v), f"mixed-sign root in walk {letters}"
        return True


def main():
    report = {}
    for name, spec in ALGEBRAS.items():
        out = run_algebra(name, spec)
        dvs, isproj_m, tau_dv, mid_dv, radp_dv, img = parse_gap(out)
        n = len(dvs)
        dims = [sum(dvs[i]) for i in range(n)]
        # dimension vectors must be unique (directed algebras)
        assert len(set(dvs.values())) == n, f"{name}: ambiguous dimension vectors"
        dv2i = {dv: i for i, dv in dvs.items()}
        tau = {m: dv2i[dv] for m, dv in tau_dv.items()}
        mid = {}
        for m, dv in mid_dv:
            mid.setdefault(m, []).append(dv2i[dv])
        radp = {}
        for m, dv in radp_dv:
            radp.setdefault(m, []).append(dv2i[dv])
        # H from hom bases; check End = k and directedness
        H = [[(len(img.get((a, b), [])) // dims[a]) if dims[a] else 0
              for b in range(n)] for a in range(n)]
        assert all(H[a][a] == 1 for a in range(n)), f"{name}: End != k"
        # K from mesh, module basis
        K = [[0] * n for _ in range(n)]
        for x in range(n):
            K[x][x] = 1
            if x in tau:
                K[tau[x]][x] += 1
                for z in mid.get(x, []):
                    K[z][x] -= 1
            else:
                for z in radp.get(x, []):
                    K[z][x] -= 1
        # verify H K = I
        for i in range(n):
            for j in range(n):
                s = sum(H[i][t] * K[t][j] for t in range(n))
                assert s == int(i == j), f"{name}: HK != I at {i},{j}"
        # topological Hom-compatible order
        succ = {a: {b for b in range(n) if b != a and H[a][b] > 0} for a in range(n)}
        indeg = {b: 0 for b in range(n)}
        for a in range(n):
            for b in succ[a]:
                indeg[b] += 1
        avail = sorted([a for a in range(n) if indeg[a] == 0])
        order = []
        while avail:
            a = avail.pop(0)
            order.append(a)
            for b in sorted(succ[a]):
                indeg[b] -= 1
                if indeg[b] == 0:
                    avail.append(b)
            avail.sort()
        assert len(order) == n, f"{name}: Hom digraph has a cycle (not directed)"
        posof = {m: p for p, m in enumerate(order)}
        # orbits
        orb = list(range(n))

        def find(a):
            while orb[a] != a:
                orb[a] = orb[orb[a]]
                a = orb[a]
            return a

        for m, t in tau.items():
            orb[find(m)] = find(t)
        reps = sorted({find(a) for a in range(n)})
        lab_of_rep = {r: i for i, r in enumerate(reps)}
        L = len(reps)
        label = [lab_of_rep[find(m)] for m in range(n)]
        # orbit adjacency from AR arrows
        adj = [set() for _ in range(L)]
        arrows = set()
        for x in range(n):
            for z in mid.get(x, []) if x in tau else radp.get(x, []):
                arrows.add((z, x))
            if x in tau:
                for z in mid.get(x, []):
                    arrows.add((tau[x], z))
        for (z, x) in arrows:
            lz, lx = label[z], label[x]
            assert lz != lx, f"{name}: AR arrow within one tau-orbit"
            adj[lz].add(lx)
            adj[lx].add(lz)
        adj = [frozenset(s) for s in adj]
        cox = Cox(L, adj)
        letters = [label[order[p]] for p in range(n)]
        proj_pos = {p for p in range(n) if order[p] not in tau}

        # T8: first occurrence <=> projective
        first_occ = set()
        seen = set()
        for p in range(n):
            if letters[p] not in seen:
                first_occ.add(p)
                seen.add(letters[p])
        assert first_occ == proj_pos, f"{name}: T8 fail"

        # TW: combinatorial word mesh equals K (position basis)
        Kpos = [[K[order[i]][order[j]] for j in range(n)] for i in range(n)]
        for q in range(n):
            col = [0] * n
            col[q] = 1
            prev = [p for p in range(q) if letters[p] == letters[q]]
            if prev:
                pq = max(prev)
                col[pq] += 1
                for lb in adj[letters[q]]:
                    occ = [r for r in range(pq + 1, q) if letters[r] == lb]
                    if occ:
                        col[max(occ)] -= 1
            else:
                for lb in adj[letters[q]]:
                    occ = [r for r in range(q) if letters[r] == lb]
                    if occ:
                        col[max(occ)] -= 1
            assert col == [Kpos[i][q] for i in range(n)], \
                f"{name}: TW word-mesh mismatch at position {q}"

        # T7 full word reduced
        assert cox.is_reduced(letters), f"{name}: full word not reduced"

        # sorted family via BFS on max-extensions
        def inc_sorted_ok(D0sorted_tuple, m):
            # all C_a + {m} reduced for a < m, given D0 sorted
            D0 = D0sorted_tuple
            for a in range(m):
                sub = [a] + [d for d in D0 if d > a] + [m]
                if not cox.is_reduced([letters[p] for p in sub]):
                    return False
            return True

        sorted_family = {(): True}
        frontier = [()]
        while frontier:
            nxt = []
            for D0 in frontier:
                start = (D0[-1] + 1) if D0 else 0
                for m in range(start, n):
                    if inc_sorted_ok(D0, m):
                        D1 = D0 + (m,)
                        sorted_family[D1] = True
                        nxt.append(D1)
            frontier = nxt
        sorted_sets = {frozenset(D) for D in sorted_family}

        # closure families (GF(2)); F_Q as deleted position sets
        LQ, LS = closure_families(n, dims, img)
        FQ = {frozenset(posof[m] for m in range(n) if m not in C) for C in LQ}

        assert sorted_sets == FQ, f"{name}: T0 fail (families differ)"

        # coverage predicate
        def covered(mpos, Dset):
            kept = [order[e] for e in range(mpos) if e not in Dset]
            z = order[mpos]
            rows = []
            for km in kept:
                rows.extend(img.get((km, z), []))
            basis = []
            for r in rows:
                x = 0
                for j, v in enumerate(r):
                    if v % 2:
                        x |= 1 << j
                for b in basis:
                    x = min(x, x ^ b)
                if x:
                    basis.append(x)
                    basis.sort(reverse=True)
            return len(basis) == dims[z]

        def trace_dim(mpos, Dset):
            kept = [order[e] for e in range(mpos) if e not in Dset]
            z = order[mpos]
            rows = []
            for km in kept:
                rows.extend(img.get((km, z), []))
            basis = []
            for r in rows:
                x = 0
                for j, v in enumerate(r):
                    if v % 2:
                        x |= 1 << j
                for b in basis:
                    x = min(x, x ^ b)
                if x:
                    basis.append(x)
                    basis.sort(reverse=True)
            return len(basis)

        # T1 per-position characterization (full for n<=10, else on family +- x)
        def in_FQ_perpos(D):
            return all(not covered(x, D) for x in D)

        if n <= 10:
            universe = [frozenset(c) for r in range(n + 1)
                        for c in itertools.combinations(range(n), r)]
        else:
            universe = set(FQ)
            for D in list(FQ):
                for x in range(n):
                    if x not in D:
                        universe.add(D | {x})
                    else:
                        universe.add(D - {x})
            universe = list(universe)
        for D in universe:
            assert (D in FQ) == in_FQ_perpos(D), f"{name}: T1 fail at {sorted(D)}"

        # increments: T2, T3, T5, T4
        stats = dict(increments=0, sorted_inc=0, nonreduced_inc=0,
                     reduced_nonsorted_inc=0, proj_inc=0)
        for D0 in sorted_family:
            start = (D0[-1] + 1) if D0 else 0
            for m in range(start, n):
                Dp = D0 + (m,)
                s1 = Dp in sorted_family or inc_sorted_ok(D0, m)
                cov = covered(m, set(Dp))
                stats["increments"] += 1
                if m in proj_pos:
                    stats["proj_inc"] += 1
                    assert s1 and not cov, f"{name}: projective increment fail {Dp}"
                    continue
                # T2
                assert s1 == (not cov), f"{name}: T2 fail {Dp}"
                # knitting / ancestry
                anc = set()
                stack = [z for z in mid.get(order[m], [])]
                stack = [posof[z] for z in stack if posof[z] in set(D0)]
                hit_proj = False
                seenz = set()
                while stack:
                    zp = stack.pop()
                    if zp in seenz:
                        continue
                    seenz.add(zp)
                    if zp in proj_pos:
                        hit_proj = True
                        continue
                    for w in mid.get(order[zp], []):
                        wp = posof[w]
                        if wp in set(D0) and wp not in seenz:
                            stack.append(wp)
                # T3 KC' (naive ancestry): hit_proj <=> sorted — statistics only
                if hit_proj != s1:
                    stats.setdefault("T3_mismatch", []).append(
                        (Dp, hit_proj, s1))
                red = cox.is_reduced([letters[p] for p in Dp])
                if red:
                    idx = {p: i for i, p in enumerate(Dp)}
                    sub = [[Kpos[a][b] for b in Dp] for a in Dp]
                    inv = mat_inv_int(sub)
                    psum = sum(inv[idx[p]][idx[m]] for p in Dp if p in proj_pos)
                    td = trace_dim(m, set(Dp))
                    assert psum == dims[order[m]] - td, \
                        f"{name}: T4 trace formula fail {Dp}: {psum} vs {dims[order[m]]-td}"
                    assert (psum > 0) == s1, f"{name}: T4 sign fail {Dp}"
                    # T9: one-step formula (R1): psum = sum g0(deleted mids)
                    #     - [tau deleted] g0(tau X_m), with g0 from base D0
                    if D0:
                        idx0 = {p: i for i, p in enumerate(D0)}
                        sub0 = [[Kpos[a][b] for b in D0] for a in D0]
                        inv0 = mat_inv_int(sub0)

                        def g0(ppos):
                            return sum(inv0[idx0[q]][idx0[ppos]]
                                       for q in D0 if q in proj_pos)
                    else:
                        def g0(ppos):
                            raise AssertionError("g0 on empty base")
                    xm = order[m]
                    delmids = [posof[z] for z in mid.get(xm, [])
                               if posof[z] in set(D0)]
                    taup = posof[tau[xm]]
                    rhs = sum(g0(z) for z in delmids)
                    if taup in set(D0):
                        rhs -= g0(taup)
                    assert psum == rhs, \
                        f"{name}: T9 (R1) fail {Dp}: psum={psum} rhs={rhs}"
                    if s1:
                        stats["sorted_inc"] += 1
                    else:
                        stats["reduced_nonsorted_inc"] += 1
                else:
                    stats["nonreduced_inc"] += 1
                    assert not s1, f"{name}: nonreduced but sorted?! {Dp}"
                    assert cov, f"{name}: T5 coverage fail {Dp}"
        stats = {k: ([list(map(list, v)) if isinstance(v, list) else v][0]
                     if k == "T3_mismatch" else v)
                 for k, v in stats.items()}
        report[name] = dict(n=n, labels=L, word="".join(str(x) for x in letters),
                            n_sorted=len(sorted_family), **stats)
        print(f"{name}: OK  n={n} |sorted|={len(sorted_family)} {stats}")

    report["gf3_T2_spot_checks"] = gf3_spot_checks()
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    DATA_PATH.write_text(json.dumps(report, indent=1, default=list))
    print(f"ALL CHECKS PASSED; wrote {DATA_PATH}")


def _rank_gfp(rows, p):
    rows = [list(r) for r in rows]
    rank = 0
    r = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] % p), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], p - 2, p)
        rows[r] = [(x * inv) % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[r])]
        r += 1
        rank += 1
    return rank


def gf3_spot_checks(names=("A3fork_in", "A3rad2", "square")):
    """Re-run the T2 increment equivalence over GF(3) on three algebras."""
    out_summary = {}
    for name in names:
        spec = ALGEBRAS[name]
        out = run_algebra(name, spec, p=3)
        dvs, isproj_m, tau_dv, mid_dv, radp_dv, img = parse_gap(out)
        n = len(dvs)
        dims = [sum(dvs[i]) for i in range(n)]
        dv2i = {dv: i for i, dv in dvs.items()}
        tau = {m: dv2i[dv] for m, dv in tau_dv.items()}
        mid = {}
        for m, dv in mid_dv:
            mid.setdefault(m, []).append(dv2i[dv])
        radp = {}
        for m, dv in radp_dv:
            radp.setdefault(m, []).append(dv2i[dv])
        H = [[(len(img.get((a, b), [])) // dims[a]) if dims[a] else 0
              for b in range(n)] for a in range(n)]
        assert all(H[a][a] == 1 for a in range(n))
        succ = {a: {b for b in range(n) if b != a and H[a][b] > 0}
                for a in range(n)}
        indeg = {b: 0 for b in range(n)}
        for a in range(n):
            for b in succ[a]:
                indeg[b] += 1
        avail = sorted([a for a in range(n) if indeg[a] == 0])
        order = []
        while avail:
            a = avail.pop(0)
            order.append(a)
            for b in sorted(succ[a]):
                indeg[b] -= 1
                if indeg[b] == 0:
                    avail.append(b)
            avail.sort()
        assert len(order) == n
        orb = list(range(n))

        def find(a):
            while orb[a] != a:
                orb[a] = orb[orb[a]]
                a = orb[a]
            return a

        for mm, t in tau.items():
            orb[find(mm)] = find(t)
        reps = sorted({find(a) for a in range(n)})
        lab = {r: i for i, r in enumerate(reps)}
        label = [lab[find(mm)] for mm in range(n)]
        adj = [set() for _ in range(len(reps))]
        for x in range(n):
            for z in (mid.get(x, []) if x in tau else radp.get(x, [])):
                adj[label[z]].add(label[x])
                adj[label[x]].add(label[z])
            if x in tau:
                for z in mid.get(x, []):
                    adj[label[tau[x]]].add(label[z])
                    adj[label[z]].add(label[tau[x]])
        adj = [frozenset(s - {i}) for i, s in enumerate(adj)]
        cox = Cox(len(reps), adj)
        letters = [label[order[q]] for q in range(n)]
        proj_pos = {q for q in range(n) if order[q] not in tau}

        def inc_ok(D0, m):
            for a in range(m):
                sub = [a] + [d for d in D0 if d > a] + [m]
                if not cox.is_reduced([letters[q] for q in sub]):
                    return False
            return True

        fam = [()]
        frontier = [()]
        while frontier:
            nxt = []
            for D0 in frontier:
                start = (D0[-1] + 1) if D0 else 0
                for m in range(start, n):
                    if inc_ok(D0, m):
                        nxt.append(D0 + (m,))
            fam += nxt
            frontier = nxt

        def covered(mpos, Dset):
            kept = [order[e] for e in range(mpos) if e not in Dset]
            z = order[mpos]
            rows = []
            for km in kept:
                rows.extend(img.get((km, z), []))
            if not rows:
                return dims[z] == 0
            return _rank_gfp(rows, 3) == dims[z]

        checks = 0
        for D0 in fam:
            start = (D0[-1] + 1) if D0 else 0
            for m in range(start, n):
                s1 = inc_ok(D0, m)
                cov = covered(m, set(D0) | {m})
                if m in proj_pos:
                    assert s1 and not cov, (name, D0, m)
                    continue
                assert s1 == (not cov), (name, D0, m, s1, cov)
                checks += 1
        print(f"{name}: GF(3) T2 OK ({checks} nonprojective increments)")
        out_summary[name] = checks
    return out_summary


if __name__ == "__main__":
    main()
