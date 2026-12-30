#!/usr/bin/env python3
"""Run or resume the exact checkpointed D32 profile census."""

from __future__ import annotations

import argparse
import collections
import concurrent.futures
import fcntl
import json
import math
import os
import platform
import resource
import shlex
import statistics
import sys
import time
from contextlib import contextmanager
from datetime import datetime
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


DIMENSION = 32
CHUNK_COUNT = 128
MANIFEST_SCHEMA = "rank-three-dimension32-gldim3-profile-manifest-v1"
SHARD_SCHEMA = "rank-three-dimension32-gldim3-profile-shard-v1"
OUTPUT_SCHEMA = "rank-three-dimension32-gldim3-profile-relay-v2"


class RunLockError(RuntimeError):
    """Raised when another orchestrator owns the shard directory."""


def freeze(value):
    if isinstance(value, list):
        return tuple(freeze(entry) for entry in value)
    return value


def timestamp() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def atomic_write_json(path: Path, value) -> None:
    """Write one complete JSON object and atomically install it."""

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
    finally:
        temporary.unlink(missing_ok=True)


@contextmanager
def exclusive_run_lock(shard_dir: Path):
    """Prevent two orchestrators from using the same shard directory."""

    shard_dir.mkdir(parents=True, exist_ok=True)
    lock_path = shard_dir / ".run.lock"
    handle = lock_path.open("a+")
    try:
        try:
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as error:
            handle.seek(0)
            owner = handle.read().strip() or "unknown owner"
            raise RunLockError(
                f"profile shard directory is already locked: {owner}"
            ) from error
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


def parse_shards(text: str | None) -> tuple[int, ...]:
    if text is None:
        return tuple(range(CHUNK_COUNT))
    selected = set()
    for component in text.split(","):
        component = component.strip()
        if not component:
            raise ValueError("empty component in --shards")
        if "-" in component:
            start_text, end_text = component.split("-", 1)
            start, end = int(start_text), int(end_text)
            if start > end:
                raise ValueError("descending --shards range")
            selected.update(range(start, end + 1))
        else:
            selected.add(int(component))
    if not selected or min(selected) < 0 or max(selected) >= CHUNK_COUNT:
        raise ValueError(f"--shards must lie between 0 and {CHUNK_COUNT - 1}")
    return tuple(sorted(selected))


def shard_path(shard_dir: Path, shard_index: int) -> Path:
    return shard_dir / (
        f"shard-{shard_index:03d}-of-{CHUNK_COUNT:03d}.json"
    )


def pair_indices(shard_index: int, pair_count: int) -> tuple[int, ...]:
    return tuple(range(shard_index, pair_count, CHUNK_COUNT))


def validate_pair(cartan, arrows) -> None:
    if sum(map(sum, cartan)) != DIMENSION or determinant(cartan) != -1:
        raise AssertionError("pair has wrong dimension or determinant")
    if any(arrows[vertex][vertex] for vertex in range(3)):
        raise AssertionError("pair arrow matrix has a loop")


def validate_pair_source(pair_record) -> tuple:
    pairs = tuple(
        freeze(pair) for pair in pair_record["pair_relay_survivors"]
    )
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
    return pairs


def profile_shard(payload):
    shard_index, indices, pairs = payload
    started = time.perf_counter()
    frontier = rank_three_gldim_three_profile_frontier(pairs)
    return {
        "schema": SHARD_SCHEMA,
        "status": "verified-computationally",
        "scope": {
            "rank": 3,
            "dimension": DIMENSION,
            "determinant": -1,
            "field": "arbitrary",
            "global_dimension_box": "gldim <= 3",
            "partition": (
                "zero-based pair index congruent to shard index modulo 128"
            ),
        },
        "shard_index_zero_based": shard_index,
        "shard_count": CHUNK_COUNT,
        "pair_indices_zero_based": indices,
        "pair_count": len(pairs),
        "pairs": pairs,
        "census": frontier.census_dict(),
        "surviving_profiles": frontier.surviving_profiles,
        "seconds": time.perf_counter() - started,
        "worker_peak_rss_kib": resource.getrusage(
            resource.RUSAGE_SELF
        ).ru_maxrss,
        "worker_pid": os.getpid(),
    }


