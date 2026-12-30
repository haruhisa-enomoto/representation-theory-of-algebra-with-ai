#!/usr/bin/env python3
"""Verify perfect one-edge matchings of the first terrain correction pairs."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import datetime
from itertools import combinations
import json
import platform
import time


def all_edges(n: int) -> list[tuple[int, int]]:
    return list(combinations(range(n), 2))


def non_path_edges(n: int) -> list[tuple[int, int]]:
    return [(a, b) for a, b in all_edges(n) if b - a >= 2]


def terrain_masks(n: int, edges: list[tuple[int, int]]) -> list[int]:
    edge_index = {edge: index for index, edge in enumerate(edges)}
    rules = [
        (
            (1 << edge_index[a, c]) | (1 << edge_index[b, d]),
            1 << edge_index[a, d],
        )
        for a, b, c, d in combinations(range(n), 4)
    ]
    return [
        mask
        for mask in range(1 << len(edges))
        if all((mask & premises) != premises or mask & conclusion for premises, conclusion in rules)
    ]


def selected(mask: int, edges: list[tuple[int, int]]) -> set[tuple[int, int]]:
    return {edge for index, edge in enumerate(edges) if mask & (1 << index)}


def even_projection(
    mask: int,
    edges: list[tuple[int, int]],
    projected_index: dict[tuple[int, int], int],
) -> int:
    result = 0
    for index, (a, b) in enumerate(edges):
        if mask & (1 << index) and a % 2 == 1 and b % 2 == 1:
            result |= 1 << projected_index[(a // 2, b // 2)]
    return result


def ancestor_parents(
    edge_set: set[tuple[int, int]], n: int
) -> tuple[int | None, ...]:
    rightmost = [
        max((b for a, b in edge_set if a == vertex), default=vertex)
        for vertex in range(n)
    ]
    return tuple(
        max((a for a in range(b) if rightmost[a] > b), default=None)
        for b in range(n - 1)
    )


def is_ideal(mask: int, parents: tuple[int | None, ...]) -> bool:
    return all(
        not mask & (1 << vertex)
        or parent is None
        or mask & (1 << parent)
        for vertex, parent in enumerate(parents)
    )


def legal_row_two(core: set[tuple[int, int]], neighbors: set[int]) -> bool:
    return all(
        d in neighbors
        for b, d in core
        for j in neighbors
        if b < j < d
    )


def legal_row_one(
    core: set[tuple[int, int]], row_two: int, row_one: int
) -> bool:
    for j in range(8):
        if not row_one & (1 << j):
            continue
        required = 0
        for b, d in core:
            if b < j < d:
                required |= 1 << d
        required |= row_two & ~((1 << (j + 1)) - 1)
        if required & ~row_one:
            return False
    return True


def coordinate_matching(
    valid: list[int], coordinates: list[int], edges: list[tuple[int, int]]
) -> tuple[list[int], list[dict]]:
    unmatched = set(valid)
    stages = []
    for coordinate in coordinates:
        bit = 1 << coordinate
        lower = [
            mask
            for mask in unmatched
            if not mask & bit and mask | bit in unmatched
        ]
        for mask in lower:
            unmatched.remove(mask)
            unmatched.remove(mask | bit)
        if lower:
            a, b = edges[coordinate]
            stages.append(
                {
                    "edge": [a + 1, b + 1],
                    "pair_count": len(lower),
                    "unmatched_after": len(unmatched),
                }
            )
    return sorted(unmatched), stages


def rank_polynomial(graphs: list[int]) -> list[int]:
    counts = Counter(mask.bit_count() for mask in graphs)
    return [counts[degree] for degree in range(max(counts) + 1)]


def add_polynomials(left: list[int], right: list[int]) -> list[int]:
    return [
        (left[i] if i < len(left) else 0)
        + (right[i] if i < len(right) else 0)
        for i in range(max(len(left), len(right)))
    ]


def divide_one_plus_q(coefficients: list[int]) -> list[int]:
    quotient = []
    previous = 0
    for coefficient in coefficients[:-1]:
        current = coefficient - previous
        quotient.append(current)
        previous = current
    assert coefficients[-1] == previous
    return quotient


def one_plus_q_valuation(coefficients: list[int]) -> tuple[int, list[int]]:
    valuation = 0
    residual = coefficients
    while sum(
        coefficient * (-1) ** degree
        for degree, coefficient in enumerate(residual)
    ) == 0:
        residual = divide_one_plus_q(residual)
        valuation += 1
    return valuation, residual


def generate_rank_nine_fiber(
    core_masks: list[int], core_edges: list[tuple[int, int]], projection: int
) -> list[int]:
    h_edges = all_edges(4)
    h_index = {edge: index for index, edge in enumerate(h_edges)}
    full_edges = non_path_edges(9)
    full_index = {edge: index for index, edge in enumerate(full_edges)}
    graphs = []
    for core_mask in core_masks:
        if even_projection(core_mask, core_edges, h_index) != projection:
            continue
        edge_set = selected(core_mask, core_edges)
        base = sum(1 << full_index[edge] for edge in edge_set)
        parents = ancestor_parents(edge_set, 8)
        for neighbor_mask in range(1 << 7):
            if not is_ideal(neighbor_mask, parents):
                continue
            extension = sum(
                1 << full_index[(vertex, 8)]
                for vertex in range(7)
                if neighbor_mask & (1 << vertex)
            )
            graphs.append(base | extension)
    return graphs


def generate_rank_ten_fiber(
    fiber: list[int], core_edges: list[tuple[int, int]], fixed: set[int]
) -> list[int]:
    full_edges = non_path_edges(10)
    full_index = {edge: index for index, edge in enumerate(full_edges)}
    graphs = []
    for core_mask in fiber:
        core = selected(core_mask, core_edges)
        base = sum(
            1 << full_index[(a + 2, b + 2)] for a, b in core
        )
        for variable_mask in range(8):
            neighbors = fixed | {
                vertex
                for index, vertex in enumerate((2, 4, 6))
                if variable_mask & (1 << index)
            }
            if not legal_row_two(core, neighbors):
                continue
            row_two = sum(1 << vertex for vertex in neighbors)
            row_two_edges = sum(
                1 << full_index[(1, vertex + 2)] for vertex in neighbors
            )
            for row_one in range(256):
                if not legal_row_one(core, row_two, row_one):
                    continue
                row_one_edges = sum(
                    1 << full_index[(0, vertex + 2)]
                    for vertex in range(8)
                    if row_one & (1 << vertex)
                )
                graphs.append(base | row_two_edges | row_one_edges)
    return graphs


def certify_pair(
    m: int,
    projections: list[int],
    left: list[int],
    right: list[int],
) -> dict:
    edges = non_path_edges(m)
    edge_index = {edge: index for index, edge in enumerate(edges)}
    base_coordinate = edge_index[(1, 7)]
    variable_coordinates = [
        index
        for index, (a, b) in enumerate(edges)
        if not (a % 2 == 1 and b % 2 == 1)
    ]
    order = [base_coordinate] + list(reversed(variable_coordinates))
    critical, stages = coordinate_matching(left + right, order, edges)
    assert not critical
    combined = add_polynomials(rank_polynomial(left), rank_polynomial(right))
    quotient = divide_one_plus_q(combined)
    assert min(quotient) >= 0
    valuation, residual = one_plus_q_valuation(combined)
    return {
        "m": m,
        "projection_masks": projections,
        "fiber_sizes": [len(left), len(right)],
        "union_size": len(left) + len(right),
        "matching_order": {
            "first_edge": [2, 8],
            "remaining_edges": "all non-even-even nonpath edges in reverse lexicographic order",
        },
        "matching_pair_count": (len(left) + len(right)) // 2,
        "critical_count": len(critical),
        "nonempty_stages": stages,
        "one_plus_q_valuation": valuation,
        "positive_first_quotient": quotient,
        "residual_at_minus_one": sum(
            coefficient * (-1) ** degree
            for degree, coefficient in enumerate(residual)
        ),
    }


def compute() -> dict:
    started = time.perf_counter()
    core_edges = non_path_edges(8)
    cores = terrain_masks(8, core_edges)
    assert len(cores) == 42271
    h_edges = all_edges(4)
    h_index = {edge: index for index, edge in enumerate(h_edges)}
    core_fibers: dict[int, list[int]] = defaultdict(list)
    for mask in cores:
        core_fibers[even_projection(mask, core_edges, h_index)].append(mask)

    rank_nine = {
        projection: generate_rank_nine_fiber(cores, core_edges, projection)
        for projection in (0, 4)
    }
    rank_ten_specs = {
        72: (4, {7}),
        76: (4, {5, 7}),
        584: (36, {7}),
        588: (36, {5, 7}),
    }
    rank_ten = {
        projection: generate_rank_ten_fiber(
            core_fibers[old_projection], core_edges, fixed
        )
        for projection, (old_projection, fixed) in rank_ten_specs.items()
    }

    pairs = [
        certify_pair(9, [0, 4], rank_nine[0], rank_nine[4]),
        certify_pair(10, [72, 76], rank_ten[72], rank_ten[76]),
        certify_pair(10, [584, 588], rank_ten[584], rank_ten[588]),
    ]
    return {
        "schema": "terrain-secondary-matching-v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "backend": "Python exhaustive bit-mask enumeration and greedy coordinate matching",
        "python": platform.python_version(),
        "platform": platform.platform(),
        "deterministic": True,
        "scope": {
            "core_vertex_count": 8,
            "core_count": len(cores),
            "correction_pair_count": len(pairs),
            "all_objects_in_each_pair_union_matched": True,
        },
        "conventions": {
            "implementation_vertices": "zero-based; output edges are one-based",
            "projection_masks": "lexicographic masks on the compressed even-vertex graph",
            "coordinate_matching": "at each scanned edge, pair all still-unmatched graphs differing only at that edge",
        },
        "pairs": pairs,
        "elapsed_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--compact", action="store_true")
    args = parser.parse_args()
    print(json.dumps(compute(), indent=None if args.compact else 2))


if __name__ == "__main__":
    main()
