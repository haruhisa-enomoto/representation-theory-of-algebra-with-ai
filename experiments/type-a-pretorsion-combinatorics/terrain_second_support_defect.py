#!/usr/bin/env python3
"""Verify the exact second support-defect decomposition for terrain graphs."""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime
from itertools import combinations
import json
from math import comb, factorial
from pathlib import Path
import platform
import time


Edge = tuple[int, int]


def is_terrain(edges: tuple[Edge, ...], support_size: int) -> bool:
    chosen = set(edges)
    return all(
        (a, c) not in chosen or (b, d) not in chosen or (a, d) in chosen
        for a, b, c, d in combinations(range(support_size), 4)
    )


def crossing_pair_count(edges: tuple[Edge, ...], support_size: int) -> int:
    chosen = set(edges)
    return sum(
        (a, c) in chosen and (b, d) in chosen
        for a, b, c, d in combinations(range(support_size), 4)
    )


def direct_counts(edge_count: int) -> Counter[str]:
    support_size = 2 * edge_count - 2
    available = list(combinations(range(support_size), 2))
    result: Counter[str] = Counter()
    for edges in combinations(available, edge_count):
        support = {endpoint for edge in edges for endpoint in edge}
        if len(support) != support_size or not is_terrain(edges, support_size):
            continue
        degrees = Counter(endpoint for edge in edges for endpoint in edge)
        profile = tuple(sorted(degrees.values(), reverse=True))
        crossing_pairs = crossing_pair_count(edges, support_size)
        if profile == (3,) + (1,) * (support_size - 1) and crossing_pairs == 0:
            result["noncrossing_star"] += 1
        elif profile == (2, 2) + (1,) * (support_size - 2):
            if crossing_pairs == 0:
                result["noncrossing_paths"] += 1
            elif crossing_pairs == 1:
                result["completed_crossing"] += 1
            else:
                result["unexpected"] += 1
        else:
            result["unexpected"] += 1
    return result


def kreweras_count(edge_count: int, four_blocks: int, three_blocks: int) -> int:
    """NC partitions of [2k-2] with the specified blocks and all others pairs."""
    vertex_count = 2 * edge_count - 2
    pair_blocks = edge_count - 2 - four_blocks - three_blocks
    if pair_blocks < 0:
        return 0
    block_count = pair_blocks + four_blocks + three_blocks
    denominator = factorial(vertex_count - block_count + 1)
    denominator *= factorial(pair_blocks)
    denominator *= factorial(four_blocks)
    denominator *= factorial(three_blocks)
    return factorial(vertex_count) // denominator


def predicted_counts(edge_count: int) -> dict[str, int]:
    one_four_block = kreweras_count(edge_count, four_blocks=1, three_blocks=0)
    two_three_blocks = kreweras_count(edge_count, four_blocks=0, three_blocks=2)
    catalan = comb(2 * edge_count, edge_count) // (edge_count + 1)
    total_closed_form = (
        catalan
        * (edge_count - 1)
        * (edge_count - 2)
        * (9 * edge_count - 1)
        // (4 * (2 * edge_count - 1))
    )
    result = {
        "one_four_block_partitions": one_four_block,
        "two_three_block_partitions": two_three_blocks,
        "noncrossing_star": 4 * one_four_block,
        "noncrossing_paths": 8 * one_four_block + 9 * two_three_blocks,
        "completed_crossing": one_four_block,
    }
    result["total"] = (
        result["noncrossing_star"]
        + result["noncrossing_paths"]
        + result["completed_crossing"]
    )
    assert result["total"] == total_closed_form
    assert one_four_block == comb(2 * edge_count - 2, edge_count - 3)
    return result


def compute(
    direct_from: int,
    direct_through: int,
    triangle_json: Path | None,
) -> dict:
    assert 3 <= direct_from <= direct_through <= 6
    started = time.perf_counter()
    rows = []
    for edge_count in range(direct_from, direct_through + 1):
        direct = direct_counts(edge_count)
        predicted = predicted_counts(edge_count)
        assert direct.get("unexpected", 0) == 0
        for family in (
            "noncrossing_star",
            "noncrossing_paths",
            "completed_crossing",
        ):
            assert direct[family] == predicted[family]
        assert sum(direct.values()) == predicted["total"]
        rows.append(
            {
                "edge_count": edge_count,
                "support_size": 2 * edge_count - 2,
                "direct": dict(direct),
                "predicted": predicted,
            }
        )
    triangle_cross_check = None
    if triangle_json is not None:
        triangle = json.loads(triangle_json.read_text())
        checked = []
        for column in triangle["columns"]:
            edge_count = column["edge_count"]
            if edge_count < 3:
                continue
            support_size = 2 * edge_count - 2
            actual = column["by_support_size"][support_size]
            expected = predicted_counts(edge_count)["total"]
            assert actual == expected
            checked.append(
                {
                    "edge_count": edge_count,
                    "support_size": support_size,
                    "value": actual,
                }
            )

        triangle_cross_check = {
            "input": str(triangle_json),
            "schema": triangle["schema"],
            "edge_count": [checked[0]["edge_count"], checked[-1]["edge_count"]],
            "rows": checked,
        }

    return {
        "schema": "terrain-second-support-defect-v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "backend": "complete direct enumeration of the closed second support-defect strata",
        "python": platform.python_version(),
        "platform": platform.platform(),
        "deterministic": True,
        "scope": {
            "edge_count": [direct_from, direct_through],
            "support_size": "2k-2",
        },
        "conventions": {
            "terrain": "crossing edges {a,c},{b,d} force {a,d} for a<b<c<d",
            "reduced": "all support vertices are incident with an edge",
            "family_order": [
                "noncrossing_star",
                "noncrossing_paths",
                "completed_crossing",
            ],
        },
        "rows": rows,
        "support_triangle_cross_check": triangle_cross_check,
        "elapsed_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--direct-from", type=int, default=3)
    parser.add_argument("--direct-through", type=int, default=6)
    parser.add_argument("--compact", action="store_true")
    parser.add_argument("--output-json", type=Path)
    parser.add_argument("--triangle-json", type=Path)
    args = parser.parse_args()
    serialized = json.dumps(
        compute(args.direct_from, args.direct_through, args.triangle_json),
        indent=None if args.compact else 2,
    )
    if args.output_json is None:
        print(serialized)
    else:
        args.output_json.write_text(serialized + "\n")


if __name__ == "__main__":
    main()
