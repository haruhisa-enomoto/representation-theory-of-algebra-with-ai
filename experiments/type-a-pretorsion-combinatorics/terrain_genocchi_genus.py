#!/usr/bin/env python3
"""Certify the genus filtration of terrain graphs and D-cycles."""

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


Edge = tuple[int, int]
Polynomial = list[int]
GENOCCHI_FIRST_KIND = [1, 1, 3, 17, 155, 2073, 38227, 929569]


def is_terrain(mask: int, edges: list[Edge], vertex_count: int) -> bool:
    chosen = {
        edge for index, edge in enumerate(edges) if mask & (1 << index)
    }
    return all(
        (a, c) not in chosen or (b, d) not in chosen or (a, d) in chosen
        for a, b, c, d in combinations(range(vertex_count), 4)
    )


def components(mask: int, edges: list[Edge], vertex_count: int) -> int:
    adjacency = [[] for _ in range(vertex_count)]
    for index, (left, right) in enumerate(edges):
        if mask & (1 << index):
            adjacency[left].append(right)
            adjacency[right].append(left)
    unseen = set(range(vertex_count))
    count = 0
    while unseen:
        count += 1
        start = unseen.pop()
        stack = [start]
        while stack:
            for neighbor in adjacency[stack.pop()]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
    return count


def froese_renken_permutation(
    mask: int, edges: list[Edge], vertex_count: int
) -> tuple[int, ...]:
    values = [
        value
        for vertex in range(vertex_count)
        for value in (2 * vertex + 2, 2 * vertex + 1)
    ]
    present = [
        edge for index, edge in enumerate(edges) if mask & (1 << index)
    ]
    present.sort(key=lambda edge: (-(edge[1] - edge[0]), edge[0], edge[1]))
    for left, right in present:
        first = 2 * left + 2
        second = 2 * right + 1
        values = [
            second
            if value == first
            else first
            if value == second
            else value
            for value in values
        ]
    return tuple(values)


def cycle_count(permutation: tuple[int, ...]) -> int:
    seen = set()
    result = 0
    for start in range(1, len(permutation) + 1):
        if start in seen:
            continue
        result += 1
        current = start
        while current not in seen:
            seen.add(current)
            current = permutation[current - 1]
    return result


def permutation_rank(permutation: tuple[int, ...]) -> int:
    vertex_count = len(permutation) // 2
    inverse = [0] * (2 * vertex_count + 1)
    for position, value in enumerate(permutation, start=1):
        inverse[value] = position
    cross = sum(
        inverse[left] % 2 == 0 and inverse[right] % 2 == 1
        for left in range(1, 2 * vertex_count + 1)
        for right in range(left + 1, 2 * vertex_count + 1)
    )
    internal = sum(
        permutation[left] > permutation[right]
        for parity in (0, 1)
        for left in range(parity, 2 * vertex_count, 2)
        for right in range(left + 2, 2 * vertex_count, 2)
    )
    return cross - comb(vertex_count + 1, 2) - internal


def outer_factor_boundaries(
    mask: int, edges: list[Edge], vertex_count: int
) -> set[int]:
    """Return the internal vertices in the maximum-neighbor factorization."""

    present = {
        edge for index, edge in enumerate(edges) if mask & (1 << index)
    }
    result = set()
    left = 0
    while left < vertex_count - 1:
        right = max(second for first, second in present if first == left)
        if right < vertex_count - 1:
            result.add(right)
        left = right
    return result


def pair_separator_positions(permutation: tuple[int, ...]) -> set[int]:
    """Return D-cycle cuts visible after deleting a consecutive value pair."""

    vertex_count = len(permutation) // 2
    result = set()
    for position in range(1, vertex_count - 1):
        low_maximum = 2 * position
        high_minimum = 2 * position + 3
        if all(
            not (
                source <= low_maximum and target >= high_minimum
                or source >= high_minimum and target <= low_maximum
            )
            for source, target in enumerate(permutation, start=1)
        ):
            result.add(position)
    return result


