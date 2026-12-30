#!/usr/bin/env python3
"""Exotic third partner for the v2-transport pair via GF(4) base change.

The v2-transport host Λ = GF(2)[v1-loop a, c: v1→v2, d: v2→v1]/(aa,
dcdc, dc−dac) carries a certified mutually orthogonal pair M1 (dv
[2,0]), M2 (dv [6,2]).  Every GF(2)-route to a third partner is dead
at measured scopes (orbit, blanket, gluing, lattice, ≤8 sweep) — but
those only see GF(2)-modules of dim ≤ 8.

Claim 13 opens new ground: an indecomposable X over Λ₄ = Λ ⊗ GF(4)
with X ≇ X^σ restricts to a GF(2)-indecomposable res X of dim
2·dim X with End-residue GF(4), and Ext_Λ^i(res X, N) ≅
Ext_{Λ₄}^i(X, N₄) for GF(2)-modules N.  So X of GF(4)-dim 5 or 6
gives res X of GF(2)-dim 10 or 12 — beyond every measured scope.

Requirements for U = M1 ⊕ M2 ⊕ res X (|U| = 3 > 2 = |A|):
  δ_i = Ext^i(X, X) = 0 and γ_i = Ext^i(X, X^σ) = 0 for all i
  (⟹ res X all-degree self-orthogonal), plus Ext^i(X, Mj₄) =
  Ext^i(Mj₄, X) = 0 for all i, j (⟹ res X orthogonal to M1, M2).
  Ext between M1, M2 is 0 all degrees by base change of the GF(2)
  certificate.  Any full hit is a BOUNDEDNESS COUNTEREXAMPLE.

Scan: enumerate indec Λ₄-modules of GF(4)-dim ≤ cap; for each rigid
non-proj-inj X with X ≇ X^σ, filter by γ¹ = 0 and the four Ext¹
partner conditions, then certify all-degree closures.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import qpa

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.boundedness_qpa import (  # noqa: E402
    mutually_orthogonal,
    self_orthogonal_closure,
)


def build_host(field):
    quiver = qpa.Quiver(
        ["v1", "v2"],
        [("v1", "v1", "a"), ("v1", "v2", "c"), ("v2", "v1", "d")],
    )
    parent = qpa.PathAlgebra(field, quiver)
    a = parent.generator("a")
    c = parent.generator("c")
    d = parent.generator("d")
    rels = [a * a, d * c * d * c, d * c - d * a * c]
    return parent.quotient(rels)


def scalar_bit(e):
    """GF(2) scalar to int; reprs look like '0 mod 2' / '1 mod 2'."""
    s = str(e)
    return int(s.split(" mod ")[0]) if " mod " in s else int(s)


ARROW_ENDPOINTS = {"a": (0, 0), "c": (0, 1), "d": (1, 0)}


def live_arrow(name, dv):
    src, tgt = ARROW_ENDPOINTS[name]
    return dv[src] > 0 and dv[tgt] > 0


def transfer_module(field2, QA2, field4, QA4, module):
    """Base-change a GF(2) module to GF(4) (entries are 0/1).
    Arrows at a zero-dimensional vertex must be omitted."""
    dv = list(module.dimension_vector)
    mats = module.arrow_matrices
    lifted = []
    for name, mat in zip(("a", "c", "d"), mats):
        if not live_arrow(name, dv):
            continue
        lifted.append((name, [[field4.element(scalar_bit(e))
                               for e in row] for row in mat]))
    return QA4.right_module_over_path_algebra_with_dimensions(
        dv, lifted)


def frobenius_twist(field, QA, module):
    dv = list(module.dimension_vector)
    mats = module.arrow_matrices
    twisted = [(name, [[field.frobenius(entry, 1) for entry in row]
                       for row in mat])
               for name, mat in zip(("a", "c", "d"), mats)
               if live_arrow(name, dv)]
    return QA.right_module_over_path_algebra_with_dimensions(
        dv, twisted)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--module-dim", type=int, default=4,
                        help="GF(4)-dim cap for the partner hunt")
    parser.add_argument("--pair-cache", type=Path, default=None,
                        help="JSON cache of the GF(2) pair's arrow "
                             "matrices; built by GF(2) enumeration if "
                             "missing")
    parser.add_argument("--type-bound", type=int, default=80)
    parser.add_argument("--closure-cap", type=int, default=400)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    started = time.perf_counter()

    def stamp():
        return f"[{round(time.perf_counter() - started, 1)}s]"

    field4 = qpa.Field.extension(2, 2)
    host4 = build_host(field4)
    QA4 = qpa.QuiverAlgebra.from_quotient_algebra(host4)
    print(f"GF(4) host dim {host4.dimension()} {stamp()}", flush=True)

    if args.pair_cache and args.pair_cache.exists():
        cache = json.loads(args.pair_cache.read_text())
        def from_cache(rec):
            dv = rec["dimension_vector"]
            actions = [(name, [[field4.element(e) for e in row]
                               for row in mat])
                       for name, mat in rec["actions"]
                       if live_arrow(name, dv)]
            return QA4.right_module_over_path_algebra_with_dimensions(
                dv, actions)
        m1 = from_cache(cache["m1"])
        m2 = from_cache(cache["m2"])
        print(f"pair loaded from cache {stamp()}", flush=True)
    else:
        # locate the certified pair over GF(2), lift it to GF(4)
        field2 = qpa.Field.prime(2)
        host2 = build_host(field2)
        QA2 = qpa.QuiverAlgebra.from_quotient_algebra(host2)
        small = QA2.all_indec_modules_of_length_at_most(8)
        print(f"GF(2) enumeration done: {len(small)} indecs {stamp()}",
              flush=True)
        m1_2 = next(m for m in small
                    if list(m.dimension_vector) == [2, 0]
                    and m.ext1(m).dimension == 0)
        m2_2 = next(m for m in small
                    if list(m.dimension_vector) == [6, 2]
                    and m.ext1(m).dimension == 0)
        if args.pair_cache:
            def to_cache(mod):
                return {"dimension_vector": list(mod.dimension_vector),
                        "actions": [
                            (name, [[scalar_bit(e) for e in row]
                                    for row in mat])
                            for name, mat in zip(("a", "c", "d"),
                                                 mod.arrow_matrices)]}
            args.pair_cache.parent.mkdir(parents=True, exist_ok=True)
            args.pair_cache.write_text(json.dumps(
                {"m1": to_cache(m1_2), "m2": to_cache(m2_2)}, indent=1))
            print(f"pair cache written to {args.pair_cache} {stamp()}",
                  flush=True)
        m1 = transfer_module(field2, QA2, field4, QA4, m1_2)
        m2 = transfer_module(field2, QA2, field4, QA4, m2_2)
    for label, mod in (("M1_4", m1), ("M2_4", m2)):
        e = mod.ext1(mod).dimension
        print(f"{label}: dv {list(mod.dimension_vector)} ext1 {e} "
              f"{stamp()}", flush=True)
        if e:
            print("base-changed pair member NOT rigid — abort", flush=True)
            return 1

    mods = QA4.all_indec_modules_of_length_at_most(args.module_dim)
    print(f"{len(mods)} GF(4)-indecs of dim <= {args.module_dim} "
          f"{stamp()}", flush=True)
    rigid = 0
    exotic_pairs = []
    partner_hits = []
    for x in mods:
        if x.is_projective or x.is_injective:
            continue
        if x.ext1(x).dimension:
            continue
        rigid += 1
        xt = frobenius_twist(field4, QA4, x)
        if x.isomorphic_to(xt):
            continue
        if any(x.dimension == prev.dimension and x.isomorphic_to(prev_t)
               for prev, prev_t in exotic_pairs):
            continue
        exotic_pairs.append((x, xt))
        gamma1 = x.ext1(xt).dimension
        e_xm1 = x.ext1(m1).dimension
        e_m1x = m1.ext1(x).dimension
        e_xm2 = x.ext1(m2).dimension
        e_m2x = m2.ext1(x).dimension
        print(f"exotic rigid GF(4)-dim {x.dimension} dv "
              f"{list(x.dimension_vector)} γ¹ {gamma1} "
              f"Ext¹(X,M1) {e_xm1} Ext¹(M1,X) {e_m1x} "
              f"Ext¹(X,M2) {e_xm2} Ext¹(M2,X) {e_m2x} {stamp()}",
              flush=True)
        if gamma1 or e_xm1 or e_m1x or e_xm2 or e_m2x:
            continue
        partner_hits.append(x)
        print(f"*** ALL Ext¹ VANISH — certifying all-degree closures "
              f"*** {stamp()}", flush=True)
        cx = self_orthogonal_closure(x, args.type_bound, args.closure_cap)
        cxt = self_orthogonal_closure(xt, args.type_bound,
                                      args.closure_cap)
        c1 = self_orthogonal_closure(m1, args.type_bound,
                                     args.closure_cap)
        c2 = self_orthogonal_closure(m2, args.type_bound,
                                     args.closure_cap)
        print(f"closures X {cx.status} X^σ {cxt.status} M1 {c1.status} "
              f"M2 {c2.status} {stamp()}", flush=True)
        if all(c.status == "certified" for c in (cx, cxt, c1, c2)):
            ok = (mutually_orthogonal(x, cx, xt, cxt)
                  and mutually_orthogonal(x, cx, m1, c1)
                  and mutually_orthogonal(x, cx, m2, c2))
            if ok:
                print(f"*** WITNESS: U = M1 ⊕ M2 ⊕ res X with X of "
                      f"GF(4)-dim {x.dimension} — |U| = 3 > 2 = |A| "
                      f"BOUNDEDNESS COUNTEREXAMPLE on v2-transport ***",
                      flush=True)
    print(f"scan done: {rigid} rigid, {len(exotic_pairs)} exotic pairs, "
          f"{len(partner_hits)} full Ext¹ hits {stamp()}", flush=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps({
            "scan": "exotic third partner for v2-transport pair "
                    "(claim 13 base change)",
            "engine": "qpa python (rust port), GF(4) = "
                      "Field.extension(2,2)",
            "module_dim_gf4": args.module_dim,
            "rigid_nonprojinj": rigid,
            "exotic_pair_count": len(exotic_pairs),
            "exotic_pair_dims": [x.dimension for x, _ in exotic_pairs],
            "full_ext1_hits": len(partner_hits),
            "seconds": round(time.perf_counter() - started, 1),
        }, indent=1))
        print(f"wrote {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
