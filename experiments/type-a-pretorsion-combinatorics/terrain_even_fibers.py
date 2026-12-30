#!/usr/bin/env python3
"""Verify even-vertex terrain fibers and their Genocchi survivor model.

For a path-edge-free terrain graph G on [m], retain only the even-numbered
vertices and compress 2i to i.  The resulting graph H is an arbitrary
terrain-like graph.  This program verifies the signed fiber identity

    sum_{G|even = H} (-1)^|E(G)|

through m <= 8, together with a coordinate matching inside every fiber.  It
also verifies, independently through r <= 5, that right-covered terrain
graphs on [r] are carried by the Froese--Renken bijection to a row-permuted
Han--Zeng Genocchi board.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import datetime
from itertools import combinations, permutations
import json
from pathlib import Path
import platform
import time


def all_edges(m: int) -> list[tuple[int, int]]:
    return list(combinations(range(m), 2))


def non_path_edges(m: int) -> list[tuple[int, int]]:
    return [(a, b) for a, b in all_edges(m) if b - a >= 2]


def terrain_rules(
    m: int, edge_index: dict[tuple[int, int], int]
) -> list[tuple[int, int]]:
    rules = []
    for a, b, c, d in combinations(range(m), 4):
        premises = (1 << edge_index[a, c]) | (1 << edge_index[b, d])
        conclusion = 1 << edge_index[a, d]
        rules.append((premises, conclusion))
    return rules


def terrain_masks(m: int, edges: list[tuple[int, int]]) -> list[int]:
    edge_index = {edge: index for index, edge in enumerate(edges)}
    rules = terrain_rules(m, edge_index)
    return [
        mask
        for mask in range(1 << len(edges))
        if all((mask & premises) != premises or mask & conclusion for premises, conclusion in rules)
    ]


def coordinate_matching(valid: list[int], coordinates: list[int]) -> list[int]:
    unmatched = set(valid)
    for edge_index in coordinates:
        bit = 1 << edge_index
        pairs = [
            (lower, lower | bit)
            for lower in sorted(unmatched)
            if not lower & bit and (lower | bit) in unmatched
        ]
        for lower, upper in pairs:
            unmatched.remove(lower)
            unmatched.remove(upper)
    return sorted(unmatched)


def even_projection(
    mask: int,
    edges: list[tuple[int, int]],
    even_edge_index: dict[tuple[int, int], int],
) -> int:
    projected = 0
    for index, (a, b) in enumerate(edges):
        # Zero-based odd vertices are one-based even vertices.
        if mask & (1 << index) and a % 2 == 1 and b % 2 == 1:
            projected |= 1 << even_edge_index[(a // 2, b // 2)]
    return projected


def is_right_covered(mask: int, edges: list[tuple[int, int]], r: int) -> bool:
    return all(
        any(a == left and mask & (1 << index) for index, (a, _) in enumerate(edges))
        for left in range(r - 1)
    )


def froese_renken_permutation(mask: int, edges: list[tuple[int, int]], r: int) -> tuple[int, ...]:
    """Return Pi(G), using an outer-to-inner valid edge order.

    Froese--Renken left-multiply the base permutation by the value
    transposition (2a,2b-1) for every one-based edge {a,b}.  In zero-based
    graph coordinates those values are 2a+2 and 2b+1.
    """

    values = [value for pair in range(r) for value in (2 * pair + 2, 2 * pair + 1)]
    present = [edge for index, edge in enumerate(edges) if mask & (1 << index)]
    # If one interval contains another then its span is strictly larger, so
    # decreasing span is a valid outer-to-inner execution order.
    present.sort(key=lambda edge: (-(edge[1] - edge[0]), edge[0], edge[1]))
    for a, b in present:
        even_value = 2 * a + 2
        odd_value = 2 * b + 1
        values = [
            odd_value if value == even_value else even_value if value == odd_value else value
            for value in values
        ]
    return tuple(values)


def is_dumont_derangement(permutation: tuple[int, ...]) -> bool:
    return all(
        (value > position if position % 2 == 1 else value < position)
        for position, value in enumerate(permutation, start=1)
    )


def delete_forced_entries(permutation: tuple[int, ...]) -> tuple[int, ...]:
    r = len(permutation) // 2
    assert permutation[1] == 1
    assert permutation[2 * r - 2] == 2 * r
    return tuple(
        value - 1
        for position, value in enumerate(permutation, start=1)
        if position not in (2, 2 * r - 1)
    )


def row_shuffle_to_genocchi(rho: tuple[int, ...]) -> tuple[int, ...]:
    """Shuffle rho rows to the standard Han--Zeng Genocchi board."""

    n = len(rho) // 2
    if n == 0:
        return ()
    result = [0] * (2 * n)
    result[0] = rho[0]
    for j in range(2, n + 1):
        result[2 * j - 2] = rho[2 * j - 3]
    for j in range(1, n):
        result[2 * j - 1] = rho[2 * j]
    result[2 * n - 1] = rho[2 * n - 1]
    return tuple(result)


def is_han_zeng_genocchi(permutation: tuple[int, ...]) -> bool:
    return all(
        (value > position if position % 2 == 1 else value <= position)
        for position, value in enumerate(permutation, start=1)
    )


def all_han_zeng_genocchi(n: int) -> set[tuple[int, ...]]:
    return {
        permutation
        for permutation in permutations(range(1, 2 * n + 1))
        if is_han_zeng_genocchi(permutation)
    }


def verify_right_covered_bijection(max_r: int) -> list[dict]:
    rows = []
    for r in range(1, max_r + 1):
        edges = all_edges(r)
        terrain = terrain_masks(r, edges)

        # The one-sided neighbor criterion is tested on every graph, not only
        # on terrain-like ones.
        graph_count = 1 << len(edges)
        for mask in range(graph_count):
            image = froese_renken_permutation(mask, edges, r)
            for left in range(r):
                has_right_neighbor = any(
                    a == left and mask & (1 << index)
                    for index, (a, _) in enumerate(edges)
                )
                assert (image[2 * left] == 2 * left + 2) == (not has_right_neighbor)

        right_covered = [mask for mask in terrain if is_right_covered(mask, edges, r)]
        images = []
        for mask in right_covered:
            image = froese_renken_permutation(mask, edges, r)
            assert is_dumont_derangement(image)
            rho = delete_forced_entries(image)
            shuffled = row_shuffle_to_genocchi(rho)
            assert is_han_zeng_genocchi(shuffled)
            images.append(shuffled)
        assert len(images) == len(set(images))

        n = r - 1
        expected = all_han_zeng_genocchi(n)
        assert set(images) == expected
        rows.append(
            {
                "r": r,
                "all_graph_count": graph_count,
                "terrain_graph_count": len(terrain),
                "right_covered_terrain_count": len(right_covered),
                "han_zeng_order": 2 * n,
                "han_zeng_genocchi_count": len(expected),
                "neighbor_criterion_holds_for_every_graph": True,
                "right_covered_images_equal_full_han_zeng_class": True,
            }
        )
    return rows


def verify_even_fibers(max_m: int) -> list[dict]:
    rows = []
    for m in range(2, max_m + 1):
        edges = non_path_edges(m)
        valid = terrain_masks(m, edges)
        r = m // 2
        compressed_edges = all_edges(r)
        compressed_edge_index = {edge: index for index, edge in enumerate(compressed_edges)}
        compressed_terrain = set(terrain_masks(r, compressed_edges))

        fibers: dict[int, list[int]] = defaultdict(list)
        for mask in valid:
            fibers[even_projection(mask, edges, compressed_edge_index)].append(mask)
        assert set(fibers) == compressed_terrain

        even_even_coordinates = {
            index for index, (a, b) in enumerate(edges) if a % 2 == 1 and b % 2 == 1
        }
        movable_coordinates = [
            index for index in range(len(edges)) if index not in even_even_coordinates
        ]
        signed_sums = {
            projection: sum((-1) ** mask.bit_count() for mask in fiber)
            for projection, fiber in fibers.items()
        }
        critical = {
            projection: coordinate_matching(fiber, movable_coordinates)
            for projection, fiber in fibers.items()
        }
        global_critical = coordinate_matching(valid, list(range(len(edges))))
        assert all(signed_sums[p] == sum((-1) ** mask.bit_count() for mask in c) for p, c in critical.items())
        assert all(len(c) <= 1 for c in critical.values())

        right_covered = {
            projection
            for projection in compressed_terrain
            if is_right_covered(projection, compressed_edges, r)
        }
        nonzero = {projection for projection, value in signed_sums.items() if value}
        critical_support = {projection for projection, value in critical.items() if value}
        if m % 2:
            assert not nonzero
            assert not critical_support
            assert not global_critical
            expected_support: set[int] = set()
            expected_sign = 0
            shared_critical_lift_count = 0
        else:
            assert nonzero == right_covered
            assert critical_support == right_covered
            expected_support = right_covered
            expected_sign = (-1) ** (r - 1)
            assert set(signed_sums.values()) <= {0, expected_sign}
            assert all(
                (-1) ** critical[projection][0].bit_count() == expected_sign
                for projection in critical_support
            )
            global_by_projection = {
                even_projection(mask, edges, compressed_edge_index): mask
                for mask in global_critical
            }
            assert len(global_by_projection) == len(global_critical)
            assert set(global_by_projection) == right_covered
            shared_critical_lift_count = sum(
                global_by_projection[projection] == critical[projection][0]
                for projection in right_covered
            )

        rows.append(
            {
                "m": m,
                "retained_even_vertex_count": r,
                "terrain_core_count": len(valid),
                "even_projection_fiber_count": len(fibers),
                "right_covered_projection_count": len(right_covered),
                "nonzero_signed_fiber_count": len(nonzero),
                "restricted_matching_critical_count": sum(len(value) for value in critical.values()),
                "restricted_matching_max_criticals_per_fiber": max(map(len, critical.values())),
                "global_lex_matching_critical_count": len(global_critical),
                "global_criticals_project_bijectively_to_expected_support": True,
                "shared_global_and_fiberwise_critical_lift_count": shared_critical_lift_count,
                "signed_support_is_expected": nonzero == expected_support,
                "nonzero_signed_fiber_value": expected_sign,
                "signed_fiber_value_counts": {
                    str(value): count for value, count in sorted(Counter(signed_sums.values()).items())
                },
            }
        )
    return rows


def compute(max_m: int, max_r: int) -> dict:
    start = time.perf_counter()
    fixture_edges = all_edges(6)
    fixture_index = {edge: index for index, edge in enumerate(fixture_edges)}
    fixture_mask = sum(
        1 << fixture_index[edge]
        for edge in ((0, 2), (0, 4), (0, 5), (1, 5), (2, 4))
    )
    fixture_image = froese_renken_permutation(fixture_mask, fixture_edges, 6)
    assert fixture_image == (4, 1, 11, 3, 9, 2, 8, 7, 10, 5, 12, 6)
    return {
        "schema": "terrain-even-fibers-v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "backend": "Python exhaustive bit-mask and permutation enumeration",
        "python": platform.python_version(),
        "deterministic": True,
        "scope": {"fiber_min_m": 2, "fiber_max_m": max_m, "bijection_min_r": 1, "bijection_max_r": max_r},
        "conventions": {
            "terrain_condition": "{a,c},{b,d} imply {a,d} for a<b<c<d",
            "terrain_core": "no path edge {i,i+1}",
            "even_projection": "retain one-based even vertices and compress 2i to i",
            "right_covered": "every vertex i<r has a neighbor j>i",
            "fiber_matching": "scan all non-even-even nonpath edges lexicographically",
            "froese_renken_action": "outer-to-inner value transpositions (2a,2b-1)",
        },
        "froese_renken_published_figure_fixture_matches": True,
        "fiber_rows": verify_even_fibers(max_m),
        "bijection_rows": verify_right_covered_bijection(max_r),
        "elapsed_seconds": round(time.perf_counter() - start, 6),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-m", type=int, default=8)
    parser.add_argument("--max-r", type=int, default=5)
    args = parser.parse_args()
    if not 2 <= args.max_m <= 8:
        raise SystemExit("this closed fiber verifier supports 2 <= max_m <= 8")
    if not 1 <= args.max_r <= 5:
        raise SystemExit("this closed bijection verifier supports 1 <= max_r <= 5")
    print(json.dumps(compute(args.max_m, args.max_r), indent=2))


if __name__ == "__main__":
    main()
