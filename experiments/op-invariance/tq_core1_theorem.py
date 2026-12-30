"""1-core theorem: TQ-OP for translation quivers with one non-projective.

THEOREM.  Let Gamma be a valid loop-free multiplicity-free translation
quiver with exactly one non-projective vertex z (tau z = w, possibly
w = z for a 1-cycle), and S = N^-(z) = N^+(w).  Then:
  (i)  z, w not in S (either membership forces a loop via translation
       incidence, and is exactly a psi-orbit hitting the diagonal);
  (ii) for D containing z, the first wave layer from z is S cap D, all
       of whose members are deleted projectives, so
       D deletable  <=>  z not in D  or  S cap D nonempty;
  (iii) LP_k = C(n-1,k) + C(n-1,k-1) - C(n-1-|S|,k-1) on BOTH
       orientations (Gamma^rev has the same S with z,w swapped), so
       graded TQ-OP holds — for every n and every pick.

This kills the two 36-orbit n=7 monster structures (1,1,1,1,1,2|-) and
(1,1,1,1,1,1|1) for all picks at once, and the whole 1-core class at
every n.

Verification below: predicate (ii) against the scalar ladder oracle and
formula (iii) against full profiles on both orientations, for the two
1-core shapes (chain-2 top, 1-cycle): exhaustive picks at n=4,5;
4000 sampled picks per structure at n=6,7.

Run from repo root (~10 min):
    uv run python experiments/op-invariance/tq_core1_theorem.py
Outputs: data/op-invariance/tq_core1_theorem.json
         results/op-invariance/tq_core1_theorem.md
"""
from __future__ import annotations

import json
import random
import sys
import time
from collections import defaultdict
from math import comb as _comb
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))

from tq_census_skipped_closure import build_tau, psi_orbits, profile
from ladder_profile_translation_quivers import ladder_good


def comb(a, b):
    return _comb(a, b) if 0 <= b <= a else 0


def main():
    t0 = time.time()
    rows = []
    bad = 0
    total_q = 0
    for n in range(4, 8):
        for shape in ("chain2", "cyc1"):
            if shape == "chain2":
                chains, cycles = tuple([1] * (n - 2) + [2]), ()
            else:
                chains, cycles = tuple([1] * (n - 1)), (1,)
            tau, nn, _ = build_tau(chains, cycles)
            assert nn == n
            z = next(v for v in range(n) if v in tau)
            w = tau[z]
            orbits = psi_orbits(n, tau)
            k = len(orbits)
            if k <= 16:
                picks = range(1 << k)
                scope = f"exhaustive 2^{k}"
            else:
                rng = random.Random(20260728 + n)
                picks = sorted({rng.randrange(1 << k) for _ in range(4000)})
                scope = f"{len(picks)} sampled of 2^{k}"
            nq = 0
            for pick in picks:
                arrows = [a for i in range(k) if pick >> i & 1
                          for a in orbits[i]]
                nq += 1
                in_nbrs = defaultdict(list)
                for (s, t) in arrows:
                    in_nbrs[t].append(s)
                S = set(in_nbrs[z])
                assert z not in S and (w == z or w not in S)
                pm = sum(1 << v for v in range(n) if v not in tau)
                for Dm in range(1 << n):
                    pred = (not (Dm >> z & 1)) or any(Dm >> u & 1 for u in S)
                    good, term = ladder_good(n, in_nbrs, tau, pm, Dm,
                                             6 * n + 12)
                    if pred != (good and term):
                        bad += 1
                lp = profile(n, arrows, tau)
                rev_tau = {b: a for a, b in tau.items()}
                lpr = profile(n, [(b, a) for (a, b) in arrows], rev_tau)
                s = len(S)
                want = [comb(n - 1, kk) + comb(n - 1, kk - 1)
                        - comb(n - 1 - s, kk - 1) for kk in range(n + 1)]
                if lp != want or lpr != want:
                    bad += 1
            total_q += nq
            rows.append(dict(n=n, shape=shape, orbits=k, scope=scope,
                             quivers=nq))
            print(f"n={n} {shape}: {scope}, {nq} quivers, bad so far {bad}",
                  flush=True)
    verdict = "CLEAN" if bad == 0 else f"{bad} BAD"
    report = dict(rows=rows, total_quivers=total_q, bad=bad, verdict=verdict,
                  seconds=round(time.time() - t0))
    (REPO_ROOT / "data/op-invariance/tq_core1_theorem.json"
     ).write_text(json.dumps(report, indent=1))
    lines = ["# 1-core theorem verification", "",
             "TQ-OP for valid TQs with exactly one non-projective vertex:",
             "deletability = [z not in D or S cap D nonempty], profile",
             "C(n-1,k) + C(n-1,k-1) - C(n-1-|S|,k-1) on both orientations.",
             ""]
    for r in rows:
        lines.append(f"- n={r['n']} {r['shape']}: {r['scope']}, "
                     f"{r['quivers']} quivers")
    lines += ["", f"Total {total_q} quivers, {bad} discrepancies.",
              "", f"Verdict: {verdict}"]
    (REPO_ROOT / "results/op-invariance/tq_core1_theorem.md"
     ).write_text("\n".join(lines) + "\n")
    print(f"verdict: {verdict}  [{time.time()-t0:.0f}s]")


if __name__ == "__main__":
    main()