def validate_shard(row, all_pairs, shard_index: int) -> None:
    if row["schema"] != SHARD_SCHEMA:
        raise AssertionError("shard schema changed")
    if (
        int(row["shard_index_zero_based"]) != shard_index
        or int(row["shard_count"]) != CHUNK_COUNT
    ):
        raise AssertionError("shard identity changed")
    expected_indices = pair_indices(shard_index, len(all_pairs))
    indices = tuple(int(index) for index in row["pair_indices_zero_based"])
    expected_pairs = tuple(all_pairs[index] for index in expected_indices)
    stored_pairs = tuple(freeze(pair) for pair in row["pairs"])
    if indices != expected_indices or stored_pairs != expected_pairs:
        raise AssertionError("shard pair partition differs from source")
    if int(row["pair_count"]) != len(expected_pairs):
        raise AssertionError("shard pair count changed")

    census = row["census"]
    if int(census["pair_representatives"]) != len(expected_pairs):
        raise AssertionError("shard census pair count changed")
    if (
        sum(int(count) for count in census["fixed_pair_status_counts"].values())
        != int(census["fixed_pair_profile_occurrences"])
    ):
        raise AssertionError("shard fixed-pair partition failed")
    orbit_sizes = {
        int(size): int(count)
        for size, count in census[
            "profile_orbit_size_distribution"
        ].items()
    }
    if sum(orbit_sizes.values()) != int(census["profile_orbits"]):
        raise AssertionError("shard profile-orbit count failed")
    if (
        sum(size * count for size, count in orbit_sizes.items())
        != int(census["labeled_profile_checksum"])
    ):
        raise AssertionError("shard labeled-profile checksum failed")

    survivors = tuple(freeze(row) for row in row["surviving_profiles"])
    if (
        len(survivors) != len(set(survivors))
        or tuple(sorted(survivors)) != survivors
        or len(survivors) != int(census["survivor_profile_orbits"])
    ):
        raise AssertionError("shard survivor list is incomplete")
    expected_pair_set = set(expected_pairs)
    if any(
        (cartan, arrows) not in expected_pair_set
        for cartan, arrows, _layers in survivors
    ):
        raise AssertionError("shard survivor belongs to another pair shard")
    if (
        len({(cartan, arrows) for cartan, arrows, _layers in survivors})
        != int(census["survivor_pair_orbits"])
    ):
        raise AssertionError("shard survivor-pair count failed")
    if float(row["seconds"]) < 0 or int(row["worker_peak_rss_kib"]) <= 0:
        raise AssertionError("shard resource measurement is invalid")


def immutable_configuration(args, pair_record, pairs) -> dict:
    return {
        "dimension": DIMENSION,
        "shard_count": CHUNK_COUNT,
        "partition": (
            "zero-based sorted pair index congruent to shard index modulo 128"
        ),
        "pair_source": str(args.pairs),
        "pair_survivor_count": len(pairs),
        "pair_relay_status_counts": pair_record["pair_relay_status_counts"],
        "pair_census": pair_record["pair_census"],
        "field": "arbitrary",
        "global_dimension_box": "gldim <= 3",
    }


def load_or_create_manifest(
    manifest_path: Path,
    configuration: dict,
) -> dict:
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text())
        if manifest["schema"] != MANIFEST_SCHEMA:
            raise AssertionError("profile manifest schema changed")
        if manifest["configuration"] != configuration:
            raise AssertionError(
                "existing profile shards use a different immutable run "
                "configuration"
            )
    else:
        manifest = {
            "schema": MANIFEST_SCHEMA,
            "status": "partial",
            "created_at": timestamp(),
            "updated_at": timestamp(),
            "configuration": configuration,
            "software": {
                "python": platform.python_version(),
                "implementation": platform.python_implementation(),
                "engine": "repository maintained lib.cartan_search API",
            },
            "completed_shards_zero_based": [],
            "invocations": [],
        }
    for invocation in manifest["invocations"]:
        if invocation["status"] == "running":
            invocation["status"] = "interrupted"
            invocation["interruption_detected_at"] = timestamp()
    return manifest


