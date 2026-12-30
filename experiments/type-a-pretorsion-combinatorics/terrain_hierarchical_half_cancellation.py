#!/usr/bin/env python3
"""Certify hierarchical matchings outside the canonical Genocchi core.

The terrain family is represented exactly by a reduced ordered binary
decision diagram.  A coordinate matching scans edges with odd one-based left
endpoint first.  The small residual set is then removed by explicit
alternating-path augmentations of that matching.
"""

from __future__ import annotations

import argparse
from collections import Counter, deque
from datetime import datetime
from functools import lru_cache
from itertools import combinations
import json
import platform
import sys
import time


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
    """Enumerate a small terrain class (used only on r compressed vertices)."""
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


class BDD:
    """Minimal reduced ordered BDD manager with exact model counting."""

    def __init__(self, variable_count: int):
        self.variable_count = variable_count
        self.nodes: list[tuple[int, int, int]] = [
            (variable_count, 0, 0),
            (variable_count, 1, 1),
        ]
        self.unique: dict[tuple[int, int, int], int] = {}

    def mk(self, level: int, low: int, high: int) -> int:
        if low == high:
            return low
        key = (level, low, high)
        result = self.unique.get(key)
        if result is None:
            result = len(self.nodes)
            self.nodes.append(key)
            self.unique[key] = result
        return result

    def var(self, level: int) -> int:
        return self.mk(level, 0, 1)

    def level(self, node: int) -> int:
        return self.nodes[node][0]

    @lru_cache(maxsize=None)
    def neg(self, node: int) -> int:
        if node < 2:
            return 1 - node
        level, low, high = self.nodes[node]
        return self.mk(level, self.neg(low), self.neg(high))

    @lru_cache(maxsize=None)
    def conjunction(self, left: int, right: int) -> int:
        if left == 0 or right == 0:
            return 0
        if left == 1:
            return right
        if right == 1 or left == right:
            return left
        if left > right:
            left, right = right, left
        left_level = self.level(left)
        right_level = self.level(right)
        level = min(left_level, right_level)
        if left_level == level:
            _, left_low, left_high = self.nodes[left]
        else:
            left_low = left_high = left
        if right_level == level:
            _, right_low, right_high = self.nodes[right]
        else:
            right_low = right_high = right
        return self.mk(
            level,
            self.conjunction(left_low, right_low),
            self.conjunction(left_high, right_high),
        )

    def disjunction(self, left: int, right: int) -> int:
        return self.neg(self.conjunction(self.neg(left), self.neg(right)))

    @lru_cache(maxsize=None)
    def cofactor(self, node: int, target_level: int, value: int) -> int:
        if node < 2:
            return node
        level, low, high = self.nodes[node]
        if level == target_level:
            return high if value else low
        if level > target_level:
            return node
        return self.mk(
            level,
            self.cofactor(low, target_level, value),
            self.cofactor(high, target_level, value),
        )

    @lru_cache(maxsize=None)
    def count_from(self, node: int, next_level: int) -> int:
        if node == 0:
            return 0
        if node == 1:
            return 1 << (self.variable_count - next_level)
        level, low, high = self.nodes[node]
        return (1 << (level - next_level)) * (
            self.count_from(low, level + 1)
            + self.count_from(high, level + 1)
        )

    def count(self, node: int) -> int:
        return self.count_from(node, 0)

    def matching_stage(self, node: int, level: int) -> tuple[int, int]:
        low = self.cofactor(node, level, 0)
        high = self.cofactor(node, level, 1)
        paired_contexts = self.conjunction(low, high)
        result = self.conjunction(node, self.neg(paired_contexts))
        # The paired-context BDD omits this variable, so model counting counts
        # each context twice, once for each of its two irrelevant values.
        return result, self.count(paired_contexts) // 2

    def cube(self, values: list[int]) -> int:
        node = 1
        for level in reversed(range(self.variable_count)):
            if values[level]:
                node = self.mk(level, 0, node)
            else:
                node = self.mk(level, node, 0)
        return node

    def enumerate_values(self, node: int) -> list[list[int]]:
        result: list[list[int]] = []

        def visit(current: int, next_level: int, prefix: list[int]) -> None:
            if current == 0:
                return
            if current == 1:
                gap = self.variable_count - next_level
                for suffix in range(1 << gap):
                    result.append(
                        prefix
                        + [(suffix >> offset) & 1 for offset in range(gap)]
                    )
                return
            level, low, high = self.nodes[current]
            gap = level - next_level
            for skipped in range(1 << gap):
                middle = [(skipped >> offset) & 1 for offset in range(gap)]
                visit(low, level + 1, prefix + middle + [0])
                visit(high, level + 1, prefix + middle + [1])

        visit(node, 0, [])
        return result

    def contains(self, node: int, values: list[int]) -> bool:
        while node >= 2:
            level, low, high = self.nodes[node]
            node = high if values[level] else low
        return node == 1


