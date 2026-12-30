#!/usr/bin/env python3
"""Exact dimension-33 rank-three pair census and terminal relay screen."""

from __future__ import annotations

import argparse
import collections
import fcntl
import json
import math
import os
import platform
import resource
import shlex
import sys
import time
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_search import (  # noqa: E402
    gldim_three_pair_relay_profile_screen,
)
from lib.cartan_search.rank_three_frontier import (  # noqa: E402
    rank_three_gldim_three_pair_frontier,
)


DIMENSION = 33
RANK = 3
SCHEMA = "rank-three-dimension33-gldim3-pair-relay-v1"


def timestamp() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def atomic_write_json(path: Path, value: object) -> None:
    """Write one complete JSON object and durably install it in place."""

    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(
        f".{path.name}.{os.getpid()}.{time.time_ns()}.tmp"
    )
    try:
        with temporary.open("x") as handle:
            json.dump(value, handle, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
        directory_fd = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(directory_fd)
        finally:
            os.close(directory_fd)
    finally:
        temporary.unlink(missing_ok=True)


@contextmanager
def exclusive_output_lock(output: Path):
    """Prevent duplicate pair enumerations targeting the same directory."""

    output.parent.mkdir(parents=True, exist_ok=True)
    lock_path = output.with_name(f".{output.name}.lock")
    handle = lock_path.open("a+")
    try:
        try:
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as error:
            handle.seek(0)
            owner = handle.read().strip() or "unknown owner"
            raise RuntimeError(f"pair stage is already locked: {owner}") from error
        handle.seek(0)
        handle.truncate()
        json.dump(
            {
                "pid": os.getpid(),
                "started_at": timestamp(),
                "command": "uv run python " + shlex.join(sys.argv),
            },
            handle,
        )
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())
        yield
    finally:
        fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
        handle.close()


def freeze(value):
    if isinstance(value, list):
        return tuple(freeze(entry) for entry in value)
    return value