def terrain_census(maximum_vertex_count: int) -> list[dict]:
    rows = []
    for vertex_count in range(1, maximum_vertex_count + 1):
        edges = list(combinations(range(vertex_count), 2))
        defect_distribution: Counter[int] = Counter()
        forest_components: Counter[int] = Counter()
        terrain_count = 0
        dcycle_count = 0
        factor_boundary_total = 0
        primitive_dcycle_count = 0
        for mask in range(1 << len(edges)):
            if not is_terrain(mask, edges, vertex_count):
                continue
            terrain_count += 1
            permutation = froese_renken_permutation(
                mask, edges, vertex_count
            )
            cycles = cycle_count(permutation)
            edge_count = mask.bit_count()
            component_count = components(mask, edges, vertex_count)
            numerator = edge_count - vertex_count + cycles
            assert numerator >= 0 and numerator % 2 == 0
            defect = numerator // 2
            forest = edge_count == vertex_count - component_count
            assert (defect == 0) == forest
            if forest:
                assert cycles == component_count
                forest_components[component_count] += 1
            assert permutation_rank(permutation) == edge_count
            defect_distribution[defect] += 1
            if cycles == 1:
                dcycle_count += 1
                boundaries = outer_factor_boundaries(
                    mask, edges, vertex_count
                )
                separators = pair_separator_positions(permutation)
                assert boundaries == separators
                factor_boundary_total += len(boundaries)
                primitive_dcycle_count += vertex_count >= 2 and not boundaries
        rows.append(
            {
                "vertex_count": vertex_count,
                "terrain_count": terrain_count,
                "cycle_defect_distribution": dict(
                    sorted(defect_distribution.items())
                ),
                "forest_count": sum(forest_components.values()),
                "forest_count_by_components": dict(
                    sorted(forest_components.items())
                ),
                "dcycle_count": dcycle_count,
                "factor_boundary_total": factor_boundary_total,
                "primitive_dcycle_count": primitive_dcycle_count,
            }
        )
    return rows


def allowed_dcycle_arc(source: int, target: int) -> bool:
    return target > source if source % 2 else target < source


