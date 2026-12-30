#!/usr/bin/env python3
"""Test canonical-lift half-cancellation for even terrain graphs.

The algebraic part computes the rank polynomial of path-edge-free terrain
graphs from the second-kind q-Gandhi recurrence and subtracts the canonical
right-covered lift polynomial.  The object part exhaustively constructs the
flip graph on the complement and finds a maximum matching.
"""

from __future__ import annotations

import argparse
from collections import Counter, deque
from datetime import datetime
from itertools import combinations
import json
from math import comb
import platform
import time


Polynomial = list[int]
BivariatePolynomial = dict[tuple[int, int], int]


def trim(row: Polynomial) -> Polynomial:
    while len(row) > 1 and row[-1] == 0:
        row.pop()
    return row


def add(left: Polynomial, right: Polynomial) -> Polynomial:
    return trim(
        [
            (left[i] if i < len(left) else 0)
            + (right[i] if i < len(right) else 0)
            for i in range(max(len(left), len(right)))
        ]
    )


def subtract(left: Polynomial, right: Polynomial) -> Polynomial:
    return trim(
        [
            (left[i] if i < len(left) else 0)
            - (right[i] if i < len(right) else 0)
            for i in range(max(len(left), len(right)))
        ]
    )


def multiply(left: Polynomial, right: Polynomial) -> Polynomial:
    result = [0] * (len(left) + len(right) - 1)
    for i, left_coefficient in enumerate(left):
        for j, right_coefficient in enumerate(right):
            result[i + j] += left_coefficient * right_coefficient
    return trim(result)


def divide_one_plus_q(row: Polynomial) -> Polynomial:
    """Divide exactly by 1+q, retaining the zero polynomial as [0]."""
    if row == [0]:
        return [0]
    quotient: Polynomial = []
    previous = 0
    for coefficient in row[:-1]:
        current = coefficient - previous
        quotient.append(current)
        previous = current
    assert row[-1] == previous
    return trim(quotient or [0])


def second_kind_next(poly: BivariatePolynomial) -> BivariatePolynomial:
    """Apply C_(n+1)(x,q)=(1+q) Delta_q(x C_n(x,q))."""
    result: BivariatePolynomial = {}
    for (x_degree, q_degree), coefficient in poly.items():
        for new_x_degree in range(x_degree + 1):
            power = x_degree - new_x_degree + 1
            for q_increment in range(power + 1):
                key = (new_x_degree + q_increment, q_degree + q_increment)
                result[key] = result.get(key, 0) + coefficient * comb(
                    power, q_increment
                )
    return result


def second_kind_at_one(index: int) -> Polynomial:
    poly: BivariatePolynomial = {(0, 0): 1}
    for _ in range(1, index):
        poly = second_kind_next(poly)
    maximum = max(q_degree for _, q_degree in poly)
    row = [0] * (maximum + 1)
    for (_, q_degree), coefficient in poly.items():
        row[q_degree] += coefficient
    return trim(row)


def terrain_rank_polynomial(vertex_count: int) -> Polynomial:
    row = second_kind_at_one(vertex_count)
    for _ in range(vertex_count - 1):
        row = divide_one_plus_q(row)
    return row


def q_integer(length: int) -> Polynomial:
    return [1] * length


def first_kind_weight(height: int) -> Polynomial:
    if height % 2:
        half = (height + 1) // 2
        return multiply(q_integer(half), q_integer(half))
    half = height // 2
    return multiply(q_integer(half), q_integer(half + 1))


def first_kind_at_one(index: int) -> Polynomial:
    """Return B_index(1,q), with B_0(1,q)=1."""
    if index == 0:
        return [1]
    states: dict[int, Polynomial] = {0: [1]}
    for step in range(2 * index):
        remaining = 2 * index - step - 1
        children: dict[int, Polynomial] = {}
        for height, row in states.items():
            if height + 1 <= remaining:
                children[height + 1] = add(children.get(height + 1, [0]), row)
            if height:
                weighted = multiply(row, first_kind_weight(height))
                children[height - 1] = add(
                    children.get(height - 1, [0]), weighted
                )
        states = children
    assert set(states) == {0}
    return states[0]


