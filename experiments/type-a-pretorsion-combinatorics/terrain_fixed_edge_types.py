#!/usr/bin/env python3
"""Certify fixed-edge support types for path-edge-free terrain graphs.

The first computation enumerates reduced ordered terrain graphs with a fixed
number of edges and no isolated vertices.  The second computes the normalized
terrain coefficients independently from the second-kind q-Gandhi recurrence.
The support-compression formula is then checked across the requested rectangle.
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


def is_terrain(edges: tuple[tuple[int, int], ...], vertex_count: int) -> bool:
    chosen = set(edges)
    return all(
        (a, c) not in chosen or (b, d) not in chosen or (a, d) in chosen
        for a, b, c, d in combinations(range(vertex_count), 4)
    )


def reduced_type_distribution(edge_count: int) -> Counter[tuple[int, int]]:
    """Count reduced types by (support size, forced adjacent gaps)."""
    result: Counter[tuple[int, int]] = Counter()
    if edge_count == 0:
        result[0, 0] = 1
        return result
    for vertex_count in range(2, 2 * edge_count + 1):
        available = list(combinations(range(vertex_count), 2))
        for edges in combinations(available, edge_count):
            support = {endpoint for edge in edges for endpoint in edge}
            if len(support) != vertex_count:
                continue
            if not is_terrain(edges, vertex_count):
                continue
            forced_gaps = sum(
                (vertex, vertex + 1) in edges
                for vertex in range(vertex_count - 1)
            )
            result[vertex_count, forced_gaps] += 1
    return result


def support_formula(
    distribution: Counter[tuple[int, int]], vertex_count: int
) -> int:
    return sum(
        multiplicity
        * (
            comb(vertex_count - forced_gaps, support_size)
            if vertex_count - forced_gaps >= support_size
            else 0
        )
        for (support_size, forced_gaps), multiplicity in distribution.items()
    )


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


def terrain_coefficients(
    vertex_count: int, maximum_edge_count: int
) -> list[int]:
    """Compute P_m through q^maximum_edge_count by q-Gandhi recurrence."""
    polynomial = {(0, 0): 1}
    for _ in range(1, vertex_count):
        polynomial = second_kind_next(polynomial, maximum_edge_count)
    normalized_rank = [0] * (maximum_edge_count + 1)
    for (_, q_degree), coefficient in polynomial.items():
        normalized_rank[q_degree] += coefficient

    terrain: list[int] = []
    for degree in range(maximum_edge_count + 1):
        coefficient = normalized_rank[degree]
        for lower_degree in range(degree):
            coefficient -= terrain[lower_degree] * comb(
                vertex_count - 1, degree - lower_degree
            )
        terrain.append(coefficient)
    return terrain


def narayana(edge_count: int, short_edges: int) -> int:
    return (
        comb(edge_count, short_edges)
        * comb(edge_count, short_edges - 1)
        // edge_count
    )


def closed_coefficient(edge_count: int, vertex_count: int) -> int:
    m = vertex_count
    if edge_count == 0:
        return 1
    if edge_count == 1:
        return (m - 1) * (m - 2) // 2
    if edge_count == 2:
        return m * (m - 1) * (m - 2) * (m - 3) // 12
    if edge_count == 3:
        return m * (m - 1) ** 2 * (m - 2) ** 2 * (m - 3) // 144
    if edge_count == 4:
        return (
            m
            * (m - 1)
            * (m - 2)
            * (m - 3)
            * (m - 4)
            * (m + 2)
            * (m * m - 4 * m + 19)
            // 2880
        )
    raise ValueError(edge_count)


def compute(maximum_edge_count: int, maximum_vertex_count: int) -> dict:
    assert 1 <= maximum_edge_count <= 5
    assert maximum_vertex_count >= 2 * maximum_edge_count
    started = time.perf_counter()
    distributions = {
        edge_count: reduced_type_distribution(edge_count)
        for edge_count in range(maximum_edge_count + 1)
    }
    rows = {
        vertex_count: terrain_coefficients(
            vertex_count, maximum_edge_count
        )
        for vertex_count in range(1, maximum_vertex_count + 1)
    }

    for edge_count, distribution in distributions.items():
        for vertex_count, row in rows.items():
            assert support_formula(distribution, vertex_count) == row[edge_count]
        if edge_count:
            top_support = {
                forced_gaps: distribution[2 * edge_count, forced_gaps]
                for forced_gaps in range(1, edge_count + 1)
            }
            assert top_support == {
                forced_gaps: narayana(edge_count, forced_gaps)
                for forced_gaps in range(1, edge_count + 1)
            }

    for edge_count in range(min(4, maximum_edge_count) + 1):
        for vertex_count, row in rows.items():
            assert closed_coefficient(edge_count, vertex_count) == row[edge_count]

    return {
        "schema": "terrain-fixed-edge-types-v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "backend": "exact reduced-type enumeration and independent truncated q-Gandhi recurrence",
        "python": platform.python_version(),
        "platform": platform.platform(),
        "deterministic": True,
        "scope": {
            "reduced_type_edge_count": [0, maximum_edge_count],
            "support_formula_vertex_count": [1, maximum_vertex_count],
            "closed_coefficients_edge_count": [0, min(4, maximum_edge_count)],
        },
        "conventions": {
            "reduced_type": "ordered terrain graph with the stated edge count and no isolated vertices",
            "forced_gap": "an edge between consecutive vertices of the reduced support",
            "P_m": "edge-rank polynomial of path-edge-free terrain graphs on [m]",
        },
        "reduced_types": [
            {
                "edge_count": edge_count,
                "total": sum(distribution.values()),
                "by_support_and_forced_gaps": [
                    {
                        "support_size": support_size,
                        "forced_gaps": forced_gaps,
                        "count": count,
                    }
                    for (support_size, forced_gaps), count in sorted(
                        distribution.items()
                    )
                ],
                "top_support_narayana": [
                    narayana(edge_count, forced_gaps)
                    for forced_gaps in range(1, edge_count + 1)
                ]
                if edge_count
                else [1],
            }
            for edge_count, distribution in distributions.items()
        ],
        "terrain_coefficients": [
            {
                "vertex_count": vertex_count,
                "coefficients": row,
            }
            for vertex_count, row in rows.items()
        ],
        "elapsed_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-k", type=int, default=5)
    parser.add_argument("--max-m", type=int, default=14)
    parser.add_argument("--compact", action="store_true")
    parser.add_argument("--output-json", type=Path)
    args = parser.parse_args()
    serialized = json.dumps(
        compute(args.max_k, args.max_m),
        indent=None if args.compact else 2,
    )
    if args.output_json is None:
        print(serialized)
    else:
        args.output_json.write_text(serialized + "\n")


if __name__ == "__main__":
    main()
