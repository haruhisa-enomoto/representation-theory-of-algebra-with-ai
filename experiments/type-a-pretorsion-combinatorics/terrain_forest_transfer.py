#!/usr/bin/env python3
"""Verify the last-vertex ancestor-forest transfer and sparse RCT lifts.

For a path-edge-free terrain graph G on [n], legal edges from a new last
vertex are the ideals of a rooted forest determined by the rightmost
neighbors of G.  This script verifies the forest description, its ideal
polynomial recursion, and the boundary-conditioned two-state recursion.

It also verifies a sparse canonical lift of every right-covered terrain
graph H on [r] into its even-vertex fiber on [2r].
"""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import platform
import time


ROOT = Path(__file__).resolve().parents[2]
SPEC = spec_from_file_location(
    "terrain_even_fibers",
    ROOT / "experiments/type-a-pretorsion-combinatorics/terrain_even_fibers.py",
)
assert SPEC and SPEC.loader
TEF = module_from_spec(SPEC)
SPEC.loader.exec_module(TEF)


Polynomial = tuple[int, ...]


def polynomial_product(left: Polynomial, right: Polynomial) -> Polynomial:
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return tuple(result)


def polynomial_at_minus_one(polynomial: Polynomial) -> int:
    return sum(coefficient * (-1) ** degree for degree, coefficient in enumerate(polynomial))


def selected_edges(mask: int, edges: list[tuple[int, int]]) -> set[tuple[int, int]]:
    return {edge for index, edge in enumerate(edges) if mask & (1 << index)}


def ancestor_forest(
    mask: int, edges: list[tuple[int, int]], n: int
) -> tuple[tuple[int | None, ...], tuple[tuple[int, ...], ...], tuple[int, ...]]:
    """Return the parent forest on candidates 0,...,n-2."""

    chosen = selected_edges(mask, edges)
    rightmost = [
        max((b for a, b in chosen if a == vertex), default=vertex)
        for vertex in range(n)
    ]
    parent: list[int | None] = []
    for b in range(n - 1):
        ancestors = [a for a in range(b) if rightmost[a] > b]
        parent.append(max(ancestors) if ancestors else None)
    children: list[list[int]] = [[] for _ in parent]
    roots = []
    for vertex, predecessor in enumerate(parent):
        if predecessor is None:
            roots.append(vertex)
        else:
            children[predecessor].append(vertex)
    return tuple(parent), tuple(tuple(row) for row in children), tuple(roots)


def is_forest_ideal(mask: int, parent: tuple[int | None, ...]) -> bool:
    return all(
        not mask & (1 << vertex)
        or predecessor is None
        or mask & (1 << predecessor)
        for vertex, predecessor in enumerate(parent)
    )


def is_legal_new_neighbor_set(
    new_mask: int, old_mask: int, edges: list[tuple[int, int]], n: int
) -> bool:
    chosen = selected_edges(old_mask, edges)
    selected = {vertex for vertex in range(n - 1) if new_mask & (1 << vertex)}
    return all(
        a in selected
        for a, c in chosen
        for b in selected
        if a < b < c < n
    )


def forest_ideal_polynomial(
    children: tuple[tuple[int, ...], ...], roots: tuple[int, ...]
) -> Polynomial:
    # J_T(q)=1+q product_C J_C(q).
    def rooted(vertex: int) -> Polynomial:
        product: Polynomial = (1,)
        for child in children[vertex]:
            product = polynomial_product(product, rooted(child))
        result = [0] * (len(product) + 1)
        result[0] = 1
        for degree, coefficient in enumerate(product):
            result[degree + 1] += coefficient
        return tuple(result)

    result: Polynomial = (1,)
    for root in roots:
        result = polynomial_product(result, rooted(root))
    return result


def boundary_partition(
    children: tuple[tuple[int, ...], ...],
    roots: tuple[int, ...],
    fixed: dict[int, int],
) -> int:
    """Alternating ideal sum with fixed vertices and all others weighted -1."""

    def solve(vertex: int) -> tuple[int, int, bool]:
        child_rows = [solve(child) for child in children[vertex]]
        forced_one = fixed.get(vertex) == 1 or any(row[2] for row in child_rows)
        absent = int(not forced_one)
        if fixed.get(vertex) == 0:
            selected = 0
        else:
            selected = 1 if fixed.get(vertex) == 1 else -1
            for child_absent, child_selected, _ in child_rows:
                selected *= child_absent + child_selected
        return absent, selected, forced_one

    total = 1
    for root in roots:
        absent, selected, _ = solve(root)
        total *= absent + selected
    return total


def brute_boundary_sum(
    ideals: list[int], vertex_count: int, fixed_vertices: list[int], fixed_mask: int
) -> int:
    total = 0
    fixed_lookup = {
        vertex: int(bool(fixed_mask & (1 << index)))
        for index, vertex in enumerate(fixed_vertices)
    }
    for ideal in ideals:
        if any(bool(ideal & (1 << vertex)) != value for vertex, value in fixed_lookup.items()):
            continue
        variable_count = sum(
            bool(ideal & (1 << vertex))
            for vertex in range(vertex_count)
            if vertex not in fixed_lookup
        )
        total += (-1) ** variable_count
    return total


