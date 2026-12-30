"""Ladder-profile reversal invariance on CYCLIC genuine translation quivers.

Closes the cyclic gap left by the 2026-07-13 acyclic sweeps
(`genuine_tq_orbit_class_hunt.py`): those verified profile reversal
invariance exhaustively for acyclic incidence translation quivers but never
tested cyclic ones at profile level (only a lemma-level q5 count was
refuted there).  This experiment tests the FULL ladder-good profile
LP(Gamma; q) against its reversal on:

  1. exhaustive stratum: all labeled multiplicity-free loop-free incidence
     translation quivers on n = 4 vertices (tau-fixed vertices INCLUDED),
     connected, containing a directed cycle;
  2. random stratum: n = 5, fixed seed, connected with a directed cycle
     (tau-fixed vertices included);
  3. the explicit 6-vertex cyclic TQ of note 2026-07-13-0255 Section 5
     (the one refuting the pure-TQ q5 diagonal equality).

Translation incidence holds by construction (equality-orbit method: pairs
(y,x) ~ (tau x, y) receive one common multiplicity in {0,1}).

Convention for non-terminating ladders (possible on abstract TQs, ruled
out on AR quivers by Iyama's Artinian criterion): a deleted set whose
ladder exceeds the cap without meeting a deleted projective or reaching
zero counts as NOT deletable ("nonterm = bad").  The complementary
"nonterm = good" bookkeeping is also reported; only the faithful
"nonterm = bad" convention is asserted to be reversal-symmetric.

Run from repo root:
    bash tools/uv-run python \
      experiments/op-invariance/cyclic_tq_ladder_profile_reversal.py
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
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))

from ladder_profile_translation_quivers import ladder_good, reverse_tq

DATA_OUT = REPO_ROOT / "data/op-invariance/cyclic_tq_ladder_profile_reversal.json"
RESULT_OUT = REPO_ROOT / "results/op-invariance/cyclic_tq_ladder_profile_reversal.md"

SEED = 20260728
N_RANDOM_TARGET = 4000
CAP_EXH = 5000
CAP_RAND = 2000


def profile_with_nonterm(tq, cap):
    """(poly with nonterm=bad, nonterm counts by kept-size)."""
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
    nonterm = [0] * (n + 1)
    for D in range(1 << n):
        good, term = ladder_good(n, in_nbrs, tau, proj_mask, D, cap)
        k = n - bin(D).count("1")
        if not term:
            nonterm[k] += 1
            continue
        if good:
            poly[k] += 1
    return poly, nonterm


def orbit_structure(n, tau):
    """Equality orbits of ordered vertex pairs under (y,x) ~ (tau x, y)."""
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
                # partner pair is a loop: this whole orbit must be zero
                forbidden.add(find(idx[(y, x)]))
            else:
                union(idx[(y, x)], idx[q])
    forbidden = {find(r) for r in forbidden}
    roots = sorted({find(i) for i in range(len(pairs))})
    free = [r for r in roots if r not in forbidden]
    return pairs, idx, find, free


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


def has_dicycle(tq):
    n = tq["n"]
    out = defaultdict(list)
    for (a, b) in tq["arrows"]:
        out[a].append(b)
    color = [0] * n

    def dfs(v):
        color[v] = 1
        for w in out[v]:
            if color[w] == 1:
                return True
            if color[w] == 0 and dfs(w):
                return True
        color[v] = 2
        return False

    return any(color[v] == 0 and dfs(v) for v in range(n))


def all_partial_injections(n, allow_fixed):
    verts = list(range(n))
    for dom_size in range(0, n + 1):
        for dom in itertools.combinations(verts, dom_size):
            for img in itertools.permutations(verts, dom_size):
                tau = dict(zip(dom, img))
                if not allow_fixed and any(tau[v] == v for v in dom):
                    continue
                yield tau


def check_tq(tq, cap):
    lp, nt = profile_with_nonterm(tq, cap)
    lpr, ntr = profile_with_nonterm(reverse_tq(tq), cap)
    capped = any(nt) or any(ntr)
    asym_bad = lp != lpr
    asym_good = [a + b for a, b in zip(lp, nt)] != [a + b for a, b in zip(lpr, ntr)]
    return lp, lpr, nt, ntr, capped, asym_bad, asym_good


def exhaustive_stratum(n, cap):
    stats = {
        "n": n,
        "cap": cap,
        "generated": 0,
        "connected_cyclic": 0,
        "with_tau_fixed": 0,
        "capped": 0,
        "asym_nonterm_bad": 0,
        "asym_nonterm_good": 0,
        "examples_asym_bad": [],
    }
    for tau in all_partial_injections(n, allow_fixed=True):
        pairs, idx, find, free = orbit_structure(n, tau)
        for bits in range(1, 1 << len(free)):
            chosen = {free[i] for i in range(len(free)) if bits >> i & 1}
            arrows = [p for p in pairs if find(idx[p]) in chosen]
            tq = {"n": n, "arrows": arrows, "tau": dict(tau)}
            stats["generated"] += 1
            if not connected_used(tq) or not has_dicycle(tq):
                continue
            stats["connected_cyclic"] += 1
            if any(tau[v] == v for v in tau):
                stats["with_tau_fixed"] += 1
            lp, lpr, nt, ntr, capped, ab, ag = check_tq(tq, cap)
            if capped:
                stats["capped"] += 1
            if ab:
                stats["asym_nonterm_bad"] += 1
                if len(stats["examples_asym_bad"]) < 10:
                    stats["examples_asym_bad"].append(
                        {"tq": {"n": n, "arrows": arrows,
                                "tau": {str(k): v for k, v in tau.items()}},
                         "LP": lp, "LP_rev": lpr})
            if ag:
                stats["asym_nonterm_good"] += 1
    return stats


def random_stratum(n, target, cap, seed):
    rng = random.Random(seed)
    verts = list(range(n))
    stats = {
        "n": n,
        "cap": cap,
        "seed": seed,
        "target": target,
        "trials": 0,
        "tested": 0,
        "with_tau_fixed": 0,
        "capped": 0,
        "asym_nonterm_bad": 0,
        "asym_nonterm_good": 0,
        "examples_asym_bad": [],
    }
    while stats["tested"] < target and stats["trials"] < 200 * target:
        stats["trials"] += 1
        dom_size = rng.randint(1, n)
        dom = tuple(rng.sample(verts, dom_size))
        img = tuple(rng.sample(verts, dom_size))
        tau = dict(zip(dom, img))
        pairs, idx, find, free = orbit_structure(n, tau)
        if not free:
            continue
        bits = rng.getrandbits(len(free))
        if bits == 0:
            continue
        chosen = {free[i] for i in range(len(free)) if bits >> i & 1}
        arrows = [p for p in pairs if find(idx[p]) in chosen]
        tq = {"n": n, "arrows": arrows, "tau": dict(tau)}
        if not connected_used(tq) or not has_dicycle(tq):
            continue
        stats["tested"] += 1
        if any(tau[v] == v for v in tau):
            stats["with_tau_fixed"] += 1
        lp, lpr, nt, ntr, capped, ab, ag = check_tq(tq, cap)
        if capped:
            stats["capped"] += 1
        if ab:
            stats["asym_nonterm_bad"] += 1
            if len(stats["examples_asym_bad"]) < 10:
                stats["examples_asym_bad"].append(
                    {"tq": {"n": n, "arrows": arrows,
                            "tau": {str(k): v for k, v in tau.items()}},
                     "LP": lp, "LP_rev": lpr})
        if ag:
            stats["asym_nonterm_good"] += 1
    return stats


def main():
    t0 = time.time()
    tq6 = {"n": 6,
           "arrows": [(1, 0), (2, 1), (3, 2), (4, 3), (5, 4),
                      (1, 3), (5, 1), (3, 5)],
           "tau": {0: 2, 1: 3, 2: 4, 3: 5}}
    lp, lpr, nt, ntr, capped, ab, ag = check_tq(tq6, CAP_EXH)
    six = {"LP": lp, "LP_rev": lpr, "capped": capped,
           "symmetric_nonterm_bad": not ab}

    exh4 = exhaustive_stratum(4, CAP_EXH)
    rnd5 = random_stratum(5, N_RANDOM_TARGET, CAP_RAND, SEED)

    out = {
        "date": time.strftime("%Y-%m-%d %H:%M:%S"),
        "six_vertex_cyclic_control": six,
        "exhaustive_n4": exh4,
        "random_n5": rnd5,
        "elapsed_sec": round(time.time() - t0, 1),
    }
    DATA_OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")

    lines = [
        "# Cyclic translation-quiver ladder-profile reversal test",
        "",
        f"- Date: {out['date']}",
        "- Script: `experiments/op-invariance/cyclic_tq_ladder_profile_reversal.py`",
        f"- Data: `data/op-invariance/cyclic_tq_ladder_profile_reversal.json`",
        "",
        "Convention: a deleted set whose factor ladder exceeds the cap without",
        "meeting a deleted projective counts as NOT deletable (nonterm = bad).",
        "",
        f"## Six-vertex cyclic control (note 2026-07-13-0255 Section 5)",
        f"- LP = {six['LP']}, LP_rev = {six['LP_rev']},"
        f" symmetric: {six['symmetric_nonterm_bad']}",
        "",
        "## Exhaustive n = 4 (tau-fixed vertices included)",
        f"- generated {exh4['generated']} labeled mult-free loop-free incidence TQs;",
        f"- {exh4['connected_cyclic']} connected with a directed cycle"
        f" ({exh4['with_tau_fixed']} containing a tau-fixed vertex);",
        f"- capped quivers: {exh4['capped']} (cap {exh4['cap']});",
        f"- asymmetric (nonterm=bad): {exh4['asym_nonterm_bad']};"
        f" asymmetric (nonterm=good): {exh4['asym_nonterm_good']}.",
        "",
        f"## Random n = 5 (seed {rnd5['seed']}, tau-fixed included)",
        f"- {rnd5['tested']} connected cyclic TQs tested"
        f" ({rnd5['trials']} trials, {rnd5['with_tau_fixed']} with tau-fixed);",
        f"- capped: {rnd5['capped']} (cap {rnd5['cap']});",
        f"- asymmetric (nonterm=bad): {rnd5['asym_nonterm_bad']};"
        f" asymmetric (nonterm=good): {rnd5['asym_nonterm_good']}.",
        "",
        f"Elapsed: {out['elapsed_sec']} s.",
    ]
    RESULT_OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
