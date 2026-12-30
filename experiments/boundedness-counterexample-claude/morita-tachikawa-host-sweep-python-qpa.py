#!/usr/bin/env python3
"""Sweep Morita-Tachikawa hosts End(Γ ⊕ DΓ) over small local bases.

By Morita-Tachikawa, the 2-simple algebras of dominant dimension >= 2 are
exactly `End_Γ(Γ ⊕ DΓ)` for local non-self-injective `Γ`; by claim 8 a
self-orthogonal pair of non-projective modules over such a host refutes
the boundedness conjecture.  The machine-verified wall (note
2026-07-22-010144) says certified modules concentrate on tau-neighbors of
the simples and form chains; this sweep probes many bases, certifies the
tau-neighbor zoo, tests pairs, and records the blocked-pair Ext profile
in degrees 1..3 both ways — hunting bases where the blocking direction
weakens to a single small degree.

Bases are two-generator local quotients over a prime field, given as
relation lists in the generators x, y; each base is verified local and
not self-injective before hosting.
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
    isomorphism_type_index,
    mutually_orthogonal,
    self_orthogonal_closure,
)


def base_catalog(field, x, y, prime):
    catalog = {
        "Lq/soc": [x * x, y * y, x * y, y * x],
        "x2,y2,yx": [x * x, y * y, y * x],
        "x2,xy,y3": [x * x, x * y, y * y * y],
        "x2,xy,yx,y3": [x * x, x * y, y * x, y * y * y],
        "x2,y2,xyx,yxy": [x * x, y * y, x * y * x, y * x * y],
        "x2-yx,y2": [x * x + y * x, y * y, x * y * x, y * x * y],
        "x3,y2,xy,yx": [x * x * x, y * y, x * y, y * x],
        "comm-x2,xy,y3": [x * x, x * y, y * x, y * y * y],
        "comm-x2y,xy2,x3,y3": [x * y + y * x if prime == 2 else x * y - y * x,
                               x * x * x, y * y * y, x * x * y, x * y * y],
        "x4,y2,xy,yx": [x * x * x * x, y * y, x * y, y * x],
        "x3,y3,xy,yx": [x * x * x, y * y * y, x * y, y * x],
        "x2,y2,xyx": [x * x, y * y, x * y * x],
    }
    if prime > 2:
        q = field.element(3 % prime, 1)
        q2 = field.element(2 % prime, 1)
        catalog["q-x2,y2,yx+q(xy)"] = [x * x, y * y,
                                       (y * x) + (x * y).scale_left(q)]
        catalog["x2,y3,xy-q(yx)"] = [x * x, y * y * y,
                                     (x * y) + (y * x).scale_left(q2),
                                     x * y * y, y * y * x]
    return catalog


def run_base(name, relations, parent, field, type_bound, dim_cap) -> dict | None:
    try:
        quotient = parent.quotient(relations)
    except Exception as exc:
        return {"base": name, "status": f"build failed: {exc}"}
    dim = int(quotient.dimension())
    if dim <= 1 or dim > 12:
        return {"base": name, "status": f"dimension {dim} out of range"}
    simples = quotient.simple_modules()
    if len(simples) != 1:
        return {"base": name, "status": "not local"}
    P = quotient.indecomposable_projectives()[0]
    if P.is_injective:
        return {"base": name, "status": "self-injective, excluded"}
    I = quotient.indecomposable_injectives()[0]
    try:
        converted = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
            [P, I], 12
        )
    except Exception as exc:
        return {"base": name, "status": f"host build failed: {exc}"}
    if converted.relations_may_be_incomplete:
        return {"base": name, "status": "host relations incomplete"}
    A = converted.algebra
    QA = A.quotient_algebra
    host_dim = int(QA.dimension())
    projs = QA.indecomposable_projectives()
    proj_inj = [i for i, p in enumerate(projs) if p.is_injective]
    if not proj_inj:
        return {"base": name, "status": "host has no projective-injective"}

    started = time.perf_counter()
    S1, S2 = QA.simple_modules()
    zoo = {"S1": S1, "S2": S2}
    for sname, base in [("S1", S1), ("S2", S2)]:
        t = base.d_tr()
        tm = base.tr_d()
        if t is not None and not t.is_zero:
            zoo[f"tau({sname})"] = t
        if tm is not None and not tm.is_zero:
            zoo[f"tau-({sname})"] = tm
    for i, p in enumerate(projs):
        r = p.radical()
        if not r.is_zero:
            zoo[f"radP{i+1}"] = r
        c_ = p.socle_inclusion().cokernel()
        if c_ is not None and not c_.is_zero:
            zoo[f"cosocP{i+1}"] = c_

    kept, uniq = [], {}
    for zname, m in zoo.items():
        if m.is_zero or m.dimension > dim_cap:
            continue
        if isomorphism_type_index(kept, m) is None:
            kept.append(m)
            uniq[zname] = m
    certified = {}
    for zname, m in uniq.items():
        closure = self_orthogonal_closure(m, type_bound, dim_cap * 2)
        if closure.status == "certified" and not m.is_projective:
            certified[zname] = (m, closure)

    pairs = []
    diagnoses = []
    for a_, b_ in itertools.combinations(sorted(certified), 2):
        ma, ca = certified[a_]
        mb, cb = certified[b_]
        if ma.isomorphic_to(mb):
            continue
        if mutually_orthogonal(ma, ca, mb, cb):
            pairs.append((a_, b_))
        else:
            profile = {}
            for direction, X, Y in [("ab", ma, mb), ("ba", mb, ma)]:
                exts = []
                cur = X
                for _ in range(3):
                    exts.append(cur.ext1(Y).dimension)
                    cur = cur.first_syzygy()
                    if cur.is_zero:
                        break
                profile[direction] = exts
            diagnoses.append({"pair": [a_, b_], "profile": profile})
    return {
        "base": name,
        "base_dimension": dim,
        "host_dimension": host_dim,
        "certified": {n: list(certified[n][0].dimension_vector) for n in certified},
        "witness_pairs": pairs,
        "blocked_diagnoses": diagnoses,
        "seconds": round(time.perf_counter() - started, 3),
        "status": "ok",
    }


def generated_monomial_catalog(x, y):
    """All monomial local bases from quadratic masks with a cubic cutoff.

    Bases: kill a subset S of the quadratic words {xx, xy, yx, yy} and all
    cubic words; skip the empty and full masks' degenerate extremes via the
    dimension filter downstream.  Exact, finite, symmetric under x<->y."""
    quad = {"xx": x * x, "xy": x * y, "yx": y * x, "yy": y * y}
    words3 = []
    for a in (x, y):
        for b in (x, y):
            for c in (x, y):
                words3.append(a * b * c)
    catalog = {}
    names = list(quad)
    for bits in range(16):
        mask = [names[k] for k in range(4) if bits & (1 << k)]
        rels = [quad[n] for n in mask] + words3
        catalog["m-" + ("".join(mask) or "none")] = rels
    return catalog


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime", type=int, default=13)
    parser.add_argument("--generated", action="store_true",
                        help="use the generated monomial catalog")
    parser.add_argument("--syzygy-type-bound", type=int, default=80)
    parser.add_argument("--dimension-cap", type=int, default=36)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    field = qpa.Field.prime(args.prime)
    quiver = qpa.Quiver(["v"], [("v", "v", "x"), ("v", "v", "y")])
    parent = qpa.PathAlgebra(field, quiver)
    x, y = parent.generator("x"), parent.generator("y")

    results = []
    catalog = (generated_monomial_catalog(x, y) if args.generated
               else base_catalog(field, x, y, args.prime))
    for name, relations in catalog.items():
        result = run_base(name, relations, parent, field,
                          args.syzygy_type_bound, args.dimension_cap)
        results.append(result)
        if result.get("status") != "ok":
            print(f"{name}: {result['status']}", flush=True)
            continue
        flag = " *** WITNESS ***" if result["witness_pairs"] else ""
        print(f"{name}: base-dim {result['base_dimension']}"
              f" host-dim {result['host_dimension']}"
              f" certified {result['certified']}"
              f" pairs {result['witness_pairs']}{flag}"
              f" [{result['seconds']}s]", flush=True)
        for d in result["blocked_diagnoses"]:
            print(f"   blocked {d['pair']}: {d['profile']}", flush=True)
    if args.output:
        args.output.write_text(json.dumps(
            {"engine": "qpa-rust Python binding",
             "prime": args.prime, "results": results},
            indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