def load_existing_shards(shard_dir: Path, pairs) -> dict[int, dict]:
    rows = {}
    for shard_index in range(CHUNK_COUNT):
        path = shard_path(shard_dir, shard_index)
        if not path.exists():
            continue
        row = json.loads(path.read_text())
        validate_shard(row, pairs, shard_index)
        rows[shard_index] = row
    return rows


def merge_shards(rows, pairs, args) -> dict:
    started = time.perf_counter()
    if set(rows) != set(range(CHUNK_COUNT)):
        raise AssertionError("cannot merge an incomplete shard set")

    fixed_statuses: collections.Counter[str] = collections.Counter()
    orbit_sizes: collections.Counter[int] = collections.Counter()
    fixed_occurrences = 0
    labeled_checksum = 0
    profile_orbits = 0
    survivors = set()
    for shard_index in range(CHUNK_COUNT):
        row = rows[shard_index]
        validate_shard(row, pairs, shard_index)
        census = row["census"]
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
        survivors.update(freeze(row) for row in row["surviving_profiles"])
        if len(survivors) - before != int(
            census["survivor_profile_orbits"]
        ):
            raise AssertionError("profile shards have overlapping survivors")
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
    shard_seconds = tuple(
        float(rows[index]["seconds"]) for index in range(CHUNK_COUNT)
    )
    output = {
        "schema": OUTPUT_SCHEMA,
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
        "sharding": {
            "shards": CHUNK_COUNT,
            "partition": (
                "zero-based sorted pair index congruent to shard index "
                "modulo 128"
            ),
            "shard_directory": str(args.shard_dir),
            "all_shards_revalidated_before_merge": True,
            "shard_pair_counts": [
                int(rows[index]["pair_count"])
                for index in range(CHUNK_COUNT)
            ],
            "shard_seconds": shard_seconds,
            "shard_peak_rss_kib": [
                int(rows[index]["worker_peak_rss_kib"])
                for index in range(CHUNK_COUNT)
            ],
        },
        "profile_census": profile_census,
        "profile_relay_status_counts": dict(sorted(terminal_statuses.items())),
        "terminal_relay_survivor_count": len(terminal_survivors),
        "terminal_relay_survivors": terminal_survivors,
        "timings": {
            "sum_profile_shard_seconds": sum(shard_seconds),
            "maximum_profile_shard_seconds": max(shard_seconds),
            "median_profile_shard_seconds": statistics.median(shard_seconds),
            "profile_relay_seconds": terminal_seconds,
            "merge_seconds": time.perf_counter() - started,
        },
        "checksums": {
            "expected_weak_cartan_compositions": math.comb(37, 8),
            "profile_orbit_count": sum(orbit_sizes.values()),
            "labeled_profile_weight": sum(
                size * count for size, count in orbit_sizes.items()
            ),
        },
        "conclusion": (
            "the exact arbitrary-field dimension-32 profile frontier is "
            "reduced to the recorded terminal radical-layer profiles"
        ),
        "command": "uv run python " + shlex.join(sys.argv),
    }
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", required=True, type=Path)
    parser.add_argument("--shard-dir", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument(
        "--shards",
        help="zero-based comma/range selection; default is all 128 shards",
    )
    args = parser.parse_args()
    if args.workers < 1:
        raise ValueError("workers must be positive")
    requested = parse_shards(args.shards)
    invocation_started = time.perf_counter()

    pair_record = json.loads(args.pairs.read_text())
    pairs = validate_pair_source(pair_record)
    configuration = immutable_configuration(args, pair_record, pairs)
    manifest_path = args.shard_dir / "manifest.json"

    with exclusive_run_lock(args.shard_dir):
        manifest = load_or_create_manifest(manifest_path, configuration)
        existing = load_existing_shards(args.shard_dir, pairs)
        invocation = {
            "invocation": len(manifest["invocations"]) + 1,
            "status": "running",
            "started_at": timestamp(),
            "pid": os.getpid(),
            "workers": min(args.workers, len(requested)),
            "requested_shards_zero_based": requested,
            "command": "uv run python " + shlex.join(sys.argv),
        }
        manifest["invocations"].append(invocation)
        manifest["completed_shards_zero_based"] = sorted(existing)
        manifest["updated_at"] = timestamp()
        atomic_write_json(manifest_path, manifest)

        missing = tuple(index for index in requested if index not in existing)
        payloads = tuple(
            (
                index,
                pair_indices(index, len(pairs)),
                tuple(pairs[pair] for pair in pair_indices(index, len(pairs))),
            )
            for index in missing
        )
        generated = []
        if payloads:
            with concurrent.futures.ProcessPoolExecutor(
                max_workers=min(args.workers, len(payloads))
            ) as executor:
                futures = {
                    executor.submit(profile_shard, payload): payload[0]
                    for payload in payloads
                }
                for future in concurrent.futures.as_completed(futures):
                    shard_index = futures[future]
                    row = future.result()
                    validate_shard(row, pairs, shard_index)
                    atomic_write_json(
                        shard_path(args.shard_dir, shard_index),
                        row,
                    )
                    existing[shard_index] = row
                    generated.append(shard_index)
                    manifest["completed_shards_zero_based"] = sorted(existing)
                    manifest["updated_at"] = timestamp()
                    atomic_write_json(manifest_path, manifest)
                    print(
                        json.dumps(
                            {
                                "stage": "shard_complete",
                                "shard": shard_index,
                                "completed_shards": len(existing),
                                "pair_count": row["pair_count"],
                                "profile_orbits": row["census"][
                                    "profile_orbits"
                                ],
                                "survivor_profile_orbits": row["census"][
                                    "survivor_profile_orbits"
                                ],
                                "seconds": row["seconds"],
                                "worker_peak_rss_kib": row[
                                    "worker_peak_rss_kib"
                                ],
                            }
                        ),
                        flush=True,
                    )

        merged = False
        if len(existing) == CHUNK_COUNT:
            output = merge_shards(existing, pairs, args)
            atomic_write_json(args.output, output)
            merged = True
        elif args.output.exists():
            raise AssertionError(
                "final output exists although the shard set is incomplete"
            )

        invocation["status"] = "completed"
        invocation["finished_at"] = timestamp()
        invocation["generated_shards_zero_based"] = sorted(generated)
        invocation["skipped_existing_shards_zero_based"] = sorted(
            set(requested) - set(generated)
        )
        invocation["elapsed_seconds"] = (
            time.perf_counter() - invocation_started
        )
        invocation["parent_peak_rss_kib"] = resource.getrusage(
            resource.RUSAGE_SELF
        ).ru_maxrss
        invocation["merged_final_artifact"] = merged
        manifest["status"] = "complete" if merged else "partial"
        manifest["completed_shards_zero_based"] = sorted(existing)
        manifest["updated_at"] = timestamp()
        atomic_write_json(manifest_path, manifest)

        print(
            json.dumps(
                {
                    "stage": "invocation_complete",
                    "requested_shards": requested,
                    "generated_shards": sorted(generated),
                    "skipped_existing_shards": sorted(
                        set(requested) - set(generated)
                    ),
                    "completed_shards": len(existing),
                    "total_shards": CHUNK_COUNT,
                    "merged_final_artifact": merged,
                    "elapsed_seconds": invocation["elapsed_seconds"],
                    "parent_peak_rss_kib": invocation[
                        "parent_peak_rss_kib"
                    ],
                },
                indent=2,
            ),
            flush=True,
        )


if __name__ == "__main__":
    try:
        main()
    except RunLockError as error:
        raise SystemExit(str(error)) from error
