"""Strongly-Sperner test on ALL abstract convex geometries with small ground
set — closing the ledger row-3 gap ("S was never tested abstractly").

A convex geometry on E = {0..m-1} is a family F of "closed" sets with
E ∈ F, ∅ ∈ F, closed under pairwise intersection, such that every
C ∈ F, C ≠ E admits x ∉ C with C ∪ {x} ∈ F (upward accessibility;
equivalently the complements form an antimatroid). Graded by cardinality.

For each geometry: Whitney numbers by |C|; unimodality; BH
(a_k ≥ a_{m-k}); strongly Sperner via Greene–Kleitman d_k = sum of the k
largest Whitney numbers for every k (d_k exact via subcat.sperner.dk_flow).

Cross-checks against the recorded 4-point census (bh-campaign ledger row
6): 485 geometries, 64 BH failures, 6 unimodality failures.

Run from repo root:

    uv run python experiments/bh-campaign/abstract_convex_sperner.py [max_m]

(default max_m = 4; exhaustive over all families, feasible through m = 4).
Writes data/bh-campaign/abstract_convex_sperner_v1.json; summary in
results/bh-campaign/abstract_convex_sperner_v1.md.
"""
from __future__ import annotations

import json
import sys
from itertools import combinations
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "lib" / "python"))

from subcat.sperner import dk_flow  # noqa: E402


def convex_geometries(m: int):
    """All convex geometries on {0..m-1} (exhaustive; feasible for m <= 4)."""
    full = (1 << m) - 1
    middles = [s for s in range(1, full)]  # candidate closed sets besides 0, E
    geoms = []
    for r in range(len(middles) + 1):
        for combo in combinations(middles, r):
            fam = {0, full, *combo}
            ok = all((a & b) in fam for a in fam for b in fam)
            if ok:
                for c in fam:
                    if c != full and not any(
                            (c | (1 << x)) in fam
                            for x in range(m) if not c & (1 << x)):
                        ok = False
                        break
            if ok:
                geoms.append(sorted(fam))
    return geoms


def analyze(fam, m):
    n = len(fam)
    size = [bin(c).count("1") for c in fam]
    whitney = [0] * (m + 1)
    for s in size:
        whitney[s] += 1
    relations = [(i, j) for i in range(n) for j in range(n)
                 if i != j and fam[i] & fam[j] == fam[i]]
    top = max(whitney)
    peak = whitney.index(top)
    unimodal = (all(whitney[i] <= whitney[i + 1] for i in range(peak))
                and all(whitney[i] >= whitney[i + 1]
                        for i in range(peak, m)))
    bh = all(whitney[k] >= whitney[m - k] for k in range(m // 2 + 1))
    desc = sorted(whitney, reverse=True)
    sperner_fail_k = None
    for k in range(1, m + 1):
        dk = dk_flow(n, relations, k)
        if dk != sum(desc[:k]):
            sperner_fail_k = (k, dk, sum(desc[:k]))
            break
    return whitney, unimodal, bh, sperner_fail_k


def main():
    max_m = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    out = {"name": "abstract_convex_sperner_v1",
           "script": "experiments/bh-campaign/abstract_convex_sperner.py",
           "conventions": "convex geometry = intersection-closed family "
                          "with 0 and E, upward-accessible; graded by "
                          "cardinality; strongly Sperner iff d_k = sum of "
                          "k largest Whitney numbers for all k "
                          "(Greene-Kleitman d_k via subcat.sperner.dk_flow)",
           "per_m": {}}
    for m in range(2, max_m + 1):
        geoms = convex_geometries(m)
        stats = {"count": len(geoms), "bh_fail": 0, "uni_fail": 0,
                 "sperner_fail": 0, "sperner_witnesses": []}
        for fam in geoms:
            whitney, unimodal, bh, sfail = analyze(fam, m)
            stats["bh_fail"] += not bh
            stats["uni_fail"] += not unimodal
            if sfail:
                stats["sperner_fail"] += 1
                if len(stats["sperner_witnesses"]) < 12:
                    stats["sperner_witnesses"].append(
                        {"family_bitmasks": fam, "whitney": whitney,
                         "k": sfail[0], "d_k": sfail[1],
                         "top_k_sum": sfail[2]})
        out["per_m"][m] = stats
        print(f"m={m}: {stats['count']} geometries | BH fail "
              f"{stats['bh_fail']} | U fail {stats['uni_fail']} | "
              f"STRONGLY-SPERNER fail {stats['sperner_fail']}")
    path = REPO / "data/bh-campaign/abstract_convex_sperner_v1.json"
    path.write_text(json.dumps(out, indent=1))
    print("wrote", path)


if __name__ == "__main__":
    main()
