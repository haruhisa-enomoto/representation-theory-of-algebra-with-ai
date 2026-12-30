#!/usr/bin/env python3
"""Q5: GF(4) cyclic-rigidity scan with σ-twist filter.

Over Λ₄ = Λ ⊗ GF(4) (Λ a canonical subspace GF(2)-host), every cyclic
module N = Λ₄/I is indecomposable (local algebra ⟹ unique maximal
submodule).  If N is Ext¹-rigid and I is NOT σ-invariant (N ≇ N^σ),
then by claim 13 res N is an exotic GF(2)-indecomposable of dim
2·dim N with dim Ext¹(res N, res N) = 2γ¹ where γ¹ = Ext¹(N, N^σ).
A rigid N with γ¹ = 0 restricts to an exotic Ext¹-rigid GF(2)-module
of dim ≥ 12 (dims ≤ 10 are closed empty by claims 14/16, so any hit
lands beyond the closed region).  A full all-degree hit (certified
closures of N and N^σ + mutual orthogonality) is a claim-6 witness.

Cyclic modules reach GF(4)-dims up to the host dimension — beyond the
GF(4)-dim-6 enumeration cap of the frontier scan — at the cost of only
scanning the ideal lattice of the regular module.

The claim-15 GF(2) analogue found rigid cyclic quotients with
σ-invariant ideals (descended, non-exotic).  This scan hunts the
non-invariant ones.
"""

from __future__ import annotations

import argparse
import importlib.util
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

_spec = importlib.util.spec_from_file_location(
    "gf4_frontier",
    Path(__file__).with_name("gf4-exotic-frontier-scan-python-qpa.py"))
_frontier = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_frontier)


def regular_module_gf4(field, alg, QA):
    """The regular right module of Λ₄ as a QA module (scalar matrices)."""
    basis = alg.canonical_basis()
    n = len(basis)
    key = {tuple(b.external_representation[0][0]): i
           for i, b in enumerate(basis)}
    zero = field.element(0)
    one = field.element(1)
    actions = []
    for gname in "xy":
        g = alg.generator(gname)
        M = [[zero] * n for _ in range(n)]
        for i, b in enumerate(basis):
            for path, _coeff in (b * g).external_representation:
                M[i][key[tuple(path)]] = one
        actions.append((gname, M))
    return QA.right_module_over_path_algebra_with_dimensions([n], actions)


def run_host(index, subspace, args):
    started = time.perf_counter()

    def stamp():
        return f"[{round(time.perf_counter() - started, 1)}s]"

    label = "+".join("".join(str(c) for c in v) for v in subspace)
    field, alg = _frontier.build_algebra_gf4(subspace, args.cutoff)
    dim = alg.dimension()
    if dim is None:
        print(f"#{index} {label}: INFINITE-dim host, skipped", flush=True)
        return {"algebra": label, "status": "infinite-dimensional"}
    dim = int(dim)
    if dim <= 3:
        print(f"#{index} {label}: dim {dim} rad²=0, protected (claim 2)",
              flush=True)
        return {"algebra": label, "dimension": dim,
                "status": "radical-square-zero, protected"}
    projs = alg.indecomposable_projectives()
    if all(p.is_injective for p in projs):
        print(f"#{index} {label}: dim {dim} self-injective, protected "
              f"(claim 11)", flush=True)
        return {"algebra": label, "dimension": dim,
                "status": "self-injective, protected"}
    QA = qpa.QuiverAlgebra.from_quotient_algebra(alg)
    reg = regular_module_gf4(field, alg, QA)
    inclusions = reg.all_submodules().flattened
    tested = 0
    rigid_mods = []
    for inc in inclusions:
        ideal_dim = int(inc.source.dimension)
        if ideal_dim in (0, dim):
            continue
        quotient = inc.cokernel()
        tested += 1
        if quotient.ext1(quotient).dimension == 0:
            rigid_mods.append(quotient)
    distinct = []
    for m in rigid_mods:
        if any(m.dimension == o.dimension and m.isomorphic_to(o)
               for o in distinct):
            continue
        distinct.append(m)
    print(f"#{index} {label}: dim {dim}, {tested} proper ideals, "
          f"{len(rigid_mods)} rigid quotients ({len(distinct)} distinct) "
          f"{stamp()}", flush=True)
    sigma_invariant = 0
    exotic = []
    gamma_hits = 0
    for m in distinct:
        mt = _frontier.frobenius_twist(field, QA, m)
        if m.isomorphic_to(mt):
            sigma_invariant += 1
            continue
        gamma1 = m.ext1(mt).dimension
        exotic.append({"gf4_dim": int(m.dimension), "gamma1": int(gamma1)})
        print(f"#{index} {label}: NON-INVARIANT rigid cyclic "
              f"GF(4)-dim {m.dimension} (GF(2)-dim {2 * m.dimension}) "
              f"γ¹ = {gamma1} {stamp()}", flush=True)
        if gamma1:
            continue
        gamma_hits += 1
        print(f"#{index} {label}: *** γ¹ = 0 EXOTIC HIT — certifying "
              f"*** {stamp()}", flush=True)
        cm = self_orthogonal_closure(m, args.type_bound, args.closure_cap)
        cmt = self_orthogonal_closure(mt, args.type_bound, args.closure_cap)
        print(f"#{index} {label}: closures {cm.status} / {cmt.status} "
              f"{stamp()}", flush=True)
        if cm.status == "certified" and cmt.status == "certified":
            if mutually_orthogonal(m, cm, mt, cmt):
                print(f"*** WITNESS: exotic all-degree self-orthogonal "
                      f"cyclic, host {label} cutoff {args.cutoff}, "
                      f"GF(4)-dim {m.dimension} — claim 6 gives a "
                      f"BOUNDEDNESS COUNTEREXAMPLE ***", flush=True)
    print(f"#{index} {label}: rigid {len(distinct)} σ-inv "
          f"{sigma_invariant} non-inv {len(exotic)} γ¹=0 {gamma_hits} "
          f"{stamp()}", flush=True)
    return {
        "algebra": label, "dimension": dim, "status": "scanned",
        "proper_ideals": tested,
        "rigid_quotients": len(rigid_mods),
        "rigid_distinct": len(distinct),
        "rigid_dims": sorted(int(m.dimension) for m in distinct),
        "sigma_invariant": sigma_invariant,
        "non_invariant": exotic,
        "gamma1_zero_hits": gamma_hits,
        "seconds": round(time.perf_counter() - started, 1),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cutoff", type=int, default=4)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--end", type=int, default=None)
    parser.add_argument("--type-bound", type=int, default=80)
    parser.add_argument("--closure-cap", type=int, default=400)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    subspaces = _frontier.degree_two_subspaces()
    end = args.end if args.end is not None else len(subspaces)
    print(f"{len(subspaces)} canonical subspaces; cyclic σ-scan "
          f"[{args.start}, {end}) at cutoff {args.cutoff}", flush=True)
    results = []
    for i in range(args.start, end):
        results.append(run_host(i, subspaces[i], args))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps({
            "scan": "Q5: GF(4) cyclic rigidity with σ-twist filter",
            "engine": "qpa python (rust port), GF(4) = Field.extension(2,2)",
            "cutoff": args.cutoff,
            "host_range": [args.start, end],
            "results": results,
        }, indent=1))
        print(f"wrote {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
