#!/usr/bin/env python3
"""P-34: Euler chi-vectors chi(S_v) = sum_i (-1)^i dim Ext^i(S_v, _A A)
on the 9 certified Gorenstein id-2 GF(2) Loewy-4 anchors.

At id(_A A) = n < infinity, chi(X) = sum_{i=0}^{n} (-1)^i dim Ext^i(X, A)
is additive on short exact sequences (the Ext long exact sequence has
finitely many terms), so it factors through K_0(mod A). Any RHom-dead
module X (Ext^{0..n}(X, A) = 0, the class T of claim 29, horn (B*))
must satisfy sum_v m_v(X) chi(S_v) = 0 with m_v the composition
multiplicities of X. Hence:

- if chi(S_v) > 0 for every v, then T = 0: SNC-left holds for A and
  horn (B*) is empty — without assuming Gorensteinness;
- otherwise the equation pins the composition vector of any T-module.

chi(S) also satisfies the left-Cartan system
  sum_v (dim e_v A e_w) chi(S_v) = dim e_w A   for every w,
because [Ae_w : S_v] = dim e_v A e_w and chi(Ae_w) = dim Hom(Ae_w, A)
= dim e_w A. So chi is Cartan-determined whenever det C != 0, and the
solvability of that integer system is a necessary condition for
id(_A A) < infinity.

Three independent computation routes per anchor, all asserted equal:
1. A-side: per-vertex Betti numbers a_i(v) of the minimal projective
   resolution of DA_A (pd = 2, P_3 = 0 asserted); chi_v = a_0 - a_1 + a_2.
   (Claim 28 duality: Ext^i_left(S_v, A) is dual to Tor_i(DA, S_v).)
2. B-side (B = A^op): chi_v = sum (-1)^i dim Ext^i_B(S_v, B_B) for
   i = 0, 1, 2, via syzygies of the simple right B-modules.
3. Cartan check: sum_v dimv(P_B(w))[v] * chi_v = dim P_A(w) for each w,
   plus the total sum_v dimv(B_B)[v] * chi_v = dim A.

Input: data/gorenstein-symmetry-proof/defect-annihilator-reachability-id2-gf2-loewy4.json
Output: data/gorenstein-symmetry-proof/euler-chi-vectors-id2-gf2-loewy4.json
"""

from __future__ import annotations

import importlib.util
import json
import sys
import time
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location(
    "p32defect",
    ROOT / "experiments/gorenstein-symmetry-proof/compute-defect-annihilator-and-reachability-id2-anchors.py",
)
p32 = importlib.util.module_from_spec(_spec)
sys.modules["p32defect"] = p32
_spec.loader.exec_module(p32)

IN_FILE = ROOT / "data/gorenstein-symmetry-proof/defect-annihilator-reachability-id2-gf2-loewy4.json"
OUT_FILE = ROOT / "data/gorenstein-symmetry-proof/euler-chi-vectors-id2-gf2-loewy4.json"

NVERTS = 2


def hom_dim(M, N):
    hb = M.hom_basis_to(N)
    return len(hb) if hb else 0


def simple_module(algebra, arrows, v, suffix=""):
    dv = [1 if i == v else 0 for i in range(NVERTS)]
    mats = []
    for name, s, t in arrows:
        if suffix:
            s, t = t, s
        if dv[s - 1] and dv[t - 1]:
            mats.append((name + suffix, [[0] * dv[t - 1] for _ in range(dv[s - 1])]))
    return algebra.module_from_integer_matrices(dv, mats)


def ext012_to_regular(M, reg, proj_hom_dims):
    """dim Ext^i(M, reg) for i = 0, 1, 2 via syzygies; reg has id <= 2."""

    def cover_hom(N):
        tv = N.top()
        tv = tv() if callable(tv) else tv
        return sum(t * r for t, r in zip(tv.dimension_vector, proj_hom_dims))

    o1 = M.first_syzygy()
    o2 = o1.first_syzygy()
    e0 = hom_dim(M, reg)
    e1 = hom_dim(o1, reg) - cover_hom(M) + e0
    e2 = hom_dim(o2, reg) - cover_hom(o1) + hom_dim(o1, reg)
    assert e1 >= 0 and e2 >= 0
    return e0, e1, e2