def terrain_bdd(
    bdd: BDD,
    vertex_count: int,
    edges: list[tuple[int, int]],
    level_of_coordinate: dict[int, int],
) -> int:
    edge_index = {edge: index for index, edge in enumerate(edges)}
    result = 1
    for a, b, c, d in combinations(range(vertex_count), 4):
        premise_one = bdd.var(level_of_coordinate[edge_index[a, c]])
        premise_two = bdd.var(level_of_coordinate[edge_index[b, d]])
        conclusion = bdd.var(level_of_coordinate[edge_index[a, d]])
        clause = bdd.disjunction(
            bdd.neg(bdd.conjunction(premise_one, premise_two)), conclusion
        )
        result = bdd.conjunction(result, clause)
    return result


def certify_rank(r: int) -> dict:
    started = time.perf_counter()
    vertex_count = 2 * r
    edges = nonpath_edges(vertex_count)
    coordinate_order = sorted(
        range(len(edges)),
        key=lambda index: (
            edges[index][0] % 2 == 1,
            edges[index][0],
            edges[index][1],
        ),
    )
    level_of_coordinate = {
        coordinate: level for level, coordinate in enumerate(coordinate_order)
    }
    bdd = BDD(len(edges))
    terrain = terrain_bdd(
        bdd, vertex_count, edges, level_of_coordinate
    )
    terrain_count = bdd.count(terrain)

    canonical_masks = canonical_lift_masks(r, edges)
    canonical = 0
    for mask in canonical_masks:
        values = [
            (mask >> coordinate_order[level]) & 1
            for level in range(len(edges))
        ]
        canonical = bdd.disjunction(canonical, bdd.cube(values))
    assert bdd.count(canonical) == len(canonical_masks)
    assert bdd.conjunction(canonical, bdd.neg(terrain)) == 0

    complement = bdd.conjunction(terrain, bdd.neg(canonical))
    complement_count = bdd.count(complement)

    projection_edges = all_edges(r)
    projection_index = {
        edge: index for index, edge in enumerate(projection_edges)
    }

    def even_projection(mask: int) -> int:
        result = 0
        for index, (left, right) in enumerate(edges):
            if (
                mask & (1 << index)
                and left % 2 == 1
                and right % 2 == 1
            ):
                result |= 1 << projection_index[(left // 2, right // 2)]
        return result

    canonical_by_projection = {
        even_projection(mask): mask for mask in canonical_masks
    }
    assert len(canonical_by_projection) == len(canonical_masks)

    def values_of(mask: int) -> list[int]:
        return [
            (mask >> coordinate_order[level]) & 1
            for level in range(len(edges))
        ]

    def mask_of(values: list[int]) -> int:
        return sum(
            value << coordinate_order[level]
            for level, value in enumerate(values)
        )

    # First inspect the same parity-first matching on the full terrain class.
    # This records the critical section which will later be transported to the
    # canonical one.
    global_family = terrain
    global_stage_roots = []
    for level in range(len(coordinate_order)):
        global_stage_roots.append(global_family)
        global_family, _ = bdd.matching_stage(global_family, level)
    global_critical = {
        mask_of(values)
        for values in bdd.enumerate_values(global_family)
    }
    global_projection_groups: dict[int, list[int]] = {}
    for mask in global_critical:
        global_projection_groups.setdefault(even_projection(mask), []).append(
            mask
        )
    assert set(canonical_by_projection) <= set(global_projection_groups)
    singleton_replacement_distances = Counter()
    singleton_rank_shifts = Counter()
    for projection, canonical_mask in canonical_by_projection.items():
        group = global_projection_groups[projection]
        if len(group) == 1:
            singleton_replacement_distances[
                (group[0] ^ canonical_mask).bit_count()
            ] += 1
            singleton_rank_shifts[
                group[0].bit_count() - canonical_mask.bit_count()
            ] += 1
    assert set(singleton_rank_shifts) <= {0}
    exceptional_global_groups = [
        {
            "projection_mask": projection,
            "right_covered": projection in canonical_by_projection,
            "critical_masks": sorted(group),
        }
        for projection, group in sorted(global_projection_groups.items())
        if len(group) != 1 or projection not in canonical_by_projection
    ]

    @lru_cache(maxsize=None)
    def in_terrain(mask: int) -> bool:
        return bdd.contains(terrain, values_of(mask))

    @lru_cache(maxsize=None)
    def global_initial_partner(mask: int) -> int | None:
        values = values_of(mask)
        for level, coordinate in enumerate(coordinate_order):
            root = global_stage_roots[level]
            if not bdd.contains(root, values):
                continue
            candidate = mask ^ (1 << coordinate)
            if bdd.contains(root, values_of(candidate)):
                return candidate
        return None

    assert all(global_initial_partner(mask) is None for mask in global_critical)
    global_override: dict[int, int] = {}

    def global_partner(mask: int) -> int | None:
        return global_override.get(mask, global_initial_partner(mask))

    global_free = set(global_critical)
    canonical_transports = []
    for projection, canonical_mask in sorted(canonical_by_projection.items()):
        if canonical_mask in global_free:
            continue
        goals = [
            mask
            for mask in global_projection_groups[projection]
            if mask in global_free
        ]
        assert len(goals) == 1
        goal = goals[0]
        queue = deque([canonical_mask])
        parent: dict[int, tuple[int, int] | None] = {canonical_mask: None}
        endpoint = None
        while queue and endpoint is None:
            current = queue.popleft()
            mate = global_partner(current)
            assert mate is not None
            for coordinate in range(len(edges)):
                candidate = mate ^ (1 << coordinate)
                if candidate == current or not in_terrain(candidate):
                    continue
                if candidate in parent:
                    continue
                parent[candidate] = (current, mate)
                if candidate == goal:
                    endpoint = candidate
                    break
                if global_partner(candidate) is not None:
                    queue.append(candidate)
        assert endpoint is not None
        triples = []
        current = endpoint
        while parent[current] is not None:
            previous, old_mate = parent[current]
            triples.append((previous, old_mate, current))
            current = previous
        triples.reverse()
        path = [triples[0][0]]
        for previous, old_mate, current in triples:
            assert global_partner(previous) == old_mate
            assert global_partner(old_mate) == previous
            path.extend([old_mate, current])
        for previous, old_mate, current in triples:
            global_override.pop(previous, None)
            global_override.pop(old_mate, None)
            global_override.pop(current, None)
        for previous, old_mate, current in triples:
            global_override[old_mate] = current
            global_override[current] = old_mate
        global_free.remove(goal)
        global_free.add(canonical_mask)
        canonical_transports.append(
            {
                "projection_mask": projection,
                "length": len(path) - 1,
                "visited_vertex_count": len(parent),
                "vertex_masks": path,
            }
        )

    defect_cancellations = []
    while global_free != canonical_masks:
        extras = global_free - canonical_masks
        start = next(
            mask for mask in sorted(extras) if mask.bit_count() % 2 == 0
        )
        odd_extras = {
            mask for mask in extras if mask.bit_count() % 2 == 1
        }
        queue = deque([start])
        parent: dict[int, int | None] = {start: None}
        endpoint = None
        while queue and endpoint is None:
            even = queue.popleft()
            old_partner = global_partner(even)
            for coordinate in range(len(edges)):
                odd = even ^ (1 << coordinate)
                if odd == old_partner or not in_terrain(odd):
                    continue
                mate = global_partner(odd)
                if mate is None:
                    if odd in odd_extras:
                        parent[odd] = even
                        endpoint = odd
                        break
                    continue
                assert global_partner(mate) == odd
                if mate not in parent:
                    parent[odd] = even
                    parent[mate] = odd
                    queue.append(mate)
        assert endpoint is not None
        path = [endpoint]
        current = endpoint
        while current != start:
            previous = parent[current]
            assert previous is not None
            path.append(previous)
            current = previous
        path.reverse()
        assert len(path) % 2 == 0
        assert all(
            (left ^ right).bit_count() == 1
            for left, right in zip(path, path[1:])
        )
        assert all(
            global_partner(path[index]) == path[index + 1]
            for index in range(1, len(path) - 1, 2)
        )
        for index in range(0, len(path), 2):
            left, right = path[index], path[index + 1]
            global_override[left] = right
            global_override[right] = left
        global_free.remove(start)
        global_free.remove(endpoint)
        defect_cancellations.append(
            {
                "length": len(path) - 1,
                "visited_vertex_count": len(parent),
                "endpoint_projection_masks": [
                    even_projection(start),
                    even_projection(endpoint),
                ],
                "vertex_masks": path,
            }
        )
    assert global_free == canonical_masks
    assert all(
        global_partner(left) == right
        and global_partner(right) == left
        and (left ^ right).bit_count() == 1
        for left, right in global_override.items()
    )

    family = complement
    stage_roots: list[int] = []
    stages = []
    for level, coordinate in enumerate(coordinate_order):
        stage_roots.append(family)
        family, pair_count = bdd.matching_stage(family, level)
        stages.append(
            {
                "edge": [
                    edges[coordinate][0] + 1,
                    edges[coordinate][1] + 1,
                ],
                "pair_count": pair_count,
                "survivor_count": bdd.count(family),
            }
        )

    critical = {
        mask_of(values) for values in bdd.enumerate_values(family)
    }
    assert len(critical) == bdd.count(family)
    free_even = {mask for mask in critical if mask.bit_count() % 2 == 0}
    free_odd = critical - free_even
    assert len(free_even) == len(free_odd)

    @lru_cache(maxsize=None)
    def in_complement(mask: int) -> bool:
        return bdd.contains(complement, values_of(mask))

    @lru_cache(maxsize=None)
    def initial_partner(mask: int) -> int | None:
        values = values_of(mask)
        for level, coordinate in enumerate(coordinate_order):
            root = stage_roots[level]
            if not bdd.contains(root, values):
                continue
            candidate = mask ^ (1 << coordinate)
            if bdd.contains(root, values_of(candidate)):
                return candidate
        return None

    assert all(initial_partner(mask) is None for mask in critical)
    override: dict[int, int] = {}

    def partner(mask: int) -> int | None:
        return override.get(mask, initial_partner(mask))

    augmentations = []
    for start in sorted(list(free_even)):
        if start not in free_even:
            continue
        queue = deque([start])
        parent: dict[int, int | None] = {start: None}
        endpoint = None
        while queue and endpoint is None:
            even = queue.popleft()
            old_partner = partner(even)
            for coordinate in range(len(edges)):
                odd = even ^ (1 << coordinate)
                if odd == old_partner or not in_complement(odd):
                    continue
                mate = partner(odd)
                if mate is None:
                    assert odd in free_odd
                    parent[odd] = even
                    endpoint = odd
                    break
                assert partner(mate) == odd
                if mate not in parent:
                    parent[odd] = even
                    parent[mate] = odd
                    queue.append(mate)
        assert endpoint is not None
        path = [endpoint]
        current = endpoint
        while current != start:
            previous = parent[current]
            assert previous is not None
            path.append(previous)
            current = previous
        path.reverse()
        assert len(path) % 2 == 0
        assert all(
            (left ^ right).bit_count() == 1
            for left, right in zip(path, path[1:])
        )
        assert all(
            partner(path[index]) == path[index + 1]
            for index in range(1, len(path) - 1, 2)
        )
        for index in range(0, len(path), 2):
            left, right = path[index], path[index + 1]
            override[left] = right
            override[right] = left
        free_even.remove(start)
        free_odd.remove(endpoint)
        augmentations.append(
            {
                "length": len(path) - 1,
                "visited_vertex_count": len(parent),
                "vertex_masks": path,
                "same_even_projection": even_projection(path[0])
                == even_projection(path[-1]),
                "endpoint_projection_masks": [
                    even_projection(path[0]),
                    even_projection(path[-1]),
                ],
            }
        )

    assert not free_even and not free_odd
    assert all(
        partner(left) == right
        and partner(right) == left
        and (left ^ right).bit_count() == 1
        for left, right in override.items()
    )
    initial_pair_count = sum(stage["pair_count"] for stage in stages)
    assert initial_pair_count == (complement_count - len(critical)) // 2
    assert initial_pair_count + len(augmentations) == complement_count // 2

    return {
        "r": r,
        "vertex_count": vertex_count,
        "terrain_count": terrain_count,
        "canonical_count": len(canonical_masks),
        "complement_count": complement_count,
        "coordinate_order": "odd one-based left endpoints first, then even; lexicographic within each block",
        "global_matching": {
            "critical_count": len(global_critical),
            "critical_even_count": sum(
                mask.bit_count() % 2 == 0 for mask in global_critical
            ),
            "critical_odd_count": sum(
                mask.bit_count() % 2 == 1 for mask in global_critical
            ),
            "critical_masks": sorted(global_critical),
            "projection_group_count": len(global_projection_groups),
            "projection_group_size_distribution": dict(
                sorted(
                    Counter(
                        len(group)
                        for group in global_projection_groups.values()
                    ).items()
                )
            ),
            "all_right_covered_projections_present": True,
            "right_covered_projection_count": len(canonical_by_projection),
            "non_right_covered_projection_count": len(
                set(global_projection_groups) - set(canonical_by_projection)
            ),
            "canonical_critical_count": len(
                global_critical & canonical_masks
            ),
            "singleton_replacement_distance_distribution": dict(
                sorted(singleton_replacement_distances.items())
            ),
            "singleton_replacement_rank_shift_distribution": dict(
                sorted(singleton_rank_shifts.items())
            ),
            "exceptional_projection_groups": exceptional_global_groups,
            "canonical_transport_count": len(canonical_transports),
            "canonical_transport_length_distribution": dict(
                sorted(
                    Counter(
                        row["length"] for row in canonical_transports
                    ).items()
                )
            ),
            "canonical_transports": canonical_transports,
            "defect_cancellation_count": len(defect_cancellations),
            "defect_cancellations": defect_cancellations,
            "final_critical_set_is_canonical_core": True,
        },
        "coordinate_stages": stages,
        "greedy_pair_count": initial_pair_count,
        "critical_count": len(critical),
        "critical_even_count": len(
            [mask for mask in critical if mask.bit_count() % 2 == 0]
        ),
        "critical_odd_count": len(
            [mask for mask in critical if mask.bit_count() % 2 == 1]
        ),
        "critical_masks": sorted(critical),
        "augmentation_count": len(augmentations),
        "augmentation_length_distribution": dict(
            sorted(Counter(row["length"] for row in augmentations).items())
        ),
        "augmentation_projection_profile": {
            "same_projection": sum(
                row["same_even_projection"] for row in augmentations
            ),
            "cross_projection": sum(
                not row["same_even_projection"] for row in augmentations
            ),
        },
        "augmentations": augmentations,
        "perfect": True,
        "bdd_node_count": len(bdd.nodes),
        "elapsed_seconds": time.perf_counter() - started,
    }


def compute(max_r: int) -> dict:
    started = time.perf_counter()
    assert 1 <= max_r <= 5
    ranks = [certify_rank(r) for r in range(1, max_r + 1)]
    expected = {
        1: (1, 1),
        2: (7, 1),
        3: (295, 3),
        4: (42271, 17),
        5: (15366679, 155),
    }
    assert all(
        (row["terrain_count"], row["canonical_count"])
        == expected[row["r"]]
        for row in ranks
    )
    return {
        "schema": "terrain-hierarchical-half-cancellation-v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "backend": "exact reduced ordered BDD, coordinate matching, and alternating-path augmentation",
        "python": platform.python_version(),
        "platform": platform.platform(),
        "deterministic": True,
        "scope": {"perfect_canonical_complement_matching_r": [1, max_r]},
        "conventions": {
            "terrain": "path-edge-free terrain graphs on [2r]",
            "canonical_core": "canonical sparse lifts L(H) for right-covered terrain graphs H on [r]",
            "rank": "number of edges",
            "matching_edges": "toggle one nonpath edge",
        },
        "ranks": ranks,
        "elapsed_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-r", type=int, default=5)
    parser.add_argument("--compact", action="store_true")
    args = parser.parse_args()
    print(
        json.dumps(
            compute(args.max_r),
            indent=None if args.compact else 2,
        )
    )


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