def canonical_rank_polynomial(r: int) -> Polynomial:
    first_kind = first_kind_at_one(r - 1)
    result = [0] * (r + 2 * (len(first_kind) - 1))
    for degree, coefficient in enumerate(first_kind):
        result[r - 1 + 2 * degree] = coefficient
    return trim(result)


def algebraic_row(r: int) -> dict:
    terrain = terrain_rank_polynomial(2 * r)
    canonical = canonical_rank_polynomial(r)
    remainder = subtract(terrain, canonical)
    quotient = divide_one_plus_q(remainder)
    assert multiply([1, 1], quotient) == remainder
    assert min(remainder) >= 0
    assert min(quotient) >= 0
    return {
        "r": r,
        "vertex_count": 2 * r,
        "terrain_count": sum(terrain),
        "canonical_count": sum(canonical),
        "complement_count": sum(remainder),
        "quotient_count": sum(quotient),
        "quotient_minimum_coefficient": min(quotient),
        "quotient_coefficients": quotient,
    }


def all_edges(vertex_count: int) -> list[tuple[int, int]]:
    return list(combinations(range(vertex_count), 2))


def nonpath_edges(vertex_count: int) -> list[tuple[int, int]]:
    return [
        (left, right)
        for left, right in all_edges(vertex_count)
        if right - left >= 2
    ]


def terrain_masks(
    vertex_count: int, edges: list[tuple[int, int]]
) -> list[int]:
    edge_index = {edge: index for index, edge in enumerate(edges)}
    rules = [
        (
            (1 << edge_index[a, c]) | (1 << edge_index[b, d]),
            1 << edge_index[a, d],
        )
        for a, b, c, d in combinations(range(vertex_count), 4)
    ]
    return [
        mask
        for mask in range(1 << len(edges))
        if all(
            (mask & premises) != premises or mask & conclusion
            for premises, conclusion in rules
        )
    ]


def selected(
    mask: int, edges: list[tuple[int, int]]
) -> set[tuple[int, int]]:
    return {
        edge for index, edge in enumerate(edges) if mask & (1 << index)
    }


def is_right_covered(
    mask: int, edges: list[tuple[int, int]], vertex_count: int
) -> bool:
    return all(
        any(
            left == vertex and mask & (1 << index)
            for index, (left, _) in enumerate(edges)
        )
        for vertex in range(vertex_count - 1)
    )


def canonical_lift_masks(
    r: int, full_edges: list[tuple[int, int]]
) -> set[int]:
    small_edges = all_edges(r)
    full_index = {edge: index for index, edge in enumerate(full_edges)}
    result: set[int] = set()
    for mask in terrain_masks(r, small_edges):
        if not is_right_covered(mask, small_edges, r):
            continue
        chosen = selected(mask, small_edges)
        lift = {(2 * left + 1, 2 * right + 1) for left, right in chosen}
        for left in range(r - 1):
            neighbors = sorted(
                right for source, right in chosen if source == left
            )
            for right in neighbors[1:]:
                lift.add((2 * left + 1, 2 * right))
        result.add(sum(1 << full_index[edge] for edge in lift))
    return result


def rank_polynomial(masks: set[int]) -> Polynomial:
    if not masks:
        return [0]
    counts = Counter(mask.bit_count() for mask in masks)
    return [counts[degree] for degree in range(max(counts) + 1)]


