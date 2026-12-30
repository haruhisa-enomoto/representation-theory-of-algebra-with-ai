#!/usr/bin/env python3
"""Compute every exact prefix-flat P79 tail over ``GF(2)``."""

from __future__ import annotations

import argparse
import collections
import concurrent.futures
import json
import platform
import shlex
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    FilteredTailSlot,
    stagewise_flat_tail_census,
)


LABEL = "D25-S15-(3,2)-P79"
SCHEMA = "rank-two-dimension25-p79-gf2-stagewise-v1"
ARROWS = (3, 2)
LAYERS = ((3, 2), (2, 4), (4, 1), (1, 2), (2, 1), (1, 0))
EXPECTED_ORBITS = 200
EXPECTED_RAW_TAILS = 34_631_680


def load_capacity(path: Path) -> dict[str, object]:
    source = json.loads(path.read_text())
    counts = source["counts"]
    rows = source["orbits"]
    if (
        source.get("schema")
        != "rank-two-dimension25-p79-gf2-capacity-v1"
        or not source["complete"]
        or source["scope"]["label"] != LABEL
        or tuple(source["profile"]["arrow_pair"]) != ARROWS
        or tuple(
            tuple(layer) for layer in source["profile"]["source_layers"]
        )
        != LAYERS
        or int(counts["raw_homogeneous_flags"]) != 72_513
        or int(counts["homogeneous_arrow_change_orbits"])
        != EXPECTED_ORBITS
        or int(counts["complete_representative_multi_jump_cover"])
        != EXPECTED_RAW_TAILS
        or len(rows) != EXPECTED_ORBITS
    ):
        raise RuntimeError("capacity artifact has incompatible P79 scope")
    if [
        int(row["homogeneous_orbit"]) for row in rows
    ] != list(range(1, EXPECTED_ORBITS + 1)):
        raise RuntimeError("capacity artifact orbit order changed")
    return source


def census_orbit(
    source: dict[str, object],
) -> dict[str, object]:
    started = time.perf_counter()
    orbit_index = int(source["homogeneous_orbit"])
    minimal = tuple(
        (tuple(layer[0]), tuple(layer[1]))
        for layer in source["minimal_relation_layers"]
    )
    slots = tuple(
        FilteredTailSlot(**row)
        for row in source["full_multi_jump"]["tail_slots"]
    )
    census = stagewise_flat_tail_census(
        ARROWS,
        LAYERS,
        minimal,
        slots,
    )
    expected_raw = int(
        source["full_multi_jump"]["raw_tail_assignment_count"]
    )
    if census.raw_tail_assignment_count != expected_raw:
        raise RuntimeError(
            f"capacity and staged cubes differ at orbit {orbit_index}"
        )
    return {
        "homogeneous_orbit": orbit_index,
        "raw_flag_weight": int(source["raw_flag_weight"]),
        "homogeneous_stabilizer_order": int(
            source["homogeneous_stabilizer_order"]
        ),
        "tail_slot_count": len(slots),
        **census.to_dict(),
        "seconds": time.perf_counter() - started,
    }


def aggregate(rows: list[dict[str, object]]) -> dict[str, object]:
    return {
        "homogeneous_orbits": len(rows),
        "representative_raw_multi_jump_tails": sum(
            int(row["raw_tail_assignments"]) for row in rows
        ),
        "terminal_flat_raw_tails": sum(
            int(row["terminal_flat_tail_count"]) for row in rows
        ),
        "tail_bit_distribution": {
            str(key): value
            for key, value in sorted(
                collections.Counter(
                    int(row["tail_slot_count"]) for row in rows
                ).items()
            )
        },
        "terminal_flat_count_distribution": {
            str(key): value
            for key, value in sorted(
                collections.Counter(
                    int(row["terminal_flat_tail_count"]) for row in rows
                ).items()
            )
        },
    }


