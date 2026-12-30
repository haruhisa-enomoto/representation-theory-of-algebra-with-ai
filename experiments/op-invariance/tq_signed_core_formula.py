"""The exact signed core formula for ladder profiles, bulk rotation, and
the wall-core identity.

Definitions.  For a valid translation quiver and C a vertex subset:
Dead(C) = members whose factor ladder inside C never reaches P cap C
(nonterm = dead).  For U subset of Dead(C), cl_C(U) = closure of U under
in-neighbors within C.  The signed core weight is

    mu_Q(C) = sum over U subset Dead(C) with cl_C(U) = C of (-1)^|U|,

mu_S the same on the reversed quiver.  Class of C: (a, b) =
(|C|, |C cup N^-(C)|) on the Q side, with N^+ on the S side.

Parts:

A. Exact formula:  LP_k = C(n,k) + sum_C mu_Q(C) * C(n-b, k-a),
   verified against brute-force profiles on both sides.

B. Bulk rotation: for C avoiding P, mu_Q(C) is (-1)^(#components) if
   Gamma[C] is shaped (every SCC a sink, equivalently no inter-SCC
   arrows) else 0, and C -> tau C is a mu- and class-preserving
   bijection onto the S-side bulk cores (C avoiding I).

C. Wall cores (C meeting P on the Q side, C meeting I on the S side):
   raw counts and per-size signed sums do NOT always match (Pascal
   trades; no-go for size-preserving bijections), but the WALL-CORE
   IDENTITY  sum mu_Q(C) C(n-b,k-a) = sum mu_S(C) C(n-b,k-a)  holds.
   Given parts A and B this identity is equivalent to TQ-OP.

Run from repo root:
    uv run python experiments/op-invariance/tq_signed_core_formula.py
"""
from __future__ import annotations

import itertools
import json
import random
import sys
import time
from collections import Counter, defaultdict
from math import comb as binom
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))

from ladder_profile_translation_quivers import ladder_good, reverse_tq
from tq_orbit_surgery_transpose_mesh import rand_tq


def dead_set(tq, C, cap=200):
    n = tq["n"]
    in_nbrs = defaultdict(list)
    for (s, t) in tq["arrows"]:
        in_nbrs[t].append(s)
    P = set(v for v in range(n) if v not in tq["tau"])
    Cl = sorted(C)
    idx = {v: i for i, v in enumerate(Cl)}
    d = len(Cl)
    theta_rows = []
    tau_row = []
    for v in Cl:
        row = [idx[u] for u in in_nbrs[v] if u in C]
        theta_rows.append(row)
        tv = tq["tau"].get(v)
        tau_row.append(idx[tv] if (tv is not None and tv in C and row) else None)
    dp = [idx[v] for v in Cl if v in P]

    def th(vec):
        out = [0] * d
        for i, c in enumerate(vec):
            if c:
                for j in theta_rows[i]:
                    out[j] += c
        return out

    def ta(vec):
        out = [0] * d
        for i, c in enumerate(vec):
            if c and tau_row[i] is not None:
                out[tau_row[i]] += c
        return out

    dead = set()
    for v in Cl:
        i0 = idx[v]
        if i0 in dp:
            continue
        prev2 = [0] * d
        prev2[i0] = 1
        prev1 = th(prev2)
        reached = any(prev1[p] for p in dp)
        steps = 0
        while not reached and any(prev1):
            steps += 1
            if steps > cap:
                break
            cur = [max(0, a - b) for a, b in zip(th(prev1), ta(prev2))]
            prev2, prev1 = prev1, cur
            reached = any(cur[p] for p in dp)
        if not reached:
            dead.add(v)
    return dead


def in_closure(tq, C, U):
    in_nbrs = defaultdict(list)
    for (s, t) in tq["arrows"]:
        in_nbrs[t].append(s)
    cl = set(U)
    stack = list(U)
    while stack:
        v = stack.pop()
        for u in in_nbrs[v]:
            if u in C and u not in cl:
                cl.add(u)
                stack.append(u)
    return cl