def verify_forest_rank(n: int) -> dict:
    edges = TEF.non_path_edges(n)
    terrain = TEF.terrain_masks(n, edges)
    alternating_counts = Counter()
    total_ideals = 0
    boundary_assignments = 0
    for graph in terrain:
        parent, children, roots = ancestor_forest(graph, edges, n)
        ideals = [
            mask for mask in range(1 << (n - 1)) if is_forest_ideal(mask, parent)
        ]
        legal = [
            mask
            for mask in range(1 << (n - 1))
            if is_legal_new_neighbor_set(mask, graph, edges, n)
        ]
        assert ideals == legal
        polynomial = forest_ideal_polynomial(children, roots)
        brute_polynomial = Counter(mask.bit_count() for mask in ideals)
        assert polynomial == tuple(
            brute_polynomial[degree] for degree in range(max(brute_polynomial, default=0) + 1)
        )
        alternating = polynomial_at_minus_one(polynomial)
        assert alternating in (0, 1)
        alternating_counts[alternating] += 1
        total_ideals += len(ideals)

        # When the new vertex n+1 is even, old one-based even vertices have
        # prescribed membership and old odd vertices remain alternating.
        if (n + 1) % 2 == 0:
            fixed_vertices = [vertex for vertex in range(n - 1) if vertex % 2 == 1]
            for fixed_mask in range(1 << len(fixed_vertices)):
                fixed = {
                    vertex: int(bool(fixed_mask & (1 << index)))
                    for index, vertex in enumerate(fixed_vertices)
                }
                expected = brute_boundary_sum(ideals, n - 1, fixed_vertices, fixed_mask)
                assert boundary_partition(children, roots, fixed) == expected
                boundary_assignments += 1
    return {
        "n": n,
        "path_edge_free_terrain_count": len(terrain),
        "total_ideal_count": total_ideals,
        "alternating_zero_count": alternating_counts[0],
        "alternating_one_count": alternating_counts[1],
        "boundary_assignments_checked": boundary_assignments,
        "legal_sets_equal_forest_ideals": True,
        "ideal_polynomial_recursion_holds": True,
        "boundary_two_state_recursion_holds": True,
    }


def canonical_lift_edges(
    mask: int, edges: list[tuple[int, int]], r: int
) -> set[tuple[int, int]]:
    chosen = selected_edges(mask, edges)
    lift = {(2 * a + 1, 2 * b + 1) for a, b in chosen}
    for a in range(r - 1):
        neighbors = sorted(b for left, b in chosen if left == a)
        for b in neighbors[1:]:
            lift.add((2 * a + 1, 2 * b))
    return lift


def is_terrain(edge_set: set[tuple[int, int]], m: int) -> bool:
    return all(
        (a, c) not in edge_set or (b, d) not in edge_set or (a, d) in edge_set
        for a in range(m)
        for b in range(a + 1, m)
        for c in range(b + 1, m)
        for d in range(c + 1, m)
    )


def verify_canonical_lifts(r: int) -> dict:
    edges = TEF.all_edges(r)
    terrain = TEF.terrain_masks(r, edges)
    right_covered = [
        mask for mask in terrain if TEF.is_right_covered(mask, edges, r)
    ]
    ranks = []
    for graph in right_covered:
        lift = canonical_lift_edges(graph, edges, r)
        assert is_terrain(lift, 2 * r)
        assert all(b - a >= 2 for a, b in lift)
        projected = {(a // 2, b // 2) for a, b in lift if a % 2 == 1 and b % 2 == 1}
        assert projected == selected_edges(graph, edges)
        expected_rank = 2 * graph.bit_count() - (r - 1)
        assert len(lift) == expected_rank
        assert len(lift) % 2 == (r - 1) % 2
        ranks.append(len(lift))
    return {
        "r": r,
        "terrain_graph_count": len(terrain),
        "right_covered_count": len(right_covered),
        "minimum_lift_rank": min(ranks, default=0),
        "maximum_lift_rank": max(ranks, default=0),
        "all_lifts_are_path_edge_free_terrain_graphs": True,
        "all_lifts_have_the_prescribed_even_projection": True,
        "lift_rank_formula_holds": True,
    }


def compute(max_n: int, max_r: int) -> dict:
    started = time.perf_counter()
    return {
        "schema": "terrain-forest-transfer-v1",
        "generated_at": datetime.now().astimezone().isoformat(),
        "scope": {"forest_min_n": 1, "forest_max_n": max_n, "lift_min_r": 1, "lift_max_r": max_r},
        "conventions": {
            "implementation_vertices": "zero-based",
            "new_path_edge": "excluded, so candidates are 0,...,n-2",
            "canonical_lift": "{i,j} maps to {2i,2j}; every nonnearest right neighbor j also gives {2i,2j-1}, in one-based notation",
        },
        "software": {"python": platform.python_version(), "platform": platform.platform()},
        "forest_rows": [verify_forest_rank(n) for n in range(1, max_n + 1)],
        "lift_rows": [verify_canonical_lifts(r) for r in range(1, max_r + 1)],
        "elapsed_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=8)
    parser.add_argument("--max-r", type=int, default=7)
    args = parser.parse_args()
    if not 1 <= args.max_n <= 8 or not 1 <= args.max_r <= 7:
        raise SystemExit("closed verifier supports max-n<=8 and max-r<=7")
    print(json.dumps(compute(args.max_n, args.max_r), indent=2))


if __name__ == "__main__":
    main()
