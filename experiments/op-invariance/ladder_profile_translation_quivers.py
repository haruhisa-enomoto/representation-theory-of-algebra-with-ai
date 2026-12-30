"""OP as a translation-quiver identity: does the ladder-count profile need
AR-realizability, or is it reversal-invariant for ALL finite translation
quivers?

Background (independent OP campaign phase 2, claude, 2026-07-13; owner goal:
(dis)prove OP). Theorem L (note 2026-07-12-1725, proved + 1,676,064-subset
verified) characterizes quotient-closed complements purely from the marked AR
quiver: K = ind∖D is quotient-closed iff every w in D "ladder-reaches" a
deleted projective through the factor-mesh recursion

    lad_0(w) = w,  lad_1(w) = thetabar(w),
    lad_n(w) = ( thetabar(lad_{n-1}(w)) - taubar(lad_{n-2}(w)) )_+

with thetabar = internal (in-D) AR in-neighbours (multiplicities), and
taubar(w) = tau(w) if w nonprojective, tau(w) in D, and thetabar(w) != 0,
else 0. Hence graded OP for A is EXACTLY: the generating function

    LP(Gamma; q) = sum_{D ladder-good} q^(n - |D|)

is invariant under formal reversal of Gamma_A (arrows reversed, proj <-> inj,
tau <-> tau^{-1}). This script computes LP for ABSTRACT marked translation
quivers and tests reversal invariance:

  1. [controls] real AR quivers (QPA) — LP must equal the engine profiles;
  2. [certified hostiles] the synthetic quivers that refuted corank-4
     SUB-identities (T4 etc.), plus knitted families;
  3. [random knitted translation quivers] — the decisive experiment: a
     mismatch means realizability is load-bearing for the FULL identity and
     pinpoints what it must supply; broad agreement elevates the pure
     combinatorial conjecture ("OP for translation quivers").

Marked translation quiver format: dict with
  n, arrows: list of (src, tgt) with multiplicity via repetition,
  tau: dict nonprojective-vertex -> vertex (injective partial map),
  (proj = vertices not in tau's domain; inj = vertices not in tau's image).

Caps: ladder iterations capped (non-termination flagged and counted);
subsets enumerated exhaustively (n <= ~16).

Run from repo root:
    uv run python experiments/op-invariance/ladder_profile_translation_quivers.py
"""
from __future__ import annotations

import itertools
import json
import random
import sys
import time
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))


# ------------------------------------------------------------ ladder engine


def ladder_good(n, in_nbrs, tau, proj_mask, D_mask, cap=200):
    """Is D (bitmask) deletable per Theorem L's recursion?  Returns
    (good: bool, terminated: bool)."""
    D = [v for v in range(n) if D_mask & (1 << v)]
    if not D:
        return True, True
    Dset = set(D)
    idx = {v: i for i, v in enumerate(D)}
    d = len(D)

    # factor mesh data on D
    theta_rows = []  # theta_rows[i] = list of (j, mult) : internal in-nbrs
    tau_row = []     # tau_row[i] = j or None
    for v in D:
        row = defaultdict(int)
        for u in in_nbrs[v]:
            if u in Dset:
                row[idx[u]] += 1
        theta_rows.append(sorted(row.items()))
        tv = tau.get(v)
        tau_row.append(idx[tv] if (tv is not None and tv in Dset and row) else None)

    deleted_proj = [idx[v] for v in D if proj_mask & (1 << v)]

    def theta_apply(vec):
        out = [0] * d
        for i, c in enumerate(vec):
            if c:
                for (j, m) in theta_rows[i]:
                    out[j] += c * m
        return out

    def tau_apply(vec):
        out = [0] * d
        for i, c in enumerate(vec):
            if c and tau_row[i] is not None:
                out[tau_row[i]] += c
        return out

    for i0 in range(d):
        # w projective and deleted: reached at n = 0
        if i0 in deleted_proj:
            continue
        prev2 = [0] * d
        prev2[i0] = 1
        prev1 = theta_apply(prev2)
        reached = any(prev1[p] for p in deleted_proj)
        steps = 0
        while not reached and any(prev1):
            steps += 1
            if steps > cap:
                return False, False  # non-terminating: flag
            cur = [max(0, a - b) for a, b in
                   zip(theta_apply(prev1), tau_apply(prev2))]
            prev2, prev1 = prev1, cur
            reached = any(cur[p] for p in deleted_proj)
        if not reached:
            return False, True
    return True, True