def write_output(
    output: Path,
    *,
    capacity: Path,
    rows: list[dict[str, object]],
    workers: int,
    started: float,
    command: str,
) -> None:
    rows.sort(key=lambda row: int(row["homogeneous_orbit"]))
    completed = tuple(int(row["homogeneous_orbit"]) for row in rows)
    if len(completed) != len(set(completed)) or any(
        not 1 <= orbit <= EXPECTED_ORBITS for orbit in completed
    ):
        raise RuntimeError("checkpoint has invalid orbit indices")
    complete = completed == tuple(range(1, EXPECTED_ORBITS + 1))
    payload = {
        "schema": SCHEMA,
        "status": (
            "verified-computationally" if complete else "running"
        ),
        "complete": complete,
        "scope": {
            "label": LABEL,
            "field": "GF(2)",
            "completed_homogeneous_orbits": list(completed),
            "complete_profile_orbit_count": EXPECTED_ORBITS,
        },
        "source": str(capacity),
        "counts": aggregate(rows),
        "orbits": rows,
        "software": {"python": platform.python_version()},
        "workers": workers,
        "seconds": time.perf_counter() - started,
        "command": command,
    }
    temporary = output.with_name(f".{output.name}.tmp")
    temporary.write_text(json.dumps(payload, indent=2) + "\n")
    temporary.replace(output)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--capacity", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--workers", type=int, default=1)
    args = parser.parse_args()
    if args.workers < 1:
        raise ValueError("workers must be positive")
    started = time.perf_counter()
    command = "uv run python " + shlex.join(sys.argv)
    capacity = load_capacity(args.capacity)
    source_rows = capacity["orbits"]
    worker_count = min(args.workers, EXPECTED_ORBITS)

    rows: list[dict[str, object]] = []
    if args.output.exists():
        checkpoint = json.loads(args.output.read_text())
        if (
            checkpoint.get("schema") != SCHEMA
            or checkpoint["scope"]["label"] != LABEL
        ):
            raise RuntimeError("existing checkpoint has incompatible scope")
        rows = checkpoint["orbits"]
    completed = {int(row["homogeneous_orbit"]) for row in rows}
    if len(completed) != len(rows):
        raise RuntimeError("checkpoint contains duplicate orbit rows")
    pending = tuple(
        orbit
        for orbit in range(1, EXPECTED_ORBITS + 1)
        if orbit not in completed
    )
    write_output(
        args.output,
        capacity=args.capacity,
        rows=rows,
        workers=worker_count,
        started=started,
        command=command,
    )
    if pending:
        with concurrent.futures.ProcessPoolExecutor(
            max_workers=min(worker_count, len(pending))
        ) as executor:
            futures = {
                executor.submit(
                    census_orbit,
                    source_rows[orbit - 1],
                ): orbit
                for orbit in pending
            }
            for future in concurrent.futures.as_completed(futures):
                row = future.result()
                rows.append(row)
                write_output(
                    args.output,
                    capacity=args.capacity,
                    rows=rows,
                    workers=worker_count,
                    started=started,
                    command=command,
                )
                print(
                    json.dumps(
                        {
                            "orbit": row["homogeneous_orbit"],
                            "tail_bits": row["tail_slot_count"],
                            "raw_tails": row["raw_tail_assignments"],
                            "flat_tails": row[
                                "terminal_flat_tail_count"
                            ],
                            "seconds": row["seconds"],
                            "completed": len(rows),
                            "total": EXPECTED_ORBITS,
                        }
                    ),
                    flush=True,
                )
    rows.sort(key=lambda row: int(row["homogeneous_orbit"]))
    counts = aggregate(rows)
    if (
        len(rows) != EXPECTED_ORBITS
        or counts["representative_raw_multi_jump_tails"]
        != EXPECTED_RAW_TAILS
    ):
        raise RuntimeError("complete stagewise scope changed")
    print(json.dumps(counts, indent=2), flush=True)


if __name__ == "__main__":
    main()
