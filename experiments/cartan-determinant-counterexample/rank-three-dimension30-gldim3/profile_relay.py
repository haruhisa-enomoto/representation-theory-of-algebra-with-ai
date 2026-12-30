#!/usr/bin/env python3
"""Exact parallel profile census over the dimension-30 pair survivors."""

from __future__ import annotations

import argparse
import collections
import concurrent.futures
import json
import math
import platform
import shlex
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_search import (  # noqa: E402
    determinant,
    gldim_three_terminal_relay_profile_screen,
)
from lib.cartan_search.rank_three_frontier import (  # noqa: E402
    rank_three_gldim_three_profile_frontier,
)


DIMENSION = 30


def freeze(value):
    if isinstance(value, list):
        return tuple(freeze(entry) for entry in value)
    return value


def profile_chunk(payload):
    chunk_index, pairs = payload
    started = time.perf_counter()
    frontier = rank_three_gldim_three_profile_frontier(pairs)
    return {
        "chunk_index": chunk_index,
        "pair_count": len(pairs),
        "census": frontier.census_dict(),
        "surviving_profiles": frontier.surviving_profiles,
        "seconds": time.perf_counter() - started,
    }


def validate_pair(cartan, arrows) -> None:
    if sum(map(sum, cartan)) != DIMENSION or determinant(cartan) != -1:
        raise AssertionError("pair has wrong dimension or determinant")
    if any(arrows[vertex][vertex] for vertex in range(3)):
        raise AssertionError("pair arrow matrix has a loop")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--chunks", type=int, default=32)
    args = parser.parse_args()
    if args.workers < 1 or args.chunks < 1:
        raise ValueError("workers and chunks must be positive")
    started = time.perf_counter()

    pair_record = json.loads(args.pairs.read_text())
    pairs = tuple(freeze(pair) for pair in pair_record["pair_relay_survivors"])
    expected = int(pair_record["pair_relay_survivor_count"])
    if (
        len(pairs) != expected
        or len(set(pairs)) != expected
        or tuple(sorted(pairs)) != pairs
    ):
        raise AssertionError("pair survivor handoff is incomplete")
    if expected != pair_record["pair_relay_status_counts"].get(
        "not_excluded",
        0,
    ):
        raise AssertionError("pair survivor status count changed")
    for pair in pairs:
        validate_pair(*pair)

    chunk_count = min(args.chunks, len(pairs)) if pairs else 0
    payloads = tuple(
        (index + 1, tuple(pairs[index::chunk_count]))
        for index in range(chunk_count)
    )
    profile_started = time.perf_counter()
    if payloads:
        with concurrent.futures.ProcessPoolExecutor(
            max_workers=min(args.workers, len(payloads))
        ) as executor:
            chunk_rows = tuple(executor.map(profile_chunk, payloads))
    else:
        chunk_rows = ()
    profile_seconds = time.perf_counter() - profile_started

    if sum(row["pair_count"] for row in chunk_rows) != len(pairs):
        raise AssertionError("profile chunks do not exhaust the pair list")
    fixed_statuses: collections.Counter[str] = collections.Counter()
    orbit_sizes: collections.Counter[int] = collections.Counter()
    fixed_occurrences = 0
    labeled_checksum = 0
    profile_orbits = 0
    survivors = set()
    for row in chunk_rows:
        census = row["census"]
        if census["pair_representatives"] != row["pair_count"]:
            raise AssertionError("a profile chunk reports the wrong pair count")
        fixed_occurrences += int(census["fixed_pair_profile_occurrences"])
        fixed_statuses.update(census["fixed_pair_status_counts"])
        labeled_checksum += int(census["labeled_profile_checksum"])
        profile_orbits += int(census["profile_orbits"])
        orbit_sizes.update(
            {
                int(size): int(count)
                for size, count in census[
                    "profile_orbit_size_distribution"
                ].items()
            }
        )
        before = len(survivors)
        survivors.update(freeze(row["surviving_profiles"]))
        if len(survivors) - before != int(
            census["survivor_profile_orbits"]
        ):
            raise AssertionError("profile chunks have overlapping survivors")
    if sum(orbit_sizes.values()) != profile_orbits:
        raise AssertionError("merged profile-orbit count checksum failed")
    if (
        sum(size * count for size, count in orbit_sizes.items())
        != labeled_checksum
    ):
        raise AssertionError("merged labeled-profile checksum failed")

    ordered_survivors = tuple(sorted(survivors))
    terminal_started = time.perf_counter()
    terminal_statuses: collections.Counter[str] = collections.Counter()
    terminal_survivors = []
    for profile in ordered_survivors:
        screen = gldim_three_terminal_relay_profile_screen(*profile)
        terminal_statuses[screen.status] += 1
        if screen.not_excluded:
            terminal_survivors.append(profile)
    terminal_seconds = time.perf_counter() - terminal_started

    profile_census = {
        "pair_representatives": len(pairs),
        "fixed_pair_profile_occurrences": fixed_occurrences,
        "fixed_pair_status_counts": dict(sorted(fixed_statuses.items())),
        "labeled_profile_checksum": labeled_checksum,
        "profile_orbits": profile_orbits,
        "profile_orbit_size_distribution": {
            str(size): count for size, count in sorted(orbit_sizes.items())
        },
        "survivor_profile_orbits": len(ordered_survivors),
        "survivor_pair_orbits": len(
            {(cartan, arrows) for cartan, arrows, _layers in ordered_survivors}
        ),
    }
    output = {
        "schema": "rank-three-dimension30-gldim3-profile-relay-v1",
        "status": "verified-computationally",
        "scope": {
            "rank": 3,
            "dimension": DIMENSION,
            "determinant": -1,
            "split_basic": True,
            "field": "arbitrary",
            "global_dimension_box": "gldim <= 3",
            "pair_source": str(args.pairs),
            "profile_scope": "all necessary radical-layer profiles",
        },
        "software": {
            "python": platform.python_version(),
            "implementation": platform.python_implementation(),
            "engine": "repository maintained lib.cartan_search API",
        },
        "parallelization": {
            "workers": min(args.workers, len(payloads)),
            "chunks": len(payloads),
            "partition": "round-robin over sorted pair representatives",
            "chunk_pair_counts": [
                {
                    "chunk": row["chunk_index"],
                    "pairs": row["pair_count"],
                    "seconds": row["seconds"],
                }
                for row in chunk_rows
            ],
        },
        "profile_census": profile_census,
        "profile_relay_status_counts": dict(sorted(terminal_statuses.items())),
        "terminal_relay_survivor_count": len(terminal_survivors),
        "terminal_relay_survivors": terminal_survivors,
        "timings": {
            "parallel_profile_wall_seconds": profile_seconds,
            "sum_profile_chunk_seconds": sum(
                float(row["seconds"]) for row in chunk_rows
            ),
            "max_profile_chunk_seconds": max(
                (float(row["seconds"]) for row in chunk_rows),
                default=0.0,
            ),
            "profile_relay_seconds": terminal_seconds,
            "total_seconds": time.perf_counter() - started,
        },
        "checksums": {
            "expected_weak_cartan_compositions": math.comb(35, 8),
            "profile_orbit_count": sum(orbit_sizes.values()),
            "labeled_profile_weight": sum(
                size * count for size, count in orbit_sizes.items()
            ),
        },
        "conclusion": (
            "the exact arbitrary-field dimension-30 profile frontier is "
            "reduced to the recorded terminal radical-layer profiles"
        ),
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "stage": "complete",
                "profile_census": profile_census,
                "terminal_statuses": output[
                    "profile_relay_status_counts"
                ],
                "terminal_survivors": len(terminal_survivors),
                "seconds": output["timings"]["total_seconds"],
            },
            indent=2,
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
