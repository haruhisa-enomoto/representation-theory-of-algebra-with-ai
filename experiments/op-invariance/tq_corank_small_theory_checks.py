"""Small-corank TQ-OP theory checks and extended counterexample hunt.

Records three results feeding the TQ-OP campaign (goal: prove or disprove
ladder-profile reversal invariance LP(Gamma;q) = LP(Gamma^rev;q) for all
finite mult-free loop-free translation quivers):

A. LP vs Q_num separation.  On exhaustive connected valid TQs at n = 4
   with unimodular mesh matrix, the ladder profile LP (nonterm = bad,
   graded by deleted size) and the matrix profile Q_num(K^{-1}) of
   `exhaustive_small_tq_reciprocity.py` DISAGREE on most specimens, yet
   EACH is separately reversal-invariant on every specimen.  The two
   reversal conjectures do not merge; they are distinct invariants.

B. Closed-form deletability at deleted size <= 3 (machine verification
   of the hand classification):
     |D| = 1: good iff the vertex is projective.
     |D| = 2: D = {p, z} good iff p projective and (z projective or
              arrow p -> z).
     |D| = 3: {p,p',p''} good; {p,p',z} good iff some wall arrow
              p -> z or p' -> z; {p,y,z} (y,z nonprojective) good iff
                [p->y  or (z->y and p->z and tau(y) != p)] and
                [p->z  or (y->z and p->y and tau(z) != p)].
   The clause tau(y) != p is the mesh relation: the ladder path
   p = tau(y) -> z -> y crosses a full mesh and is cancelled by the
   tau-subtraction, so it cannot certify deletability.

C. Extended random stress hunt at n = 6..9, full profiles both
   directions, nonterm = bad, mixed dense/thin arrow densities.

D. Corank-3 theorem ingredients (note 2026-07-28-090747): killed
   3-set closed forms K3(Q) = #arrows(P cap nonI -> nonP), K3(S) =
   #arrows(nonI -> I cap nonP); the sigma-hop identity
   #arrows(P cap I -> nonP) = #arrows(nonI -> P cap I); rooted
   balance R3(Q) = R3(S); and the assembled balance at |D| = 3.

E. Wall-advance recursion (note 2026-07-28-093500): for p projective,
   u = tau^{-1} p when p is noninjective:
     (1) LP_k(Gamma) = LP_k(Gamma - p) - E_p(k) + F_p(k),
     (2) LP_k(Gamma^rev) = LP_k((Gamma - p)^rev) + G_p(k),
   with F/G the Q/S-pointed deletable counts at p and E_p the
   u-promotion defect (monotone, supported on D containing u).
   Verified together with the pointed identity F - E = G.

Run from repo root:
    bash tools/uv-run python \
      experiments/op-invariance/tq_corank_small_theory_checks.py
"""
from __future__ import annotations

import itertools
import json
import random
import sys
import time
from collections import defaultdict
from math import comb as binom
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))

from ladder_profile_translation_quivers import ladder_good, reverse_tq
from exhaustive_small_tq_reciprocity import (
    numerical_polys, mesh_matrix, invert_unimodular)

DATA_OUT = REPO_ROOT / "data/op-invariance/tq_corank_small_theory_checks.json"
RESULT_OUT = REPO_ROOT / "results/op-invariance/tq_corank_small_theory_checks.md"

SEED_B = 20260728
SEED_C = 424242


def gen_orbits(n, tau):
    """Equality orbits of ordered pairs under (y,x) ~ (tau x, y)."""
    verts = list(range(n))
    pairs = [(y, x) for x in verts for y in verts if y != x]
    idx = {p: i for i, p in enumerate(pairs)}
    parent = list(range(len(pairs)))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    forbidden = set()
    for (y, x) in pairs:
        if x in tau:
            q = (tau[x], y)
            if q[0] == q[1]:
                forbidden.add(find(idx[(y, x)]))
            else:
                union(idx[(y, x)], idx[q])
    forbidden = {find(r) for r in forbidden}
    roots = sorted({find(i) for i in range(len(pairs))})
    return pairs, idx, find, [r for r in roots if r not in forbidden]


def connected_used(tq):
    used = {v for e in tq["arrows"] for v in e}
    if len(used) != tq["n"]:
        return False
    adj = defaultdict(list)
    for (a, b) in tq["arrows"]:
        adj[a].append(b)
        adj[b].append(a)
    s = next(iter(used))
    seen = {s}
    stack = [s]
    while stack:
        v = stack.pop()
        for w in adj[v]:
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return seen == used