def maximum_flip_matching(
    vertices: set[int], edge_count: int
) -> tuple[dict[int, int], Counter[int]]:
    left = [mask for mask in vertices if mask.bit_count() % 2 == 0]
    right = {mask for mask in vertices if mask.bit_count() % 2 == 1}
    assert len(left) == len(right)
    pair_left: dict[int, int] = {}
    pair_right: dict[int, int] = {}
    distance: dict[int, int] = {}

    def neighbors(mask: int):
        for coordinate in range(edge_count):
            candidate = mask ^ (1 << coordinate)
            if candidate in right:
                yield candidate

    def breadth_first_search() -> bool:
        queue: deque[int] = deque()
        for vertex in left:
            if vertex not in pair_left:
                distance[vertex] = 0
                queue.append(vertex)
            else:
                distance[vertex] = -1
        augmenting = False
        while queue:
            vertex = queue.popleft()
            for candidate in neighbors(vertex):
                mate = pair_right.get(candidate)
                if mate is None:
                    augmenting = True
                elif distance[mate] < 0:
                    distance[mate] = distance[vertex] + 1
                    queue.append(mate)
        return augmenting

    def depth_first_search(vertex: int) -> bool:
        for candidate in neighbors(vertex):
            mate = pair_right.get(candidate)
            if mate is None or (
                distance.get(mate) == distance[vertex] + 1
                and depth_first_search(mate)
            ):
                pair_left[vertex] = candidate
                pair_right[candidate] = vertex
                return True
        distance[vertex] = -1
        return False

    while breadth_first_search():
        for vertex in left:
            if vertex not in pair_left:
                depth_first_search(vertex)

    coordinate_counts = Counter(
        (left_mask ^ right_mask).bit_length() - 1
        for left_mask, right_mask in pair_left.items()
    )
    return pair_left, coordinate_counts


def matching_row(r: int) -> dict:
    vertex_count = 2 * r
    edges = nonpath_edges(vertex_count)
    terrain = set(terrain_masks(vertex_count, edges))
    canonical = canonical_lift_masks(r, edges)
    assert canonical <= terrain
    assert rank_polynomial(terrain) == terrain_rank_polynomial(vertex_count)
    assert rank_polynomial(canonical) == canonical_rank_polynomial(r)
    complement = terrain - canonical
    matching, coordinate_counts = maximum_flip_matching(
        complement, len(edges)
    )
    assert all(
        (left ^ right).bit_count() == 1
        for left, right in matching.items()
    )
    return {
        "r": r,
        "vertex_count": vertex_count,
        "terrain_count": len(terrain),
        "canonical_count": len(canonical),
        "complement_count": len(complement),
        "even_complement_count": sum(
            mask.bit_count() % 2 == 0 for mask in complement
        ),
        "odd_complement_count": sum(
            mask.bit_count() % 2 == 1 for mask in complement
        ),
        "matching_pair_count": len(matching),
        "perfect": 2 * len(matching) == len(complement),
        "matching_coordinate_counts": {
            f"{edges[index][0] + 1}-{edges[index][1] + 1}": count
            for index, count in sorted(coordinate_counts.items())
        },
    }


def compute(max_algebraic_r: int, max_matching_r: int) -> dict:
    started = time.perf_counter()
    assert 1 <= max_matching_r <= 4
    assert max_matching_r <= max_algebraic_r
    algebraic = [algebraic_row(r) for r in range(1, max_algebraic_r + 1)]
    matching = [matching_row(r) for r in range(1, max_matching_r + 1)]
    assert all(row["perfect"] for row in matching)
    return {
        "schema": "terrain-canonical-half-cancellation-v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "backend": "exact q-Gandhi recurrences, exhaustive terrain enumeration, and Hopcroft-Karp matching",
        "python": platform.python_version(),
        "platform": platform.platform(),
        "deterministic": True,
        "scope": {
            "coefficientwise_positive_quotient_r": [1, max_algebraic_r],
            "perfect_flip_matching_r": [1, max_matching_r],
        },
        "conventions": {
            "terrain": "path-edge-free terrain graphs on [2r]",
            "canonical_core": "canonical sparse lifts L(H) for right-covered terrain graphs H on [r]",
            "flip_graph": "two complement graphs are adjacent when they differ by one nonpath edge",
            "rank": "number of edges",
        },
        "algebraic": algebraic,
        "matching": matching,
        "elapsed_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-algebraic-r", type=int, default=8)
    parser.add_argument("--max-matching-r", type=int, default=4)
    parser.add_argument("--compact", action="store_true")
    args = parser.parse_args()
    print(
        json.dumps(
            compute(args.max_algebraic_r, args.max_matching_r),
            indent=None if args.compact else 2,
        )
    )


if __name__ == "__main__":
    main()
