#!/usr/bin/env python3
"""GF(4)-native exotic-rigid frontier scan (GF(2)-dim 12 = GF(4)-dim 6).

Claim 13: for Λ a GF(2)-host, Λ₄ = Λ ⊗ GF(4), X a Λ₄-module,
dim Ext^i(res X, res X) = 2δ_i + 2γ_i with δ_i = dim Ext^i_{Λ₄}(X, X)
and γ_i = dim Ext^i_{Λ₄}(X, X^σ) (σ = Frobenius twist).  res X is
exotic (End-residue GF(4)) iff X ≇ X^σ.  So an exotic Ext¹-rigid
GF(2)-module of dim 2d is exactly res X for X of GF(4)-dim d with
δ¹ = γ¹ = 0 and X ≇ X^σ.  A full hit (δ_i = γ_i = 0 all i, certified
by syzygy closure + mutual orthogonality of {X, X^σ}) gives a
certified all-degree self-orthogonal exotic indecomposable — claim 6
then finishes the campaign.

Hosts: Λ = GF(2)<x,y>/(Q + rad^cutoff), Q a 2-dim subspace of the
degree-2 span, up to x<->y swap (21 classes), base-changed to GF(4)
by building the same presentation over Field.extension(2, 2).
Protected hosts are skipped: dim ≤ 3 (radical-square-zero, claim 2)
and self-injective (claim 11).  Enumeration to GF(4)-dim ≤ 6 covers
GF(2)-dims ≤ 12; dims ≤ 5 cross-check claims 14/16 (must be empty).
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
    mutually_orthogonal,
    self_orthogonal_closure,
)


def degree_two_subspaces():
    """All 2-dim subspaces of span{x^2, xy, yx, y^2} over GF(2), up to
    the x<->y swap symmetry.  Identical to the GF(2) hunt's list."""
    vectors = [v for v in itertools.product((0, 1), repeat=4) if any(v)]

    def swap(v):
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


def build_algebra_gf4(subspace, cutoff):
    field = qpa.Field.extension(2, 2)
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
    return field, parent.quotient(relations)


def frobenius_twist(field, QA, module):
    """X^σ: apply the prime-field Frobenius entrywise to arrow matrices."""
    mats = module.arrow_matrices
    twisted = [[[field.frobenius(entry, 1) for entry in row]
                for row in mat] for mat in mats]
    return QA.right_module_over_path_algebra_with_dimensions(
        list(module.dimension_vector),
        [("x", twisted[0]), ("y", twisted[1])])


