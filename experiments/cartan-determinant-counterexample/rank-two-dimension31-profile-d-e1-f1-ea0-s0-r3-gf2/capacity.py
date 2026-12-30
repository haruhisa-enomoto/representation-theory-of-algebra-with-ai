#!/usr/bin/env python3
"""Exact factorized capacity census for the remaining profile-D strata."""

from __future__ import annotations

import argparse
import collections
import concurrent.futures
import json
import os
import platform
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
    gf2_tensor_factor_supports,
    gf2_tensor_subspace,
)


CONTEXT = GF2BipartiteCubicLineContext((2, 4))
X = gf2_standard_basis(2)
A = (1,)
STRATA = {
    "e2-f2-ea1-s0-r6": ((2, 2, 1, 0, 6), 15),
    "e2-f2-ea0-s0-r6": ((2, 2, 0, 0, 6), 32),
    "e1-f1-ea0-s0-r3": ((1, 1, 0, 0, 3), 2),
    "e1-f1-ea1-s0-r3": ((1, 1, 1, 0, 3), 1),
    "e1-f1-ea1-s1-r2": ((1, 1, 1, 1, 2), 1),
    "e1-f2-ea0-s0-r4": ((1, 2, 0, 0, 4), 3),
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
    parser.add_argument(
        "--pair-workers",
        type=int,
        default=1,
        help=(
            "parallelize compatible-pair enumeration inside a single cubic "
            "type; mutually exclusive with multi-type worker parallelism"
        ),
    )
    return parser.parse_args()


def forced_factor_supports(
    forced: tuple[int, ...],
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Return the least E and F with forced <= (E tensor X) cap (X tensor F)."""

    required_e = []
    required_f = []
    for value in forced:
        e_slices, _right_x = gf2_tensor_factor_supports(value, 8, 2)
        _left_x, f_slices = gf2_tensor_factor_supports(value, 2, 8)
        required_e.extend(e_slices)
        required_f.extend(f_slices)
    return gf2_canonical_basis(required_e), gf2_canonical_basis(required_f)


def enumerate_pair_chunk(
    task: dict[str, object],
) -> tuple[
    collections.Counter[int],
    collections.Counter[int],
    list[dict[str, object]],
    int,
]:
    forced = tuple(int(value) for value in task["forced"])
    forced_rank = int(task["forced_rank"])
    f_spaces = tuple(
        tuple(int(value) for value in space) for space in task["f_spaces"]
    )
    universal_dimensions: collections.Counter[int] = collections.Counter()
    extension_fibers: collections.Counter[int] = collections.Counter()
    valid_rows = []
    homogeneous_flags = 0
    for e_space_values in task["e_spaces"]:
        e_space = tuple(int(value) for value in e_space_values)
        for f_space in f_spaces:
            universal = CONTEXT.universal_start0_cubic_basis(e_space, f_space)
            # This assertion checks the exact factorization on every retained
            # pair rather than treating it merely as a counting shortcut.
            if not gf2_is_subspace(forced, universal):
                raise RuntimeError("factorized forced containment failed")
            universal_dimensions[len(universal)] += 1
            relative_ambient = len(universal) - forced_rank
            relative_target = 7 - forced_rank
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
    return (
        universal_dimensions,
        extension_fibers,
        valid_rows,
        homogeneous_flags,
    )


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

    required_e, required_f = forced_factor_supports(forced)
    if not gf2_is_subspace(e_support, required_e):
        raise RuntimeError("factorized E requirement lost the cubic support")
    if not gf2_is_subspace(f_support, required_f):
        raise RuntimeError("factorized F requirement lost the cubic support")
    e_spaces = gf2_subspaces_containing(
        CONTEXT.full_quadratic,
        required_e,
        4,
    )
    f_spaces = gf2_subspaces_containing(
        CONTEXT.full_quadratic,
        required_f,
        6,
    )

    raw_e = gf2_subspace_count(8 - e_rank, 4 - e_rank)
    raw_f = gf2_subspace_count(8 - f_rank, 6 - f_rank)
    expected_e = gf2_subspace_count(8 - len(required_e), 4 - len(required_e))
    expected_f = gf2_subspace_count(8 - len(required_f), 6 - len(required_f))
    if (len(e_spaces), len(f_spaces)) != (expected_e, expected_f):
        raise RuntimeError("factorized quadratic choice count changed")

    pair_workers = int(task["pair_workers"])
    if pair_workers == 1:
        chunks = (e_spaces,)
    else:
        chunk_size = max(1, (len(e_spaces) + pair_workers * 8 - 1) // 8)
        chunks = tuple(
            e_spaces[index : index + chunk_size]
            for index in range(0, len(e_spaces), chunk_size)
        )
    pair_tasks = [
        {
            "forced": forced,
            "forced_rank": len(forced),
            "e_spaces": chunk,
            "f_spaces": f_spaces,
        }
        for chunk in chunks
    ]
    if pair_workers == 1:
        parts = [enumerate_pair_chunk(pair_tasks[0])]
    else:
        with concurrent.futures.ProcessPoolExecutor(
            max_workers=min(pair_workers, len(pair_tasks))
        ) as executor:
            parts = list(executor.map(enumerate_pair_chunk, pair_tasks))
    universal_dimensions: collections.Counter[int] = collections.Counter()
    extension_fibers: collections.Counter[int] = collections.Counter()
    valid_rows = []
    homogeneous_flags = 0
    completed_e_spaces = 0
    for chunk, part in zip(chunks, parts, strict=True):
        part_dimensions, part_fibers, part_rows, part_flags = part
        universal_dimensions.update(part_dimensions)
        extension_fibers.update(part_fibers)
        valid_rows.extend(part_rows)
        homogeneous_flags += part_flags
        completed_e_spaces += len(chunk)
        if pair_workers > 1:
            print(
                json.dumps(
                    {
                        "q": q_value,
                        "completed_compatible_e_spaces": completed_e_spaces,
                        "total_compatible_e_spaces": len(e_spaces),
                        "capacity_valid_pairs": len(valid_rows),
                        "homogeneous_flags": homogeneous_flags,
                        "elapsed_seconds": time.perf_counter() - started,
                    }
                ),
                flush=True,
            )

    containing_count = len(e_spaces) * len(f_spaces)
    return {
        "q": q_value,
        "cubic_orbit_size": int(cubic_row["orbit_size"]),
        "e_support": list(e_support),
        "f_support": list(f_support),
        "forced_p_space": list(forced),
        "forced_e_requirement": list(required_e),
        "forced_f_requirement": list(required_f),
        "raw_e_choices": raw_e,
        "raw_f_choices": raw_f,
        "raw_quadratic_pairs": raw_e * raw_f,
        "forced_compatible_e_choices": len(e_spaces),
        "forced_compatible_f_choices": len(f_spaces),
        "pairs_whose_universal_space_contains_forced": containing_count,
        "universal_dimension_distribution": {
            str(dimension): count
            for dimension, count in sorted(universal_dimensions.items())
        },
        "seven_plane_extension_count_distribution": {
            str(size): count for size, count in sorted(extension_fibers.items())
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
    if args.pair_workers < 1:
        raise ValueError("pair-workers must be positive")
    if args.limit_types is not None and args.limit_types < 1:
        raise ValueError("limit-types must be positive")
    started = time.perf_counter()
    invariants, expected_types = STRATA[args.stratum]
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
    complete = args.limit_types is None or args.limit_types >= len(selected)
    if args.limit_types is not None:
        selected = selected[: args.limit_types]
    tasks = [
        {
            "cubic_row": cubic_row,
            "invariants": invariants,
            "pair_workers": args.pair_workers,
        }
        for cubic_row in selected
    ]
    if args.pair_workers > 1:
        if len(tasks) != 1:
            raise ValueError(
                "pair-workers greater than one requires a single cubic type"
            )
        rows = [enumerate_type(tasks[0])]
    elif args.workers == 1:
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
        "method": (
            "exact factorization of forced containment into the least "
            "quadratic E and F requirements, followed by exhaustive "
            "enumeration of every compatible pair"
        ),
        "invariant_stratum": list(invariants),
        "field": "GF(2)",
        "engine": {
            "python": platform.python_version(),
            "implementation": "lib.cartan_rank_two exact GF(2) bitsets",
        },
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