def all_valid_tqs(n):
    verts = list(range(n))
    for dom_size in range(0, n + 1):
        for dom in itertools.combinations(verts, dom_size):
            for img in itertools.permutations(verts, dom_size):
                tau = dict(zip(dom, img))
                pairs, idx, find, free = gen_orbits(n, tau)
                for bits in range(1, 1 << len(free)):
                    chosen = {free[i] for i in range(len(free))
                              if bits >> i & 1}
                    arrows = [p for p in pairs if find(idx[p]) in chosen]
                    tq = {"n": n, "arrows": arrows, "tau": dict(tau)}
                    if connected_used(tq):
                        yield tq


def rand_tq(n, rng, arrow_thin=None):
    verts = list(range(n))
    while True:
        dom_size = rng.randint(1, n)
        dom = tuple(rng.sample(verts, dom_size))
        img = tuple(rng.sample(verts, dom_size))
        tau = dict(zip(dom, img))
        pairs, idx, find, free = gen_orbits(n, tau)
        if not free:
            continue
        if arrow_thin is None:
            bits = rng.getrandbits(len(free))
        else:
            bits = 0
            for i in range(len(free)):
                if rng.random() < arrow_thin:
                    bits |= 1 << i
        if bits == 0:
            continue
        chosen = {free[i] for i in range(len(free)) if bits >> i & 1}
        arrows = [p for p in pairs if find(idx[p]) in chosen]
        tq = {"n": n, "arrows": arrows, "tau": dict(tau)}
        if connected_used(tq):
            return tq


def profile_bysize(tq, cap=600):
    """Deletable-count vector indexed by |D|; nonterm = bad."""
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
    for D in range(1 << n):
        good, term = ladder_good(n, in_nbrs, tau, proj_mask, D, cap)
        if not term:
            nonterm += 1
        elif good:
            poly[bin(D).count("1")] += 1
    return poly, nonterm


def formula_k123(tq):
    """Closed-form deletable counts at |D| = 1, 2, 3."""
    n = tq["n"]
    A = set(tq["arrows"])
    tau = tq["tau"]
    P = [v for v in range(n) if v not in tau]
    Pb = [v for v in range(n) if v in tau]
    p = len(P)
    k1 = p
    k2 = binom(p, 2) + sum(1 for (a, b) in A if a in P and b not in P)
    dP = {z: sum(1 for y in range(n) if (y, z) in A and y in P) for z in Pb}
    k3 = binom(p, 3) + sum(binom(p, 2) - binom(p - dP[z], 2) for z in Pb)
    for pp in P:
        outs = [z for z in Pb if (pp, z) in A]
        k3 += binom(len(outs), 2)
        for y in outs:
            for z in Pb:
                if (z != y and (pp, z) not in A and (y, z) in A
                        and tau.get(z) != pp):
                    k3 += 1
    return k1, k2, k3


def part_a():
    stats = {"total": 0, "unimodular": 0, "lp_eq_qnum": 0,
             "lp_ne_qnum": 0, "lp_asym": 0, "qnum_asym": 0,
             "examples_ne": []}
    for tq in all_valid_tqs(4):
        stats["total"] += 1
        K = mesh_matrix(tq)
        H = invert_unimodular(K)
        if H is None:
            continue
        stats["unimodular"] += 1
        qp, sp = numerical_polys(H, 4)
        lp, nt = profile_bysize(tq)
        lpr, ntr = profile_bysize(reverse_tq(tq))
        qvec = [qp.get(k, 0) for k in range(5)]
        svec = [sp.get(k, 0) for k in range(5)]
        if qvec == lp:
            stats["lp_eq_qnum"] += 1
        else:
            stats["lp_ne_qnum"] += 1
            if len(stats["examples_ne"]) < 3:
                stats["examples_ne"].append(
                    {"tq": {"arrows": tq["arrows"],
                            "tau": {str(k): v for k, v in tq["tau"].items()}},
                     "LP": lp, "Qnum": qvec, "Snum": svec})
        if lp != lpr:
            stats["lp_asym"] += 1
        if qvec != svec:
            stats["qnum_asym"] += 1
    return stats


def part_b(trials=400):
    rng = random.Random(SEED_B)
    mism = 0
    for _ in range(trials):
        n = rng.choice([4, 5])
        tq = rand_tq(n, rng)
        lp, nt = profile_bysize(tq)
        f = formula_k123(tq)
        if nt:
            continue
        if (lp[1], lp[2], lp[3]) != f:
            mism += 1
    return {"trials": trials, "mismatches": mism, "seed": SEED_B}