def analyse(row):
    arrows = p32.QUIVERS[row["class"]]
    A = p32.rebuild_algebra(arrows, row["key"])

    simples_a = [simple_module(A, arrows, v) for v in range(NVERTS)]
    projs_a = A.indecomposable_projectives()
    for w, P in enumerate(projs_a):
        assert [hom_dim(P, S) for S in simples_a] == [
            1 if v == w else 0 for v in range(NVERTS)
        ], "projective/vertex alignment"

    # route 1: Betti numbers of the resolution of DA_A
    injs = A.indecomposable_injectives()
    DA = qpa.MatrixModule.direct_sum(injs)
    res = DA.projective_resolution()
    assert res.object(3).dimension == 0  # pd DA_A = 2 = id(_A A)
    betti = [
        [hom_dim(res.object(i), S) for S in simples_a] for i in range(3)
    ]
    chi_a = [betti[0][v] - betti[1][v] + betti[2][v] for v in range(NVERTS)]

    # route 2: Ext^*_B(S_v, B_B) over B = A^op
    B = A.opposite
    B = B() if callable(B) else B
    projs_b = B.indecomposable_projectives()
    B_reg = qpa.MatrixModule.direct_sum(projs_b)
    proj_hom_dims = [hom_dim(P, B_reg) for P in projs_b]
    exts_b = []
    for v in range(NVERTS):
        S = simple_module(B, arrows, v, suffix="_op")
        exts_b.append(ext012_to_regular(S, B_reg, proj_hom_dims))
    chi_b = [e0 - e1 + e2 for e0, e1, e2 in exts_b]
    assert chi_a == chi_b, (chi_a, chi_b)

    # route 3: Cartan system. [Ae_w : S_v] = dimv(P_B(w))[v];
    # chi(Ae_w) = dim e_w A = dim P_A(w).
    for w in range(NVERTS):
        lhs = sum(
            projs_b[w].dimension_vector[v] * chi_a[v] for v in range(NVERTS)
        )
        assert lhs == projs_a[w].dimension, (w, lhs, projs_a[w].dimension)
    total = sum(B_reg.dimension_vector[v] * chi_a[v] for v in range(NVERTS))
    assert total == row["dim_A"]

    positive = all(c > 0 for c in chi_a)
    return {
        "class": row["class"],
        "key": row["key"],
        "dim_A": row["dim_A"],
        "domdim0": row["domdim0"],
        "R_equals_DA": row["R_equals_DA"],
        "betti_DA": betti,
        "exts_B_side": exts_b,
        "chi": chi_a,
        "chi_positive": positive,
        "T_numerically_dead": positive,
    }


def main() -> None:
    data = json.loads(IN_FILE.read_text())
    results = []
    t0 = time.time()
    for row in data["results"]:
        out = analyse(row)
        results.append(out)
        print(
            f"{out['class']} chi={out['chi']} betti={out['betti_DA']} "
            f"positive={out['chi_positive']} domdim0={out['domdim0']}",
            flush=True,
        )
    payload = {
        "schema": "euler-chi-vectors-id2-v1",
        "engine": {
            "name": "qpa rust port (python binding)",
            "port_git_commit": getattr(qpa, "PORT_GIT_COMMIT", "unknown"),
        },
        "field": "GF(2)",
        "scope": (
            "all 9 certified Gorenstein id-2 GF(2) Loewy-4 two-vertex "
            "anchors (6 LL, 3 LT); chi computed by two independent routes "
            "plus the Cartan-system assertion"
        ),
        "results": results,
        "total_seconds": round(time.time() - t0, 2),
    }
    OUT_FILE.write_text(json.dumps(payload, indent=1))
    print("wrote", OUT_FILE)


if __name__ == "__main__":
    main()