def dcycle_genus_row(vertex_count: int) -> Counter[int]:
    size = 2 * vertex_count
    permutation = [0] * size
    result: Counter[int] = Counter()

    def extend(current: int, used: int) -> None:
        if used.bit_count() == size:
            if not allowed_dcycle_arc(current, 1):
                return
            permutation[current - 1] = 1
            edge_rank = permutation_rank(tuple(permutation))
            numerator = edge_rank - vertex_count + 1
            assert numerator >= 0 and numerator % 2 == 0
            result[numerator // 2] += 1
            return
        for target in range(2, size + 1):
            bit = 1 << (target - 1)
            if used & bit or not allowed_dcycle_arc(current, target):
                continue
            permutation[current - 1] = target
            extend(target, used | bit)

    extend(1, 1)
    return result


def primitive_dcycle_genus_row(vertex_count: int) -> Counter[int]:
    """Enumerate D-cycle terrain graphs containing their outer edge."""

    if vertex_count < 2:
        return Counter()
    edges = list(combinations(range(vertex_count), 2))
    outer_index = edges.index((0, vertex_count - 1))
    result: Counter[int] = Counter()
    for mask in range(1 << len(edges)):
        if not mask & (1 << outer_index):
            continue
        if not is_terrain(mask, edges, vertex_count):
            continue
        permutation = froese_renken_permutation(mask, edges, vertex_count)
        if cycle_count(permutation) != 1:
            continue
        numerator = mask.bit_count() - vertex_count + 1
        assert numerator >= 0 and numerator % 2 == 0
        result[numerator // 2] += 1
    return result


def polynomial_multiply(
    left: Polynomial, right: Polynomial, degree_bound: int
) -> Polynomial:
    result = [0] * min(degree_bound + 1, len(left) + len(right) - 1)
    for i, left_coefficient in enumerate(left):
        for j, right_coefficient in enumerate(right):
            if i + j <= degree_bound:
                result[i + j] += left_coefficient * right_coefficient
    return result


def tree_counts(maximum_vertex_count: int) -> list[int]:
    # T(x)=1/(1-x Cat(2x)).
    catalan = [
        2**degree * comb(2 * degree, degree) // (degree + 1)
        for degree in range(maximum_vertex_count)
    ]
    result = [1]
    for degree in range(1, maximum_vertex_count):
        result.append(
            sum(catalan[index] * result[degree - 1 - index] for index in range(degree))
        )
    return result


def forest_component_row(
    vertex_count: int, trees: list[int]
) -> list[int]:
    if vertex_count == 0:
        return [1]
    result = [0]
    for component_count in range(1, vertex_count + 1):
        power = [1]
        for _ in range(component_count):
            power = polynomial_multiply(
                power, trees, vertex_count - component_count
            )
        result.append(
            comb(vertex_count + 1, component_count)
            * power[vertex_count - component_count]
            // (vertex_count + 1)
        )
    return result


def compute(maximum_terrain_n: int, maximum_dcycle_n: int) -> dict:
    assert 1 <= maximum_terrain_n <= 6
    assert maximum_terrain_n <= maximum_dcycle_n <= 8
    started = time.perf_counter()
    terrain_rows = terrain_census(maximum_terrain_n)
    trees = tree_counts(maximum_dcycle_n)

    forest_rows = []
    for vertex_count in range(maximum_dcycle_n + 1):
        row = forest_component_row(vertex_count, trees)
        forest_rows.append(row)
        if 1 <= vertex_count <= maximum_terrain_n:
            direct = terrain_rows[vertex_count - 1]
            assert row[1:] == [
                int(direct["forest_count_by_components"].get(component_count, 0))
                for component_count in range(1, vertex_count + 1)
            ]

    dcycle_rows = []
    for vertex_count in range(1, maximum_dcycle_n + 1):
        distribution = dcycle_genus_row(vertex_count)
        assert sum(distribution.values()) == GENOCCHI_FIRST_KIND[
            vertex_count - 1
        ]
        assert distribution[0] == trees[vertex_count - 1]
        dcycle_rows.append(
            {
                "vertex_count": vertex_count,
                "genus_coefficients": [
                    distribution[genus]
                    for genus in range(max(distribution, default=0) + 1)
                ],
                "dcycle_count": sum(distribution.values()),
                "genus_zero_count": distribution[0],
            }
        )

    primitive_rows = []
    primitive_polynomials: list[Polynomial] = [[0]]
    dcycle_polynomials = [
        list(row["genus_coefficients"]) for row in dcycle_rows
    ]
    for vertex_count in range(2, maximum_dcycle_n + 1):
        size = vertex_count - 1
        explained = [0] * len(dcycle_polynomials[size])
        for first_size in range(1, size):
            product = polynomial_multiply(
                primitive_polynomials[first_size],
                dcycle_polynomials[size - first_size],
                len(explained) - 1,
            )
            for genus, coefficient in enumerate(product):
                explained[genus] += coefficient
        reciprocal = [
            coefficient - explained[genus]
            for genus, coefficient in enumerate(dcycle_polynomials[size])
        ]
        while len(reciprocal) > 1 and reciprocal[-1] == 0:
            reciprocal.pop()
        verified_directly = vertex_count <= maximum_terrain_n
        if verified_directly:
            distribution = primitive_dcycle_genus_row(vertex_count)
            direct = [
                distribution[genus]
                for genus in range(max(distribution, default=0) + 1)
            ]
            assert direct == reciprocal
        primitive_polynomials.append(reciprocal)
        primitive_rows.append(
            {
                "vertex_count": vertex_count,
                "genus_coefficients": reciprocal,
                "primitive_dcycle_count": sum(reciprocal),
                "verified_by_direct_outer_edge_census": verified_directly,
            }
        )

    return {
        "schema": "terrain-genocchi-genus-v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "backend": "complete terrain-graph and directed Hamiltonian D-cycle enumeration",
        "python": platform.python_version(),
        "platform": platform.platform(),
        "deterministic": True,
        "scope": {
            "complete_terrain_vertex_count": [1, maximum_terrain_n],
            "complete_dcycle_half_size": [1, maximum_dcycle_n],
            "primitive_reciprocal_half_size": [2, maximum_dcycle_n],
            "direct_primitive_dcycle_half_size": [2, maximum_terrain_n],
            "forest_formula_vertex_count": [0, maximum_dcycle_n],
        },
        "cycle_defect": "(|E(G)|-n+cyc(Pi(G)))/2",
        "dcycle_genus": "(ell(sigma)-n+1)/2",
        "terrain_rows": terrain_rows,
        "forest_rows_by_components": forest_rows,
        "forest_totals": [sum(row) for row in forest_rows],
        "terrain_tree_counts": trees,
        "dcycle_genus_rows": dcycle_rows,
        "primitive_dcycle_genus_rows": primitive_rows,
        "elapsed_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--terrain-through", type=int, default=6)
    parser.add_argument("--dcycle-through", type=int, default=8)
    parser.add_argument("--compact", action="store_true")
    parser.add_argument("--output-json", type=Path)
    args = parser.parse_args()
    serialized = json.dumps(
        compute(args.terrain_through, args.dcycle_through),
        indent=None if args.compact else 2,
    )
    if args.output_json is None:
        print(serialized)
    else:
        args.output_json.write_text(serialized + "\n")


if __name__ == "__main__":
    main()
