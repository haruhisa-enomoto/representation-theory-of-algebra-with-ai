#!/usr/bin/env python3
"""Compute the exact prefix-flat tail census for all P96 flag orbits."""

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


LABEL = "D25-S15-(3,2)-P96"


def parse_orbits(text: str | None, count: int) -> tuple[int, ...]:
    if text is None:
        return tuple(range(1, count + 1))
    selected = set()
    for component in text.split(","):
        if "-" in component:
            start, stop = map(int, component.split("-", 1))
            if start > stop:
                raise ValueError("descending orbit range")
            selected.update(range(start, stop + 1))
        else:
            selected.add(int(component))
    if not selected or min(selected) < 1 or max(selected) > count:
        raise ValueError(f"orbits must lie between 1 and {count}")
    return tuple(sorted(selected))


def census_orbit(profile, orbit_index: int) -> dict[str, object]:
    started = time.perf_counter()
    source = profile["orbits"][orbit_index - 1]
    if int(source["homogeneous_orbit"]) != orbit_index:
        raise RuntimeError("cost artifact orbit order changed")
    arrows = tuple(profile["arrow_pair"])
    layers = tuple(tuple(layer) for layer in profile["source_layers"])
    minimal = tuple(
        (tuple(layer[0]), tuple(layer[1]))
        for layer in source["minimal_relation_layers"]
    )
    slots = tuple(
        FilteredTailSlot(**row)
        for row in source["full_multi_jump"]["tail_slots"]
    )
    census = stagewise_flat_tail_census(
        arrows,
        layers,
        minimal,
        slots,
    )
    if (
        census.raw_tail_assignment_count
        != int(source["full_multi_jump"]["raw_tail_assignment_count"])
    ):
        raise RuntimeError("the capacity and staged tail cubes differ")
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


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cost", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--orbits")
    parser.add_argument("--workers", type=int, default=1)
    args = parser.parse_args()
    if args.workers < 1:
        raise ValueError("workers must be positive")
    started = time.perf_counter()
    cost = json.loads(args.cost.read_text())
    profile = next(
        row for row in cost["profiles"] if row["label"] == LABEL
    )
    if (
        not profile["completed"]
        or int(profile["arrow_change_orbit_count"]) != 62
        or len(profile["orbits"]) != 62
    ):
        raise RuntimeError("cost artifact has incompatible P96 scope")
    selected = parse_orbits(args.orbits, len(profile["orbits"]))
    rows = []
    with concurrent.futures.ProcessPoolExecutor(
        max_workers=min(args.workers, len(selected))
    ) as executor:
        futures = {
            executor.submit(census_orbit, profile, orbit): orbit
            for orbit in selected
        }
        for future in concurrent.futures.as_completed(futures):
            row = future.result()
            rows.append(row)
            print(
                json.dumps(
                    {
                        "orbit": row["homogeneous_orbit"],
                        "raw_tails": row["raw_tail_assignments"],
                        "flat_tails": row["terminal_flat_tail_count"],
                        "seconds": row["seconds"],
                    }
                ),
                flush=True,
            )
    rows.sort(key=lambda row: int(row["homogeneous_orbit"]))
    terminal_distribution = collections.Counter(
        int(row["terminal_flat_tail_count"]) for row in rows
    )
    complete = len(selected) == len(profile["orbits"])
    output = {
        "schema": "rank-two-dimension25-p96-gf2-stagewise-v1",
        "status": "verified-computationally",
        "complete": complete,
        "scope": {
            "label": LABEL,
            "field": "GF(2)",
            "selected_homogeneous_orbits": list(selected),
            "complete_profile_orbit_count": len(profile["orbits"]),
        },
        "source": str(args.cost),
        "counts": {
            "homogeneous_orbits": len(rows),
            "representative_raw_multi_jump_tails": sum(
                int(row["raw_tail_assignments"]) for row in rows
            ),
            "terminal_flat_raw_tails": sum(
                int(row["terminal_flat_tail_count"]) for row in rows
            ),
            "terminal_flat_count_distribution": {
                str(key): value
                for key, value in sorted(terminal_distribution.items())
            },
        },
        "orbits": rows,
        "software": {"python": platform.python_version()},
        "workers": min(args.workers, len(selected)),
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2), flush=True)


if __name__ == "__main__":
    main()