def mu_of(tq, C):
    dl = sorted(dead_set(tq, C))
    mu = 0
    for mask in range(1, 1 << len(dl)):
        U = {dl[i] for i in range(len(dl)) if mask >> i & 1}
        if in_closure(tq, C, U) == C:
            mu += (-1) ** len(U)
    return mu


def cls_of(tq, C):
    nb = defaultdict(set)
    for (s, t) in tq["arrows"]:
        nb[t].add(s)
    bd = set(C)
    for c in C:
        bd |= nb[c]
    return (len(C), len(bd))


def shaped_value(tq, C):
    """(-1)^components if Gamma[C] has no arrows between SCCs, else 0."""
    Cl = sorted(C)
    idx = {v: i for i, v in enumerate(Cl)}
    d = len(Cl)
    adj = [[] for _ in range(d)]
    for (s, t) in tq["arrows"]:
        if s in C and t in C:
            adj[idx[s]].append(idx[t])
    # Tarjan-free SCC via double DFS (small d)
    order = []
    seen = [False] * d

    def dfs1(u):
        seen[u] = True
        for w in adj[u]:
            if not seen[w]:
                dfs1(w)
        order.append(u)

    for u in range(d):
        if not seen[u]:
            dfs1(u)
    radj = [[] for _ in range(d)]
    for u in range(d):
        for w in adj[u]:
            radj[w].append(u)
    comp = [-1] * d
    c = 0
    for u in reversed(order):
        if comp[u] == -1:
            stack = [u]
            comp[u] = c
            while stack:
                v = stack.pop()
                for w in radj[v]:
                    if comp[w] == -1:
                        comp[w] = c
                        stack.append(w)
            c += 1
    for u in range(d):
        for w in adj[u]:
            if comp[u] != comp[w]:
                return 0
    return (-1) ** c


def brute_profile(tq, cap=400):
    n = tq["n"]
    in_nbrs = defaultdict(list)
    for (s, t) in tq["arrows"]:
        in_nbrs[t].append(s)
    pm = sum(1 << v for v in range(n) if v not in tq["tau"])
    LP = [0] * (n + 1)
    for r in range(n + 1):
        for comb in itertools.combinations(range(n), r):
            good, term = ladder_good(n, in_nbrs, tq["tau"], pm,
                                     sum(1 << v for v in comb), cap)
            if term and good:
                LP[r] += 1
    return LP


def part_a():
    rng = random.Random(777333)
    formula_fail = balance_class_fail = tested = 0
    for _ in range(80):
        n = rng.choice([4, 5, 6])
        tq = rand_tq(n, rng)
        tqr = reverse_tq(tq)
        tested += 1
        for t in (tq, tqr):
            LP = brute_profile(t)
            terms = []
            for mask in range(1, 1 << n):
                C = {v for v in range(n) if mask >> v & 1}
                m = mu_of(t, C)
                if m:
                    terms.append((m,) + cls_of(t, C))
            for k in range(n + 1):
                pred = binom(n, k) + sum(m * binom(n - b, k - a)
                                         for (m, a, b) in terms
                                         if k >= a)
                if pred != LP[k]:
                    formula_fail += 1
                    break
        # classwise signed balance is NOT expected to hold; count failures
        FQ = Counter()
        FS = Counter()
        for mask in range(1, 1 << n):
            C = {v for v in range(n) if mask >> v & 1}
            mq = mu_of(tq, C)
            ms = mu_of(tqr, C)
            if mq:
                FQ[cls_of(tq, C)] += mq
            if ms:
                FS[cls_of(tqr, C)] += ms
        if FQ != FS:
            balance_class_fail += 1
    return {"tqs": tested, "formula_failures": formula_fail,
            "classwise_balance_failures": balance_class_fail}


