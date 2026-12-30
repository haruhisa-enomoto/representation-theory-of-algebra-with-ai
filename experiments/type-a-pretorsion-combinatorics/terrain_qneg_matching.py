#!/usr/bin/env python3
"""Verify terrain-core rank rows and the lexicographic q=-1 matching.

An edge set on [m] is terrain-like when

    {a,c}, {b,d} in E and a<b<c<d  =>  {a,d} in E.

Path edges {i,i+1} are free, so this program enumerates only path-edge-free
cores.  It then applies the deterministic coordinate matching which scans the
remaining edges (a,b) lexicographically and pairs two still-unmatched cores
when they differ only at that edge.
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


ROOT = Path(__file__).resolve().parents[2]
Q_GANDHI_DATA = ROOT / "data/type-a-pretorsion-combinatorics/image_closed_q_gandhi_v1.json"


def non_path_edges(m: int) -> list[tuple[int, int]]:
    return [(a, b) for a in range(m) for b in range(a + 2, m)]


def terrain_rules(
    m: int, edge_index: dict[tuple[int, int], int]
) -> list[tuple[int, int]]:
    rules = []
    for a, b, c, d in combinations(range(m), 4):
        premises = (1 << edge_index[a, c]) | (1 << edge_index[b, d])
        conclusion = 1 << edge_index[a, d]
        rules.append((premises, conclusion))
    return rules


def terrain_cores(m: int) -> tuple[list[tuple[int, int]], list[int]]:
    edges = non_path_edges(m)
    edge_index = {edge: index for index, edge in enumerate(edges)}
    rules = terrain_rules(m, edge_index)
    valid = [
        mask
        for mask in range(1 << len(edges))
        if all((mask & premises) != premises or mask & conclusion for premises, conclusion in rules)
    ]
    return edges, valid


def rank_row(masks: list[int], degree: int) -> list[int]:
    counts = Counter(mask.bit_count() for mask in masks)
    return [counts[index] for index in range(degree + 1)]


def restore_free_path_edges(core_row: list[int], m: int) -> list[int]:
    result = [0] * (len(core_row) + m - 1)
    for core_degree, coefficient in enumerate(core_row):
        for path_degree in range(m):
            result[core_degree + path_degree] += coefficient * comb(m - 1, path_degree)
    return result


def coordinate_matching(valid: list[int], coordinates: range):
    valid_set = set(valid)
    unmatched = set(valid)
    stage_pair_counts = []
    matched_pairs = 0
    for edge_index in coordinates:
        bit = 1 << edge_index
        pairs = [
            (lower, lower | bit)
            for lower in sorted(unmatched)
            if not lower & bit and (lower | bit) in unmatched
        ]
        for lower, upper in pairs:
            assert lower in valid_set and upper in valid_set
            assert lower.bit_count() + 1 == upper.bit_count()
            unmatched.remove(lower)
            unmatched.remove(upper)
        stage_pair_counts.append(len(pairs))
        matched_pairs += len(pairs)
    assert 2 * matched_pairs + len(unmatched) == len(valid)
    return sorted(unmatched), stage_pair_counts, matched_pairs


def lexicographic_matching(valid: list[int], edge_count: int):
    return coordinate_matching(valid, range(edge_count))


def first_row_survivor_bit(mask: int, edges: list[tuple[int, int]], m: int) -> int:
    """Compute epsilon_m for a core with vertex 1 isolated (zero-based vertex 0)."""
    assert all(not (mask & (1 << i)) for i, (a, _) in enumerate(edges) if a == 0)
    downset_left: dict[int, int] = {}
    epsilon = {1: 1}  # Empty threshold poset on original vertices through 2.
    for d in range(2, m):
        left_neighbors = [
            a
            for index, (a, b) in enumerate(edges)
            if b == d and a >= 1 and mask & (1 << index)
        ]
        threshold = max(2, min(left_neighbors) + 1) if left_neighbors else d
        downset_left[d] = (
            d
            if threshold == d
            else min(downset_left[j] for j in range(threshold, d))
        )
        epsilon[d] = epsilon[downset_left[d] - 1] - epsilon[d - 1]
        assert epsilon[d] in (0, 1)
    return epsilon[m - 1]


def load_q_gandhi_rows() -> dict[int, list[int]]:
    payload = json.loads(Q_GANDHI_DATA.read_text(encoding="utf-8"))
    return {
        row["n"]: row["q_coefficients_at_x_1_low_to_high"]
        for row in payload["rows"]
    }


def encoded_edges(mask: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    return [
        [a + 1, b + 1]
        for index, (a, b) in enumerate(edges)
        if mask & (1 << index)
    ]


def compute(max_m: int) -> dict:
    q_gandhi_rows = load_q_gandhi_rows()
    rows = []
    start = time.perf_counter()
    for m in range(2, max_m + 1):
        edges, valid = terrain_cores(m)
        core_row = rank_row(valid, len(edges))
        full_row = restore_free_path_edges(core_row, m)
        assert full_row == q_gandhi_rows[m - 1]

        critical, stage_pair_counts, pair_count = lexicographic_matching(valid, len(edges))
        first_row_edge_count = m - 2
        first_row_survivors, _, first_row_pair_count = coordinate_matching(
            valid, range(first_row_edge_count)
        )
        first_row_mask = (1 << first_row_edge_count) - 1
        assert all(not mask & first_row_mask for mask in first_row_survivors)
        predicted_first_row_survivors = {
            mask
            for mask in valid
            if not mask & first_row_mask and first_row_survivor_bit(mask, edges, m) == 1
        }
        assert set(first_row_survivors) == predicted_first_row_survivors
        signed_core_sum = sum((-1) ** mask.bit_count() for mask in valid)
        signed_critical_sum = sum((-1) ** mask.bit_count() for mask in critical)
        assert signed_core_sum == signed_critical_sum
        critical_parities = sorted({mask.bit_count() % 2 for mask in critical})

        rows.append(
            {
                "m": m,
                "quiver_rank_n": m - 1,
                "non_path_edge_count": len(edges),
                "terrain_core_count": len(valid),
                "terrain_core_rank_coefficients_low_to_high": core_row,
                "full_terrain_rank_coefficients_low_to_high": full_row,
                "matches_q_gandhi_image_closed_row": True,
                "lexicographic_stage_pair_counts": stage_pair_counts,
                "matched_pair_count": pair_count,
                "first_row_matched_pair_count": first_row_pair_count,
                "first_row_survivor_count": len(first_row_survivors),
                "first_row_survivors_all_isolate_vertex_1": True,
                "survivor_bit_recurrence_matches_first_row": True,
                "critical_count": len(critical),
                "critical_rank_parities": critical_parities,
                "critical_rank_counts": {
                    str(rank): count
                    for rank, count in sorted(Counter(mask.bit_count() for mask in critical).items())
                },
                "signed_core_sum": signed_core_sum,
                "signed_critical_sum": signed_critical_sum,
                "critical_graphs_one_based": [encoded_edges(mask, edges) for mask in critical],
            }
        )

    return {
        "schema": "terrain-qneg-lex-matching-v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "backend": "Python exhaustive bit-mask enumeration",
        "python": platform.python_version(),
        "deterministic": True,
        "scope": {"min_m": 2, "max_m": max_m},
        "conventions": {
            "vertices": "1,...,m",
            "core": "terrain-like graph with every path edge {i,i+1} absent",
            "edge_order": "lexicographic in (a,b), with 1<=a<b<=m and b-a>=2",
            "matching": "at edge e, pair all still-unmatched valid cores differing exactly at e",
        },
        "elapsed_seconds": round(time.perf_counter() - start, 6),
        "rows": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-m", type=int, default=8)
    args = parser.parse_args()
    if not 2 <= args.max_m <= 8:
        raise SystemExit("this closed verifier supports 2 <= max_m <= 8")
    print(json.dumps(compute(args.max_m), indent=2))


if __name__ == "__main__":
    main()
