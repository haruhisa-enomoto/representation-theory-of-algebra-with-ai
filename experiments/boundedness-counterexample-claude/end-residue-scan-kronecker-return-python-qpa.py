#!/usr/bin/env python3
"""Scan self-orthogonal modules for exotic endomorphism residue fields.

Motivation: by the tensor-splitting reduction
(`boundedness-counterexample-claude:6`), a self-orthogonal pair `(U_1,U_2)`
over a split 2-simple algebra in which some `End(U_r)/rad` is a proper field
extension of the base field already yields a boundedness-conjecture witness
over `A ⊗ A`.  Over a split local algebra a single self-orthogonal
indecomposable with exotic End-residue suffices.  No prior search recorded
this invariant.

This program re-enumerates the sixteen monomial Kronecker-return masks of
`boundedness-counterexample:6` (quiver `a,b: 1 -> 2`, `c: 2 -> 1`; kill all
cubic paths and a subset `S` of `{ac, bc, ca, cb}`) over GF(2) through a
configurable module dimension, certifies all-degree self-orthogonality by
finite syzygy closure, and reports `dim End`, `dim rad End`, and the residue
degree for every certified module, plus the pair criterion
`sum_{r,s} gcd(e_r, e_s) > 4` for every compatible pair.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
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

MASK_PATHS = ["ac", "bc", "ca", "cb"]


def build_mask_algebra(mask: int):
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(
        ["v1", "v2"],
        [("v1", "v2", "a"), ("v1", "v2", "b"), ("v2", "v1", "c")],
    )
    parent = qpa.PathAlgebra(field, quiver)
    a, b, c = (parent.generator(n) for n in "abc")
    words = {"ac": a * c, "bc": b * c, "ca": c * a, "cb": c * b}
    relations = [
        # all cubic paths
        a * c * a, a * c * b, b * c * a, b * c * b, c * a * c, c * b * c,
    ]
    for i, name in enumerate(MASK_PATHS):
        if mask & (1 << i):
            relations.append(words[name])
    quotient = parent.quotient(relations)
    return qpa.QuiverAlgebra.from_quotient_algebra(quotient)


def residue_degree(module: qpa.MatrixModule) -> tuple[int, int, int]:
    endo = module.endomorphism_algebra()
    end_dim = endo.dimension
    rad_dim = len(endo.radical_basis_matrices)
    return end_dim, rad_dim, end_dim - rad_dim


def run_mask(mask: int, max_dim: int, type_bound: int) -> dict:
    algebra = build_mask_algebra(mask)
    started = time.perf_counter()
    modules = algebra.all_indec_modules_of_length_at_most(max_dim)
    certified: dict[int, SyzygyClosureCheck] = {}
    residues = {}
    for index, module in enumerate(modules):
        closure = self_orthogonal_closure(module, type_bound)
        if closure.status == "certified":
            certified[index] = closure
            residues[index] = residue_degree(module)

    exotic = {i: r for i, r in residues.items() if r[2] > 1}
    pairs = []
    witness_pairs = []
    order = sorted(certified)
    for x, y in itertools.combinations(order, 2):
        if mutually_orthogonal(modules[x], certified[x], modules[y], certified[y]):
            ex, ey = residues[x][2], residues[y][2]
            total = math.gcd(ex, ex) + 2 * math.gcd(ex, ey) + math.gcd(ey, ey)
            pairs.append((x, y, ex, ey, total))
            if total > 4:
                witness_pairs.append((x, y, ex, ey, total))

    return {
        "mask": mask,
        "mask_relations": [MASK_PATHS[i] for i in range(4) if mask & (1 << i)],
        "indecomposables": len(modules),
        "self_orthogonal": len(certified),
        "residue_degrees": {
            str(i): {"dimvec": list(modules[i].dimension_vector),
                     "end": residues[i][0], "rad": residues[i][1],
                     "residue": residues[i][2]}
            for i in order
        },
        "exotic_residues": {str(i): residues[i] for i in exotic},
        "compatible_pairs": pairs,
        "witness_pairs": witness_pairs,
        "seconds": round(time.perf_counter() - started, 3),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-module-dimension", type=int, default=6)
    parser.add_argument("--syzygy-type-bound", type=int, default=128)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    results = []
    exotic_total = 0
    witness_total = 0
    for mask in range(16):
        result = run_mask(mask, args.max_module_dimension, args.syzygy_type_bound)
        results.append(result)
        exotic_total += len(result["exotic_residues"])
        witness_total += len(result["witness_pairs"])
        print(
            f"mask={mask:02d} rel={','.join(result['mask_relations']) or '-'}"
            f" indec={result['indecomposables']}"
            f" self-orth={result['self_orthogonal']}"
            f" pairs={len(result['compatible_pairs'])}"
            f" EXOTIC={len(result['exotic_residues'])}"
            f" WITNESS-PAIRS={len(result['witness_pairs'])}"
            f" [{result['seconds']}s]",
            flush=True,
        )
    print(f"TOTAL exotic residues: {exotic_total}, witness pairs: {witness_total}")
    if args.output:
        args.output.write_text(json.dumps(
            {"engine": "qpa-rust Python binding", "field": "GF(2)",
             "side": "right", "results": results}, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
