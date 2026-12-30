#!/usr/bin/env python3
"""Certify the connected terrain grammar and generalized-Catalan tree atoms."""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime
from heapq import heapify, heappop, heappush
from itertools import combinations, product
import json
from math import comb
from pathlib import Path
import platform
import time


Edge = tuple[int, int]
Polynomial = list[int]


def catalan(index: int) -> int:
    return comb(2 * index, index) // (index + 1)


def generalized_catalan(maximum_index: int) -> list[int]:
    result = [1]
    for index in range(1, maximum_index + 1):
        result.append(
            sum(
                2 ** (part - 1)
                * catalan(part - 1)
                * result[index - part]
                for part in range(1, index + 1)
            )
        )
    return result


def prufer_tree(code: tuple[int, ...], vertex_count: int) -> tuple[Edge, ...]:
    if vertex_count == 1:
        return ()
    degrees = [1] * vertex_count
    for vertex in code:
        degrees[vertex] += 1
    leaves = [vertex for vertex, degree in enumerate(degrees) if degree == 1]
    heapify(leaves)
    edges = []
    for vertex in code:
        leaf = heappop(leaves)
        edges.append(tuple(sorted((leaf, vertex))))
        degrees[leaf] -= 1
        degrees[vertex] -= 1
        if degrees[vertex] == 1:
            heappush(leaves, vertex)
    if vertex_count == 2:
        leaves = [0, 1]
    edges.append(tuple(sorted((heappop(leaves), heappop(leaves)))))
    return tuple(sorted(edges))


def all_trees(vertex_count: int):
    if vertex_count == 1:
        yield ()
        return
    for code in product(range(vertex_count), repeat=vertex_count - 2):
        yield prufer_tree(code, vertex_count)


def is_terrain(edges: tuple[Edge, ...], vertex_count: int) -> bool:
    chosen = set(edges)
    return all(
        (a, c) not in chosen or (b, d) not in chosen or (a, d) in chosen
        for a, b, c, d in combinations(range(vertex_count), 4)
    )


def outer_component_word(edges: tuple[Edge, ...], vertex_count: int) -> str:
    chosen = set(edges)
    chosen.remove((0, vertex_count - 1))
    left = {0}
    while True:
        enlarged = left | {
            y for x, y in chosen if x in left
        } | {
            x for x, y in chosen if y in left
        }
        if enlarged == left:
            break
        left = enlarged
    return "".join(
        "L" if vertex in left else "R"
        for vertex in range(1, vertex_count - 1)
    )


def run_lengths(word: str) -> list[int]:
    if not word:
        return []
    result = []
    start = 0
    for index in range(1, len(word) + 1):
        if index == len(word) or word[index] != word[start]:
            result.append(index - start)
            start = index
    return result


def direct_tree_data(maximum_vertex_count: int) -> dict:
    generalized = generalized_catalan(maximum_vertex_count - 1)
    tree_counts = [1]
    max_neighbor_rows = []
    outer_word_rows = []
    for vertex_count in range(2, maximum_vertex_count + 1):
        count = 0
        max_neighbors: Counter[int] = Counter()
        outer_words: Counter[str] = Counter()
        for edges in all_trees(vertex_count):
            if not is_terrain(edges, vertex_count):
                continue
            count += 1
            maximum_neighbor = max(
                endpoint for start, endpoint in edges if start == 0
            )
            max_neighbors[maximum_neighbor] += 1
            if (0, vertex_count - 1) in edges:
                outer_words[
                    outer_component_word(edges, vertex_count)
                ] += 1
        tree_counts.append(count)
        assert count == generalized[vertex_count - 1]

        expected_max_neighbors = {
            part: 2 ** (part - 1)
            * catalan(part - 1)
            * tree_counts[vertex_count - part - 1]
            for part in range(1, vertex_count)
        }
        assert dict(max_neighbors) == expected_max_neighbors
        max_neighbor_rows.append(
            {
                "vertex_count": vertex_count,
                "actual": dict(max_neighbors),
                "expected": expected_max_neighbors,
            }
        )

        expected_outer_words = {
            word: product_of(
                tree_counts[length] for length in run_lengths(word)
            )
            for word in outer_words
        }
        assert dict(outer_words) == expected_outer_words
        assert sum(outer_words.values()) == (
            2 ** (vertex_count - 2) * catalan(vertex_count - 2)
        )
        outer_word_rows.append(
            {
                "vertex_count": vertex_count,
                "word_counts": dict(sorted(outer_words.items())),
            }
        )
    return {
        "tree_counts": tree_counts,
        "generalized_catalan": generalized,
        "max_neighbor_rows": max_neighbor_rows,
        "outer_word_rows": outer_word_rows,
    }


def product_of(values) -> int:
    result = 1
    for value in values:
        result *= value
    return result


