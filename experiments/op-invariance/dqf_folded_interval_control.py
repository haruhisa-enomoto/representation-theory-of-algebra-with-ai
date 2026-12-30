"""Machine control for Theorem DQ-F (Dynkin-quotient OP over finite fields).

Claim under test (the NEW sigma-bookkeeping of the folded quotient theorem,
note 2026-07-13 claude, Track A):

  Let Qbar = A5 quiver 1->2->3<-4<-5 with sigma: i <-> 6-i, and let
  Abar = k A5 / (x1x2, x5x4) (both sigma-conjugate length-2 paths killed).
  Then S = ind(Abar) is sigma-stable and bi-closed in mod kA5, its missing
  set B is the unique reduced subword of the AR-reading word omega for an
  element b of W = S6, b lies in the folded group W_sigma = <s1s5, s2s4, s3>
  (type B3), and the theorem predicts

    (folded profile of L_Q(A))  =  (folded profile of L_S(A))
        = sum_{v in W_sigma, b <= v (Bruhat in S6)} q^(9 - ell_sigma(v)),

  where the folded profile grades a sigma-stable closed set by its number of
  sigma-orbits (= size over the finite-field form A = H/I, H the B3 species).

This script verifies, over GF(2) (field-independent string combinatorics):
  1. [anchor] hereditary kA5: #sigma-stable closed sets = 48 = |W(B3)| per
     side, folded profile [1,3,5,7,8,8,7,5,3,1] (matches the equivariant
     folding hunt note 2026-07-11-1616 and the folded Poincare polynomial);
  2. [DQ unfolded control] profiles of L_Q(Abar), L_S(Abar) both equal the
     Bruhat interval polynomial sum_{b<=v<=w0} q^(15-ell(v)) (audited
     Theorem DQ, 2026-07-12-2126 + 2152);
  3. [DQ-F folded control] sigma-stable closed sets graded by orbit count,
     both sides, equal the folded interval polynomial above;
  4. [word audit] B is leftmost, rightmost, and the UNIQUE reduced
     omega-subword for b; b in W_sigma; ell_sigma(b) = #orbit-blocks of B.

Conventions: right modules over GF(2), quotient closure = trace of direct
sums (Gen criterion), submodule closure = joint-kernel criterion; ORT grades
by the MISSING set; profiles grade by size. Run from repo root:

    uv run python experiments/op-invariance/dqf_folded_interval_control.py
"""
from __future__ import annotations

import itertools
import json
import sys
from collections import deque
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))

from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402

# GAP/closure machinery now lives in subcat.qpa_closure (promoted 2026-07-13
# after three experiments needed it; results re-verified identical).
from subcat.qpa_closure import gap_program, parse_gap, closure_families  # noqa: E402


# ------------------------------------------------------------ Coxeter layer


def perm_mul(a, b):
    """(a*b)(i) = a(b(i)); permutations as tuples, 0-indexed."""
    return tuple(a[b[i]] for i in range(len(b)))


def perm_inv_count(p):
    return sum(1 for i in range(len(p)) for j in range(i + 1, len(p)) if p[i] > p[j])


def bruhat_leq(u, w):
    """u <= w in Bruhat order on S_n (dominance criterion)."""
    n = len(u)
    for i in range(1, n):
        cu = sorted(u[:i])
        cw = sorted(w[:i])
        # r_u(i,j) = #{k<=i : u(k)<=j} must be >= r_w(i,j) for all j
        ru = [0] * (n + 1)
        rw = [0] * (n + 1)
        for x in cu:
            ru[x + 1] += 1
        for x in cw:
            rw[x + 1] += 1
        au = 0
        aw = 0
        for j in range(n):
            au += ru[j + 1]
            aw += rw[j + 1]
            if au < aw:
                return False
    return True


