#!/usr/bin/env python3
"""Certify the primitive two-theta genus-two insertion grammar."""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime
from functools import lru_cache
from itertools import combinations
import json
from pathlib import Path
import platform
import time

from subcat.terrain_theta import (
    Graph,
    core_category,
    is_terrain,
    one_cycle_cores,
    one_cycle_theta_core_count,
    primitive_two_theta_core_count,
    theta_insertion_slot_count,
    theta_insertion_slot_visible,
)


@lru_cache(None)
def mapped_cores(support: tuple[int, ...]) -> tuple[Graph, ...]:
    return tuple(
        frozenset((support[first], support[second]) for first, second in core)
        for core in one_cycle_cores(len(support))
    )


def expected_category_slots(vertex_count: int) -> dict[str, int]:
    if vertex_count < 6:
        raise ValueError("the stable category table starts at six vertices")
    n = vertex_count
    return {
        "both-boundary": 4 * n + 10,
        "interior-middle-1": (n - 4) * (4 * n + 6),
        "interior-middle-ge-2": (n - 4) * (n - 5) * (4 * n + 8),
        "one-boundary-long-exterior-1": 8 * n + 12,
        "one-boundary-long-exterior-2": 16 * n + 22,
        "one-boundary-long-exterior-ge-3": 2 * (n - 6) * (10 * n + 15),
        "one-boundary-middle-0": 8 * n + 14,
        "one-boundary-middle-1": 16 * n + 22,
    }


def slot_row(vertex_count: int) -> dict[str, object]:
    by_category: Counter[str] = Counter()
    for core in one_cycle_cores(vertex_count):
        by_category[core_category(core, vertex_count)] += sum(
            theta_insertion_slot_visible(core, vertex, gap, vertex_count)
            for vertex in range(vertex_count)
            for gap in range(vertex_count - 1)
        )
    if vertex_count >= 6:
        expected = expected_category_slots(vertex_count)
        assert {
            category: by_category[category] for category in expected
        } == expected
        assert set(by_category) <= set(expected)
    total = sum(by_category.values())
    assert total == theta_insertion_slot_count(vertex_count)
    return {
        "vertex_count": vertex_count,
        "theta_core_count": one_cycle_theta_core_count(vertex_count),
        "visible_slot_count": total,
        "visible_slots_by_category": dict(sorted(by_category.items())),
    }


def direct_two_theta_graphs(vertex_count: int) -> set[Graph]:
    vertices = set(range(vertex_count))
    result: set[Graph] = set()
    for articulation in range(vertex_count):
        others = sorted(vertices - {articulation})
        for first_size in range(4, vertex_count - 2):
            for chosen in combinations(others, first_size - 1):
                first_support = tuple(sorted(chosen + (articulation,)))
                second_support = tuple(
                    sorted((vertices - set(chosen)) | {articulation})
                )
                if len(second_support) < 4 or first_support >= second_support:
                    continue
                for first in mapped_cores(first_support):
                    for second in mapped_cores(second_support):
                        graph = first | second
                        if is_terrain(graph):
                            result.add(graph)
    return result


def inserted_two_theta_graphs(vertex_count: int) -> set[Graph]:
    result: set[Graph] = set()
    for outer_size in range(4, vertex_count - 2):
        inner_size = vertex_count + 1 - outer_size
        for outer in one_cycle_cores(outer_size):
            for gap in range(outer_size - 1):
                outer_support = tuple(
                    list(range(gap + 1))
                    + list(range(gap + inner_size, vertex_count))
                )
                inserted = tuple(range(gap + 1, gap + inner_size))
                mapped_outer = frozenset(
                    (outer_support[first], outer_support[second])
                    for first, second in outer
                )
                for vertex in range(outer_size):
                    if not theta_insertion_slot_visible(
                        outer, vertex, gap, outer_size
                    ):
                        continue
                    articulation = outer_support[vertex]
                    inner_support = (
                        (articulation,) + inserted
                        if vertex <= gap
                        else inserted + (articulation,)
                    )
                    for inner in mapped_cores(inner_support):
                        graph = mapped_outer | inner
                        assert is_terrain(graph)
                        assert (0, vertex_count - 1) in graph
                        result.add(graph)
    return result


def pair_row(vertex_count: int) -> dict[str, int]:
    direct = direct_two_theta_graphs(vertex_count)
    primitive = {
        graph for graph in direct if (0, vertex_count - 1) in graph
    }
    inserted = inserted_two_theta_graphs(vertex_count)
    assert primitive == inserted
    expected_primitive = primitive_two_theta_core_count(vertex_count)
    assert len(primitive) == expected_primitive
    decomposable = sum(
        one_cycle_theta_core_count(first_size)
        * one_cycle_theta_core_count(vertex_count + 1 - first_size)
        for first_size in range(4, vertex_count - 2)
    )
    assert len(direct) == len(primitive) + decomposable
    return {
        "vertex_count": vertex_count,
        "all_two_theta_core_count": len(direct),
        "primitive_two_theta_core_count": len(primitive),
        "decomposable_interval_gluing_count": decomposable,
    }


def compute(theta_through: int, pair_through: int) -> dict[str, object]:
    if theta_through < 6:
        raise ValueError("--theta-through must be at least 6")
    if not 7 <= pair_through <= theta_through:
        raise ValueError("--pair-through must lie from 7 to --theta-through")
    started = time.perf_counter()
    slot_rows = [slot_row(size) for size in range(4, theta_through + 1)]
    pair_rows = [pair_row(size) for size in range(7, pair_through + 1)]
    polynomial_rows = []
    for size in range(10, theta_through + 4):
        numerator = 2 * (
            size**6
            - 5 * size**5
            - 90 * size**4
            + 585 * size**3
            + 119 * size**2
            - 2650 * size
            - 4350
        )
        assert numerator % 15 == 0
        count = primitive_two_theta_core_count(size)
        assert count == numerator // 15
        polynomial_rows.append(
            {"vertex_count": size, "primitive_count": count}
        )
    return {
        "schema": "terrain-two-theta-cores-v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "backend": "exact theta-template slot scan and complete block-pair census",
        "python": platform.python_version(),
        "deterministic": True,
        "scope": {
            "theta_slot_vertex_count": [4, theta_through],
            "complete_two_theta_pair_vertex_count": [7, pair_through],
            "closed_polynomial_check_vertex_count": [10, theta_through + 3],
        },
        "visible_slot_formula": {
            "4": 40,
            "5": 220,
            "stable": "4r^3-4r^2-40r+36 (r>=6)",
        },
        "primitive_convolution": "V_n=sum_{r=4}^{n-3} W_r u_{n+1-r}",
        "slot_rows": slot_rows,
        "pair_rows": pair_rows,
        "polynomial_rows": polynomial_rows,
        "elapsed_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--theta-through", type=int, default=14)
    parser.add_argument("--pair-through", type=int, default=9)
    parser.add_argument("--output-json", type=Path)
    arguments = parser.parse_args()
    payload = compute(arguments.theta_through, arguments.pair_through)
    encoded = json.dumps(payload, indent=2, sort_keys=True) + "\n"
    if arguments.output_json:
        arguments.output_json.write_text(encoded, encoding="utf-8")
    else:
        print(encoded, end="")


if __name__ == "__main__":
    main()
