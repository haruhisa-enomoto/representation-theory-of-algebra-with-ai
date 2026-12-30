#!/usr/bin/env python3
"""Hunt certified self-orthogonal indecomposables with exotic End-residue
over nonmonomial split local GF(2)-algebras.

By claim 6, ONE certified all-degree self-orthogonal indecomposable `M`
with End-residue `GF(4)` (or bigger) over a split local algebra `Λ`
finishes the campaign: `M ⊗ M` over `Λ ⊗ Λ` is basic self-orthogonal
with 2 summands over a local algebra — a boundedness counterexample —
and `lib/tensor_words_qpa.py` verifies it directly over the tensor
algebra.

Claim 7 killed the exotic candidates of the Kronecker-return masks via
the tangent obstruction: exotic point modules there sit in
positive-dimensional families, so their self-Ext contains the family
tangent.  A RIGID exotic module must be isolated — the hunt is for
algebras whose module moduli collapse to a discrete set containing a
Galois-conjugate pair (slopes forced into GF(4) \\ GF(2)).  Such a pair
appears over GF(2) as one even-dimensional indecomposable with
End-residue GF(4); the σ-symmetry of the conjugate pair means no
Ext-order obstruction applies to it.

Scope: Λ = GF(2)<x,y>/I with I = (two-dimensional subspace Q of the
degree-2 span {x², xy, yx, y²}) + (all words of a cutoff length L).
Self-injective quotients are skipped (claim 11: local self-injective is
ARC/TC2 territory).  Radical-square-zero quotients are skipped
(claim 2).  For every indecomposable module of dimension ≤ the cap:
End-residue degree, Ext¹-rigidity, and syzygy-closure certification.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
import time
from pathlib import Path

import qpa

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.boundedness_qpa import (  # noqa: E402
    self_orthogonal_closure,
)


def residue_degree(module):
    endo = module.endomorphism_algebra()
    return endo.dimension - len(endo.radical_basis_matrices)


def degree_two_subspaces():
    """All 2-dimensional subspaces of span{x^2, xy, yx, y^2} over GF(2),
    up to the x<->y swap symmetry."""
    vectors = [v for v in itertools.product((0, 1), repeat=4) if any(v)]

    def swap(v):
        # basis order: x2, xy, yx, y2; x<->y maps x2<->y2 and xy<->yx
        return (v[3], v[2], v[1], v[0])

    def span(u, v):
        w = tuple(a ^ b for a, b in zip(u, v))
        return frozenset([u, v, w])

    subspaces = set()
    for u, v in itertools.combinations(vectors, 2):
        subspaces.add(span(u, v))
    canonical = {}
    for sub in subspaces:
        mirrored = frozenset(swap(v) for v in sub)
        key = min(tuple(sorted(sub)), tuple(sorted(mirrored)))
        canonical[key] = sub
    return [sorted(sub) for _, sub in sorted(canonical.items())]


def build_algebra(subspace, cutoff):
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(["v"], [("v", "v", "x"), ("v", "v", "y")])
    parent = qpa.PathAlgebra(field, quiver)
    x, y = parent.generator("x"), parent.generator("y")
    basis = [x * x, x * y, y * x, y * y]
    relations = []
    for vec in subspace:
        el = None
        for c, b in zip(vec, basis):
            if c:
                el = b if el is None else el + b
        relations.append(el)
    for word in itertools.product((x, y), repeat=cutoff):
        el = word[0]
        for w in word[1:]:
            el = el * w
        relations.append(el)
    return parent.quotient(relations)


def run_algebra(index, subspace, args):
    started = time.perf_counter()
    label = "+".join("".join(str(c) for c in v) for v in subspace)
    try:
        quotient = build_algebra(subspace, args.cutoff)
        dim = int(quotient.dimension())
    except Exception as exc:
        return {"algebra": label, "status": f"build failed: {exc}"}
    if dim <= 3:
        return {"algebra": label, "dimension": dim,
                "status": "radical-square-zero or smaller, skipped"}
    projs = quotient.indecomposable_projectives()
    if all(p.is_injective for p in projs):
        return {"algebra": label, "dimension": dim,
                "status": "self-injective, TC2-protected"}
    try:
        mods = qpa.QuiverAlgebra.from_quotient_algebra(
            quotient).all_indec_modules_of_length_at_most(args.module_dim)
    except Exception as exc:
        return {"algebra": label, "dimension": dim,
                "status": f"enumeration failed: {exc}"}
    exotic_rigid = []
    exotic_all = 0
    certified_trivial = 0
    witnesses = []
    for m in mods:
        deg = residue_degree(m)
        if deg < 2:
            if (not m.is_projective and m.ext1(m).dimension == 0):
                closure = self_orthogonal_closure(
                    m, args.type_bound, args.closure_cap)
                if closure.status == "certified":
                    certified_trivial += 1
            continue
        exotic_all += 1
        if m.ext1(m).dimension:
            continue
        closure = self_orthogonal_closure(m, args.type_bound, args.closure_cap)
        entry = {"dv": list(m.dimension_vector), "residue": deg,
                 "closure": closure.status}
        exotic_rigid.append(entry)
        if closure.status == "certified" and not m.is_projective:
            witnesses.append(entry)
    return {
        "algebra": label,
        "dimension": dim,
        "status": "ok",
        "modules": len(mods),
        "exotic_total": exotic_all,
        "exotic_rigid": exotic_rigid,
        "certified_trivial_residue": certified_trivial,
        "witnesses": witnesses,
        "seconds": round(time.perf_counter() - started, 2),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cutoff", type=int, default=4,
                        help="all words of this length are killed")
    parser.add_argument("--module-dim", type=int, default=6)
    parser.add_argument("--closure-cap", type=int, default=400)
    parser.add_argument("--type-bound", type=int, default=80)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--end", type=int, default=None,
                        help="process indices start..end-1 (shard support)")
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    results = []
    subspaces = degree_two_subspaces()
    print(f"{len(subspaces)} degree-2 subspaces, cutoff {args.cutoff}",
          flush=True)
    for index, subspace in enumerate(subspaces):
        if index < args.start:
            continue
        if args.end is not None and index >= args.end:
            break
        result = run_algebra(index, subspace, args)
        results.append(result)
        if result.get("status") != "ok":
            print(f"[{index}] {result['algebra']}: {result['status']}",
                  flush=True)
            continue
        flag = " *** EXOTIC WITNESS ***" if result["witnesses"] else ""
        print(f"[{index}] {result['algebra']}: dim {result['dimension']} "
              f"modules {result['modules']} exotic {result['exotic_total']} "
              f"exotic-rigid {len(result['exotic_rigid'])} "
              f"certified-trivial {result['certified_trivial_residue']}"
              f"{flag} [{result['seconds']}s]", flush=True)
        for e in result["exotic_rigid"]:
            print(f"      exotic rigid: {e}", flush=True)
    if args.output:
        args.output.write_text(json.dumps(
            {"engine": "qpa-rust Python binding", "prime": 2,
             "module_side": "right", "cutoff": args.cutoff,
             "module_dim": args.module_dim, "results": results},
            indent=2, sort_keys=True))
        print(f"wrote {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