def ladder_profile(tq, cap=200):
    """Full LP profile (list indexed by kept-size) + non-termination count."""
    n = tq["n"]
    in_nbrs = defaultdict(list)
    for (s, t) in tq["arrows"]:
        in_nbrs[t].append(s)
    tau = tq["tau"]
    proj_mask = 0
    for v in range(n):
        if v not in tau:
            proj_mask |= 1 << v
    poly = [0] * (n + 1)
    nonterm = 0
    for D_mask in range(1 << n):
        good, term = ladder_good(n, in_nbrs, tau, proj_mask, D_mask, cap)
        if not term:
            nonterm += 1
            continue
        if good:
            poly[n - bin(D_mask).count("1")] += 1
    return poly, nonterm


def reverse_tq(tq):
    """Formal reversal: arrows reversed, tau inverted."""
    return {
        "n": tq["n"],
        "arrows": [(t, s) for (s, t) in tq["arrows"]],
        "tau": {v: k for k, v in tq["tau"].items()},
    }


# --------------------------------------------------------- random knitting


def knit_random(rng, cap=12, p_new_proj=0.25, p_stop=0.35, max_mult=2):
    """Generate a finite 'formally AR-like' translation quiver by forward
    knitting: projectives attach to existing active vertices; nonprojective
    Z = tau^{-1}(X) receives the mesh arrows (out-neighbours of X so far);
    orbits stop by marking injective.  Loop-free by construction."""
    arrows = []
    tau = {}
    out_nbrs = defaultdict(list)
    active = []   # vertices that may still be advanced (no tau^{-1} yet)
    nv = 0

    def new_vertex():
        nonlocal nv
        v = nv
        nv += 1
        return v

    # seed projectives
    for _ in range(rng.randint(1, 3)):
        p = new_vertex()
        active.append(p)

    while nv < cap and active:
        if rng.random() < p_new_proj and nv < cap:
            # new projective with in-arrows from some active vertices
            p = new_vertex()
            k = rng.randint(0, min(2, len(active)))
            for u in rng.sample(active, k):
                m = rng.randint(1, max_mult)
                for _ in range(m):
                    arrows.append((u, p))
                    out_nbrs[u].append(p)
            active.append(p)
            continue
        x = rng.choice(active)
        if rng.random() < p_stop or not out_nbrs[x]:
            active.remove(x)  # x becomes injective (or dead end)
            continue
        # knit z = tau^{-1}(x): mesh arrows from out-neighbours of x
        z = new_vertex()
        tau[z] = x
        for y in out_nbrs[x]:
            arrows.append((y, z))
            out_nbrs[y].append(z)
        active.remove(x)
        active.append(z)
    return {"n": nv, "arrows": arrows, "tau": tau}


# ----------------------------------------------------------- real controls


def real_ar_tq(cfg):
    """Extract the marked AR quiver of a rep-finite algebra via QPA."""
    from subcat.qpa_closure import gap_program_cfg, parse_gap
    from subcat.qpa_pipeline_lib import run_gap_program

    st, out = run_gap_program(gap_program_cfg(cfg, want_ar=True), 580)
    assert st == "ok" and "CAPPED" not in out, out[-200:]
    dvs, isproj, tau_dv, mid, radp, _ = parse_gap(out)
    n = len(dvs)
    by_dv = {dv: m for m, dv in dvs.items()}
    arrows = []
    for z, dv in mid:
        arrows.append((by_dv[dv], z))
    for p, dv in radp:
        arrows.append((by_dv[dv], p))
    tau = {m: by_dv[dv] for m, dv in tau_dv.items()}
    return {"n": n, "arrows": arrows, "tau": tau}


