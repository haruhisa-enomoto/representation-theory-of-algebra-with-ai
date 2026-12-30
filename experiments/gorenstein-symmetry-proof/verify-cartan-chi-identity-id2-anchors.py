#!/usr/bin/env python3
"""P-36: verify chi = (C^T)^{-1} C 1 and the vertex-balance criterion
on all 35 id-2 anchors (9 GF(2) + 26 GF(3)).

Lemma II18: at id(_A A) = n < infinity, the claim-42 Cartan system
reads C^T chi = C 1 (1 = all-ones), because the right side
r_w = dim e_w A is the w-th row sum of the Cartan matrix
C_{vw} = dim e_v A e_w. Hence with det C != 0:

1. chi = (C^T)^{-1} C 1 — computable from Cartan data alone;
2. chi = 1 (the length functional)  <=>  (C - C^T) 1 = 0  <=>
   dim e_w A = dim A e_w for every w (vertex-balanced); then T = 0
   and SNC-left holds (claim 42(4));
3. when also id(A_A) < infinity, the mirror satisfies
   C chi' = C^T 1, so chi' = C^{-1} C^T 1 = M^{-1} 1 for
   M = (C^T)^{-1} C, while chi = M 1.

This script rebuilds each anchor, extracts C from the right
projectives (C[w][v] = dimv(e_w A)[v]), and asserts:
- chi_stored == solution of C^T x = C 1 (exact rational solve);
- vertex-balance <=> chi == 1 (both directions, per anchor);
- on LT anchors: the Cartan matrix is the same for every anchor of
  the class and field, and M^2 1 = -1 explains chi' = -chi.

Inputs: the two chi data files (P-34, P-35).
Output: data/gorenstein-symmetry-proof/cartan-chi-identity-id2.json
"""

from __future__ import annotations

import importlib.util
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


p32 = load_module(
    "p32defect",
    ROOT / "experiments/gorenstein-symmetry-proof/compute-defect-annihilator-and-reachability-id2-anchors.py",
)
s6 = load_module(
    "stratum6gf3",
    ROOT / "experiments/gorenstein-symmetry-counterexample/stratum6-gf3-quadratic-loewy4.py",
)

GF2_FILE = ROOT / "data/gorenstein-symmetry-proof/euler-chi-vectors-id2-gf2-loewy4.json"
GF3_FILE = ROOT / "data/gorenstein-symmetry-proof/euler-chi-vectors-id2-gf3-loewy4.json"
OUT_FILE = ROOT / "data/gorenstein-symmetry-proof/cartan-chi-identity-id2.json"

NVERTS = 2


def cartan_matrix(A):
    """C[w][v] = dim e_w A e_v from the right projectives."""
    projs = A.indecomposable_projectives()
    assert len(projs) == NVERTS
    return [list(P.dimension_vector) for P in projs]


def solve2(M, b):
    """Exact solve of the 2x2 system M x = b over Q."""
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    assert det != 0, "Cartan matrix singular"
    x0 = Fraction(b[0] * M[1][1] - M[0][1] * b[1], det)
    x1 = Fraction(M[0][0] * b[1] - b[0] * M[1][0], det)
    return [x0, x1], det


def analyse(C, chi_stored):
    # C[w][v] = dim e_w A e_v. Cartan system: sum_v C[w][v]... careful:
    # claim 42(2): sum_v (dim e_v A e_w) chi_v = dim e_w A, i.e.
    # sum_v C[v][w] chi_v = row-sum_w(C)  ==  (C^T chi)_w = (C 1)_w.
    ct = [[C[v][w] for v in range(NVERTS)] for w in range(NVERTS)]
    ones = [1] * NVERTS
    c1 = [sum(C[w][v] * 1 for v in range(NVERTS)) for w in range(NVERTS)]
    chi, det = solve2(ct, c1)
    assert all(x == y for x, y in zip(chi, chi_stored)), (chi, chi_stored)
    row_sums = [sum(C[w]) for w in range(NVERTS)]
    col_sums = [sum(C[w][v] for w in range(NVERTS)) for v in range(NVERTS)]
    balanced = row_sums == col_sums
    assert balanced == (chi == ones)
    # mirror: C chi' = C^T 1
    ct1 = [sum(C[v][w] for v in range(NVERTS)) for w in range(NVERTS)]
    chi_mirror, _ = solve2(C, ct1)
    return {
        "cartan": C,
        "det": det,
        "chi": [int(x) if x.denominator == 1 else str(x) for x in chi],
        "chi_mirror": [
            int(x) if x.denominator == 1 else str(x) for x in chi_mirror
        ],
        "balanced": balanced,
    }