def main():
    NV = 5
    arrows = [("x1", 1, 2), ("x2", 2, 3), ("x5", 5, 4), ("x4", 4, 3)]
    sigma_vertex = {1: 5, 2: 4, 3: 3, 4: 2, 5: 1}

    report = {"checks": {}}

    # ---------- GAP: hereditary (with AR data) and quotient
    print("[gap] hereditary kA5 ...", flush=True)
    st, out_h = run_gap_program(gap_program(NV, arrows, [], want_ar=True), 600)
    assert st == "ok", out_h[-500:]
    dvs_h, isproj_h, tau_h, mid_h, radp_h, img_h = parse_gap(out_h)
    n_h = len(dvs_h)
    assert n_h == 15, n_h

    print("[gap] quotient kA5/(x1x2, x5x4) ...", flush=True)
    st, out_q = run_gap_program(
        gap_program(NV, arrows, [["x1", "x2"], ["x5", "x4"]], want_ar=False), 600
    )
    assert st == "ok", out_q[-500:]
    dvs_q, isproj_q, _, _, _, img_q = parse_gap(out_q)
    n_q = len(dvs_q)
    assert n_q == 10, n_q

    dims_h = {m: sum(dv) for m, dv in dvs_h.items()}
    dims_q = {m: sum(dv) for m, dv in dvs_q.items()}

    # sigma action on modules via dimension vectors (intervals: all distinct)
    def sigma_of(dvs):
        by_dv = {dv: m for m, dv in dvs.items()}
        act = {}
        for m, dv in dvs.items():
            sdv = tuple(dv[sigma_vertex[i + 1] - 1] for i in range(NV))
            act[m] = by_dv[sdv]
        return act

    sig_h = sigma_of(dvs_h)
    sig_q = sigma_of(dvs_q)

    # ---------- closure families
    print("[py] closure families (hereditary) ...", flush=True)
    LQ_h, LS_h = closure_families(n_h, [dims_h[m] for m in range(n_h)], img_h)
    print("[py] closure families (quotient) ...", flush=True)
    LQ_q, LS_q = closure_families(n_q, [dims_q[m] for m in range(n_q)], img_q)

    def profile(fam, n):
        poly = [0] * (n + 1)
        for C in fam:
            poly[len(C)] += 1
        return poly

    def sigma_stable(fam, act):
        return [C for C in fam if frozenset(act[m] for m in C) == C]

    def orbit_count(C, act):
        seen = set()
        cnt = 0
        for m in C:
            if m in seen:
                continue
            cnt += 1
            seen.add(m)
            seen.add(act[m])
        return cnt

    def folded_profile(fam, act, n_orb):
        poly = [0] * (n_orb + 1)
        for C in sigma_stable(fam, act):
            poly[orbit_count(C, act)] += 1
        return poly

    n_orb_h = orbit_count(frozenset(range(n_h)), sig_h)
    assert n_orb_h == 9, n_orb_h
    n_orb_q = orbit_count(frozenset(range(n_q)), sig_q)
    assert n_orb_q == 6, n_orb_q

    # ---------- check 1: hereditary anchor
    fold_LQ_h = folded_profile(LQ_h, sig_h, n_orb_h)
    fold_LS_h = folded_profile(LS_h, sig_h, n_orb_h)
    anchor = [1, 3, 5, 7, 8, 8, 7, 5, 3, 1]
    report["checks"]["anchor_B3_Q"] = (fold_LQ_h == anchor, fold_LQ_h)
    report["checks"]["anchor_B3_S"] = (fold_LS_h == anchor, fold_LS_h)

    # ---------- AR reading word omega for hereditary
    by_dv_h = {dv: m for m, dv in dvs_h.items()}
    ar_edges = set()
    for z, dv in mid_h:
        ar_edges.add((by_dv_h[dv], z))
    for p, dv in radp_h:
        ar_edges.add((by_dv_h[dv], p))
    # tau map (module index -> module index)
    tau_map = {m: by_dv_h[dv] for m, dv in tau_h.items()}

    # orbit label: chase tau back to a projective; projectives are mods[0..4]
    # in vertex order (IndecProjectiveModules)
    inv_tau = {v: k for k, v in tau_map.items()}  # tau^{-1}
    label = {}
    for p in sorted(isproj_h):
        # vertex index of projective p: dv of P_v has top S_v; P's come first
        # in vertex order, so p in 0..4 corresponds to vertex p+1
        assert p < NV
        m = p
        while True:
            label[m] = p + 1
            if m not in inv_tau:
                break
            m = inv_tau[m]
    assert len(label) == n_h

    # topological order of AR digraph (reading)
    indeg = {m: 0 for m in range(n_h)}
    for a, b in ar_edges:
        indeg[b] += 1
    order = []
    ready = sorted([m for m in range(n_h) if indeg[m] == 0])
    while ready:
        m = ready.pop(0)
        order.append(m)
        for (a, b) in sorted(ar_edges):
            if a == m:
                indeg[b] -= 1
                if indeg[b] == 0:
                    ready.append(b)
        ready.sort()
    assert len(order) == n_h

    # word omega
    def s_i(i, n=6):
        p = list(range(n))
        p[i - 1], p[i] = p[i], p[i - 1]
        return tuple(p)

    ident = tuple(range(6))
    omega = [label[m] for m in order]

    def word_prod(letters):
        p = ident
        for i in letters:
            p = perm_mul(p, s_i(i))
        return p

    w0 = word_prod(omega)
    report["checks"]["omega_is_w0"] = (
        w0 == tuple(reversed(range(6))) and perm_inv_count(w0) == 15,
        omega,
    )

    # ---------- missing set B, element b
    killed_dvs = set()
    alive_dvs = set(dvs_q.values())
    for m, dv in dvs_h.items():
        if dv not in alive_dvs:
            killed_dvs.add(dv)
    assert len(killed_dvs) == 5
    B_pos = [r for r in range(n_h) if dvs_h[order[r]] in killed_dvs]
    b = word_prod([omega[r] for r in B_pos])
    report["checks"]["b_length_5"] = (perm_inv_count(b) == 5, perm_inv_count(b))

    # uniqueness of B as reduced subword for b
    reps = [
        E
        for E in itertools.combinations(range(n_h), 5)
        if word_prod([omega[r] for r in E]) == b
    ]
    report["checks"]["B_unique_subword"] = (reps == [tuple(B_pos)], len(reps))

    # ---------- folded group W_sigma = <s1s5, s2s4, s3> (B3), lengths
    gens = [
        perm_mul(s_i(1), s_i(5)),
        perm_mul(s_i(2), s_i(4)),
        s_i(3),
    ]
    ell_sigma = {ident: 0}
    frontier = deque([ident])
    while frontier:
        u = frontier.popleft()
        for gph in gens:
            v = perm_mul(u, gph)
            if v not in ell_sigma:
                ell_sigma[v] = ell_sigma[u] + 1
                frontier.append(v)
    report["checks"]["W_sigma_order_48"] = (len(ell_sigma) == 48, len(ell_sigma))
    report["checks"]["b_in_W_sigma"] = (b in ell_sigma, None)

    # ---------- predicted polynomials
    # unfolded (Theorem DQ): sum over b <= v in S6 of q^(15 - ell(v))
    all_perms = list(itertools.permutations(range(6)))
    interval_poly = [0] * (n_h + 1)
    for v in all_perms:
        if bruhat_leq(b, v):
            interval_poly[n_h - perm_inv_count(v)] += 1
    pred_unfolded = interval_poly[: n_q + 1]  # sizes 0..10

    # folded (Theorem DQ-F): sum over v in W_sigma, b <= v, q^(9 - ell_sigma(v))
    folded_poly = [0] * (n_orb_h + 1)
    for v, l in ell_sigma.items():
        if bruhat_leq(b, v):
            folded_poly[n_orb_h - l] += 1
    pred_folded = folded_poly[: n_orb_q + 1]  # folded sizes 0..6

    # ---------- check 2: unfolded DQ control
    prof_LQ_q = profile(LQ_q, n_q)
    prof_LS_q = profile(LS_q, n_q)
    report["checks"]["DQ_unfolded_Q"] = (prof_LQ_q == pred_unfolded, prof_LQ_q, pred_unfolded)
    report["checks"]["DQ_unfolded_S"] = (prof_LS_q == pred_unfolded, prof_LS_q, pred_unfolded)

    # ---------- check 3: folded DQ-F control
    fold_LQ_q = folded_profile(LQ_q, sig_q, n_orb_q)
    fold_LS_q = folded_profile(LS_q, sig_q, n_orb_q)
    report["checks"]["DQF_folded_Q"] = (fold_LQ_q == pred_folded, fold_LQ_q, pred_folded)
    report["checks"]["DQF_folded_S"] = (fold_LS_q == pred_folded, fold_LS_q, pred_folded)

    # ---------- check 4: ell_sigma(b) equals orbit-block count of B
    b_orbmiss = orbit_count(
        frozenset(by_dv_h[dv] for dv in killed_dvs), sig_h
    )
    report["checks"]["ell_sigma_b_blocks"] = (
        b in ell_sigma and ell_sigma[b] == b_orbmiss,
        (ell_sigma.get(b), b_orbmiss),
    )

    ok = all(v[0] for v in report["checks"].values())
    report["verdict"] = "ALL CHECKS PASS" if ok else "FAILURES PRESENT"
    report["scope"] = (
        "A5 quiver 1->2->3<-4<-5, sigma i<->6-i, quotient by (x1x2, x5x4); "
        "closures over GF(2) (string combinatorics, field-independent); "
        "Coxeter side in S6 with W_sigma = <s1s5, s2s4, s3> of type B3"
    )
    data_path = REPO_ROOT / "data" / "op-invariance" / "dqf_folded_interval_control.json"
    data_path.parent.mkdir(parents=True, exist_ok=True)
    data_path.write_text(json.dumps(report, indent=2, default=str) + "\n")
    print(json.dumps(report, indent=2, default=str))
    print("VERDICT:", report["verdict"])
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
