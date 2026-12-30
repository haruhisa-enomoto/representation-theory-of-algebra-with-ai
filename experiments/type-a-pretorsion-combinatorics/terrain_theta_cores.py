#!/usr/bin/env python3
"""Certify the branch-refined classification of terrain theta cores."""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime
from itertools import combinations, permutations
import json
from pathlib import Path
import platform
import time

from subcat.terrain_theta import (
    Edge,
    PathTriple,
    branch_vertices,
    graph_from_paths,
    template_graphs,
)


def all_edges(vertex_count: int) -> list[Edge]:
    return list(combinations(range(vertex_count), 2))


def is_terrain(mask: int, edges: list[Edge], vertex_count: int) -> bool:
    chosen = {
        edge for index, edge in enumerate(edges) if mask & (1 << index)
    }
    return all(
        (left, inner_right) not in chosen
        or (inner_left, right) not in chosen
        or (left, right) in chosen
        for left, inner_left, inner_right, right in combinations(
            range(vertex_count), 4
        )
    )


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
        even_value = 2 * left + 2
        odd_value = 2 * right + 1
        values = [
            odd_value
            if value == even_value
            else even_value
            if value == odd_value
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


def mask_from_edge_set(edges: list[Edge], chosen: frozenset[Edge]) -> int:
    edge_index = {edge: index for index, edge in enumerate(edges)}
    return sum(1 << edge_index[edge] for edge in chosen)


def theta_graphs(vertex_count: int) -> set[frozenset[Edge]]:
    """Generate every simple theta graph, once, from its three paths."""

    result: set[frozenset[Edge]] = set()
    for source, target in combinations(range(vertex_count), 2):
        internal = tuple(
            vertex
            for vertex in range(vertex_count)
            if vertex not in (source, target)
        )
        for order in permutations(internal):
            for first_cut in range(vertex_count - 1):
                for second_cut in range(first_cut, vertex_count - 1):
                    segments = (
                        order[:first_cut],
                        order[first_cut:second_cut],
                        order[second_cut:],
                    )
                    # A simple theta graph has at most one direct path.
                    if sum(not segment for segment in segments) > 1:
                        continue
                    if segments != tuple(sorted(segments)):
                        continue
                    paths: PathTriple = tuple(  # type: ignore[assignment]
                        (source,) + segment + (target,) for segment in segments
                    )
                    graph = graph_from_paths(vertex_count, paths)
                    assert graph is not None
                    result.add(graph)
    return result


def predicted_branch_count(
    vertex_count: int, source: int, target: int, cycles: int
) -> int:
    maximum = vertex_count - 1
    if cycles == 3:
        if (source, target) == (0, maximum):
            return 4 * vertex_count - 16
        if (source, target) in ((0, maximum - 1), (1, maximum)):
            return 2 * vertex_count - 9
        return 0

    left = source
    middle = target - source - 1
    right = maximum - target
    if left and right:
        return 0 if middle == 0 else 2 if middle == 1 else 4
    if not left and not right:
        return 2
    outside = right if not left else left
    if middle == 0:
        return 2
    if middle == 1:
        return 4
    if outside == 1:
        return 2
    if outside == 2:
        return 4
    return 5


def valid_one_leaf_extensions(
    graph: frozenset[Edge], vertex_count: int, internal_only: bool
) -> int:
    """Count gap insertions of one leaf that remain terrain."""

    result = 0
    gaps = range(1, vertex_count) if internal_only else range(vertex_count + 1)
    for gap in gaps:
        def relabel(vertex: int) -> int:
            return vertex if vertex < gap else vertex + 1

        core = {
            tuple(sorted((relabel(first), relabel(second))))
            for first, second in graph
        }
        for old_parent in range(vertex_count):
            parent = relabel(old_parent)
            leaf = tuple(sorted((gap, parent)))
            chosen = core | {leaf}
            result += all(
                not (leaf[0] < first < leaf[1] < second)
                or (leaf[0], second) in chosen
                for first, second in core
            ) and all(
                not (first < leaf[0] < second < leaf[1])
                or (first, leaf[1]) in chosen
                for first, second in core
            )
    return result


def predicted_one_leaf_branch_count(
    vertex_count: int, source: int, target: int
) -> int:
    maximum = vertex_count - 1
    left = source
    middle = target - source - 1
    right = maximum - target
    if left and right:
        return 0 if middle == 0 else 4 * vertex_count + 6 if middle == 1 else 8 * vertex_count + 16
    if not left and not right:
        return 4 * vertex_count + 10
    outside = right if not left else left
    if middle == 0:
        return 4 * vertex_count + 7
    if middle == 1:
        return 8 * vertex_count + 11
    if outside == 1:
        return 4 * vertex_count + 6
    if outside == 2:
        return 8 * vertex_count + 11
    return 10 * vertex_count + 15


def census(maximum_vertex_count: int) -> list[dict]:
    rows = []
    for vertex_count in range(4, maximum_vertex_count + 1):
        edges = all_edges(vertex_count)
        theta = theta_graphs(vertex_count)
        terrain = {
            graph
            for graph in theta
            if is_terrain(
                mask_from_edge_set(edges, graph), edges, vertex_count
            )
        }
        cycle_distribution: Counter[int] = Counter()
        branch_distribution: Counter[tuple[int, int, int]] = Counter()
        for graph in terrain:
            mask = mask_from_edge_set(edges, graph)
            cycles = cycle_count(
                froese_renken_permutation(mask, edges, vertex_count)
            )
            assert cycles in (1, 3)
            source, target = branch_vertices(vertex_count, graph)
            cycle_distribution[cycles] += 1
            branch_distribution[(source, target, cycles)] += 1

        if vertex_count >= 6:
            for source, target in combinations(range(vertex_count), 2):
                for cycles in (1, 3):
                    actual = {
                        graph
                        for graph in terrain
                        if branch_vertices(vertex_count, graph)
                        == (source, target)
                        and cycle_count(
                            froese_renken_permutation(
                                mask_from_edge_set(edges, graph),
                                edges,
                                vertex_count,
                            )
                        )
                        == cycles
                    }
                    proposed = template_graphs(
                        vertex_count, source, target, cycles
                    )
                    assert actual == proposed
                    assert len(actual) == predicted_branch_count(
                        vertex_count, source, target, cycles
                    )
            assert cycle_distribution[1] == (
                2 * vertex_count * vertex_count - 6 * vertex_count - 2
            )
            assert cycle_distribution[3] == 8 * vertex_count - 34
            assert len(terrain) == (
                2 * vertex_count * vertex_count + 2 * vertex_count - 36
            )

        rows.append(
            {
                "vertex_count": vertex_count,
                "all_theta_graph_count": len(theta),
                "terrain_theta_graph_count": len(terrain),
                "cycle_distribution": {
                    str(cycles): count
                    for cycles, count in sorted(cycle_distribution.items())
                },
                "branch_distribution": [
                    {
                        "source": source,
                        "target": target,
                        "cycles": cycles,
                        "count": count,
                    }
                    for (source, target, cycles), count in sorted(
                        branch_distribution.items()
                    )
                ],
                "template_classification_verified": vertex_count >= 6,
            }
        )
    return rows


def one_leaf_census(maximum_vertex_count: int) -> list[dict]:
    rows = []
    for vertex_count in range(4, maximum_vertex_count + 1):
        branch_rows = []
        total = 0
        for source, target in combinations(range(vertex_count), 2):
            cores = template_graphs(vertex_count, source, target, 1)
            internal_count = sum(
                valid_one_leaf_extensions(core, vertex_count, True)
                for core in cores
            )
            all_count = sum(
                valid_one_leaf_extensions(core, vertex_count, False)
                for core in cores
            )
            if vertex_count >= 6:
                assert internal_count == predicted_one_leaf_branch_count(
                    vertex_count, source, target
                )
            assert all_count == internal_count + 4 * len(cores)
            if cores:
                branch_rows.append(
                    {
                        "source": source,
                        "target": target,
                        "core_count": len(cores),
                        "internal_one_leaf_extension_count": internal_count,
                        "all_one_leaf_extension_count": all_count,
                    }
                )
            total += internal_count
        expected_internal = (
            40
            if vertex_count == 4
            else 220
            if vertex_count == 5
            else 4 * vertex_count**3
            - 4 * vertex_count**2
            - 40 * vertex_count
            + 36
        )
        assert total == expected_internal
        core_count = 4 if vertex_count == 4 else 17 if vertex_count == 5 else (
            2 * vertex_count**2 - 6 * vertex_count - 2
        )
        all_total = total + 4 * core_count
        expected_all = (
            56
            if vertex_count == 4
            else 288
            if vertex_count == 5
            else 4 * vertex_count**3
            + 4 * vertex_count**2
            - 64 * vertex_count
            + 28
        )
        assert all_total == expected_all
        rows.append(
            {
                "core_vertex_count": vertex_count,
                "internal_one_leaf_extension_count": total,
                "all_one_leaf_extension_count": all_total,
                "branch_distribution": branch_rows,
                "closed_formula_verified": vertex_count >= 6,
            }
        )
    return rows


def crossing_outer_edge(first: Edge, second: Edge) -> Edge | None:
    a, b = first
    c, d = second
    if a < c < b < d:
        return (a, d)
    if c < a < d < b:
        return (c, b)
    return None


def valid_bridge_extension(
    core: set[Edge], bridges: tuple[Edge, Edge]
) -> bool:
    chosen = core | set(bridges)
    for index, bridge in enumerate(bridges):
        for other in list(core) + list(bridges[index + 1 :]):
            forced = crossing_outer_edge(bridge, other)
            if forced is not None and forced not in chosen:
                return False
    return True


def two_vertex_forest_extensions(
    graph: frozenset[Edge], vertex_count: int
) -> tuple[int, int]:
    """Count two direct leaves and one length-two branch, respectively."""

    total_vertices = vertex_count + 2
    two_leaves = two_path = 0
    for positions in combinations(range(total_vertices), vertex_count):
        off_core = sorted(set(range(total_vertices)) - set(positions))
        first_new, second_new = off_core
        core = {
            tuple(sorted((positions[first], positions[second])))
            for first, second in graph
        }
        for first_parent in positions:
            for second_parent in positions:
                bridges = (
                    tuple(sorted((first_new, first_parent))),
                    tuple(sorted((second_new, second_parent))),
                )
                two_leaves += valid_bridge_extension(core, bridges)
        for parent in positions:
            for root, leaf in (
                (first_new, second_new),
                (second_new, first_new),
            ):
                bridges = (
                    tuple(sorted((root, parent))),
                    tuple(sorted((root, leaf))),
                )
                two_path += valid_bridge_extension(core, bridges)
    return two_leaves, two_path


def predicted_two_path_branch_count(
    vertex_count: int, source: int, target: int
) -> int:
    maximum = vertex_count - 1
    left = source
    middle = target - source - 1
    right = maximum - target
    if left and right:
        return 0 if middle == 0 else 8 * vertex_count + 40 if middle == 1 else 16 * vertex_count + 88
    if not left and not right:
        return 8 * vertex_count + 48
    outside = right if not left else left
    if middle == 0:
        return 8 * vertex_count + 42
    if middle == 1:
        return 16 * vertex_count + 78
    if outside == 1:
        return 8 * vertex_count + 40
    if outside == 2:
        return 16 * vertex_count + 78
    return 20 * vertex_count + 100


def predicted_two_leaves_branch_count(
    vertex_count: int, source: int, target: int
) -> int:
    maximum = vertex_count - 1
    left = source
    middle = target - source - 1
    right = maximum - target
    interior_short = 4 * vertex_count**2 + 32 * vertex_count + 61
    interior_long = 8 * vertex_count**2 + 72 * vertex_count + 156
    boundary_zero = 4 * vertex_count**2 + 34 * vertex_count + 68
    boundary_one = 8 * vertex_count**2 + 62 * vertex_count + 112
    boundary_long = 10 * vertex_count**2 + 80 * vertex_count + 150
    if left and right:
        if middle == 0:
            return 0
        if middle == 1:
            return interior_short
        return interior_long + (2 if middle == 2 else 0)
    if not left and not right:
        return 4 * vertex_count**2 + 40 * vertex_count + 95
    outside = right if not left else left
    if middle == 0:
        return boundary_zero
    if middle == 1:
        return boundary_one
    if outside == 1:
        return interior_short
    if outside == 2:
        return boundary_one + 1
    return boundary_long - int(middle >= 3 and outside >= 4)


def two_vertex_forest_census(maximum_vertex_count: int) -> list[dict]:
    rows = []
    for vertex_count in range(4, maximum_vertex_count + 1):
        total_leaves = total_path = 0
        branch_rows = []
        for source, target in combinations(range(vertex_count), 2):
            cores = template_graphs(vertex_count, source, target, 1)
            counts = [
                two_vertex_forest_extensions(core, vertex_count)
                for core in cores
            ]
            leaves = sum(count[0] for count in counts)
            path = sum(count[1] for count in counts)
            if vertex_count >= 8:
                assert leaves == predicted_two_leaves_branch_count(
                    vertex_count, source, target
                )
                assert path == predicted_two_path_branch_count(
                    vertex_count, source, target
                )
            if cores:
                branch_rows.append(
                    {
                        "source": source,
                        "target": target,
                        "core_count": len(cores),
                        "two_leaves_count": leaves,
                        "length_two_branch_count": path,
                    }
                )
            total_leaves += leaves
            total_path += path

        expected_path = (
            136
            if vertex_count == 4
            else 678
            if vertex_count == 5
            else 8 * vertex_count**3
            + 20 * vertex_count**2
            - 164 * vertex_count
            + 44
        )
        expected_leaves = (
            444
            if vertex_count == 4
            else 2715
            if vertex_count == 5
            else 6872
            if vertex_count == 6
            else 4 * vertex_count**4
            + 24 * vertex_count**3
            - 58 * vertex_count**2
            - 289 * vertex_count
            + 325
        )
        assert total_path == expected_path
        assert total_leaves == expected_leaves
        rows.append(
            {
                "core_vertex_count": vertex_count,
                "two_leaves_count": total_leaves,
                "length_two_branch_count": total_path,
                "two_vertex_forest_count": total_leaves + total_path,
                "branch_distribution": branch_rows,
                "branch_formulas_verified": vertex_count >= 8,
            }
        )
    return rows


def compute(
    maximum_vertex_count: int,
    maximum_one_leaf_vertex_count: int | None,
    maximum_two_forest_vertex_count: int | None,
) -> dict:
    assert 6 <= maximum_vertex_count <= 9
    assert maximum_one_leaf_vertex_count is None or (
        6 <= maximum_one_leaf_vertex_count <= 40
    )
    assert maximum_two_forest_vertex_count is None or (
        8 <= maximum_two_forest_vertex_count <= 16
    )
    started = time.perf_counter()
    result = {
        "schema": "terrain-theta-cores-v1",
        "generated_at": datetime.now().astimezone().isoformat(
            timespec="seconds"
        ),
        "agent": "codex",
        "backend": "complete simple-theta path-triple enumeration",
        "python": platform.python_version(),
        "platform": platform.platform(),
        "deterministic": True,
        "scope": {
            "complete_vertex_count": [4, maximum_vertex_count],
            "all_rank_template_check": [6, maximum_vertex_count],
        },
        "rows": census(maximum_vertex_count),
    }
    if maximum_one_leaf_vertex_count is not None:
        result["scope"]["one_leaf_template_check"] = [
            4,
            maximum_one_leaf_vertex_count,
        ]
        result["one_leaf_rows"] = one_leaf_census(
            maximum_one_leaf_vertex_count
        )
    if maximum_two_forest_vertex_count is not None:
        result["scope"]["two_vertex_forest_template_check"] = [
            4,
            maximum_two_forest_vertex_count,
        ]
        result["two_vertex_forest_rows"] = two_vertex_forest_census(
            maximum_two_forest_vertex_count
        )
    result["elapsed_seconds"] = time.perf_counter() - started
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--through", type=int, default=9)
    parser.add_argument("--one-leaf-through", type=int)
    parser.add_argument("--two-forest-through", type=int)
    parser.add_argument("--output-json", type=Path)
    args = parser.parse_args()
    result = compute(
        args.through, args.one_leaf_through, args.two_forest_through
    )
    serialized = json.dumps(result, indent=2, sort_keys=True)
    if args.output_json:
        args.output_json.parent.mkdir(parents=True, exist_ok=True)
        args.output_json.write_text(serialized + "\n", encoding="utf-8")
    else:
        print(serialized)


if __name__ == "__main__":
    main()
