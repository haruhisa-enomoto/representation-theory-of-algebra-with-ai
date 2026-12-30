#!/usr/bin/env python3
"""Anchor the acyclic tower-exclusion theorem on two hand-built models.

Both models try to realize the "bad tower" of the equality strand: an
indecomposable projective-injective U with essential simple socle ke,
B = A/ke, and P = U/ke projective-injective over B whose radical-mod-socle
has two nonzero summands (which would violate the one-step criterion (6)).

The theorem proved in notes/2026-09-01 (tower exclusion, acyclic case) says
this is impossible: B special biserial forces P non-injective over B via a
doubled socle, or B fails special biseriality outright.  The two models
realize the two failure modes:

* variant 1 (diamond): the epsilon'-escape relation must sit at the x1
  level to keep U injective, which keeps b1*epsp alive in B -> B not SB,
  and rho = p1 - p2 becomes a second B-socle element of P.
* variant 3 (two disjoint routes): B stays SB, but the epsilon'-live path
  pi' = d1*h1 is a second B-socle element of P, so P is not injective
  over B and the mesh of P is not the V.5.5 bad shape.

Both models place the two branch tops at ONE vertex y, so dim e_wAe_y = 2
with scalar side-algebras: nondistributive, hence representation-INFINITE
(Jans).  QPA confirms (finite_type_decision reason "NonDistributive").
This is the theorem's case (2): the shared-vertex configuration, where the
shared-arrow escape hole lived, cannot occur over a rep-finite algebra.

Run from anywhere; exit 0 means every predicted value was reproduced.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))

import qpa  # noqa: E402


def value(obj):
    return obj() if callable(obj) else obj


def build(vertices, arrows, relation_builder):
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(vertices, arrows)
    parent = qpa.PathAlgebra(field, quiver)
    gen = {name: parent.generator(name) for (_, _, name) in arrows}
    relations, socle_path = relation_builder(gen)
    algebra = parent.quotient(relations)
    quotient = parent.quotient(relations + [socle_path])
    return parent, gen, algebra, quotient


def report(tag, algebra, quotient, exp):
    ok = True

    def check(name, got, want):
        nonlocal ok
        mark = "ok" if got == want else "MISMATCH"
        if got != want:
            ok = False
        print(f"  {tag}.{name}: got={got} expected={want} [{mark}]")

    check("A.admissible", value(algebra.is_admissible), True)
    check("A.special_biserial", value(algebra.is_special_biserial), exp["A_sb"])
    projs = list(algebra.indecomposable_projectives())
    u = next(p for p in projs if p.dimension == exp["U_dim"])
    check("U.dim_vector", list(u.dimension_vector), exp["U_dimvec"])
    check("U.socle_dim", value(u.socle).dimension, 1)
    check("U.injective", value(u.is_injective), True)
    check("U.indecomposable", value(u.is_indecomposable), True)
    check("B.admissible", value(quotient.is_admissible), True)
    check("B.special_biserial", value(quotient.is_special_biserial), exp["B_sb"])
    bprojs = list(quotient.indecomposable_projectives())
    p = next(q for q in bprojs if list(q.dimension_vector) == exp["P_dimvec"])
    check("P.socle_dim", value(p.socle).dimension, exp["P_socle_dim"])
    check("P.injective_over_B", value(p.is_injective), False)
    rad = value(p.radical)
    rad_top_parts = [] if value(rad.is_zero) else list(value(rad.top).decompose())
    check("radP.top_summands", len(rad_top_parts), exp["radP_top"])
    ft = algebra.finite_type_decision()
    check("A.rep_finite", ft.value, False)
    check("A.infinite_reason", ft.reason, "NonDistributive")
    return ok


def main() -> int:
    ok = True

    def diamond(gen):
        a1, a2, b1, b2 = gen["a1"], gen["a2"], gen["b1"], gen["b2"]
        eps, epsp, alpha = gen["eps"], gen["epsp"], gen["alpha"]
        relations = [
            b1 * epsp - b1 * eps * alpha,
            b2 * epsp,
            a1 * b1 * eps - a2 * b2 * eps,
        ]
        return relations, a1 * b1 * eps * alpha

    _, _, alg1, quo1 = build(
        ["w", "x1", "x2", "y", "vp", "v"],
        [
            ("w", "x1", "a1"), ("w", "x2", "a2"),
            ("x1", "y", "b1"), ("x2", "y", "b2"),
            ("y", "vp", "eps"), ("y", "v", "epsp"), ("vp", "v", "alpha"),
        ],
        diamond,
    )
    print("variant 1 (diamond, epsilon'-relation forced to x1 level):")
    ok &= report(
        "v1", alg1, quo1,
        {
            "A_sb": False,
            "U_dim": 7,
            "U_dimvec": [1, 1, 1, 2, 1, 1],
            "B_sb": False,
            "P_dimvec": [1, 1, 1, 2, 1, 0],
            "P_socle_dim": 2,
            "radP_top": 2,
        },
    )

    def disjoint(gen):
        d0, d1, h0, h1 = gen["d0"], gen["d1"], gen["h0"], gen["h1"]
        eps, epsp, alpha = gen["eps"], gen["epsp"], gen["alpha"]
        relations = [
            h1 * eps,
            h0 * epsp,
            d1 * h1 * epsp - d0 * h0 * eps * alpha,
        ]
        return relations, d0 * h0 * eps * alpha

    _, _, alg3, quo3 = build(
        ["w", "z0", "z1", "y", "vp", "v"],
        [
            ("w", "z0", "d0"), ("w", "z1", "d1"),
            ("z0", "y", "h0"), ("z1", "y", "h1"),
            ("y", "vp", "eps"), ("y", "v", "epsp"), ("vp", "v", "alpha"),
        ],
        disjoint,
    )
    print("variant 3 (arrow-disjoint epsilon/epsilon' routes):")
    ok &= report(
        "v3", alg3, quo3,
        {
            "A_sb": True,
            "U_dim": 7,
            "U_dimvec": [1, 1, 1, 2, 1, 1],
            "B_sb": True,
            "P_dimvec": [1, 1, 1, 2, 1, 0],
            "P_socle_dim": 2,
            "radP_top": 2,
        },
    )

    print("ALL OK" if ok else "MISMATCHES PRESENT")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