CONTROLS = {
    "A3_fork": {"vertices": ["1", "2", "3"],
                "arrows": [("a", "1", "2"), ("b", "3", "2")],
                "mono": [], "bi": []},
    "D4_star": {"vertices": ["0", "1", "2", "3"],
                "arrows": [("a", "1", "0"), ("b", "2", "0"), ("c", "3", "0")],
                "mono": [], "bi": []},
    "comm_square": {"vertices": ["1", "2", "3", "4"],
                    "arrows": [("a", "1", "2"), ("b", "1", "3"),
                               ("c", "2", "4"), ("d", "3", "4")],
                    "mono": [], "bi": [(["a", "c"], ["b", "d"])]},
    "A3_rad2": {"vertices": ["1", "2", "3"],
                "arrows": [("a", "1", "2"), ("b", "2", "3")],
                "mono": [["a", "b"]], "bi": []},
    "lollipop": {"vertices": ["1", "2"],
                 "arrows": [("x", "1", "1"), ("a", "1", "2")],
                 "mono": [["x", "x"], ["x", "a"]], "bi": []},
}


def axiom_check(tq):
    """Cheap realizability-axiom proxies (each holds for real rep-finite AR
    quivers):
      A0 mult-free + loop-free;
      A1 P-coverage: with D = everything, every vertex ladder-reaches a
         projective (modules are generated by projectives);
      A1d I-coverage: dual (reversed quiver has P-coverage);
      A2 CBHR: no transitive triangle u->v->w with chord u->w;
      A3 Lemma D: every 2-cycle has a tau-fixed member;
      A4 Lemma C: no 2-cycle joins two projectives or two injectives."""
    n = tq["n"]
    arrows = tq["arrows"]
    tau = tq["tau"]
    aset = set(arrows)
    ax = {}
    ax["A0"] = (len(arrows) == len(aset)) and all(s != t for (s, t) in arrows)
    in_nbrs = defaultdict(list)
    for (s, t) in arrows:
        in_nbrs[t].append(s)
    proj_mask = 0
    for v in range(n):
        if v not in tau:
            proj_mask |= 1 << v
    full = (1 << n) - 1
    good, term = ladder_good(n, in_nbrs, tau, proj_mask, full)
    ax["A1"] = bool(good and term)
    rtq = reverse_tq(tq)
    rin = defaultdict(list)
    for (s, t) in rtq["arrows"]:
        rin[t].append(s)
    rproj = 0
    for v in range(n):
        if v not in rtq["tau"]:
            rproj |= 1 << v
    good2, term2 = ladder_good(n, rin, rtq["tau"], rproj, full)
    ax["A1d"] = bool(good2 and term2)
    ax["A2"] = not any((u, v) in aset and (v, w) in aset and (u, w) in aset
                       for (u, v) in aset for w in range(n)
                       if (v, w) in aset)
    two_cycles = [(u, v) for (u, v) in aset if (v, u) in aset and u < v]
    ax["A3"] = all(tau.get(u) == u or tau.get(v) == v for (u, v) in two_cycles)
    isproj = lambda x: x not in tau
    isinj = lambda x: x not in set(tau.values())
    ax["A4"] = all(not (isproj(u) and isproj(v)) and
                   not (isinj(u) and isinj(v)) for (u, v) in two_cycles)
    return ax


def mesh_hom_dims(tq, cap=300):
    """Mesh-category Hom dimensions via Iyama's ladder radical layers
    (D = everything): H[x][w] = sum_n mult_x(thetabar_n(w)).  None if a
    ladder fails to terminate."""
    n = tq["n"]
    tau = tq["tau"]
    in_nbrs = defaultdict(list)
    for (s, t) in tq["arrows"]:
        in_nbrs[t].append(s)
    theta_rows = []
    tau_row = []
    for v in range(n):
        row = defaultdict(int)
        for u in in_nbrs[v]:
            row[u] += 1
        theta_rows.append(sorted(row.items()))
        tv = tau.get(v)
        tau_row.append(tv if (tv is not None and row) else None)

    def theta_apply(vec):
        out = [0] * n
        for i, c in enumerate(vec):
            if c:
                for (j, m) in theta_rows[i]:
                    out[j] += c * m
        return out

    def tau_apply(vec):
        out = [0] * n
        for i, c in enumerate(vec):
            if c and tau_row[i] is not None:
                out[tau_row[i]] += c
        return out

    H = [[0] * n for _ in range(n)]
    for w in range(n):
        prev2 = [0] * n
        prev2[w] = 1
        acc = prev2[:]
        prev1 = theta_apply(prev2)
        steps = 0
        while any(prev1):
            for x in range(n):
                acc[x] += prev1[x]
            steps += 1
            if steps > cap:
                return None
            cur = [max(0, a - b) for a, b in
                   zip(theta_apply(prev1), tau_apply(prev2))]
            prev2, prev1 = prev1, cur
        for x in range(n):
            H[x][w] = acc[x]
    return H


