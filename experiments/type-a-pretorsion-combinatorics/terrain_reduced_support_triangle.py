#!/usr/bin/env python3
"""Compute the edge/support triangle of reduced terrain graphs exactly."""

from __future__ import annotations

import argparse
from datetime import datetime
from itertools import combinations
import json
from math import comb
from pathlib import Path
import platform
import time


def second_kind_next(
    polynomial: dict[tuple[int, int], int], maximum_q_degree: int
) -> dict[tuple[int, int], int]:
    result: dict[tuple[int, int], int] = {}
    for (x_degree, q_degree), coefficient in polynomial.items():
        for new_x_degree in range(x_degree + 1):
            power = x_degree - new_x_degree + 1
            for increment in range(
                min(power, maximum_q_degree - q_degree) + 1
            ):
                key = new_x_degree + increment, q_degree + increment
                result[key] = result.get(key, 0) + coefficient * comb(
                    power, increment
                )
    return result


def path_edge_free_row(
    vertex_count: int, maximum_edge_count: int
) -> list[int]:
    if vertex_count == 0:
        return [1] + [0] * maximum_edge_count
    polynomial = {(0, 0): 1}
    for _ in range(1, vertex_count):
        polynomial = second_kind_next(polynomial, maximum_edge_count)
    normalized = [0] * (maximum_edge_count + 1)
    for (_, q_degree), coefficient in polynomial.items():
        normalized[q_degree] += coefficient

    result: list[int] = []
    for degree in range(maximum_edge_count + 1):
        coefficient = normalized[degree]
        for lower_degree in range(degree):
            coefficient -= result[lower_degree] * comb(
                vertex_count - 1, degree - lower_degree
            )
        result.append(coefficient)
    return result


def multiply_one_plus_power(row: list[int], exponent: int) -> list[int]:
    return [
        sum(
            comb(exponent, increment) * row[degree - increment]
            for increment in range(min(exponent, degree) + 1)
        )
        for degree in range(len(row))
    ]


def reduced_triangle(maximum_edge_count: int) -> list[list[int]]:
    maximum_support = 2 * maximum_edge_count
    full_rows = []
    for vertex_count in range(maximum_support + 1):
        path_free = path_edge_free_row(
            vertex_count, maximum_edge_count
        )
        full_rows.append(
            multiply_one_plus_power(
                path_free, max(0, vertex_count - 1)
            )
        )

    reduced = []
    for support_size in range(maximum_support + 1):
        reduced.append(
            [
                sum(
                    (-1) ** (support_size - vertex_count)
                    * comb(support_size, vertex_count)
                    * full_rows[vertex_count][edge_count]
                    for vertex_count in range(support_size + 1)
                )
                for edge_count in range(maximum_edge_count + 1)
            ]
        )
    return reduced


def is_terrain(edges: tuple[tuple[int, int], ...], support_size: int) -> bool:
    chosen = set(edges)
    return all(
        (a, c) not in chosen or (b, d) not in chosen or (a, d) in chosen
        for a, b, c, d in combinations(range(support_size), 4)
    )


def direct_reduced_total(edge_count: int) -> int:
    if edge_count == 0:
        return 1
    total = 0
    for support_size in range(2, 2 * edge_count + 1):
        available = list(combinations(range(support_size), 2))
        for edges in combinations(available, edge_count):
            support = {endpoint for edge in edges for endpoint in edge}
            if len(support) == support_size and is_terrain(
                edges, support_size
            ):
                total += 1
    return total


def catalan(index: int) -> int:
    return comb(2 * index, index) // (index + 1)


def compute(maximum_edge_count: int, direct_through: int) -> dict:
    assert 1 <= direct_through <= 5
    assert direct_through <= maximum_edge_count <= 20
    started = time.perf_counter()
    triangle = reduced_triangle(maximum_edge_count)

    totals = []
    for edge_count in range(maximum_edge_count + 1):
        column = [
            triangle[support_size][edge_count]
            for support_size in range(2 * edge_count + 1)
        ]
        assert min(column) >= 0
        assert all(
            triangle[support_size][edge_count] == 0
            for support_size in range(2 * edge_count + 1, len(triangle))
        )
        if edge_count:
            assert column[2 * edge_count] == catalan(edge_count)
            assert column[2 * edge_count - 1] == (
                3 * (edge_count - 1) * catalan(edge_count) // 2
            )
        totals.append(sum(column))

    direct_totals = [
        direct_reduced_total(edge_count)
        for edge_count in range(direct_through + 1)
    ]
    assert direct_totals == totals[: direct_through + 1]

    return {
        "schema": "terrain-reduced-support-triangle-v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "backend": "exact q-Gandhi normalization, binomial inversion, and bounded direct reduced-type enumeration",
        "python": platform.python_version(),
        "platform": platform.platform(),
        "deterministic": True,
        "scope": {
            "edge_count": [0, maximum_edge_count],
            "support_size": [0, 2 * maximum_edge_count],
            "independent_direct_edge_count": [0, direct_through],
        },
        "conventions": {
            "reduced": "terrain-like ordered graph with no isolated vertices",
            "support_size": "number of vertices, all of which are incident with an edge",
            "edge_count": "number of edges, including consecutive-vertex edges",
        },
        "totals_by_edge_count": totals,
        "independent_direct_totals": direct_totals,
        "columns": [
            {
                "edge_count": edge_count,
                "total": totals[edge_count],
                "by_support_size": [
                    triangle[support_size][edge_count]
                    for support_size in range(2 * edge_count + 1)
                ],
                "top_catalan": catalan(edge_count)
                if edge_count
                else 1,
                "first_defect": (
                    3 * (edge_count - 1) * catalan(edge_count) // 2
                    if edge_count
                    else 0
                ),
            }
            for edge_count in range(maximum_edge_count + 1)
        ],
        "elapsed_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-k", type=int, default=15)
    parser.add_argument("--direct-through", type=int, default=5)
    parser.add_argument("--compact", action="store_true")
    parser.add_argument("--output-json", type=Path)
    args = parser.parse_args()
    serialized = json.dumps(
        compute(args.max_k, args.direct_through),
        indent=None if args.compact else 2,
    )
    if args.output_json is None:
        print(serialized)
    else:
        args.output_json.write_text(serialized + "\n")


if __name__ == "__main__":
    main()
