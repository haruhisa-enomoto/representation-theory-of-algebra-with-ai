#!/usr/bin/env python3
"""Certify the crossing formula for the Froese--Renken edge rank.

The search enumerates every strict D-permutation (Dumont derangement of the
second kind) in the requested closed rank range.  It independently computes
the two-row edge rank, inversions, crossings, nestings, and cycle classes.
"""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime
from itertools import combinations
import json
from math import comb
from pathlib import Path
import platform
import time
from typing import Iterator


Permutation = tuple[int, ...]

MEDIAN_GENOCCHI = [1, 2, 8, 56, 608, 9440]
FIRST_GENOCCHI = [1, 1, 3, 17, 155, 2073]
GENUS_ROWS = [
    [1],
    [1],
    [3],
    [13, 4],
    [67, 73, 14, 1],
    [381, 902, 580, 187, 22, 1],
]


def strict_d_permutations(half_size: int) -> Iterator[Permutation]:
    """Generate all strict D-permutations on ``[2 * half_size]``."""

    size = 2 * half_size
    permutation = [0] * size

    def extend(position: int, used: int) -> Iterator[Permutation]:
        if position > size:
            yield tuple(permutation)
            return
        for target in range(1, size + 1):
            bit = 1 << (target - 1)
            if used & bit:
                continue
            allowed = target > position if position % 2 else target < position
            if not allowed:
                continue
            permutation[position - 1] = target
            yield from extend(position + 1, used | bit)

    yield from extend(1, 0)


def inverse(permutation: Permutation) -> list[int]:
    result = [0] * (len(permutation) + 1)
    for position, value in enumerate(permutation, start=1):
        result[value] = position
    return result


def cycle_count(permutation: Permutation) -> int:
    unseen = set(range(1, len(permutation) + 1))
    result = 0
    while unseen:
        result += 1
        current = min(unseen)
        while current in unseen:
            unseen.remove(current)
            current = permutation[current - 1]
    return result


def inversion_count(permutation: Permutation) -> int:
    return sum(
        permutation[first] > permutation[second]
        for first in range(len(permutation))
        for second in range(first + 1, len(permutation))
    )


def two_row_statistics(permutation: Permutation) -> tuple[int, int, int]:
    """Return ``(K, I, cross_row_inversions)`` from the rank definition."""

    size = len(permutation)
    positions = inverse(permutation)
    mixed_increasing = sum(
        positions[first] % 2 == 0 and positions[second] % 2 == 1
        for first in range(1, size + 1)
        for second in range(first + 1, size + 1)
    )
    same_row_inversions = sum(
        permutation[first] > permutation[second]
        for parity in (0, 1)
        for first in range(parity, size, 2)
        for second in range(first + 2, size, 2)
    )
    cross_row_inversions = sum(
        permutation[first] > permutation[second]
        for first in range(size)
        for second in range(first + 1, size)
        if first % 2 != second % 2
    )
    return mixed_increasing, same_row_inversions, cross_row_inversions


def arc_statistics(permutation: Permutation) -> dict[str, int]:
    positions = inverse(permutation)
    cycle_class = Counter()
    for vertex in range(1, len(permutation) + 1):
        predecessor = positions[vertex]
        successor = permutation[vertex - 1]
        if predecessor < vertex > successor:
            cycle_class["cpeak"] += 1
        elif predecessor > vertex < successor:
            cycle_class["cval"] += 1
        elif predecessor < vertex < successor:
            cycle_class["cdrise"] += 1
        elif predecessor > vertex > successor:
            cycle_class["cdfall"] += 1
        else:
            raise AssertionError("strict D-permutations have no fixed points")

    upper = [
        (source, target)
        for source, target in enumerate(permutation, start=1)
        if source < target
    ]
    lower = [
        (source, target)
        for source, target in enumerate(permutation, start=1)
        if source > target
    ]
    upper_crossings = upper_nestings = 0
    for index, (first_source, first_target) in enumerate(upper):
        for second_source, second_target in upper[index + 1 :]:
            assert first_source < second_source
            upper_crossings += (
                first_source < second_source < first_target < second_target
            )
            upper_nestings += (
                first_source < second_source < second_target < first_target
            )
    lower_crossings = lower_nestings = 0
    for index, (first_source, first_target) in enumerate(lower):
        for second_source, second_target in lower[index + 1 :]:
            assert first_source < second_source
            lower_crossings += (
                first_target < second_target < first_source < second_source
            )
            lower_nestings += (
                second_target < first_target < first_source < second_source
            )

    return {
        **{
            name: cycle_class[name]
            for name in ("cpeak", "cval", "cdrise", "cdfall")
        },
        "ucross": upper_crossings,
        "lcross": lower_crossings,
        "unest": upper_nestings,
        "lnest": lower_nestings,
    }