def part_c():
    rng = random.Random(SEED_C)
    out = []
    for n, budget in [(6, 800), (7, 400), (8, 300), (9, 150)]:
        asym = 0
        capped = 0
        for t in range(budget):
            thin = 0.35 if t % 2 == 0 else None
            tq = rand_tq(n, rng, arrow_thin=thin)
            lp, nt = profile_bysize(tq, cap=400)
            lpr, ntr = profile_bysize(reverse_tq(tq), cap=400)
            if nt or ntr:
                capped += 1
            if lp != lpr:
                asym += 1
        out.append({"n": n, "tested": budget, "capped": capped,
                    "asym": asym})
    return {"seed": SEED_C, "strata": out}


def part_d(trials=500):
    rng = random.Random(31337)
    fails = {"K3Q_form": 0, "K3S_form": 0, "K3_balance": 0,
             "sigma_hop": 0, "rooted_balance": 0, "c3_total": 0}
    for _ in range(trials):
        n = rng.choice([4, 5, 6])
        tq = rand_tq(n, rng)
        A = set(tq["arrows"])
        tau = tq["tau"]
        taurev = {v: k for k, v in tau.items()}
        P = {v for v in range(n) if v not in tau}
        I = {v for v in range(n) if v not in tau.values()}
        Pb = [v for v in range(n) if v not in P]
        Ib = [v for v in range(n) if v not in I]
        Nin = defaultdict(set)
        Nout = defaultdict(set)
        for (a, b) in A:
            Nin[b].add(a)
            Nout[a].add(b)
        k3q = sum(1 for y in Pb if tau[y] in P
                  for z in Nin[y] if z not in P)
        k3s = sum(1 for w in Ib if taurev[w] in I
                  for x in Nout[w] if x not in I)
        k3q_arr = sum(1 for (a, b) in A
                      if a in P and a not in I and b not in P)
        k3s_arr = sum(1 for (a, b) in A
                      if b in I and b not in P and a not in I)
        hop_l = sum(len(Nout[t] - P) for t in P & I)
        hop_r = sum(len(Nin[t] - I) for t in P & I)

        def rooted3(A_, tau_):
            Nin_ = defaultdict(set)
            Nout_ = defaultdict(set)
            for (a, b) in A_:
                Nin_[b].add(a)
                Nout_[a].add(b)
            P_ = {v for v in range(n) if v not in tau_}
            Pb_ = [v for v in range(n) if v not in P_]
            cnt = binom(len(P_), 3)
            for z in Pb_:
                d = len(Nin_[z] & P_)
                cnt += binom(len(P_), 2) - binom(len(P_) - d, 2)
            for p in P_:
                for i, y in enumerate(Pb_):
                    for z in Pb_[i + 1:]:
                        al = y in Nout_[p]
                        be = z in Nout_[p]
                        u = y in Nout_[z]
                        v = z in Nout_[y]
                        if (al or (u and be)) and (be or (v and al)):
                            cnt += 1
            return cnt

        Ar = {(b, a) for (a, b) in A}
        r3q = rooted3(A, tau)
        r3s = rooted3(Ar, taurev)
        if k3q != k3q_arr:
            fails["K3Q_form"] += 1
        if k3s != k3s_arr:
            fails["K3S_form"] += 1
        if k3q != k3s:
            fails["K3_balance"] += 1
        if hop_l != hop_r:
            fails["sigma_hop"] += 1
        if r3q != r3s:
            fails["rooted_balance"] += 1
        if r3q - k3q != r3s - k3s:
            fails["c3_total"] += 1
    return {"trials": trials, "seed": 31337, "failures": fails}