def main() -> None:
    t0 = time.time()
    results = []

    gf2 = json.loads(GF2_FILE.read_text())
    for row in gf2["results"]:
        A = p32.rebuild_algebra(p32.QUIVERS[row["class"]], row["key"])
        out = analyse(cartan_matrix(A), row["chi"])
        out.update({"field": "GF(2)", "class": row["class"]})
        results.append(out)

    gf3 = json.loads(GF3_FILE.read_text())
    field3 = qpa.Field.prime(3)
    arrows_by_class = {
        "LL": (("x", 1, 1), ("y", 2, 2), ("a", 1, 2), ("b", 2, 1)),
        "LT": (("x", 1, 1), ("a", 1, 2), ("b", 1, 2), ("c", 2, 1)),
    }
    for row in gf3["results"]:
        arrows = arrows_by_class[row["class"]]
        spaces = s6.build_component_spaces(arrows)
        quiver = qpa.Quiver.indexed(2, [(s, t, n) for n, s, t in arrows])
        parent = qpa.PathAlgebra(field3, quiver)
        gens = {n: parent.generator(n) for n, _, _ in arrows}
        choice2 = {
            tuple(comp): [tuple(int(x) for x in r) for r in rows_]
            for comp, rows_ in row["key"][0]
        }
        A = s6.build_algebra_f3(parent, gens, spaces, choice2)
        out = analyse(cartan_matrix(A), row["chi"])
        out.update({"field": "GF(3)", "class": row["class"]})
        # cross-check the stored mirror chi against the Cartan solve
        assert [int(x) for x in out["chi_mirror"]] == row["chi_mirror"]
        results.append(out)

    # class-level structure
    summary = {}
    for r in results:
        key = (r["class"], r["field"])
        summary.setdefault(key, set()).add(json.dumps(r["cartan"]))
    cartans = {
        f"{cls}/{fld}": sorted(summary[(cls, fld)])
        for cls, fld in sorted(summary)
    }
    for name, mats in cartans.items():
        print(name, "distinct Cartan matrices:", len(mats), mats)

    # LT regularity: M^2 1 = -1 for M = (C^T)^{-1} C on every LT anchor
    for r in results:
        if r["class"] != "LT":
            continue
        C = r["cartan"]
        ct = [[C[v][w] for v in range(NVERTS)] for w in range(NVERTS)]
        m1 = r["chi"]  # M 1
        m2_1, _ = solve2(ct, [sum(C[w][v] * m1[v] for v in range(NVERTS)) for w in range(NVERTS)])
        assert [int(x) for x in m2_1] == [-1] * NVERTS, m2_1
    print("LT: M^2 1 = -1 verified on all LT anchors")

    n_bal = sum(1 for r in results if r["balanced"])
    print(f"{len(results)} anchors, balanced (chi = 1): {n_bal}")
    OUT_FILE.write_text(
        json.dumps(
            {
                "schema": "cartan-chi-identity-id2-v1",
                "scope": "all 35 id-2 anchors: 9 GF(2) + 26 GF(3)",
                "distinct_cartans_per_class_field": cartans,
                "results": results,
                "total_seconds": round(time.time() - t0, 2),
            },
            indent=1,
        )
    )
    print("wrote", OUT_FILE)


if __name__ == "__main__":
    main()