def cycle_master_profile(permutation: Permutation) -> dict[str, int]:
    """Return the local profile retained by Deb--Sokal's second master fraction."""

    positions = inverse(permutation)
    cycle_class = {}
    for vertex in range(1, len(permutation) + 1):
        predecessor = positions[vertex]
        successor = permutation[vertex - 1]
        if predecessor < vertex > successor:
            cycle_class[vertex] = "cpeak"
        elif predecessor > vertex < successor:
            cycle_class[vertex] = "cval"
        elif predecessor < vertex < successor:
            cycle_class[vertex] = "cdrise"
        elif predecessor > vertex > successor:
            cycle_class[vertex] = "cdfall"
        else:
            raise AssertionError("strict D-permutations have no fixed points")

    size = len(permutation)
    ucross = [0] * (size + 1)
    unest = [0] * (size + 1)
    lcross = [0] * (size + 1)
    lnest = [0] * (size + 1)
    ucross_prime = [0] * (size + 1)
    unest_prime = [0] * (size + 1)
    for first, second, third, fourth in combinations(range(1, size + 1), 4):
        if permutation[first - 1] == third and permutation[second - 1] == fourth:
            ucross[second] += 1
            ucross_prime[third] += 1
        if permutation[first - 1] == fourth and permutation[second - 1] == third:
            unest[second] += 1
            unest_prime[third] += 1
        if permutation[third - 1] == first and permutation[fourth - 1] == second:
            lcross[third] += 1
        if permutation[fourth - 1] == first and permutation[third - 1] == second:
            lnest[third] += 1

    profile: Counter[str] = Counter()
    for vertex, kind in cycle_class.items():
        if kind == "cval":
            profile[f"A:{ucross[vertex] + unest[vertex]}"] += 1
        elif kind == "cpeak":
            profile[f"B:{lcross[vertex]},{lnest[vertex]}"] += 1
        elif kind == "cdfall":
            profile[f"C:{lcross[vertex]},{lnest[vertex]}"] += 1
        else:
            profile[f"D:{ucross_prime[vertex]},{unest_prime[vertex]}"] += 1
    return dict(sorted(profile.items()))


def master_profile_collision() -> dict[str, object]:
    witnesses = [
        (4, 1, 7, 3, 8, 5, 9, 2, 10, 6),
        (5, 1, 9, 3, 6, 4, 8, 2, 10, 7),
    ]
    rows = []
    for permutation in witnesses:
        assert all(
            target > position if position % 2 else target < position
            for position, target in enumerate(permutation, start=1)
        )
        assert cycle_count(permutation) == 1
        statistics = arc_statistics(permutation)
        edge_rank = (
            statistics["cdfall"]
            + statistics["ucross"]
            + statistics["lcross"]
        )
        rows.append(
            {
                "permutation": list(permutation),
                "edge_rank": edge_rank,
                "genus": (edge_rank - 4) // 2,
                "cycle_master_profile": cycle_master_profile(permutation),
            }
        )
    assert [row["edge_rank"] for row in rows] == [6, 4]
    assert [row["genus"] for row in rows] == [1, 0]
    assert rows[0]["cycle_master_profile"] == rows[1]["cycle_master_profile"]
    return {
        "scope": "two explicit D-cycles on [10]",
        "verdict": "the second cycle-aware master profile does not determine terrain edge rank or genus",
        "rows": rows,
    }


def census(maximum_half_size: int) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for half_size in range(1, maximum_half_size + 1):
        total = 0
        dcycles = 0
        genus_distribution: Counter[int] = Counter()
        rank_distribution: Counter[int] = Counter()
        for permutation in strict_d_permutations(half_size):
            total += 1
            stats = arc_statistics(permutation)
            crossings = stats["ucross"] + stats["lcross"]
            nestings = stats["unest"] + stats["lnest"]
            mixed, internal, cross_row = two_row_statistics(permutation)
            inversions = inversion_count(permutation)
            edge_rank = mixed - internal - comb(half_size + 1, 2)

            assert internal == nestings
            assert mixed == cross_row + comb(half_size, 2)
            assert edge_rank == inversions - half_size - 2 * nestings
            assert edge_rank == stats["cdfall"] + crossings
            assert stats["cval"] + stats["cdrise"] == half_size
            assert stats["cpeak"] + stats["cdfall"] == half_size
            assert stats["cpeak"] == stats["cval"]
            rank_distribution[edge_rank] += 1

            if cycle_count(permutation) != 1:
                continue
            dcycles += 1
            numerator = edge_rank - half_size + 1
            assert numerator >= 0 and numerator % 2 == 0
            genus = numerator // 2
            assert genus == (1 - stats["cpeak"] + crossings) // 2
            genus_distribution[genus] += 1

        assert total == MEDIAN_GENOCCHI[half_size - 1]
        assert dcycles == FIRST_GENOCCHI[half_size - 1]
        genus_row = [
            genus_distribution[index]
            for index in range(max(genus_distribution, default=0) + 1)
        ]
        assert genus_row == GENUS_ROWS[half_size - 1]
        rows.append(
            {
                "half_size": half_size,
                "strict_d_permutation_count": total,
                "dcycle_count": dcycles,
                "dcycle_genus_distribution": genus_row,
                "edge_rank_distribution": dict(sorted(rank_distribution.items())),
            }
        )
    return rows


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--through", type=int, default=6)
    parser.add_argument("--output-json", type=Path)
    return parser.parse_args()


def main() -> None:
    arguments = parse_arguments()
    if not 1 <= arguments.through <= 6:
        raise ValueError("--through must lie between 1 and 6")
    started = time.perf_counter()
    rows = census(arguments.through)
    payload = {
        "schema": "dumont-crossing-rank-v1",
        "generated_at": datetime.now().astimezone().isoformat(),
        "agent": "codex",
        "backend": "deterministic exhaustive Python enumeration",
        "deterministic": True,
        "scope": {"complete_half_size": [1, arguments.through]},
        "identities": {
            "edge_rank": "ell=cdfall+ucross+lcross",
            "dcycle_genus": "g=(1-cpeak+ucross+lcross)/2",
            "auxiliary": [
                "I=unest+lnest",
                "K=cross_row_inversions+binom(n,2)",
                "ell=inv-n-2(unest+lnest)",
            ],
        },
        "rows": rows,
        "cycle_master_rank_collision": master_profile_collision(),
        "software": {"python": platform.python_version()},
        "elapsed_seconds": time.perf_counter() - started,
    }
    encoded = json.dumps(payload, indent=2, sort_keys=True) + "\n"
    if arguments.output_json:
        arguments.output_json.write_text(encoded, encoding="utf-8")
    else:
        print(encoded, end="")


if __name__ == "__main__":
    main()
