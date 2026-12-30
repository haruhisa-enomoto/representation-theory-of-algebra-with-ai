#!/usr/bin/env python3
"""Exhaustive exact-ideal validity for the three-type profile-D tail box."""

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
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_complement_basis,
    gf2_filtered_ideal_basis,
    gf2_filtered_quotient_dimension,
    gf2_minimal_bipartite_relation_layers,
    gf2_span,
    gf2_standard_basis,
    gf2_tensor_subspace,
)


HERE = Path(__file__).resolve().parent
DATA = ROOT / "data/cartan-determinant-counterexample"
CONTEXT = GF2BipartiteCubicLineContext((2, 4))
ARROWS = (2, 4)
X = gf2_standard_basis(2)
A = (1,)
EXPECTED_DIMENSION = 31


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--flags",
        type=Path,
        default=(
            DATA
            / "rank-two-dimension31-profile-d-e2-f2-ea2-s2-r4-gf2-"
            "homogeneous.json"
        ),
    )
    parser.add_argument(
        "--top-socle",
        type=Path,
        default=(
            DATA
            / "rank-two-dimension31-profile-d-e2-f2-ea2-s2-r4-gf2-"
            "top-socle.json"
        ),
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=(
            DATA
            / "rank-two-dimension31-profile-d-e2-f2-ea2-s2-r4-gf2-"
            "direct-validity.json"
        ),
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=min(8, os.cpu_count() or 1),
    )
    parser.add_argument(
        "--limit-flags",
        type=int,
        default=None,
    )
    return parser.parse_args()


def signature(q: int, row: dict[str, object]):
    e_space = tuple(int(value) for value in row["e_space"])
    f_space = tuple(int(value) for value in row["f_space"])
    p_space = tuple(int(value) for value in row["p_space"])
    w0 = gf2_tensor_subspace(A, (q,), 32)
    return (
        CONTEXT.h1,
        (e_space, f_space),
        (p_space, (q,)),
        (w0, gf2_tensor_subspace((q,), X, 2)),
        (gf2_tensor_subspace(w0, X, 2), ()),
    )


def process_flag(task: dict[str, object]) -> dict[str, object]:
    started = time.perf_counter()
    flag_index = int(task["flag_index"])
    q = int(task["q"])
    flag_row = task["flag_row"]
    sig = signature(q, flag_row)
    minimal = gf2_minimal_bipartite_relation_layers(sig[:3], ARROWS)
    slots = gf2_bipartite_tail_slots(sig, minimal, ARROWS)
    gauge_basis = gf2_bipartite_arrow_lift_gauge_basis(
        sig,
        ARROWS,
        slots,
    )
    complement = gf2_complement_basis(
        gf2_standard_basis(len(slots)),
        gauge_basis,
    )
    classes = tuple(sorted(gf2_span(complement)))
    if len(classes) != int(task["expected_tail_classes"]):
        raise RuntimeError("tail class count changed")
    residual = {
        int(value) for value in task["top_residual_representatives"]
    }
    quotient_dimensions: collections.Counter[int] = collections.Counter()
    valid = []
    valid_residual = []
    zero_tail_dimension = None
    for tail in classes:
        ideal = gf2_filtered_ideal_basis(
            minimal,
            slots,
            tail,
            ARROWS,
            max_degree=5,
        )
        dimension = gf2_filtered_quotient_dimension(
            ideal,
            ARROWS,
            max_degree=5,
        )
        quotient_dimensions[dimension] += 1
        if tail == 0:
            zero_tail_dimension = dimension
        if dimension == EXPECTED_DIMENSION:
            valid.append(tail)
            if tail in residual:
                valid_residual.append(tail)
    if zero_tail_dimension is None:
        raise RuntimeError("zero tail is missing from the gauge complement")
    return {
        "flag_index": flag_index,
        "q": q,
        "minimal_relation_counts": [
            [len(left), len(right)] for left, right in minimal
        ],
        "tail_slots": len(slots),
        "arrow_lift_gauge_rank": len(gauge_basis),
        "tail_gauge_classes": len(classes),
        "zero_tail_quotient_dimension": zero_tail_dimension,
        "quotient_dimension_distribution": {
            str(dimension): count
            for dimension, count in sorted(quotient_dimensions.items())
        },
        "valid_tail_gauge_classes": len(valid),
        "valid_top_socle_classes": len(valid) - len(valid_residual),
        "valid_residual_classes": len(valid_residual),
        "valid_class_representatives": valid,
        "valid_residual_class_representatives": valid_residual,
        "runtime_seconds": time.perf_counter() - started,
    }


