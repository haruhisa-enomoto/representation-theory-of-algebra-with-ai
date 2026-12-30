#!/usr/bin/env python3
"""Hunt self-orthogonal pairs of non-projectives over gendo-quantum algebras.

By the projective-injective reduction (`boundedness-counterexample-claude:8`),
over a 2-simple algebra with an indecomposable projective-injective `Q`, any
self-orthogonal pair of non-projective modules completes to a witness
`Q ⊕ W_1 ⊕ W_2` for the boundedness conjecture.  By the tensor-splitting
reduction (claim 6), even a single non-projective self-orthogonal module
with exotic endomorphism residue would suffice via the tensor square.

Hosts: `A = End_Λ(Λ ⊕ G)` for the quantum exterior algebra
`Λ = k<x,y>/(x^2, y^2, xy + q yx)` over a prime field, with `q` of small
multiplicative order (finite syzygy orbits, certifiable closures) and
generators `G` among: the simple, rank-1 modules, `rad Λ`, `Λ/soc`.

For each host: enumerate indecomposables to the dimension bound, certify
all-degree self-orthogonality by syzygy closure, record End-residue
degrees, and search compatible pairs among non-projectives.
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
    SyzygyClosureCheck,
    mutually_orthogonal,
    self_orthogonal_closure,
)


def build_base(prime: int, q_value: int):
    field = qpa.Field.prime(prime)
    quiver = qpa.Quiver(["v"], [("v", "v", "x"), ("v", "v", "y")])
    parent = qpa.PathAlgebra(field, quiver)
    x, y = parent.generator("x"), parent.generator("y")
    q = field.element(q_value, 1)
    quotient = parent.quotient([x * x, y * y, (x * y) + (y * x).scale_left(q)])
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    return field, quotient, algebra


def generator_module(field, quotient, algebra, name: str):
    P = quotient.indecomposable_projectives()[0]
    if name == "simple":
        return quotient.simple_modules()[0]
    if name == "rad":
        return P.radical()
    if name == "cosoc":
        return P.socle_inclusion().cokernel()
    if name.startswith("rank1:"):
        alpha = int(name.split(":")[1])
        S = lambda v: field.element(v, 1)
        return algebra.right_module_over_path_algebra_with_dimensions(
            [2],
            [("x", [[S(0), S(alpha)], [S(0), S(0)]]),
             ("y", [[S(0), S(1)], [S(0), S(0)]])],
        )
    raise ValueError(f"unknown generator {name}")


def run_host(prime: int, q_value: int, gen_name: str, max_dim: int,
             type_bound: int, conversion_bound: int) -> dict:
    field, quotient, algebra = build_base(prime, q_value)
    P = quotient.indecomposable_projectives()[0]
    G = generator_module(field, quotient, algebra, gen_name)
    converted = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
        [P, G], conversion_bound
    )
    if converted.relations_may_be_incomplete:
        raise RuntimeError("gendo relation search incomplete; raise the bound")
    A = converted.algebra
    QA = A.quotient_algebra
    projectives = QA.indecomposable_projectives()
    proj_inj = [i for i, p in enumerate(projectives) if p.is_injective]

    started = time.perf_counter()
    modules = A.all_indec_modules_of_length_at_most(max_dim)
    enumeration_seconds = round(time.perf_counter() - started, 3)

    certified: dict[int, SyzygyClosureCheck] = {}
    residues: dict[int, int] = {}
    for index, module in enumerate(modules):
        closure = self_orthogonal_closure(module, type_bound)
        if closure.status == "certified":
            certified[index] = closure
            endo = module.endomorphism_algebra()
            residues[index] = endo.dimension - len(endo.radical_basis_matrices)

    order = sorted(certified)
    nonproj = [i for i in order if not modules[i].is_projective]
    pairs = []
    witness_pairs = []
    for a, b in itertools.combinations(order, 2):
        if mutually_orthogonal(modules[a], certified[a], modules[b], certified[b]):
            record = (a, b, modules[a].is_projective, modules[b].is_projective)
            pairs.append(record)
            if not record[2] and not record[3]:
                witness_pairs.append(record)

    return {
        "host": f"End(L+{gen_name}) GF({prime}) q={q_value}",
        "gendo_dimension": int(QA.dimension()),
        "projective_dimvecs": [list(p.dimension_vector) for p in projectives],
        "projective_injectives": proj_inj,
        "max_module_dimension": max_dim,
        "indecomposables": len(modules),
        "enumeration_seconds": enumeration_seconds,
        "certified": [
            {"index": i, "dimvec": list(modules[i].dimension_vector),
             "projective": modules[i].is_projective,
             "end_residue": residues[i]}
            for i in order
        ],
        "certified_nonprojective": nonproj,
        "exotic_nonprojective": [
            i for i in nonproj if residues[i] > 1
        ],
        "compatible_pairs": pairs,
        "witness_pairs": witness_pairs,
        "seconds": round(time.perf_counter() - started, 3),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime", type=int, default=13)
    parser.add_argument("--q", type=int, default=3)
    parser.add_argument("--generators", type=str, default="simple;rad;cosoc;rank1:1")
    parser.add_argument("--max-module-dimension", type=int, default=4)
    parser.add_argument("--syzygy-type-bound", type=int, default=150)
    parser.add_argument("--conversion-bound", type=int, default=10)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    results = []
    for gen_name in args.generators.split(";"):
        result = run_host(args.prime, args.q, gen_name,
                          args.max_module_dimension, args.syzygy_type_bound,
                          args.conversion_bound)
        results.append(result)
        print(
            f"{result['host']}: dim={result['gendo_dimension']}"
            f" indec={result['indecomposables']}"
            f" certified={len(result['certified'])}"
            f" nonproj={len(result['certified_nonprojective'])}"
            f" EXOTIC={len(result['exotic_nonprojective'])}"
            f" pairs={len(result['compatible_pairs'])}"
            f" WITNESS-PAIRS={len(result['witness_pairs'])}"
            f" [{result['seconds']}s]",
            flush=True,
        )
    if args.output:
        args.output.write_text(json.dumps(
            {"engine": "qpa-rust Python binding", "side": "right",
             "results": results}, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