def part_b():
    rng = random.Random(246813579)
    rot_fail = shaped_fail = tested = 0
    matched = 0
    for _ in range(60):
        n = rng.choice([4, 5, 6])
        tq = rand_tq(n, rng)
        tqr = reverse_tq(tq)
        tau = tq["tau"]
        P = set(v for v in range(n) if v not in tau)
        tested += 1
        for mask in range(1, 1 << n):
            C = {v for v in range(n) if mask >> v & 1}
            if C & P:
                continue
            muq = mu_of(tq, C)
            if muq != shaped_value(tq, C):
                shaped_fail += 1
            tC = {tau[v] for v in C}
            mus = mu_of(tqr, tC)
            if muq != mus or (muq and cls_of(tq, C) != cls_of(tqr, tC)):
                rot_fail += 1
            elif muq:
                matched += 1
    return {"tqs": tested, "rotation_failures": rot_fail,
            "shaped_formula_failures": shaped_fail,
            "matched_nonzero_bulk_cores": matched}


def part_c():
    rng = random.Random(998877)
    tested = count_mismatch = per_size_mismatch = poly_fail = 0
    for _ in range(120):
        n = rng.choice([4, 5, 6])
        tq = rand_tq(n, rng)
        tqr = reverse_tq(tq)
        tau = tq["tau"]
        P = set(v for v in range(n) if v not in tau)
        Iv = set(range(n)) - set(tau.values())
        tested += 1
        wq = []
        ws = []
        for mask in range(1, 1 << n):
            C = {v for v in range(n) if mask >> v & 1}
            if C & P:
                m = mu_of(tq, C)
                if m:
                    wq.append((m,) + cls_of(tq, C))
            if C & Iv:
                m = mu_of(tqr, C)
                if m:
                    ws.append((m,) + cls_of(tqr, C))
        if len(wq) != len(ws):
            count_mismatch += 1
        fq = Counter()
        fs = Counter()
        for (m, a, b) in wq:
            fq[a] += m
        for (m, a, b) in ws:
            fs[a] += m
        if fq != fs:
            per_size_mismatch += 1
        for k in range(n + 1):
            lhs = sum(m * binom(n - b, k - a) for (m, a, b) in wq if k >= a)
            rhs = sum(m * binom(n - b, k - a) for (m, a, b) in ws if k >= a)
            if lhs != rhs:
                poly_fail += 1
                break
    return {"tqs": tested, "raw_count_mismatches": count_mismatch,
            "per_size_signed_mismatches": per_size_mismatch,
            "wall_identity_failures": poly_fail}


def main():
    t0 = time.time()
    results = {}
    for name, fn in [("A_exact_formula", part_a),
                     ("B_bulk_rotation", part_b),
                     ("C_wall_cores", part_c)]:
        t = time.time()
        results[name] = fn()
        results[name]["seconds"] = round(time.time() - t, 1)
        print(name, results[name])
    results["total_seconds"] = round(time.time() - t0, 1)

    data_path = REPO_ROOT / "data" / "op-invariance" / \
        "tq_signed_core_formula.json"
    data_path.write_text(json.dumps(results, indent=2))

    a, b, c = (results["A_exact_formula"], results["B_bulk_rotation"],
               results["C_wall_cores"])
    md = [
        "# Signed core formula, bulk rotation, wall-core identity",
        "",
        "Generated by `experiments/op-invariance/tq_signed_core_formula.py`.",
        "",
        f"- Part A: {a['tqs']} random TQs (seed 777333, n=4..6), both "
        f"directions: exact formula failures {a['formula_failures']}; "
        f"classwise signed balance fails on "
        f"{a['classwise_balance_failures']} TQs (expected: Pascal trades).",
        f"- Part B: {b['tqs']} TQs (seed 246813579): bulk-rotation failures "
        f"{b['rotation_failures']}, shaped-formula failures "
        f"{b['shaped_formula_failures']}, matched nonzero bulk cores "
        f"{b['matched_nonzero_bulk_cores']}.",
        f"- Part C: {c['tqs']} TQs (seed 998877), wall cores only: raw count "
        f"mismatches {c['raw_count_mismatches']}, per-size signed mismatches "
        f"{c['per_size_signed_mismatches']}, wall-core identity failures "
        f"{c['wall_identity_failures']}.",
        "",
    ]
    res_path = REPO_ROOT / "results" / "op-invariance" / \
        "tq_signed_core_formula.md"
    res_path.write_text("\n".join(md))
    print("wrote", data_path)
    print("wrote", res_path)


if __name__ == "__main__":
    main()
