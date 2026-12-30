#!/usr/bin/env python3
"""Certify the first failures of signed even-vertex terrain decimation.

The conjectural fiber formula is correct through m=8.  This program uses
exact one- and two-row transfers over all 42,271 path-edge-free terrain
cores on eight vertices to compute every fiber at m=9 and m=10.  It also
directly enumerates the two new rows in each exceptional m=10 fiber.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import datetime
from itertools import combinations
import json
import platform
import time


Polynomial = tuple[int, ...]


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


def terrain(edge_set: set[tuple[int, int]], n: int) -> bool:
    return all(
        (a, c) not in edge_set or (b, d) not in edge_set or (a, d) in edge_set
        for a, b, c, d in combinations(range(n), 4)
    )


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


def is_right_covered(mask: int, edges: list[tuple[int, int]], n: int) -> bool:
    return all(
        any(a == left and mask & (1 << index) for index, (a, _) in enumerate(edges))
        for left in range(n - 1)
    )


def edge_list(mask: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    return [[a + 1, b + 1] for a, b in sorted(selected(mask, edges))]


def polynomial_product(left: Polynomial, right: Polynomial) -> Polynomial:
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return tuple(result)


def shifted_polynomial(counter: Counter[int]) -> dict[str, int]:
    return {str(degree): counter[degree] for degree in sorted(counter)}


def ancestor_forest(
    edge_set: set[tuple[int, int]], n: int
) -> tuple[tuple[tuple[int, ...], ...], tuple[int, ...]]:
    rightmost = [
        max((b for a, b in edge_set if a == vertex), default=vertex)
        for vertex in range(n)
    ]
    parents = []
    for b in range(n - 1):
        predecessors = [a for a in range(b) if rightmost[a] > b]
        parents.append(max(predecessors) if predecessors else None)
    children: list[list[int]] = [[] for _ in parents]
    roots = []
    for vertex, parent in enumerate(parents):
        if parent is None:
            roots.append(vertex)
        else:
            children[parent].append(vertex)
    return tuple(tuple(row) for row in children), tuple(roots)


def forest_ideal_polynomial(
    children: tuple[tuple[int, ...], ...], roots: tuple[int, ...]
) -> Polynomial:
    def tree(vertex: int) -> Polynomial:
        product: Polynomial = (1,)
        for child in children[vertex]:
            product = polynomial_product(product, tree(child))
        return (1,) + product

    result: Polynomial = (1,)
    for root in roots:
        result = polynomial_product(result, tree(root))
    return result


def rank_nine(
    cores: list[int], edges: list[tuple[int, int]]
) -> tuple[dict, dict[int, list[int]]]:
    h_edges = all_edges(4)
    h_index = {edge: index for index, edge in enumerate(h_edges)}
    signed_sums = defaultdict(int)
    fiber_core_masks: dict[int, list[int]] = defaultdict(list)
    exceptional_polynomials = {0: Counter(), 4: Counter()}
    total_graphs = 0
    for mask in cores:
        edge_set = selected(mask, edges)
        projection = even_projection(mask, edges, h_index)
        fiber_core_masks[projection].append(mask)
        children, roots = ancestor_forest(edge_set, 8)
        polynomial = forest_ideal_polynomial(children, roots)
        signed_extension = sum(coefficient * (-1) ** degree for degree, coefficient in enumerate(polynomial))
        signed_sums[projection] += (-1) ** mask.bit_count() * signed_extension
        total_graphs += sum(polynomial)
        if projection in exceptional_polynomials:
            for degree, coefficient in enumerate(polynomial):
                exceptional_polynomials[projection][mask.bit_count() + degree] += coefficient

    nonzero = {projection: value for projection, value in signed_sums.items() if value}
    assert nonzero == {0: -1, 4: 1}
    assert sum(signed_sums.values()) == 0
    rows = [
        {
            "projection_mask": projection,
            "projection_edges": edge_list(projection, h_edges),
            "core_count": len(fiber_core_masks[projection]),
            "fiber_count": sum(exceptional_polynomials[projection].values()),
            "rank_polynomial": shifted_polynomial(exceptional_polynomials[projection]),
            "signed_sum": value,
        }
        for projection, value in sorted(nonzero.items())
    ]
    summary = {
        "m": 9,
        "retained_even_vertex_count": 4,
        "fiber_count": len(signed_sums),
        "terrain_core_count": total_graphs,
        "signed_value_counts": {
            str(value): count for value, count in sorted(Counter(signed_sums.values()).items())
        },
        "global_signed_sum": sum(signed_sums.values()),
        "nonzero_fibers": rows,
    }
    return summary, fiber_core_masks


def row_one_epsilon(
    core: set[tuple[int, int]], row_two_neighbors: set[int], n: int
) -> int:
    leftmost = [
        -1
        if d in row_two_neighbors
        else min((a for a, right in core if right == d), default=d)
        for d in range(n)
    ]
    downset_left: list[int] = []
    epsilon = {-1: 1}
    for d in range(n):
        threshold = leftmost[d] + 1
        if threshold >= d:
            downset_left.append(d)
        else:
            downset_left.append(min(downset_left[threshold:d]))
        epsilon[d] = epsilon[downset_left[d] - 1] - epsilon[d - 1]
        assert epsilon[d] in (0, 1)
    return epsilon[n - 1]


def legal_row_two(core: set[tuple[int, int]], neighbors: set[int]) -> bool:
    return all(
        d in neighbors
        for b, d in core
        for j in neighbors
        if b < j < d
    )


def two_row_transfer(
    core: set[tuple[int, int]], fixed_neighbors: set[int], n: int
) -> int:
    variable = list(range(2, n, 2))
    total = 0
    for mask in range(1 << len(variable)):
        neighbors = fixed_neighbors | {
            vertex for index, vertex in enumerate(variable) if mask & (1 << index)
        }
        if legal_row_two(core, neighbors):
            total += (-1) ** len(neighbors) * row_one_epsilon(core, neighbors, n)
    return total


def legal_row_one_direct(
    core: set[tuple[int, int]], row_two: int, row_one: int, n: int
) -> bool:
    for j in range(n):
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


def direct_two_row_polynomial(
    fiber: list[int], edges: list[tuple[int, int]], fixed_neighbors: set[int]
) -> Counter[int]:
    variable = (2, 4, 6)
    result = Counter()
    for core_mask in fiber:
        core = selected(core_mask, edges)
        for variable_mask in range(1 << len(variable)):
            neighbors = fixed_neighbors | {
                vertex
                for index, vertex in enumerate(variable)
                if variable_mask & (1 << index)
            }
            if not legal_row_two(core, neighbors):
                continue
            row_two = sum(1 << vertex for vertex in neighbors)
            for row_one in range(1 << 8):
                if legal_row_one_direct(core, row_two, row_one, 8):
                    rank = core_mask.bit_count() + len(neighbors) + row_one.bit_count()
                    result[rank] += 1
    return result


def rank_ten(
    cores: list[int], edges: list[tuple[int, int]], fiber_core_masks: dict[int, list[int]]
) -> dict:
    old_h_edges = all_edges(4)
    old_h_index = {edge: index for index, edge in enumerate(old_h_edges)}
    full_h_edges = all_edges(5)
    full_h_index = {edge: index for index, edge in enumerate(full_h_edges)}
    core_sets = {mask: selected(mask, edges) for mask in cores}
    fixed_vertices = (1, 3, 5, 7)
    signed_sums = {}
    row_data = {}
    transfer_value_counts = Counter()

    for projection, fiber in sorted(fiber_core_masks.items()):
        shifted_projection = {
            (a + 1, b + 1) for a, b in selected(projection, old_h_edges)
        }
        for fixed_mask in range(1 << len(fixed_vertices)):
            fixed = {
                vertex
                for index, vertex in enumerate(fixed_vertices)
                if fixed_mask & (1 << index)
            }
            full_h = shifted_projection | {
                (0, (vertex + 1) // 2) for vertex in fixed
            }
            if not terrain(full_h, 5):
                continue
            h_mask = sum(1 << full_h_index[edge] for edge in full_h)
            value = 0
            for core_mask in fiber:
                local = two_row_transfer(core_sets[core_mask], fixed, 8)
                transfer_value_counts[local] += 1
                value += (-1) ** core_mask.bit_count() * local
            signed_sums[h_mask] = value
            row_data[h_mask] = (projection, fixed_mask, fixed)

    right_covered = {
        h_mask
        for h_mask in signed_sums
        if is_right_covered(h_mask, full_h_edges, 5)
    }
    assert len(right_covered) == 155
    assert all(signed_sums[h_mask] == 1 for h_mask in right_covered)
    exceptions = {
        h_mask: value
        for h_mask, value in signed_sums.items()
        if value != int(h_mask in right_covered)
    }
    assert exceptions == {72: -1, 76: 1, 584: 1, 588: -1}

    exception_rows = []
    for h_mask, value in sorted(exceptions.items()):
        projection, fixed_mask, fixed = row_data[h_mask]
        polynomial = direct_two_row_polynomial(
            fiber_core_masks[projection], edges, fixed
        )
        direct_signed_sum = sum(
            (-1) ** degree * coefficient for degree, coefficient in polynomial.items()
        )
        assert direct_signed_sum == value
        exception_rows.append(
            {
                "projection_mask": h_mask,
                "projection_edges": edge_list(h_mask, full_h_edges),
                "old_projection_mask": projection,
                "fixed_neighbor_mask": fixed_mask,
                "core_count": len(fiber_core_masks[projection]),
                "fiber_count": sum(polynomial.values()),
                "rank_polynomial": shifted_polynomial(polynomial),
                "signed_sum": value,
            }
        )

    return {
        "m": 10,
        "retained_even_vertex_count": 5,
        "fiber_count": len(signed_sums),
        "right_covered_fiber_count": len(right_covered),
        "nonzero_fiber_count": sum(bool(value) for value in signed_sums.values()),
        "signed_value_counts": {
            str(value): count for value, count in sorted(Counter(signed_sums.values()).items())
        },
        "global_signed_sum": sum(signed_sums.values()),
        "local_two_row_transfer_value_counts": {
            str(value): count for value, count in sorted(transfer_value_counts.items())
        },
        "right_covered_fibers_all_have_value_one": True,
        "exceptional_non_right_covered_fibers": exception_rows,
    }


def compute() -> dict:
    started = time.perf_counter()
    edges = non_path_edges(8)
    cores = terrain_masks(8, edges)
    assert len(cores) == 42271
    nine, fiber_core_masks = rank_nine(cores, edges)
    ten = rank_ten(cores, edges, fiber_core_masks)
    return {
        "schema": "terrain-decimation-breakdown-v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "backend": "Python exhaustive bit-mask enumeration with exact ancestor-forest and two-row transfers",
        "python": platform.python_version(),
        "platform": platform.platform(),
        "deterministic": True,
        "scope": {
            "core_vertex_count": 8,
            "core_count": len(cores),
            "computed_fiber_ranks": [9, 10],
            "all_fibers_computed": True,
        },
        "conventions": {
            "implementation_vertices": "zero-based; output edge lists are one-based",
            "terrain_rule": "{a,c},{b,d} imply {a,d} for a<b<c<d",
            "terrain_cores": "path edges are absent",
            "projection": "retain one-based even vertices and divide labels by two",
            "signed_fiber": "sum (-1)^number_of_edges over a fixed projection fiber",
            "edge_mask_order": "lexicographic combinations(range(n),2)",
        },
        "rank_9": nine,
        "rank_10": ten,
        "elapsed_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--compact", action="store_true")
    args = parser.parse_args()
    result = compute()
    print(json.dumps(result, indent=None if args.compact else 2, sort_keys=False))


if __name__ == "__main__":
    main()