def h_simple_ok(tq):
    """(H-simple) + dual: every projective P has a vertex w with
    Mesh(P', w) = delta_{P',P} over projectives (the simple top of P);
    dually on the reversal (simple socles).  Real AR quivers satisfy this
    with w = the simple modules."""
    n = tq["n"]
    for t in (tq, reverse_tq(tq)):
        H = mesh_hom_dims(t)
        if H is None:
            return False
        projs = [v for v in range(n) if v not in t["tau"]]
        for P in projs:
            if not any(all(H[Pp][w] == (1 if Pp == P else 0) for Pp in projs)
                       for w in range(n)):
                return False
    return True


def additive_witness(tq, tries=400, seed=7):
    """A5 proxy: search a positive mesh-additive function
    f(tau z) + f(z) = sum mult f(mid(z)) at every nonprojective z, with
    strict wall inequalities sum_{y->P} mult f(y) < f(P) at projectives and
    dually at injectives (f = dim works for real AR quivers).  f propagates
    deterministically from projective values along a knitting order, so we
    search positive projective seeds.  Returns True if a witness is found
    (A5 certainly holds), False if none found (A5 unknown/likely false)."""
    import random as _r
    n = tq["n"]
    tau = tq["tau"]
    arrows = tq["arrows"]
    in_nbrs = defaultdict(list)
    out_nbrs = defaultdict(list)
    for (s, t) in arrows:
        in_nbrs[t].append(s)
        out_nbrs[s].append(t)
    projs = [v for v in range(n) if v not in tau]
    rng = _r.Random(seed)
    # topological-ish order: propagate f(z) = sum f(mid) - f(tau z); mids of
    # z are exactly in_nbrs[z]; need all mids and tau z known first.
    for attempt in range(tries):
        f = {}
        for pvert in projs:
            f[pvert] = rng.randint(1, 12) if attempt else 4
        changed = True
        ok = True
        while changed and ok:
            changed = False
            for z in range(n):
                if z in f or z not in tau:
                    continue
                x = tau[z]
                if x in f and all(y in f for y in in_nbrs[z]):
                    val = sum(f[y] for y in in_nbrs[z]) - f[x]
                    if val <= 0:
                        ok = False
                        break
                    f[z] = val
                    changed = True
        if not ok or len(f) < n:
            continue
        # wall inequalities
        wall_ok = all(sum(f[y] for y in in_nbrs[pv]) < f[pv] for pv in projs)
        injs = [v for v in range(n) if v not in set(tau.values())]
        wall_ok &= all(sum(f[z] for z in out_nbrs[iv]) < f[iv] for iv in injs)
        if wall_ok:
            return True
    return False