def main() -> None:
    args = parse_args()
    if args.workers < 1:
        raise ValueError("workers must be positive")
    started = time.perf_counter()
    flags = json.loads(args.flags.read_text())
    top = json.loads(args.top_socle.read_text())
    top_by_flag = {
        int(row["flag_index"]): row for row in top["rows"]
    }
    tasks = []
    flag_index = 0
    for cubic_row in flags["rows"]:
        q = int(cubic_row["q"])
        for flag_row in cubic_row["representatives"]:
            flag_index += 1
            top_row = top_by_flag[flag_index]
            tasks.append(
                {
                    "flag_index": flag_index,
                    "q": q,
                    "flag_row": flag_row,
                    "expected_tail_classes": top_row[
                        "tail_gauge_classes"
                    ],
                    "top_residual_representatives": top_row[
                        "residual_class_representatives"
                    ],
                }
            )
    complete = args.limit_flags is None or args.limit_flags >= len(tasks)
    if args.limit_flags is not None:
        if args.limit_flags < 1:
            raise ValueError("limit-flags must be positive")
        tasks = tasks[: args.limit_flags]

    rows_by_index = {}
    with concurrent.futures.ProcessPoolExecutor(
        max_workers=args.workers
    ) as executor:
        futures = {
            executor.submit(process_flag, task): int(task["flag_index"])
            for task in tasks
        }
        completed = 0
        for future in concurrent.futures.as_completed(futures):
            row = future.result()
            rows_by_index[int(row["flag_index"])] = row
            completed += 1
            if completed % 10 == 0 or completed == len(tasks):
                print(
                    json.dumps(
                        {
                            "completed_flags": completed,
                            "total_flags": len(tasks),
                            "elapsed_seconds": (
                                time.perf_counter() - started
                            ),
                        }
                    ),
                    flush=True,
                )
    rows = [rows_by_index[index] for index in sorted(rows_by_index)]
    counts = {
        "complete_homogeneous_box": complete,
        "processed_homogeneous_flag_orbits": len(rows),
        "tail_gauge_classes": sum(
            int(row["tail_gauge_classes"]) for row in rows
        ),
        "valid_tail_gauge_classes": sum(
            int(row["valid_tail_gauge_classes"]) for row in rows
        ),
        "valid_top_socle_classes": sum(
            int(row["valid_top_socle_classes"]) for row in rows
        ),
        "valid_residual_classes": sum(
            int(row["valid_residual_classes"]) for row in rows
        ),
    }
    flags_schema = str(flags["schema"])
    if not flags_schema.endswith("-homogeneous-v1"):
        raise RuntimeError("homogeneous input has an incompatible schema")
    result = {
        "schema": (
            flags_schema.removesuffix("-homogeneous-v1")
            + "-direct-validity-v1"
        ),
        "status": "verified-computationally",
        "invariant_stratum": flags["invariant_stratum"],
        "inputs": [args.flags.name, args.top_socle.name],
        "method": (
            "exhaustive maintained exact truncated two-sided ideal through "
            "degree five on every arrow-gauge class"
        ),
        "workers": args.workers,
        "counts": counts,
        "rows": rows,
        "runtime_seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    if complete:
        expected_flags = flags["scope"]["homogeneous_flag_orbits"]
        expected_classes = flags["scope"]["tail_gauge_classes_upper"]
        if len(rows) != expected_flags:
            raise RuntimeError("complete flag count changed")
        if counts["tail_gauge_classes"] != expected_classes:
            raise RuntimeError("complete tail class count changed")
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(counts, indent=2))
    print(json.dumps({"runtime_seconds": result["runtime_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
