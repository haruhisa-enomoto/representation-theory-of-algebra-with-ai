#!/usr/bin/env python3
"""Verify the folded-diamond seed and optionally enumerate one baseline."""

from __future__ import annotations

import argparse
import itertools
import json
import sys
import time
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.boundedness_qpa import self_orthogonal_closure  # noqa: E402


def rref_masks(rows):
    rows = [row for row in rows if row]
    pivot_row = 0
    for bit in range(4):
        position = next(
            (index for index in range(pivot_row, len(rows)) if rows[index] >> bit & 1),
            None,
        )
        if position is None:
            continue
        rows[pivot_row], rows[position] = rows[position], rows[pivot_row]
        for index in range(len(rows)):
            if index != pivot_row and rows[index] >> bit & 1:
                rows[index] ^= rows[pivot_row]
        pivot_row += 1
    return tuple(rows[:pivot_row])


def all_subspaces():
    spaces = {()}
    nonzero = range(1, 16)
    for size in range(1, 5):
        for rows in itertools.combinations(nonzero, size):
            spaces.add(rref_masks(rows))
    return sorted(spaces, key=lambda basis: (len(basis), basis))


def relation(paths, mask):
    result = None
    for index, path in enumerate(paths):
        if mask >> index & 1:
            result = path if result is None else result + path
    return result


def build(opposite_basis):
    field = qpa.Field.prime(2)
    parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            ["x", "y"],
            [
                ("x", "y", "a"),
                ("x", "y", "b"),
                ("y", "x", "c"),
                ("y", "x", "d"),
            ],
        ),
    )
    a, b, c, d = (parent.generator(name) for name in "abcd")
    cubics = [
        first * second * third
        for first in (a, b)
        for second in (c, d)
        for third in (a, b)
    ] + [
        first * second * third
        for first in (c, d)
        for second in (a, b)
        for third in (c, d)
    ]
    opposite_paths = [c * a, c * b, d * a, d * b]
    algebra = parent.quotient(
        [
            a * d - b * c,
            b * d + b * c + a * c,
            *(relation(opposite_paths, mask) for mask in opposite_basis),
            *cubics,
        ]
    )
    identity = [[1, 0], [0, 1]]
    companion = [[0, 1], [1, 1]]
    zero = [[0, 0], [0, 0]]
    module = algebra.module_from_integer_matrices(
        [4, 2],
        [
            ("a", identity + zero),
            ("b", companion + zero),
            ("c", [[0, 0, 1, 0], [0, 0, 0, 1]]),
            ("d", [[0, 0, 0, 1], [0, 0, 1, 1]]),
        ],
    )
    return algebra, module


def end_data(module):
    end = module.endomorphism_algebra()
    radical = len(end.radical_basis_matrices)
    return [end.dimension, radical, end.dimension - radical]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--enumerate-bound", type=int, default=0)
    args = parser.parse_args()
    if args.enumerate_bound < 0:
        parser.error("--enumerate-bound must be nonnegative")
    started = time.perf_counter()
    rows = []
    candidates = []
    spaces = all_subspaces()
    print(f"{len(spaces)} subspaces", flush=True)
    for position, basis in enumerate(spaces):
        algebra, module = build(basis)
        ext1 = module.ext1(module).dimension
        ext2 = None
        if ext1 == 0:
            ext2 = module.first_syzygy().ext1(module).dimension
        row = {
            "basis_masks": basis,
            "relation_dimension": len(basis),
            "algebra_dimension": int(algebra.dimension()),
            "ext1": ext1,
            "ext2": ext2,
        }
        rows.append(row)
        if ext1 == 0 and ext2 == 0:
            closure = self_orthogonal_closure(module, 100, 600)
            row["endomorphism"] = end_data(module)
            row["closure_status"] = closure.status
            row["closure_types"] = [item.dimension_vector for item in closure.types]
            candidates.append(row)
            print("CANDIDATE " + json.dumps(row, sort_keys=True), flush=True)
        if (position + 1) % 10 == 0:
            print(f"{position + 1}/{len(spaces)}", flush=True)
    baseline_algebra, baseline_seed = build(())
    baseline = {
        "algebra_dimension": int(baseline_algebra.dimension()),
        "seed_dimension_vector": baseline_seed.dimension_vector,
        "seed_indecomposable": baseline_seed.is_indecomposable,
        "seed_projective": baseline_seed.is_projective,
        "seed_injective": baseline_seed.is_injective,
        "seed_endomorphism": end_data(baseline_seed),
        "seed_ext1": baseline_seed.ext1(baseline_seed).dimension,
        "seed_ext2": baseline_seed.first_syzygy().ext1(baseline_seed).dimension,
    }
    enumeration = None
    if args.enumerate_bound:
        enumeration_started = time.perf_counter()
        quiver_algebra = qpa.QuiverAlgebra.from_quotient_algebra(baseline_algebra)
        modules = quiver_algebra.all_indec_modules_of_length_at_most(
            args.enumerate_bound
        )
        print(f"enumerated {len(modules)} modules", flush=True)
        rigid = []
        for position, module in enumerate(modules):
            if module.ext1(module).dimension:
                continue
            closure = self_orthogonal_closure(module, 128, 512)
            rigid.append(
                {
                    "position": position,
                    "dimension_vector": module.dimension_vector,
                    "projective": module.is_projective,
                    "injective": module.is_injective,
                    "endomorphism": end_data(module),
                    "closure_status": closure.status,
                    "closure_type_dimension_vectors": [
                        item.dimension_vector for item in closure.types
                    ],
                }
            )
        enumeration = {
            "module_dimension_bound": args.enumerate_bound,
            "indecomposables": len(modules),
            "ext1_rigid": len(rigid),
            "self_orthogonal": sum(
                row["closure_status"] == "certified" for row in rigid
            ),
            "rigid_rows": rigid,
            "enumeration_seconds": round(
                time.perf_counter() - enumeration_started, 3
            ),
        }
    result = {
        "field": "GF(2)",
        "module_side": "right",
        "rank": 2,
        "presentation": {
            "arrows": ["a,b:x->y", "c,d:y->x"],
            "fixed_relations": [
                "ad-bc",
                "bd+bc+ac",
                "all paths of length three",
            ],
        },
        "quadratic_path_order": ["ca", "cb", "da", "db"],
        "baseline": baseline,
        "rows": rows,
        "candidates": candidates,
        "baseline_enumeration": enumeration,
        "seconds": round(time.perf_counter() - started, 3),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
