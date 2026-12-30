#!/usr/bin/env python3
"""Exact capacity census for the two leading remaining profile-D strata."""

from __future__ import annotations

import argparse
import collections
import concurrent.futures
import json
import os
import shlex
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


HERE = Path(__file__).resolve().parent
CONTEXT = GF2BipartiteCubicLineContext((2, 4))
X = gf2_standard_basis(2)
A = (1,)
STRATA = {
    "e2-f2-ea1-s0-r6": {
        "invariants": (2, 2, 1, 0, 6),
        "expected_types": 15,
    },
    "e2-f3-ea0-s0-r7": {
        "invariants": (2, 3, 0, 0, 7),
        "expected_types": 70,
    },
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stratum", choices=tuple(STRATA), required=True)
    parser.add_argument(
        "--cubic",
        type=Path,
        default=(
            ROOT
            / "data/cartan-determinant-counterexample/"
            "rank-two-dimension31-profile-d-gf2-cubic-types.json"
        ),
    )
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--limit-types", type=int, default=None)
    parser.add_argument(
        "--workers",
        type=int,
        default=min(8, os.cpu_count() or 1),
    )
    return parser.parse_args()


def enumerate_type(task: dict[str, object]) -> dict[str, object]:
    started = time.perf_counter()
    cubic_row = task["cubic_row"]
    invariants = tuple(int(value) for value in task["invariants"])
    q_value = int(cubic_row["q"])
    e_rank, f_rank, _e_a_rank, _intersection_rank, forced_rank = invariants
    e_support, f_support = CONTEXT.q_supports(q_value)
    if (len(e_support), len(f_support)) != (e_rank, f_rank):
        raise RuntimeError("cubic support ranks changed")
    forced = gf2_canonical_basis(
        (
            *gf2_tensor_subspace(A, f_support, 8),
            *gf2_tensor_subspace(e_support, X, 2),
        )
    )
    if len(forced) != forced_rank:
        raise RuntimeError("forced cubic rank changed")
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
    expected_e = gf2_subspace_count(8 - e_rank, 4 - e_rank)
    expected_f = gf2_subspace_count(8 - f_rank, 6 - f_rank)
    if (len(e_spaces), len(f_spaces)) != (expected_e, expected_f):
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
        if e_index % 200 == 0 or e_index == len(e_spaces):
            print(
                json.dumps(
                    {
                        "q": q_value,
                        "completed_e_spaces": e_index,
                        "total_e_spaces": len(e_spaces),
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
    configuration = STRATA[args.stratum]
    invariants = tuple(configuration["invariants"])
    expected_types = int(configuration["expected_types"])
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
        == invariants
    ]
    if len(selected) != expected_types:
        raise RuntimeError("the expected cubic orbit count changed")
    complete = (
        args.limit_types is None or args.limit_types >= len(selected)
    )
    if args.limit_types is not None:
        selected = selected[: args.limit_types]
    tasks = [
        {"cubic_row": cubic_row, "invariants": invariants}
        for cubic_row in selected
    ]
    if args.workers == 1:
        rows = [enumerate_type(task) for task in tasks]
    else:
        with concurrent.futures.ProcessPoolExecutor(
            max_workers=min(args.workers, len(tasks))
        ) as executor:
            rows = list(executor.map(enumerate_type, tasks))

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
    expected_raw_per_type = (
        gf2_subspace_count(8 - invariants[0], 4 - invariants[0])
        * gf2_subspace_count(8 - invariants[1], 6 - invariants[1])
    )
    if complete and counts["raw_quadratic_pairs"] != (
        expected_types * expected_raw_per_type
    ):
        raise RuntimeError("raw quadratic-pair count changed")
    result = {
        "schema": f"rank2-d31-profile-d-{args.stratum}-capacity-v1",
        "status": "verified-computationally",
        "invariant_stratum": list(invariants),
        "field": "GF(2)",
        "profile": {
            "cartan": [[6, 5], [11, 9]],
            "arrows": [2, 4],
            "layers": [[2, 4], [4, 6], [7, 1], [1, 2], [2, 0]],
            "fixed_a": 1,
        },
        "cubic_invariants": {
            "e_rank": invariants[0],
            "f_rank": invariants[1],
            "e_a_rank": invariants[2],
            "intersection_rank": invariants[3],
            "forced_p_rank": invariants[4],
        },
        "workers": args.workers,
        "counts": counts,
        "rows": rows,
        "runtime_seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(counts, indent=2))
    print(json.dumps({"runtime_seconds": result["runtime_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