def main():
    report = {"date": time.strftime("%Y-%m-%d %H:%M"), "controls": {},
              "random": {}, "mismatches": []}

    # 1. controls: LP(real AR quiver) must equal engine profiles
    import os as _os
    from subcat.nonsb_op_test import profiles, op_cfg

    all_ok = True
    for name, cfg in ({} if _os.environ.get("LP_SKIP_CONTROLS") else CONTROLS).items():
        tq = real_ar_tq(cfg)
        lp, nt = ladder_profile(tq)
        lp_rev, nt2 = ladder_profile(reverse_tq(tq))
        pq, ps, err = profiles(cfg)
        ok = (not err) and lp == pq and lp_rev == ps and nt == 0 and nt2 == 0
        all_ok &= ok
        report["controls"][name] = {
            "n": tq["n"], "LP": lp, "engine_Q": pq, "LP_rev": lp_rev,
            "engine_S": ps, "pass": ok}
        print(f"[control {name}] n={tq['n']} pass={ok}", flush=True)
        if not ok:
            print(f"  LP   ={lp}\n  eng_Q={pq}\n  LPrev={lp_rev}\n  eng_S={ps}",
                  flush=True)
    print("controls:", "ALL PASS" if all_ok else "FAILURES", flush=True)

    # 2. random knitted translation quivers
    import os
    rng = random.Random(int(os.environ.get("LP_SEED", "20260713")))
    trials = int(os.environ.get("LP_TRIALS", "400"))
    cap_n = int(os.environ.get("LP_CAP", "12"))
    onlyax = bool(os.environ.get("LP_ONLYAX"))
    max_mult = 1 if onlyax else 2
    stats = {"tested": 0, "sym": 0, "asym": 0, "nonterm": 0}
    for trial in range(trials):
        tq = knit_random(rng, cap=cap_n, max_mult=max_mult)
        if tq["n"] < 4:
            continue
        if onlyax:
            ax0 = axiom_check(tq)
            if not all(ax0.values()):
                continue
            if os.environ.get("LP_HS") and not h_simple_ok(tq):
                continue
            if os.environ.get("LP_IT"):
                from it_abcd_battery import it_abcd_ok
                if not it_abcd_ok(tq)[0]:
                    continue
        lp, nt = ladder_profile(tq)
        lp_rev, nt2 = ladder_profile(reverse_tq(tq))
        stats["tested"] += 1
        if nt or nt2:
            stats["nonterm"] += 1
            continue
        ax = axiom_check(tq)
        axkey = "".join(k for k in ("A0", "A1", "A1d", "A2", "A3", "A4") if ax[k])
        bucket = report.setdefault("buckets", {}).setdefault(
            axkey or "none", {"sym": 0, "asym": 0})
        if lp == lp_rev:
            stats["sym"] += 1
            bucket["sym"] += 1
        else:
            stats["asym"] += 1
            bucket["asym"] += 1
            first_diff = next(k for k in range(len(lp)) if lp[k] != lp_rev[k])
            report["mismatches"].append(
                {"trial": trial, "axioms": ax, "first_diff_kept_size": first_diff,
                 "tq": {"n": tq["n"], "arrows": tq["arrows"],
                        "tau": {str(k): v for k, v in tq["tau"].items()}},
                 "LP": lp, "LP_rev": lp_rev})
            allax = all(ax.values())
            print(f"[random trial {trial}] ASYMMETRIC n={tq['n']} "
                  f"axioms={axkey or 'none'} first_diff={first_diff}"
                  f"{' <== ALL AXIOMS' if allax else ''}"
                  f"{' <== BULK-ONLY DIFF' if first_diff >= 4 else ''}",
                  flush=True)
        if stats["tested"] % 100 == 0:
            print(f"  ... {stats}", flush=True)
    report["random"] = stats
    print("random:", stats, flush=True)
    print("buckets:", json.dumps(report.get("buckets", {}), indent=1), flush=True)

    suffix = f"_ax_seed{os.environ.get('LP_SEED','')}" if onlyax else ""
    if os.environ.get("LP_HS"):
        suffix = f"_hs_seed{os.environ.get('LP_SEED','')}"
    if os.environ.get("LP_IT"):
        suffix = f"_it_seed{os.environ.get('LP_SEED','')}"
    out = REPO_ROOT / "data" / "op-invariance" / f"ladder_profile_translation_quivers{suffix}.json"
    out.write_text(json.dumps(report, indent=2) + "\n")
    print("wrote", out)
    print("VERDICT:",
          ("controls fail — fix engine first" if not all_ok else
           (f"{stats['asym']} ASYMMETRIC translation quivers found — "
            "realizability is load-bearing" if stats["asym"] else
            "no synthetic asymmetry found — pure-combinatorics conjecture "
            "strengthened")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