def polynomial_product(left: Polynomial, right: Polynomial) -> Polynomial:
    maximum_degree = len(left) - 1
    result = [0] * (maximum_degree + 1)
    for i, left_value in enumerate(left):
        if not left_value:
            continue
        for j, right_value in enumerate(right[: maximum_degree + 1 - i]):
            if right_value:
                result[i + j] += left_value * right_value
    return result


def series_product(left, right, maximum_z_degree: int):
    maximum_q_degree = len(left[0]) - 1
    result = [
        [0] * (maximum_q_degree + 1)
        for _ in range(maximum_z_degree + 1)
    ]
    for i, left_coefficient in enumerate(left):
        for j, right_coefficient in enumerate(
            right[: maximum_z_degree + 1 - i]
        ):
            coefficient = polynomial_product(
                left_coefficient, right_coefficient
            )
            for degree, value in enumerate(coefficient):
                result[i + j][degree] += value
    return result


def connected_tree_atoms(triangle: dict, maximum_support: int) -> list[int]:
    maximum_q_degree = len(triangle["columns"]) - 1
    reduced = [
        [0] * (maximum_q_degree + 1)
        for _ in range(maximum_support + 1)
    ]
    for support_size in range(maximum_support + 1):
        for edge_count in range(maximum_q_degree + 1):
            if support_size <= 2 * edge_count:
                reduced[support_size][edge_count] = triangle["columns"][
                    edge_count
                ]["by_support_size"][support_size]

    connected = [
        [0] * (maximum_q_degree + 1)
        for _ in range(maximum_support + 1)
    ]
    identity = [[1] + [0] * maximum_q_degree] + [
        [0] * (maximum_q_degree + 1)
        for _ in range(maximum_support)
    ]
    for support_size in range(2, maximum_support + 1):
        residual = reduced[support_size][:]
        power = identity
        for block_size in range(1, support_size):
            power = series_product(power, reduced, maximum_support)
            coefficient = power[support_size - block_size]
            contribution = polynomial_product(
                connected[block_size], coefficient
            )
            residual = [
                value - decrement
                for value, decrement in zip(residual, contribution)
            ]
        assert min(residual) >= 0
        assert all(residual[degree] == 0 for degree in range(support_size - 1))
        connected[support_size] = residual
    return [
        connected[support_size][support_size - 1]
        for support_size in range(2, maximum_support + 1)
    ]


def third_defect(edge_count: int) -> int:
    cat = catalan(edge_count)
    return (
        cat
        * (edge_count - 2)
        * (
            9 * edge_count**3
            - 30 * edge_count**2
            + 13 * edge_count
            - 4
        )
        // (8 * (2 * edge_count - 1))
    )


def compute(maximum_direct_n: int, triangle_json: Path) -> dict:
    assert 2 <= maximum_direct_n <= 9
    started = time.perf_counter()
    triangle = json.loads(triangle_json.read_text())
    direct = direct_tree_data(maximum_direct_n)

    maximum_atom_support = min(16, len(triangle["columns"]) + 1)
    atom_counts = connected_tree_atoms(triangle, maximum_atom_support)
    generalized = generalized_catalan(maximum_atom_support - 1)
    assert atom_counts == generalized[1:maximum_atom_support]

    third_defect_rows = []
    for edge_count in range(3, len(triangle["columns"])):
        support_size = 2 * edge_count - 3
        actual = triangle["columns"][edge_count]["by_support_size"][
            support_size
        ]
        expected = third_defect(edge_count)
        assert actual == expected
        third_defect_rows.append(
            {
                "edge_count": edge_count,
                "support_size": support_size,
                "value": actual,
            }
        )

    return {
        "schema": "terrain-connected-grammar-v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "backend": "Pruefer enumeration plus exact noncrossing-component inversion",
        "python": platform.python_version(),
        "platform": platform.platform(),
        "deterministic": True,
        "scope": {
            "complete_direct_tree_vertex_count": [1, maximum_direct_n],
            "component_inversion_tree_vertex_count": [2, maximum_atom_support],
            "third_support_defect_edge_count": [
                third_defect_rows[0]["edge_count"],
                third_defect_rows[-1]["edge_count"],
            ],
            "input_support_triangle": str(triangle_json),
        },
        "direct_tree_verification": direct,
        "component_inversion_tree_counts": atom_counts,
        "third_support_defect": third_defect_rows,
        "elapsed_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--direct-through", type=int, default=8)
    parser.add_argument(
        "--triangle-json",
        type=Path,
        default=Path(
            "data/type-a-pretorsion-combinatorics/"
            "terrain_reduced_support_triangle_v1.json"
        ),
    )
    parser.add_argument("--compact", action="store_true")
    parser.add_argument("--output-json", type=Path)
    args = parser.parse_args()
    serialized = json.dumps(
        compute(args.direct_through, args.triangle_json),
        indent=None if args.compact else 2,
    )
    if args.output_json is None:
        print(serialized)
    else:
        args.output_json.write_text(serialized + "\n")


if __name__ == "__main__":
    main()
