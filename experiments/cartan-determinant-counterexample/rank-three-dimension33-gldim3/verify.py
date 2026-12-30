#!/usr/bin/env python3
"""Verify the exact dimension-33 rank-three pair-stage artifact."""

from __future__ import annotations

import argparse
import fcntl
import itertools
import json
import math
import os
import platform
import shlex
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_search import (  # noqa: E402
    determinant,
    gldim_three_pair_relay_profile_screen,
    matrix_transpose,
    radical_square_corner_budgets,
    second_syzygy_composition_dimensions,
)


DIMENSION = 33
RANK = 3
PAIR_SCHEMA = "rank-three-dimension33-gldim3-pair-relay-v1"
VERIFY_SCHEMA = "rank-three-dimension33-gldim3-pair-verification-v1"
PERMUTATIONS = tuple(itertools.permutations(range(RANK)))


def freeze(value):
    if isinstance(value, list):
        return tuple(freeze(entry) for entry in value)
    return value


def atomic_write_json(path: Path, value: object) -> None:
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


def transpose(matrix):
    return tuple(tuple(row) for row in zip(*matrix, strict=True))


def transform_matrix(matrix, permutation, opposite):
    transformed = tuple(
        tuple(
            matrix[permutation[row]][permutation[column]]
            for column in range(RANK)
        )
        for row in range(RANK)
    )
    return transpose(transformed) if opposite else transformed


def canonical_pair(cartan, arrows):
    return min(
        (
            transform_matrix(cartan, permutation, opposite),
            transform_matrix(arrows, permutation, opposite),
        )
        for permutation in PERMUTATIONS
        for opposite in (False, True)
    )


def pair_orbit_size(cartan, arrows):
    return len(
        {
            (
                transform_matrix(cartan, permutation, opposite),
                transform_matrix(arrows, permutation, opposite),
            )
            for permutation in PERMUTATIONS
            for opposite in (False, True)
        }
    )


def strongly_connected(arrows) -> bool:
    for adjacency in (arrows, transpose(arrows)):
        seen = {0}
        stack = [0]
        while stack:
            source = stack.pop()
            for target, multiplicity in enumerate(adjacency[source]):
                if multiplicity and target not in seen:
                    seen.add(target)
                    stack.append(target)
        if len(seen) != RANK:
            return False
    return True


def walks(arrows, length):
    partial = tuple((vertex,) for vertex in range(RANK))
    for _step in range(length):
        partial = tuple(
            (*walk, target)
            for walk in partial
            for target in range(RANK)
            if arrows[walk[-1]][target]
        )
    return partial


def has_length_three_capacity(cartan, arrows) -> bool:
    higher = radical_square_corner_budgets(cartan, arrows)
    return any(
        all(
            higher[walk[end]][walk[start]] > 0
            for start in range(len(walk))
            for end in range(start + 2, len(walk))
        )
        for walk in walks(arrows, 3)
    )


