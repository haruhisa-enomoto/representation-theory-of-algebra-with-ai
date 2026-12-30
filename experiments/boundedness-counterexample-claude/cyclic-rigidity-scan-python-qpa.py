#!/usr/bin/env python3
"""Cyclic-obstruction conjecture scan over the subspace-algebra family.

Conjecture (noncommutative Jothilingam, split local case): over a split
local f.d. algebra, every cyclic non-projective module N = Lambda/I has
Ext^1(N, N) != 0.  Commutatively this is Jothilingam's theorem.  If it
holds for the GF(4)-hosts, every GF(4)-Loewy shape with top layer 1
dies at ALL dimensions and the dim-10 exotic stratum reduces to
top->=2 shapes.

Over GF(2) everything is finite: build the regular module of each of
the 21 canonical cutoff-c subspace algebras from its canonical basis
(checked constructor), enumerate ALL right ideals (all_submodules of
the regular module), form each cyclic quotient as the cokernel of the
inclusion, and measure Ext^1(N, N).  Any zero is a counterexample to
the conjecture and is reported loudly.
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
    "exotic_hunt",
    Path(__file__).with_name("exotic-rigid-local-hunt-python-qpa.py"))
_hunt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_hunt)


def regular_module(alg):
    basis = alg.canonical_basis()
    n = len(basis)
    key = {tuple(b.external_representation[0][0]): i
           for i, b in enumerate(basis)}
    mats = []
    for gname in "xy":
        g = alg.generator(gname)
        M = [[0] * n for _ in range(n)]
        for i, b in enumerate(basis):
            for path, _coeff in (b * g).external_representation:
                M[i][key[tuple(path)]] = 1
        mats.append((gname, M))
    return alg.module_from_integer_matrices([n], mats)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cutoff", type=int, default=4)
    parser.add_argument("--certify", action="store_true",
                        help="closure-certify rigid quotients and test "
                             "mutual orthogonality (pair = witness)")
    parser.add_argument("--type-bound", type=int, default=80)
    parser.add_argument("--closure-cap", type=int, default=400)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    started = time.perf_counter()
    records = []
    counterexamples = 0
    for index, subspace in enumerate(_hunt.degree_two_subspaces()):
        alg = _hunt.build_algebra(subspace, args.cutoff)
        dim = int(alg.dimension())
        reg = regular_module(alg)
        inclusions = reg.all_submodules().flattened
        tested = 0
        rigid = []
        rigid_mods = []
        min_ext = None
        for inc in inclusions:
            ideal_dim = int(inc.source.dimension)
            if ideal_dim in (0, dim):
                continue
            quotient = inc.cokernel()
            e = quotient.ext1(quotient).dimension
            tested += 1
            min_ext = e if min_ext is None else min(min_ext, e)
            if e == 0:
                rigid.append(int(quotient.dimension))
                rigid_mods.append(quotient)
                counterexamples += 1
                print(f"*** [{index}] RIGID CYCLIC QUOTIENT dim "
                      f"{quotient.dimension} — CONJECTURE COUNTEREXAMPLE "
                      f"***", flush=True)
        certified = []
        cert_info = []
        if args.certify and rigid_mods:
            distinct = []
            for m in rigid_mods:
                if any(m.isomorphic_to(o) for o in distinct):
                    continue
                distinct.append(m)
            for m in distinct:
                closure = self_orthogonal_closure(m, args.type_bound,
                                                  args.closure_cap)
                status = closure.status
                inj = bool(m.is_injective)
                print(f"    [{index}] rigid cyclic dim {m.dimension} "
                      f"closure {status} injective {inj}", flush=True)
                cert_info.append({"dim": int(m.dimension),
                                  "closure": status, "injective": inj})
                if status == "certified":
                    certified.append((m, closure))
            for a in range(len(certified)):
                for b in range(a + 1, len(certified)):
                    ma, ca = certified[a]
                    mb, cb = certified[b]
                    if mutually_orthogonal(ma, ca, mb, cb):
                        print(f"*** [{index}] CERTIFIED ORTHOGONAL CYCLIC "
                              f"PAIR dims {ma.dimension},{mb.dimension} — "
                              f"|U|=2 > 1=|A| BOUNDEDNESS WITNESS ***",
                              flush=True)
        records.append({
            "algebra_index": index, "dimension": dim,
            "proper_ideals": tested, "rigid_quotients": rigid,
            "min_ext1": min_ext, "certify": cert_info,
        })
        print(f"[{index}] dim {dim} ideals {tested} rigid {len(rigid)} "
              f"min-ext1 {min_ext} "
              f"[{round(time.perf_counter() - started, 1)}s]", flush=True)
    total = sum(r["proper_ideals"] for r in records)
    print(f"TOTAL {total} cyclic quotients, {counterexamples} rigid",
          flush=True)
    result = {
        "engine": "qpa-rust Python binding", "prime": 2,
        "module_side": "right", "cutoff": args.cutoff,
        "conjecture": "cyclic non-projective over split local => "
                      "Ext1(N,N) != 0",
        "results": records,
        "total_quotients": total,
        "rigid_found": counterexamples,
        "seconds": round(time.perf_counter() - started, 2),
    }
    if args.output:
        args.output.write_text(json.dumps(result, indent=2, sort_keys=True))
        print(f"wrote {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