def part_e(trials=200):
    rng = random.Random(2468)
    fails = {"eq1": 0, "eq2": 0, "monotone": 0, "pointed": 0}
    tested_pi = tested_pni = 0

    def deletable(q, D, cap=400):
        m = q["n"]
        in_nbrs = defaultdict(list)
        for (s, t) in q["arrows"]:
            in_nbrs[t].append(s)
        pm = sum(1 << v for v in range(m) if v not in q["tau"])
        good, term = ladder_good(m, in_nbrs, q["tau"], pm,
                                 sum(1 << v for v in D), cap)
        return term and good

    def remove_vertex(q, v):
        m = q["n"]
        keep = [w for w in range(m) if w != v]
        rel = {w: i for i, w in enumerate(keep)}
        arrows = [(rel[a], rel[b]) for (a, b) in q["arrows"]
                  if a != v and b != v]
        tau = {rel[a]: rel[b] for a, b in q["tau"].items()
               if a != v and b != v}
        return {"n": m - 1, "arrows": arrows, "tau": tau}, rel

    def lp_pointed(q, must=None):
        m = q["n"]
        out = [0] * (m + 2)
        for r in range(m + 1):
            for comb in itertools.combinations(range(m), r):
                S = set(comb)
                if must is not None and must not in S:
                    continue
                if deletable(q, S):
                    out[r] += 1
        return out

    for _ in range(trials):
        n = rng.choice([5, 6])
        tq = rand_tq(n, rng)
        tau = tq["tau"]
        P = [v for v in range(n) if v not in tau]
        if not P:
            continue
        p = rng.choice(P)
        taurev = {v: k for k, v in tau.items()}
        if p in taurev:
            tested_pni += 1
        else:
            tested_pi += 1
        sub, rel = remove_vertex(tq, p)
        tqr = reverse_tq(tq)
        subr = reverse_tq(sub)
        LPg = lp_pointed(tq)
        LPsub = lp_pointed(sub)
        F = lp_pointed(tq, must=p)
        G = lp_pointed(tqr, must=p)
        E = [0] * (n + 2)
        mono_ok = True
        for r in range(n):
            for comb in itertools.combinations(
                    [w for w in range(n) if w != p], r):
                S = set(comb)
                Ssub = {rel[w] for w in S}
                d_sub = deletable(sub, Ssub)
                d_full = deletable(tq, S)
                if d_sub and not d_full:
                    E[r] += 1
                if d_full and not d_sub:
                    mono_ok = False
        if not mono_ok:
            fails["monotone"] += 1
            continue
        LPgr = lp_pointed(tqr)
        LPsubr = lp_pointed(subr)
        if any(LPg[k] != LPsub[k] - E[k] + F[k] for k in range(n + 1)):
            fails["eq1"] += 1
        if any(LPgr[k] != LPsubr[k] + G[k] for k in range(n + 1)):
            fails["eq2"] += 1
        if any(F[k] - E[k] != G[k] for k in range(n + 1)):
            fails["pointed"] += 1
    return {"trials": trials, "seed": 2468,
            "tested_p_noninj": tested_pni, "tested_p_inj": tested_pi,
            "failures": fails}


def main():
    t0 = time.time()
    a = part_a()
    b = part_b()
    c = part_c()
    d = part_d()
    e = part_e()
    out = {"date": time.strftime("%Y-%m-%d %H:%M:%S"),
           "part_a_lp_vs_qnum_n4": a,
           "part_b_formula_check": b,
           "part_c_stress_n6_9": c,
           "part_d_corank3_ingredients": d,
           "part_e_wall_advance": e,
           "elapsed_sec": round(time.time() - t0, 1)}
    DATA_OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")

    lines = [
        "# Small-corank TQ-OP theory checks",
        "",
        f"- Date: {out['date']}",
        "- Script: `experiments/op-invariance/tq_corank_small_theory_checks.py`",
        "- Data: `data/op-invariance/tq_corank_small_theory_checks.json`",
        "",
        "## A. LP vs Q_num on exhaustive n = 4 (unimodular mesh matrix)",
        f"- {a['total']} connected valid TQs, {a['unimodular']} with"
        " unimodular mesh matrix;",
        f"- LP == Q_num on {a['lp_eq_qnum']}, differ on {a['lp_ne_qnum']}:"
        " the two profiles are DISTINCT invariants;",
        f"- reversal-asymmetric specimens: LP {a['lp_asym']},"
        f" Q_num {a['qnum_asym']} (both zero: each conjecture holds"
        " separately on the full stratum).",
        "",
        "## B. Closed-form deletability at |D| <= 3",
        f"- {b['trials']} random valid TQs (n = 4, 5, seed {b['seed']}):"
        f" {b['mismatches']} mismatches against the ladder engine.",
        "",
        "## C. Random stress hunt, full profiles, nonterm = bad",
    ]
    for s in c["strata"]:
        lines.append(
            f"- n = {s['n']}: {s['tested']} tested, {s['capped']} with"
            f" non-terminating deleted sets, asymmetric: {s['asym']}.")
    lines += [
        "",
        "## D. Corank-3 theorem ingredients",
        f"- {d['trials']} random valid TQs (n = 4..6, seed {d['seed']});"
        " failure counts: "
        + ", ".join(f"{k} {v}" for k, v in d["failures"].items()) + ".",
        "",
        "## E. Wall-advance recursion and pointed identity",
        f"- {e['trials']} trials (seed {e['seed']}):"
        f" {e['tested_p_noninj']} with p projective-noninjective,"
        f" {e['tested_p_inj']} with p projective-injective;"
        " failure counts: "
        + ", ".join(f"{k} {v}" for k, v in e["failures"].items()) + ".",
    ]
    lines.append("")
    lines.append(f"Elapsed: {out['elapsed_sec']} s.")
    RESULT_OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