def validate_survivor(cartan, arrows) -> int:
    if (
        len(cartan) != RANK
        or len(arrows) != RANK
        or any(len(row) != RANK for row in (*cartan, *arrows))
    ):
        raise AssertionError("stored pair does not have rank three")
    if (
        any(value < 0 for row in cartan for value in row)
        or any(cartan[vertex][vertex] < 1 for vertex in range(RANK))
        or sum(map(sum, cartan)) != DIMENSION
        or determinant(cartan) != -1
    ):
        raise AssertionError("stored Cartan matrix has the wrong scope")
    if (
        any(value < 0 for row in arrows for value in row)
        or any(arrows[vertex][vertex] for vertex in range(RANK))
        or not strongly_connected(arrows)
    ):
        raise AssertionError("stored arrow matrix has the wrong scope")
    radical_square_corner_budgets(cartan, arrows)
    for side_cartan, side_arrows in (
        (cartan, arrows),
        (matrix_transpose(cartan), matrix_transpose(arrows)),
    ):
        omega_two = second_syzygy_composition_dimensions(
            side_cartan,
            side_arrows,
        )
        if any(value < 0 for row in omega_two for value in row):
            raise AssertionError("stored pair has a negative second syzygy")
    if not has_length_three_capacity(cartan, arrows):
        raise AssertionError("stored pair has no length-three capacity")
    if canonical_pair(cartan, arrows) != (cartan, arrows):
        raise AssertionError("stored pair is not canonical")
    screen = gldim_three_pair_relay_profile_screen(cartan, arrows)
    if not screen.not_excluded or screen.status != "not_excluded":
        raise AssertionError("stored pair does not survive the pair relay")
    return pair_orbit_size(cartan, arrows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    started = time.perf_counter()

    lock_path = args.pairs.with_name(f".{args.pairs.name}.lock")
    lock_handle = lock_path.open("a+")
    try:
        try:
            fcntl.flock(
                lock_handle.fileno(),
                fcntl.LOCK_SH | fcntl.LOCK_NB,
            )
        except BlockingIOError as error:
            raise RuntimeError("pair artifact is still being generated") from error

        record = json.loads(args.pairs.read_text())
        if record["schema"] != PAIR_SCHEMA:
            raise AssertionError("pair artifact schema changed")
        scope = record["scope"]
        if scope != {
            "rank": RANK,
            "dimension": DIMENSION,
            "determinant": -1,
            "split_basic": True,
            "field": "arbitrary",
            "global_dimension_box": "gldim <= 3",
            "pair_scope": "loopless strongly connected Cartan/arrow pairs",
            "symmetry": "six vertex permutations times opposition",
        }:
            raise AssertionError("pair artifact scope changed")

        census = record["pair_census"]
        expected_compositions = math.comb(
            DIMENSION - RANK + RANK * RANK - 1,
            RANK * RANK - 1,
        )
        if (
            census["dimension"] != DIMENSION
            or census["cartan_compositions"] != expected_compositions
        ):
            raise AssertionError("weak-composition census failed")
        orbit_sizes = {
            int(size): int(count)
            for size, count in census[
                "pair_orbit_size_distribution"
            ].items()
        }
        if (
            any(size <= 0 or 12 % size for size in orbit_sizes)
            or sum(orbit_sizes.values()) != census["pair_orbits"]
            or sum(size * count for size, count in orbit_sizes.items())
            != census["j3_capacity_labeled_pairs"]
        ):
            raise AssertionError("full pair-orbit checksum failed")
        if not (
            census["cartan_compositions"]
            >= census["det_minus_one_labeled_cartans"]
            and census["strongly_connected_labeled_pairs"]
            >= census["nonnegative_syzygy_labeled_pairs"]
            >= census["j3_capacity_labeled_pairs"]
        ):
            raise AssertionError("full census counts are not monotone")

        statuses = {
            str(status): int(count)
            for status, count in record[
                "pair_relay_status_counts"
            ].items()
        }
        allowed_statuses = {
            "left_betti_capacity",
            "left_terminal_p01",
            "left_q2_relay_p01",
            "right_betti_capacity",
            "right_terminal_p01",
            "right_q2_relay_p01",
            "not_excluded",
        }
        if (
            not set(statuses) <= allowed_statuses
            or sum(statuses.values()) != census["pair_orbits"]
        ):
            raise AssertionError("pair-relay partition failed")

        survivors = tuple(
            freeze(pair) for pair in record["pair_relay_survivors"]
        )
        if (
            len(survivors) != record["pair_relay_survivor_count"]
            or len(survivors) != statuses.get("not_excluded", 0)
            or len(set(survivors)) != len(survivors)
            or tuple(sorted(survivors)) != survivors
        ):
            raise AssertionError("pair-relay survivor handoff failed")
        survivor_orbit_sizes: dict[int, int] = {}
        for cartan, arrows in survivors:
            size = validate_survivor(cartan, arrows)
            survivor_orbit_sizes[size] = (
                survivor_orbit_sizes.get(size, 0) + 1
            )

        verification = {
            "schema": VERIFY_SCHEMA,
            "status": "verified-computationally",
            "verified": True,
            "scope": record["scope"],
            "checks": {
                "weak_composition_count": expected_compositions,
                "pair_orbit_count": census["pair_orbits"],
                "pair_labeled_checksum": (
                    census["j3_capacity_labeled_pairs"]
                ),
                "pair_relay_partition": sum(statuses.values()),
                "pair_relay_survivors": len(survivors),
                "survivor_orbit_size_distribution": {
                    str(size): count
                    for size, count in sorted(
                        survivor_orbit_sizes.items()
                    )
                },
                "all_survivors_in_scope": True,
                "all_survivors_canonical": True,
                "all_survivors_relay_rechecked": True,
            },
            "software": {
                "python": platform.python_version(),
                "implementation": platform.python_implementation(),
                "engine": "repository maintained lib.cartan_search API",
            },
            "seconds": time.perf_counter() - started,
            "command": "uv run python " + shlex.join(sys.argv),
            "conclusion": (
                "the exact dimension-33 pair artifact passes its census, "
                "symmetry, scope, and survivor-relay invariants"
            ),
        }
        atomic_write_json(args.output, verification)
        print(json.dumps(verification, indent=2), flush=True)
    finally:
        fcntl.flock(lock_handle.fileno(), fcntl.LOCK_UN)
        lock_handle.close()


if __name__ == "__main__":
    main()
