#!/usr/bin/env python3
"""P-35: Euler chi-vectors on the 26 GF(3) id-2 anchors (18 LL, 8 LT).

Extends P-34 (claim 42) to the GF(3) Gorenstein id-2 anchors of the
counterexample-thread census (stratum GS-6), testing whether the
chi sign patterns are profile-constant across fields: GF(2) gave
chi = (1, 1) on all LL anchors and chi = (3, -7) on all LT anchors.

Per anchor:
- rebuild the algebra from the stored presentation key with the
  stratum-6 builder (exact same code path as the census);
- re-certify Gorenstein id 2 on both sides: the minimal projective
  resolution of DA over A and over B = A^op both have P_3 = 0 and
  P_2 != 0;
- compute chi(S_v) = sum_i (-1)^i dim Ext^i(S_v, _A A) by two
  independent routes (Betti numbers of the DA_A resolution; Ext over
  B against B_B via syzygies) plus the left-Cartan assertion of
  claim 42(2);
- compute the mirror chi'(S_v) = sum_i (-1)^i dim Ext^i(S_v, A_A)
  (right modules; defined since id(A_A) = 2) from the Betti numbers
  of the DA_B resolution, with its own Cartan assertion
  sum_v (dim e_w A e_v) chi'(S_v) = dim A e_w;
- record e0(v) = dim Hom_B(S_v, B_B) (left-socle support) and the
  mirror e0'(v) (right-socle support).

Scope is exact: all 26 rows of stratum6-quiver-{LL,LT} with status
gorenstein and id = 2.

Output: data/gorenstein-symmetry-proof/euler-chi-vectors-id2-gf3-loewy4.json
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
    "stratum6",
    ROOT / "experiments/gorenstein-symmetry-counterexample/stratum6-gf3-quadratic-loewy4.py",
)
s6 = importlib.util.module_from_spec(_spec)
sys.modules["stratum6"] = s6
_spec.loader.exec_module(s6)
stratum1 = sys.modules["stratum6"].stratum1

IN_DIR = ROOT / "data/gorenstein-symmetry-counterexample"
OUT_FILE = ROOT / "data/gorenstein-symmetry-proof/euler-chi-vectors-id2-gf3-loewy4.json"

NVERTS = 2
FIELD = qpa.Field.prime(3)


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


def dual_resolution_betti(algebra, simples):
    """Betti vectors of the minimal projective resolution of the sum of
    indecomposable injectives; asserts pd = 2 exactly."""
    injs = algebra.indecomposable_injectives()
    DA = qpa.MatrixModule.direct_sum(injs)
    res = DA.projective_resolution()
    assert res.object(3).dimension == 0
    assert res.object(2).dimension > 0
    return [[hom_dim(res.object(i), S) for S in simples] for i in range(3)]


def analyse(cls, arrows, row):
    spaces = s6.build_component_spaces(arrows)
    quiver = qpa.Quiver.indexed(2, [(s, t, n) for n, s, t in arrows])
    parent = qpa.PathAlgebra(FIELD, quiver)
    generators = {n: parent.generator(n) for n, _, _ in arrows}
    choice2 = {
        tuple(comp): [tuple(int(x) for x in r) for r in rows_]
        for comp, rows_ in row["key"][0]
    }
    A = s6.build_algebra_f3(parent, generators, spaces, choice2)
    assert len(A.canonical_basis()) == row["algebra_dimension"] == 10

    simples_a = [simple_module(A, arrows, v) for v in range(NVERTS)]
    projs_a = A.indecomposable_projectives()
    for w, P in enumerate(projs_a):
        assert [hom_dim(P, S) for S in simples_a] == [
            1 if v == w else 0 for v in range(NVERTS)
        ]

    B = A.opposite
    B = B() if callable(B) else B
    simples_b = [simple_module(B, arrows, v, suffix="_op") for v in range(NVERTS)]
    projs_b = B.indecomposable_projectives()
    B_reg = qpa.MatrixModule.direct_sum(projs_b)
    A_reg = qpa.MatrixModule.direct_sum(projs_a)

    # certification: pd(DA_A) = 2 (= id(_A A)) and pd(DA_B) = 2 (= id(A_A))
    betti_a = dual_resolution_betti(A, simples_a)  # left chi, route 1
    betti_b = dual_resolution_betti(B, simples_b)  # mirror chi'

    chi = [betti_a[0][v] - betti_a[1][v] + betti_a[2][v] for v in range(NVERTS)]
    chi_mirror = [
        betti_b[0][v] - betti_b[1][v] + betti_b[2][v] for v in range(NVERTS)
    ]

    # route 2 for chi: Ext^*_B(S_v, B_B); e0 = left-socle multiplicities
    proj_hom_b = [hom_dim(P, B_reg) for P in projs_b]
    exts_b = [ext012_to_regular(S, B_reg, proj_hom_b) for S in simples_b]
    assert chi == [e0 - e1 + e2 for e0, e1, e2 in exts_b]
    # mirror route 2: Ext^*_A(S_v, A_A); e0' = right-socle multiplicities
    proj_hom_a = [hom_dim(P, A_reg) for P in projs_a]
    exts_a = [ext012_to_regular(S, A_reg, proj_hom_a) for S in simples_a]
    assert chi_mirror == [e0 - e1 + e2 for e0, e1, e2 in exts_a]

    # Cartan assertions: dimv(P_B(w))[v] = dim e_v A e_w, and mirrored
    for w in range(NVERTS):
        lhs = sum(projs_b[w].dimension_vector[v] * chi[v] for v in range(NVERTS))
        assert lhs == projs_a[w].dimension, (cls, w, lhs)
        lhs_m = sum(
            projs_a[w].dimension_vector[v] * chi_mirror[v] for v in range(NVERTS)
        )
        assert lhs_m == projs_b[w].dimension, (cls, w, lhs_m)

    return {
        "class": cls,
        "key": row["key"],
        "dim_A": 10,
        "betti_DA_over_A": betti_a,
        "betti_DA_over_B": betti_b,
        "chi": chi,
        "chi_mirror": chi_mirror,
        "left_socle_mults": [e[0] for e in exts_b],
        "right_socle_mults": [e[0] for e in exts_a],
        "chi_positive": all(c > 0 for c in chi),
        "chi_mirror_positive": all(c > 0 for c in chi_mirror),
    }


def main() -> None:
    results = []
    t0 = time.time()
    for cls in ("LL", "LT"):
        data = json.loads(
            (IN_DIR / f"stratum6-quiver-{cls}-quadratic-loewy4-gf3.json").read_text()
        )
        arrows = [tuple(a) for a in data["arrows"]]
        anchors = [
            r
            for r in data["rows"]
            if r["status"] == "gorenstein"
            and r["left_selfinjective_dimension"] == 2
        ]
        for row in anchors:
            out = analyse(cls, arrows, row)
            results.append(out)
            print(
                f"{cls} chi={out['chi']} chi'={out['chi_mirror']} "
                f"socle L{out['left_socle_mults']} R{out['right_socle_mults']} "
                f"pos={out['chi_positive']}/{out['chi_mirror_positive']}",
                flush=True,
            )
    payload = {
        "schema": "euler-chi-vectors-id2-gf3-v1",
        "engine": {
            "name": "qpa rust port (python binding)",
            "port_git_commit": getattr(qpa, "PORT_GIT_COMMIT", "unknown"),
        },
        "field": "GF(3)",
        "scope": (
            "all 26 Gorenstein id-2 GF(3) Loewy-4 two-vertex anchors of "
            "census stratum GS-6 (18 LL, 8 LT); chi and mirror chi' by two "
            "independent routes each plus Cartan assertions; both-side "
            "id = 2 re-certified per anchor"
        ),
        "results": results,
        "total_seconds": round(time.time() - t0, 2),
    }
    OUT_FILE.write_text(json.dumps(payload, indent=1))
    print("wrote", OUT_FILE)


if __name__ == "__main__":
    main()