def validate_record(record: dict[str, object]) -> None:
    """Check the finite-partition and serialization invariants."""

    if record["schema"] != SCHEMA:
        raise AssertionError("pair artifact schema changed")
    scope = record["scope"]
    if (
        scope["rank"] != RANK
        or scope["dimension"] != DIMENSION
        or scope["determinant"] != -1
        or scope["field"] != "arbitrary"
        or scope["global_dimension_box"] != "gldim <= 3"
    ):
        raise AssertionError("pair artifact scope changed")

    census = record["pair_census"]
    if census["dimension"] != DIMENSION:
        raise AssertionError("pair census dimension changed")
    expected_compositions = math.comb(
        DIMENSION - RANK + RANK * RANK - 1,
        RANK * RANK - 1,
    )
    if census["cartan_compositions"] != expected_compositions:
        raise AssertionError("weak-composition census failed")
    orbit_sizes = {
        int(size): int(count)
        for size, count in census["pair_orbit_size_distribution"].items()
    }
    if (
        any(size <= 0 or 12 % size for size in orbit_sizes)
        or sum(orbit_sizes.values()) != census["pair_orbits"]
        or sum(size * count for size, count in orbit_sizes.items())
        != census["j3_capacity_labeled_pairs"]
    ):
        raise AssertionError("pair orbit checksum failed")
    if not (
        census["strongly_connected_labeled_pairs"]
        >= census["nonnegative_syzygy_labeled_pairs"]
        >= census["j3_capacity_labeled_pairs"]
    ):
        raise AssertionError("pair screen counts are not monotone")

    statuses = record["pair_relay_status_counts"]
    if sum(statuses.values()) != census["pair_orbits"]:
        raise AssertionError("pair-relay statuses do not partition pair orbits")
    survivors = tuple(freeze(pair) for pair in record["pair_relay_survivors"])
    expected = record["pair_relay_survivor_count"]
    if (
        len(survivors) != expected
        or len(set(survivors)) != expected
        or tuple(sorted(survivors)) != survivors
        or statuses.get("not_excluded", 0) != expected
    ):
        raise AssertionError("pair-relay survivor handoff is incomplete")
    if any(float(value) < 0 for value in record["timings"].values()):
        raise AssertionError("negative runtime recorded")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--progress-every", type=int, default=250_000)
    args = parser.parse_args()
    if args.progress_every < 1:
        raise ValueError("--progress-every must be positive")

    with exclusive_output_lock(args.output):
        if args.output.exists():
            existing = json.loads(args.output.read_text())
            validate_record(existing)
            print(
                json.dumps(
                    {
                        "stage": "existing_complete",
                        "pair_orbits": existing["pair_census"]["pair_orbits"],
                        "survivors": existing["pair_relay_survivor_count"],
                    }
                ),
                flush=True,
            )
            return

        total_started = time.perf_counter()
        started_at = timestamp()
        started = time.perf_counter()
        pair_frontier = rank_three_gldim_three_pair_frontier(DIMENSION)
        pair_seconds = time.perf_counter() - started
        pair_census = pair_frontier.census_dict()
        print(
            json.dumps(
                {
                    "stage": "pair_frontier",
                    "pair_orbits": pair_census["pair_orbits"],
                    "seconds": pair_seconds,
                    "peak_rss_kib": resource.getrusage(
                        resource.RUSAGE_SELF
                    ).ru_maxrss,
                }
            ),
            flush=True,
        )

        started = time.perf_counter()
        statuses: collections.Counter[str] = collections.Counter()
        survivors = []
        for index, pair in enumerate(pair_frontier.representatives, start=1):
            screen = gldim_three_pair_relay_profile_screen(*pair)
            statuses[screen.status] += 1
            if screen.not_excluded:
                survivors.append(pair)
            if index % args.progress_every == 0:
                print(
                    json.dumps(
                        {
                            "stage": "pair_relay_progress",
                            "tested": index,
                            "total": pair_census["pair_orbits"],
                            "survivors": len(survivors),
                            "seconds": time.perf_counter() - started,
                        }
                    ),
                    flush=True,
                )
        relay_seconds = time.perf_counter() - started

        output = {
            "schema": SCHEMA,
            "status": "verified-computationally",
            "scope": {
                "rank": RANK,
                "dimension": DIMENSION,
                "determinant": -1,
                "split_basic": True,
                "field": "arbitrary",
                "global_dimension_box": "gldim <= 3",
                "pair_scope": (
                    "loopless strongly connected Cartan/arrow pairs"
                ),
                "symmetry": "six vertex permutations times opposition",
            },
            "software": {
                "python": platform.python_version(),
                "implementation": platform.python_implementation(),
                "engine": "repository maintained lib.cartan_search API",
                "driver_boundary": (
                    "self-contained durable driver importing only maintained "
                    "library code"
                ),
            },
            "pair_census": pair_census,
            "pair_relay_status_counts": dict(sorted(statuses.items())),
            "pair_relay_survivor_count": len(survivors),
            "pair_relay_survivors": survivors,
            "timings": {
                "pair_frontier_seconds": pair_seconds,
                "pair_relay_seconds": relay_seconds,
                "total_seconds": time.perf_counter() - total_started,
            },
            "resources": {
                "peak_rss_kib": resource.getrusage(
                    resource.RUSAGE_SELF
                ).ru_maxrss,
            },
            "started_at": started_at,
            "completed_at": timestamp(),
            "conclusion": (
                "the exact arbitrary-field dimension-33 pair frontier is "
                "reduced to the recorded pair-relay survivors"
            ),
            "command": "uv run python " + shlex.join(sys.argv),
        }
        validate_record(output)
        atomic_write_json(args.output, output)
        print(
            json.dumps(
                {
                    "stage": "complete",
                    "statuses": output["pair_relay_status_counts"],
                    "survivors": len(survivors),
                    "seconds": output["timings"]["total_seconds"],
                    "peak_rss_kib": output["resources"]["peak_rss_kib"],
                }
            ),
            flush=True,
        )


if __name__ == "__main__":
    main()
