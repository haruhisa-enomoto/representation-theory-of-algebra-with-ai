#!/usr/bin/env python3
"""Exact capacity census for the eight-type e2/f2/e_a1/s1 stratum."""

from __future__ import annotations

import argparse
import collections
import concurrent.futures
import json
import os
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    GF2BipartiteCubicLineContext,
    gf2_canonical_basis,
    gf2_is_subspace,
    gf2_standard_basis,
    gf2_subspace_count,
    gf2_subspaces_containing,
    gf2_tensor_subspace,
)


DATA = ROOT / "data/cartan-determinant-counterexample"
CONTEXT = GF2BipartiteCubicLineContext((2, 4))
X = gf2_standard_basis(2)
A = (1,)
INVARIANTS = (2, 2, 1, 1, 5)
EXPECTED_TYPES = 8


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--cubic",
        type=Path,
        default=(
            ROOT
            / "data/cartan-determinant-counterexample/"
            "rank-two-dimension31-profile-d-gf2-cubic-types.json"
        ),
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=(
            DATA
            / "rank-two-dimension31-profile-d-e2-f2-ea1-s1-r5-gf2-"
            "capacity.json"
        ),
    )
    parser.add_argument("--limit-types", type=int, default=None)
    parser.add_argument(
        "--workers",
        type=int,
        default=min(EXPECTED_TYPES, os.cpu_count() or 1),
    )
    return parser.parse_args()


def enumerate_type(cubic_row: dict[str, object]) -> dict[str, object]:
    started = time.perf_counter()
    q_value = int(cubic_row["q"])
    e_support, f_support = CONTEXT.q_supports(q_value)
    forced = gf2_canonical_basis(
        (
            *gf2_tensor_subspace(A, f_support, 8),
            *gf2_tensor_subspace(e_support, X, 2),
        )
    )
    if len(forced) != 5:
        raise RuntimeError("forced cubic space is not five-dimensional")
    e_spaces = gf2_subspaces_containing(
        CONTEXT.full_quadratic,
        e_support,
        4,
    )
    f_spaces = gf2_subspaces_containing(
        CONTEXT.full_quadratic,
        f_support,
        6,
    )
    if (len(e_spaces), len(f_spaces)) != (651, 651):
        raise RuntimeError("quadratic choice count changed")

    universal_dimensions: collections.Counter[int] = collections.Counter()
    extension_fibers: collections.Counter[int] = collections.Counter()
    containing_count = 0
    valid_rows = []
    homogeneous_flags = 0
    for e_index, e_space in enumerate(e_spaces, start=1):
        for f_space in f_spaces:
            universal = CONTEXT.universal_start0_cubic_basis(e_space, f_space)
            if not gf2_is_subspace(forced, universal):
                continue
            containing_count += 1
            universal_dimensions[len(universal)] += 1
            relative_ambient = len(universal) - len(forced)
            relative_target = 7 - len(forced)
            fiber_size = (
                gf2_subspace_count(relative_ambient, relative_target)
                if relative_target <= relative_ambient
                else 0
            )
            extension_fibers[fiber_size] += 1
            homogeneous_flags += fiber_size
            if fiber_size:
                valid_rows.append(
                    {
                        "e_space": list(e_space),
                        "f_space": list(f_space),
                        "universal_space": list(universal),
                        "universal_dimension": len(universal),
                        "seven_plane_extensions": fiber_size,
                    }
                )
        if e_index % 100 == 0 or e_index == len(e_spaces):
            print(
                json.dumps(
                    {
                        "q": q_value,
                        "completed_e_spaces": e_index,
                        "total_e_spaces": len(e_spaces),
                        "pairs_containing_forced": containing_count,
                        "capacity_valid_pairs": len(valid_rows),
                        "homogeneous_flags": homogeneous_flags,
                        "elapsed_seconds": time.perf_counter() - started,
                    }
                ),
                flush=True,
            )
    return {
        "q": q_value,
        "cubic_orbit_size": int(cubic_row["orbit_size"]),
        "e_support": list(e_support),
        "f_support": list(f_support),
        "forced_p_space": list(forced),
        "raw_e_choices": len(e_spaces),
        "raw_f_choices": len(f_spaces),
        "raw_quadratic_pairs": len(e_spaces) * len(f_spaces),
        "pairs_whose_universal_space_contains_forced": containing_count,
        "universal_dimension_distribution": {
            str(dimension): count
            for dimension, count in sorted(universal_dimensions.items())
        },
        "seven_plane_extension_count_distribution": {
            str(size): count
            for size, count in sorted(extension_fibers.items())
        },
        "capacity_valid_pairs": len(valid_rows),
        "homogeneous_flags": homogeneous_flags,
        "capacity_valid_rows": valid_rows,
        "runtime_seconds": time.perf_counter() - started,
    }


def main() -> None:
    args = parse_args()
    if args.workers < 1:
        raise ValueError("workers must be positive")
    if args.limit_types is not None and args.limit_types < 1:
        raise ValueError("limit-types must be positive")
    started = time.perf_counter()
    cubic = json.loads(args.cubic.read_text())
    selected = [
        row
        for row in cubic["representatives"]
        if (
            row["e_rank"],
            row["f_rank"],
            row["e_a_rank"],
            row["intersection_rank"],
            row["forced_p_rank"],
        )
        == INVARIANTS
    ]
    if len(selected) != EXPECTED_TYPES:
        raise RuntimeError("the expected eight cubic orbits changed")
    complete = (
        args.limit_types is None or args.limit_types >= len(selected)
    )
    if args.limit_types is not None:
        selected = selected[: args.limit_types]

    if args.workers == 1:
        rows = [enumerate_type(cubic_row) for cubic_row in selected]
    else:
        with concurrent.futures.ProcessPoolExecutor(
            max_workers=min(args.workers, len(selected))
        ) as executor:
            rows = list(executor.map(enumerate_type, selected))
    counts = {
        "complete_invariant_stratum": complete,
        "cubic_orbits": len(rows),
        "raw_quadratic_pairs": sum(
            int(row["raw_quadratic_pairs"]) for row in rows
        ),
        "pairs_whose_universal_space_contains_forced": sum(
            int(row["pairs_whose_universal_space_contains_forced"])
            for row in rows
        ),
        "capacity_valid_pairs": sum(
            int(row["capacity_valid_pairs"]) for row in rows
        ),
        "homogeneous_flags": sum(
            int(row["homogeneous_flags"]) for row in rows
        ),
    }
    if complete and counts["raw_quadratic_pairs"] != 3_390_408:
        raise RuntimeError("raw quadratic-pair count changed")
    result = {
        "schema": "rank2-d31-profile-d-e2-f2-ea1-s1-r5-capacity-v1",
        "status": "verified-computationally",
        "invariant_stratum": list(INVARIANTS),
        "field": "GF(2)",
        "profile": {
            "cartan": [[6, 5], [11, 9]],
            "arrows": [2, 4],
            "layers": [[2, 4], [4, 6], [7, 1], [1, 2], [2, 0]],
            "fixed_a": 1,
        },
        "cubic_invariants": {
            "e_rank": 2,
            "f_rank": 2,
            "e_a_rank": 1,
            "intersection_rank": 1,
            "forced_p_rank": 5,
        },
        "workers": args.workers,
        "counts": counts,
        "rows": rows,
        "runtime_seconds": time.perf_counter() - started,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(counts, indent=2))
    print(json.dumps({"runtime_seconds": result["runtime_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
