"""
Mesh-positivity-guided generator for Igusa-Todorov quivers.
Ensures condition B (chi >= 0) and A (vanishing) incrementally by construction.
Filters for condition C (socle vertex) at the end.
"""
from __future__ import annotations

import random
import time
import sys
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))

from ladder_profile_translation_quivers import reverse_tq, ladder_profile
from it_abcd_battery import it_abcd_ok

def check_subquiver(n, arrows, tau, cap):
    """Return True if chi_matrices vanishes within cap and is all >= 0."""
    dprime = [[0] * n for _ in range(n)]
    for (s, t) in arrows:
        dprime[s][t] += 1

    chis = []
    chi0 = [[1 if x == y else 0 for y in range(n)] for x in range(n)]
    chis.append(chi0)
    prev2 = None
    prev1 = chi0
    for i in range(1, cap + 2):
        cur = [[0] * n for _ in range(n)]
        for x in range(n):
            row_prev1 = prev1[x]
            crow = cur[x]
            for z in range(n):
                c = row_prev1[z]
                if c:
                    dz = dprime[z]
                    for y in range(n):
                        if dz[y]:
                            crow[y] += c * dz[y]
            if prev2 is not None:
                for y in range(n):
                    ty = tau.get(y)
                    if ty is not None:
                        crow[y] -= prev2[x][ty]

        # Check B (positivity)
        for row in cur:
            for val in row:
                if val < 0:
                    return False

        chis.append(cur)
        if not any(any(row) for row in cur) and \
           not any(any(row) for row in prev1):
            return True
        prev2, prev1 = prev1, cur

    return False

def generate_guided_tq(rng, cap_n=12, p_new_proj=0.25, p_stop=0.35, max_retries=50):
    for attempt in range(max_retries):
        arrows = []
        tau = {}
        out_nbrs = defaultdict(list)
        active = []
        nv = 0

        n_start = rng.randint(1, 3)
        for _ in range(n_start):
            active.append(nv)
            nv += 1

        success = True
        while nv < cap_n and active:
            cand_moves = []

            for _ in range(3):
                k = rng.randint(0, min(2, len(active)))
                parents = rng.sample(active, k)
                cand_moves.append(("proj", parents))

            # Calculate parents for each vertex
            in_nbrs = defaultdict(list)
            for s, t in arrows:
                in_nbrs[t].append(s)

            for x in active:
                if out_nbrs[x] and all(p not in active for p in in_nbrs[x]):
                    cand_moves.append(("tau", x))

            rng.shuffle(cand_moves)

            move_ok = False
            for move in cand_moves:
                new_arrows = list(arrows)
                new_tau = dict(tau)

                if move[0] == "proj":
                    parents = move[1]
                    for p in parents:
                        new_arrows.append((p, nv))
                else:
                    x = move[1]
                    new_tau[nv] = x
                    for y in out_nbrs[x]:
                        new_arrows.append((y, nv))

                if check_subquiver(nv + 1, new_arrows, new_tau, cap=4*cap_n + 2):
                    arrows = new_arrows
                    tau = new_tau
                    if move[0] == "proj":
                        parents = move[1]
                        for p in parents:
                            out_nbrs[p].append(nv)
                        active.append(nv)
                    else:
                        x = move[1]
                        for y in out_nbrs[x]:
                            out_nbrs[y].append(nv)
                        active.remove(x)

                        if rng.random() >= p_stop:
                            active.append(nv)

                    nv += 1
                    move_ok = True
                    break

            if not move_ok:
                success = False
                break

        if success and nv >= 4:
            tq = {"n": nv, "arrows": arrows, "tau": tau}

            ok, _ = it_abcd_ok(tq)
            if ok:
                return tq

    return None

def main():
    rng = random.Random()
    trials = 1000

    print(f"Starting mesh-positivity-guided sweep ({trials} trials)...", flush=True)
    stats = {"tested": 0, "accepted_ABCD": 0, "sym": 0, "asym": 0}

    start = time.time()
    for i in range(trials):
        tq = generate_guided_tq(rng, cap_n=10)
        stats["tested"] += 1
        if tq is None:
            continue

        stats["accepted_ABCD"] += 1
        lp, nt = ladder_profile(tq)
        lp_rev, nt2 = ladder_profile(reverse_tq(tq))

        if nt or nt2:
            continue

        if lp == lp_rev:
            stats["sym"] += 1
        else:
            stats["asym"] += 1
            print(f"\n[!] ASYMMETRIC COUNTEREXAMPLE FOUND! size {tq['n']}")
            print(f"Arrows: {tq['arrows']}")
            print(f"Tau: {tq['tau']}")

        if (i + 1) % 100 == 0:
            print(f"Progress: {i+1}/{trials} | Accepted IT-ABCD: {stats['accepted_ABCD']} | Sym: {stats['sym']} | Asym: {stats['asym']}", flush=True)

    end = time.time()
    print(f"\nSweep complete in {end - start:.2f}s", flush=True)
    print(f"Final Stats: {stats}", flush=True)

if __name__ == "__main__":
    sys.exit(main())
