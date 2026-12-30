#!/usr/bin/env python3
"""Search gldim-2 two-vertex full-kill algebras for a 3-summand witness.

Family ``B(p,q)``: quiver with arrows ``f_1..f_p: v1 -> v2`` and
``g_1..g_q: v2 -> v1``; the ideal kills every length-2 path through vertex 2
returning to vertex 1 (all ``f_i g_j``).  Then one simple has projective
dimension 1, the other 2, so the algebra has global dimension 2 and every
module is self-orthogonality-checkable in finitely many degrees.  The target
is a basic self-orthogonal module with three indecomposable summands, which
would refute the boundedness conjecture (Enomoto, arXiv:2301.13498v2).
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
import time
from importlib.metadata import version
from pathlib import Path

import qpa

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.boundedness_qpa import (  # noqa: E402
    SyzygyClosureCheck,
    mutually_orthogonal,
    self_orthogonal_closure,
)


def build_algebra(field_order: int, p: int, q: int) -> qpa.QuiverAlgebra:
    field = qpa.Field.prime(field_order)
    forward = [("v1", "v2", f"f{i}") for i in range(1, p + 1)]
    backward = [("v2", "v1", f"g{j}") for j in range(1, q + 1)]
    quiver = qpa.Quiver(["v1", "v2"], forward + backward)
    parent = qpa.PathAlgebra(field, quiver)
    relations = [
        parent.generator(f"f{i}") * parent.generator(f"g{j}")
        for i in range(1, p + 1)
        for j in range(1, q + 1)
    ]
    quotient = parent.quotient(relations)
    expected = 2 + p + q + p * q
    if quotient.dimension() != str(expected):
        raise RuntimeError(
            f"B({p},{q}): expected dimension {expected}, got {quotient.dimension()}"
        )
    return qpa.QuiverAlgebra.from_quotient_algebra(quotient)


def projective_dimension(module: qpa.MatrixModule, bound: int) -> int | None:
    """Length of the minimal projective resolution, or None if it exceeds bound."""
    current = module
    for step in range(bound + 1):
        if current.is_zero:
            return step - 1 if step > 0 else 0
        syzygy = current.first_syzygy()
        if syzygy.is_zero:
            return step
        current = syzygy
    return None


def check_global_dimension_two(algebra: qpa.QuiverAlgebra) -> None:
    simples = algebra.all_indec_modules_of_length_at_most(1)
    if len(simples) != 2:
        raise RuntimeError(f"expected 2 simples, found {len(simples)}")
    pds = sorted(
        pd for pd in (projective_dimension(s, 8) for s in simples) if pd is not None
    )
    if len(pds) != 2 or max(pds) != 2:
        raise RuntimeError(f"expected global dimension 2, simple pds {pds}")


def run_family(
    field_order: int, p: int, q: int, max_dim: int, type_bound: int
) -> dict:
    algebra = build_algebra(field_order, p, q)
    check_global_dimension_two(algebra)
    started = time.perf_counter()
    modules = algebra.all_indec_modules_of_length_at_most(max_dim)
    enumeration_seconds = time.perf_counter() - started

    closures: dict[int, SyzygyClosureCheck] = {}
    dimension_vectors: dict[int, list[int]] = {}
    pds: dict[int, int | None] = {}
    unresolved = 0
    for index, module in enumerate(modules):
        closure = self_orthogonal_closure(module, type_bound)
        if closure.status == "certified":
            closures[index] = closure
            dimension_vectors[index] = list(module.dimension_vector)
            pds[index] = projective_dimension(module, 8)
        elif closure.status == "unresolved":
            unresolved += 1

    certified = sorted(closures)
    pairs: set[tuple[int, int]] = set()
    for a, b in itertools.combinations(certified, 2):
        if mutually_orthogonal(modules[a], closures[a], modules[b], closures[b]):
            pairs.add((a, b))

    triangles = [
        (a, b, c)
        for a, b, c in itertools.combinations(certified, 3)
        if (a, b) in pairs and (a, c) in pairs and (b, c) in pairs
    ]

    return {
        "family": f"B({p},{q})",
        "p": p,
        "q": q,
        "field": f"GF({field_order})",
        "algebra_dimension": 2 + p + q + p * q,
        "max_module_dimension": max_dim,
        "indecomposables": len(modules),
        "self_orthogonal": len(certified),
        "unresolved": unresolved,
        "self_orthogonal_detail": [
            {
                "index": index,
                "dimension_vector": dimension_vectors[index],
                "projective_dimension": pds[index],
            }
            for index in certified
        ],
        "compatible_pairs": sorted(pairs),
        "compatible_triangles": triangles,
        "enumeration_seconds": round(enumeration_seconds, 3),
        "total_seconds": round(time.perf_counter() - started, 3),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--field", type=int, default=2)
    parser.add_argument(
        "--families",
        type=str,
        default="1,1;2,1;3,1;2,2",
        help="semicolon-separated p,q pairs",
    )
    parser.add_argument("--max-module-dimension", type=int, default=6)
    parser.add_argument("--syzygy-type-bound", type=int, default=64)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    families = [
        tuple(int(part) for part in chunk.split(","))
        for chunk in args.families.split(";")
    ]
    results = []
    for p, q in families:
        result = run_family(
            args.field, p, q, args.max_module_dimension, args.syzygy_type_bound
        )
        results.append(result)
        print(
            f"B({p},{q}) dim={result['algebra_dimension']}"
            f" indec={result['indecomposables']}"
            f" self-orth={result['self_orthogonal']}"
            f" pairs={len(result['compatible_pairs'])}"
            f" TRIANGLES={len(result['compatible_triangles'])}"
            f" unresolved={result['unresolved']}"
            f" [{result['total_seconds']}s]",
            flush=True,
        )

    payload = {
        "engine": "qpa-rust Python binding",
        "engine_version": version("qpa-rust"),
        "side": "right",
        "convention": "arrow composition left-to-right; relations f_i*g_j",
        "results": results,
    }
    if args.output:
        args.output.write_text(json.dumps(payload, indent=2, sort_keys=True))
    else:
        print(json.dumps(payload, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
