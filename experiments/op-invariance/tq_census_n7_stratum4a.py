"""n = 7 TQ census, stratum 4a: tau-structures with 20..21 psi-orbits.

Extends the claim-31 census (exhaustive for n <= 6) to the first n = 7
stratum.  Pilot counts (2026-07-28): 110 tau-structures at n = 7; 55 have
<= 13 psi-orbits (~50k canonical picks — this stratum); 49 mid-size
structures (14..23 orbits, ~5M canonical picks) are stratum 2; the 6
monsters (>= 24 orbits, ~1.75e9 picks) are out of brute reach, but the
42-orbit tau-empty structure (seven 1-chains, no cycles) is trivial by
the tau-empty lemma (every vertex projective and injective, so every D
is deletable both ways and LP_k = C(7,k) on both sides).

Reuses the machinery of tq_census_skipped_closure.py: connected
canonical picks under block symmetry, full 2^7-subset ladder profiles on
both orientations.  Disconnected picks are component convolutions of
n <= 6 cases, all verified by claim 31.

Run from repo root (a few minutes):
    uv run python experiments/op-invariance/tq_census_n7_stratum4a.py
Outputs: data/op-invariance/tq_census_n7_stratum4a.json
         results/op-invariance/tq_census_n7_stratum4a.md
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))

from tq_census_skipped_closure import (build_tau, psi_orbits,
                                       close_structure)

ORBIT_MIN = 20
ORBIT_CAP = 21
N = 7


def tau_structures(n):
    def parts(rem, minlen):
        if rem == 0:
            yield []
        for l in range(minlen, rem + 1):
            for rest in parts(rem - l, l):
                yield [l] + rest
    for csum in range(n + 1):
        for chains in parts(csum, 1):
            for cycles in parts(n - csum, 1):
                yield tuple(chains), tuple(cycles)


def main():
    t0 = time.time()
    todo = []
    skipped_big = []
    for chains, cycles in tau_structures(N):
        tau, nn, _ = build_tau(chains, cycles)
        k = len(psi_orbits(N, tau))
        if ORBIT_MIN <= k <= ORBIT_CAP:
            todo.append((chains, cycles, k))
        elif k > ORBIT_CAP:
            skipped_big.append((chains, cycles, k))
    print(f"{len(todo)} structures with {ORBIT_MIN}..{ORBIT_CAP} orbits; "
          f"{len(skipped_big)} deferred to later strata", flush=True)

    rows = []
    tot_checked = tot_mism = 0
    for chains, cycles, k in sorted(todo, key=lambda r: r[2]):
        r = close_structure(N, chains, cycles)
        rows.append(r)
        tot_checked += r["connected_checked"]
        tot_mism += r["mismatches"]
        print(f"n=7 chains={chains} cycles={cycles}: {r['orbits']} orbits, "
              f"|G|={r['group']}, connected checked {r['connected_checked']}, "
              f"mismatches {r['mismatches']}  [{r['seconds']}s]", flush=True)

    verdict = "ALL CLEAN" if tot_mism == 0 else f"{tot_mism} MISMATCHES"
    report = dict(orbit_cap=ORBIT_CAP, structures=rows,
                  deferred=[dict(chains=list(c), cycles=list(y), orbits=k)
                            for (c, y, k) in skipped_big],
                  total_connected_checked=tot_checked,
                  total_mismatches=tot_mism, verdict=verdict,
                  seconds=round(time.time() - t0))
    (REPO_ROOT / "data/op-invariance/tq_census_n7_stratum4a.json"
     ).write_text(json.dumps(report, indent=1))
    lines = [f"# n=7 census, stratum 4a ({ORBIT_MIN}..{ORBIT_CAP} psi-orbits)", "",
             f"{len(rows)} structures, {tot_checked} connected canonical "
             f"quivers, {tot_mism} mismatches.", ""]
    for r in rows:
        lines.append(f"- chains={r['chains']} cycles={r['cycles']}: "
                     f"{r['orbits']} orbits, {r['connected_checked']} checked, "
                     f"{r['mismatches']} mismatches")
    lines += ["", f"Deferred (> {ORBIT_CAP} orbits): {len(skipped_big)} "
              "structures (strata 2+; tau-empty 42-orbit structure trivial "
              "by lemma).", "", f"Verdict: {verdict}"]
    (REPO_ROOT / "results/op-invariance/tq_census_n7_stratum4a.md"
     ).write_text("\n".join(lines) + "\n")
    print(f"verdict: {verdict}  [{time.time()-t0:.0f}s]")


if __name__ == "__main__":
    main()
