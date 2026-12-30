#!/usr/bin/env python3
"""Sweep gendo hosts End_B(B ⊕ M) over 2-simple self-injective bases.

The gendo/Morita-Tachikawa survey (note 2026-07-22-010144) closed local
self-injective bases: certified self-orthogonal non-projectives are
tau-neighbors of the non-dominant simple and totally Ext-ordered, never a
pair.  Its recorded escape hatch is non-local bases: for a 2-simple
self-injective `B` and an indecomposable non-projective `M`, the host
`A = End_B(B ⊕ M)` has three simples and (at least) two indecomposable
projective-injectives `Hom(B ⊕ M, B_i)`, so by claim 8 a self-orthogonal
pair of non-projective non-injective `A`-modules is a witness.  By claim
11 the remaining shapes (full-projective or full-injective padding) are
ARC-hard and are not searched.

Bases: the self-injective Nakayama truncations `k(1⇄2)/J^n` and the
trivial extension of the Kronecker algebra (symmetric, special biserial,
representation-infinite).  Generators `M`: all indecomposable non-projective
`B`-modules up to a dimension bound.  Probe zoo per host: simples,
tau-orbit of every simple to distance 2, radicals and cosocles of
projectives, first syzygies of certified modules.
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


def two_cycle_nakayama(prime: int, n: int):
    field = qpa.Field.prime(prime)
    quiver = qpa.Quiver(["v1", "v2"], [("v1", "v2", "a"), ("v2", "v1", "b")])
    parent = qpa.PathAlgebra(field, quiver)
    a, b = parent.generator("a"), parent.generator("b")
    words = []
    for start in (a, b):
        w = start
        alternating = [a, b] if start is a else [b, a]
        for i in range(1, n):
            w = w * alternating[i % 2]
        words.append(w)
    return parent.quotient(words)


def kronecker_trivial_extension(prime: int, arrows: int):
    field = qpa.Field.prime(prime)
    names = ["x", "y", "z"][:arrows]
    quiver = qpa.Quiver(["v1", "v2"],
                        [("v1", "v2", n) for n in names])
    parent = qpa.PathAlgebra(field, quiver)
    algebra = qpa.QuiverAlgebra.from_path_algebra(parent)
    return algebra.trivial_extension()


def base_catalog(prime: int):
    catalog = {}
    for n in (3, 4, 5):
        catalog[f"nakayama-J{n}"] = two_cycle_nakayama(prime, n)
    for arrows in (2, 3):
        try:
            catalog[f"trivext-K{arrows}"] = kronecker_trivial_extension(
                prime, arrows)
        except Exception as exc:
            print(f"trivial extension K{arrows} unavailable: {exc}",
                  file=sys.stderr)
    return catalog


def as_quotient(base):
    if isinstance(base, qpa.QuiverAlgebra):
        return base.quotient_algebra
    return base


def host_from_generator(P_list, M, cap):
    converted = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
        list(P_list) + [M], cap
    )
    if converted.relations_may_be_incomplete:
        raise RuntimeError("host relations incomplete")
    return converted.algebra


def probe_zoo(QA, tau_depth):
    simples = QA.simple_modules()
    zoo = {}
    for i, s in enumerate(simples):
        zoo[f"S{i+1}"] = s
        for sign, step in (("+", "d_tr"), ("-", "tr_d")):
            cur = s
            for j in range(1, tau_depth + 1):
                cur = getattr(cur, step)()
                if cur is None or cur.is_zero:
                    break
                zoo[f"tau{sign}{j}(S{i+1})"] = cur
    for i, p in enumerate(QA.indecomposable_projectives()):
        r = p.radical()
        if not r.is_zero:
            zoo[f"radP{i+1}"] = r
        c = p.socle_inclusion().cokernel()
        if c is not None and not c.is_zero:
            zoo[f"cosocP{i+1}"] = c
    return zoo


def run_host(base_name, quotient, M, m_index, args) -> dict:
    started = time.perf_counter()
    projs = quotient.indecomposable_projectives()
    label = f"{base_name}/M{m_index}(dv={list(M.dimension_vector)})"
    try:
        A = host_from_generator(projs, M, args.relation_cap)
    except Exception as exc:
        return {"host": label, "status": f"host build failed: {exc}"}
    QA = A.quotient_algebra
    host_dim = int(QA.dimension())
    host_projs = QA.indecomposable_projectives()
    proj_inj = sum(1 for p in host_projs if p.is_injective)
    rank = len(host_projs)
    if proj_inj == rank:
        return {"host": label, "status": "self-injective host, TC2-protected",
                "host_dimension": host_dim}
    pair_suffices = proj_inj >= rank - 1

    zoo = probe_zoo(QA, args.tau_depth)
    kept, uniq = [], {}
    for zname, m in zoo.items():
        if m.is_zero or m.dimension > args.module_cap:
            continue
        if isomorphism_type_index(kept, m) is None:
            kept.append(m)
            uniq[zname] = m
    certified = {}
    for zname, m in uniq.items():
        closure = self_orthogonal_closure(m, args.type_bound, args.closure_cap)
        if (closure.status == "certified" and not m.is_projective
                and not m.is_injective):
            certified[zname] = (m, closure)
    syz_added = {}
    for zname, (m, _) in list(certified.items()):
        s = m.first_syzygy()
        if s.is_zero or s.dimension > args.module_cap:
            continue
        for summand in ([s] if s.is_indecomposable else s.decompose()):
            if isomorphism_type_index(kept, summand) is not None:
                continue
            kept.append(summand)
            closure = self_orthogonal_closure(
                summand, args.type_bound, args.closure_cap)
            if (closure.status == "certified" and not summand.is_projective
                    and not summand.is_injective):
                key = f"Omega({zname})#{len(syz_added)}"
                certified[key] = (summand, closure)
                syz_added[key] = True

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
        "host": label,
        "status": "ok",
        "host_dimension": host_dim,
        "rank": rank,
        "proj_inj": proj_inj,
        "pair_suffices": pair_suffices,
        "certified": {n: list(certified[n][0].dimension_vector)
                      for n in certified},
        "witness_pairs": pairs,
        "blocked_diagnoses": diagnoses,
        "seconds": round(time.perf_counter() - started, 2),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime", type=int, default=2)
    parser.add_argument("--generator-dim", type=int, default=4,
                        help="max total dimension of base generators M")
    parser.add_argument("--module-cap", type=int, default=40)
    parser.add_argument("--closure-cap", type=int, default=400)
    parser.add_argument("--type-bound", type=int, default=80)
    parser.add_argument("--tau-depth", type=int, default=2)
    parser.add_argument("--relation-cap", type=int, default=12)
    parser.add_argument("--bases", type=str, default="")
    parser.add_argument("--generator-start", type=int, default=0)
    parser.add_argument("--generator-limit", type=int, default=None)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    results = []
    catalog = base_catalog(args.prime)
    if args.bases:
        wanted = set(args.bases.split(","))
        catalog = {k: v for k, v in catalog.items() if k in wanted}
    for base_name, base in catalog.items():
        quotient = as_quotient(base)
        dim = int(quotient.dimension())
        projs = quotient.indecomposable_projectives()
        selfinj = all(p.is_injective for p in projs)
        print(f"== base {base_name}: dim {dim}, simples "
              f"{len(quotient.simple_modules())}, self-injective {selfinj}",
              flush=True)
        if not selfinj:
            print(f"   skipped: base not self-injective", flush=True)
            continue
        modules = qpa.QuiverAlgebra.from_quotient_algebra(
            quotient).all_indec_modules_of_length_at_most(args.generator_dim)
        generators = [m for m in modules if not m.is_projective]
        stop = (
            None
            if args.generator_limit is None
            else args.generator_start + args.generator_limit
        )
        indexed_generators = list(enumerate(generators))[
            args.generator_start:stop
        ]
        print(f"   {len(generators)} generator candidates (dim <= "
              f"{args.generator_dim}); testing {len(indexed_generators)} "
              f"from index {args.generator_start}", flush=True)
        for m_index, M in indexed_generators:
            print(
                f"   starting M{m_index}(dv={list(M.dimension_vector)})",
                flush=True,
            )
            result = run_host(base_name, quotient, M, m_index, args)
            results.append(result)
            if result.get("status") != "ok":
                print(f"   {result['host']}: {result['status']}", flush=True)
                continue
            flag = " *** WITNESS ***" if result["witness_pairs"] else ""
            print(f"   {result['host']}: host-dim {result['host_dimension']}"
                  f" proj-inj {result['proj_inj']}/{result['rank']}"
                  f" certified {sorted(result['certified'])}"
                  f" pairs {result['witness_pairs']}{flag}"
                  f" [{result['seconds']}s]", flush=True)
            for d in result["blocked_diagnoses"]:
                print(f"      blocked {d['pair']}: {d['profile']}", flush=True)
    if args.output:
        args.output.write_text(json.dumps(
            {"engine": "qpa-rust Python binding", "prime": args.prime,
             "module_side": "right", "results": results},
            indent=2, sort_keys=True))
        print(f"wrote {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