def run_host(index, subspace, args):
    started = time.perf_counter()

    def stamp():
        return f"[{round(time.perf_counter() - started, 1)}s]"

    label = "+".join("".join(str(c) for c in v) for v in subspace)
    field, quotient = build_algebra_gf4(subspace, args.cutoff)
    dim = quotient.dimension()
    if dim is None:
        print(f"#{index} {label}: INFINITE-dim host, skipped", flush=True)
        return {"algebra": label, "status": "infinite-dimensional"}
    dim = int(dim)
    if dim <= 3:
        print(f"#{index} {label}: dim {dim} rad²=0, protected (claim 2)",
              flush=True)
        return {"algebra": label, "dimension": dim,
                "status": "radical-square-zero, protected"}
    projs = quotient.indecomposable_projectives()
    if all(p.is_injective for p in projs):
        print(f"#{index} {label}: dim {dim} self-injective, protected "
              f"(claim 11)", flush=True)
        return {"algebra": label, "dimension": dim,
                "status": "self-injective, protected"}
    QA = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    try:
        mods = QA.all_indec_modules_of_length_at_most(args.module_dim)
    except Exception as exc:
        print(f"#{index} {label}: enumeration failed: {exc}", flush=True)
        return {"algebra": label, "dimension": dim,
                "status": f"enumeration failed: {exc}"}
    print(f"#{index} {label}: host dim {dim}, {len(mods)} indecs of "
          f"GF(4)-dim <= {args.module_dim} {stamp()}", flush=True)
    rigid = 0
    sigma_invariant = 0
    exotic_pairs = []          # one member per {X, X^sigma} pair
    gamma_hits = []
    per_dim_rigid = {}
    for m in mods:
        if m.is_projective or m.is_injective:
            continue
        if m.ext1(m).dimension:
            continue
        rigid += 1
        d = m.dimension
        per_dim_rigid[d] = per_dim_rigid.get(d, 0) + 1
        mt = frobenius_twist(field, QA, m)
        if m.isomorphic_to(mt):
            sigma_invariant += 1
            continue
        # dedupe: skip if m is the twist of an already-recorded candidate
        if any(m.dimension == prev.dimension and m.isomorphic_to(prev_t)
               for prev, prev_t in exotic_pairs):
            continue
        exotic_pairs.append((m, mt))
        gamma1 = m.ext1(mt).dimension
        print(f"#{index} {label}: EXOTIC Ext¹-rigid candidate "
              f"GF(4)-dim {d} (GF(2)-dim {2 * d}) γ¹ = {gamma1} "
              f"{stamp()}", flush=True)
        if gamma1:
            continue
        gamma_hits.append((m, mt))
        print(f"#{index} {label}: *** γ¹ = 0 HIT — certifying "
              f"all-degree closure *** {stamp()}", flush=True)
        cm = self_orthogonal_closure(m, args.type_bound, args.closure_cap)
        cmt = self_orthogonal_closure(mt, args.type_bound, args.closure_cap)
        print(f"#{index} {label}: closures {cm.status} / {cmt.status} "
              f"{stamp()}", flush=True)
        if cm.status == "certified" and cmt.status == "certified":
            if mutually_orthogonal(m, cm, mt, cmt):
                print(f"*** WITNESS: exotic all-degree self-orthogonal "
                      f"indecomposable, host {label} cutoff "
                      f"{args.cutoff}, GF(4)-dim {d} — claim 6 gives a "
                      f"BOUNDEDNESS COUNTEREXAMPLE ***", flush=True)
    line = (f"#{index} {label}: dim {dim} modules {len(mods)} "
            f"rigid {rigid} σ-inv {sigma_invariant} "
            f"exotic-pairs {len(exotic_pairs)} γ¹=0 {len(gamma_hits)} "
            f"{stamp()}")
    print(line, flush=True)
    return {
        "algebra": label, "dimension": dim, "status": "scanned",
        "modules": len(mods), "rigid_nonprojinj": rigid,
        "rigid_per_gf4_dim": {str(k): v
                              for k, v in sorted(per_dim_rigid.items())},
        "sigma_invariant": sigma_invariant,
        "exotic_pair_count": len(exotic_pairs),
        "exotic_pair_dims": [m.dimension for m, _ in exotic_pairs],
        "gamma1_zero_hits": len(gamma_hits),
        "seconds": round(time.perf_counter() - started, 1),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cutoff", type=int, default=4)
    parser.add_argument("--module-dim", type=int, default=6,
                        help="GF(4)-dim cap (6 = GF(2)-dim 12)")
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--end", type=int, default=None)
    parser.add_argument("--type-bound", type=int, default=80)
    parser.add_argument("--closure-cap", type=int, default=400)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    subspaces = degree_two_subspaces()
    end = args.end if args.end is not None else len(subspaces)
    print(f"{len(subspaces)} canonical subspaces; scanning "
          f"[{args.start}, {end}) at cutoff {args.cutoff}, "
          f"GF(4)-dim <= {args.module_dim}", flush=True)
    results = []
    for i in range(args.start, end):
        results.append(run_host(i, subspaces[i], args))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps({
            "scan": "GF(4)-native exotic-rigid frontier "
                    "(claim 13 σ-twist filter)",
            "engine": "qpa python (rust port), GF(4) = Field.extension(2,2)",
            "cutoff": args.cutoff,
            "module_dim_gf4": args.module_dim,
            "host_range": [args.start, end],
            "results": results,
        }, indent=1))
        print(f"wrote {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
