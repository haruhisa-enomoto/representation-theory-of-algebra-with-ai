#!/usr/bin/env python3
"""Find exact point/edge/square partitions of small terrain classes."""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime
from itertools import combinations
import json
from pathlib import Path
import platform
import time

import numpy as np
import scipy
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_array


def nonpath_edges(n: int) -> list[tuple[int, int]]:
    return [(a, b) for a, b in combinations(range(n), 2) if b - a >= 2]


def terrain_masks(n: int, edges: list[tuple[int, int]]) -> set[int]:
    index = {e: i for i, e in enumerate(edges)}
    rules = [
        ((1 << index[a, c]) | (1 << index[b, d]), 1 << index[a, d])
        for a, b, c, d in combinations(range(n), 4)
    ]
    return {
        mask
        for mask in range(1 << len(edges))
        if all(
            mask & premise != premise or mask & conclusion
            for premise, conclusion in rules
        )
    }


def selected(mask: int, edges: list[tuple[int, int]]) -> set[tuple[int, int]]:
    return {edge for i, edge in enumerate(edges) if mask & (1 << i)}


def right_covered(mask: int, edges: list[tuple[int, int]], n: int) -> bool:
    chosen = selected(mask, edges)
    return all(any(a == i for a, _ in chosen) for i in range(n - 1))


def canonical_lifts(r: int, full_edges: list[tuple[int, int]]) -> set[int]:
    small_edges = list(combinations(range(r), 2))
    full_index = {edge: i for i, edge in enumerate(full_edges)}
    result = set()
    for mask in terrain_masks(r, small_edges):
        if not right_covered(mask, small_edges, r):
            continue
        chosen = selected(mask, small_edges)
        lifted = {(2 * a + 1, 2 * b + 1) for a, b in chosen}
        for a in range(r - 1):
            neighbors = sorted(b for source, b in chosen if source == a)
            lifted.update((2 * a + 1, 2 * b) for b in neighbors[1:])
        result.add(sum(1 << full_index[e] for e in lifted))
    return result


def divide_one_plus(row: list[int]) -> list[int]:
    result = []
    previous = 0
    for value in row[:-1]:
        current = value - previous
        result.append(current)
        previous = current
    assert row[-1] == previous
    return result


def certify_rank(r: int) -> dict:
    started = time.perf_counter()
    n = 2 * r
    edges = nonpath_edges(n)
    terrain = terrain_masks(n, edges)
    core = canonical_lifts(r, edges)
    complement = terrain - core
    vertices = sorted(complement)
    vertex_index = {mask: i for i, mask in enumerate(vertices)}

    terrain_rank = Counter(mask.bit_count() for mask in terrain)
    core_rank = Counter(mask.bit_count() for mask in core)
    maximum = max(terrain_rank)
    first_remainder = [
        terrain_rank[d] - core_rank[d] for d in range(maximum + 1)
    ]
    first_quotient = divide_one_plus(first_remainder)
    marked = [0] * (maximum + 1)
    for degree, count in core_rank.items():
        if degree:
            marked[degree - 1] += degree * count
    second_remainder = [
        (first_quotient[d] if d < len(first_quotient) else 0) - marked[d]
        for d in range(max(len(first_quotient), len(marked)))
    ]
    while second_remainder and second_remainder[-1] == 0:
        second_remainder.pop()
    square_counts = divide_one_plus(second_remainder)

    cells: list[tuple[str, int, tuple[int, ...], tuple[int, ...]]] = []
    for base in vertices:
        absent = [i for i in range(len(edges)) if not base & (1 << i)]
        for coordinate in absent:
            other = base | (1 << coordinate)
            if other in complement:
                cells.append(
                    ("edge", base.bit_count(), (base, other), (coordinate,))
                )
        for first, second in combinations(absent, 2):
            masks = (
                base,
                base | (1 << first),
                base | (1 << second),
                base | (1 << first) | (1 << second),
            )
            if all(mask in complement for mask in masks):
                cells.append(("square", base.bit_count(), masks, (first, second)))

    count_rows: dict[tuple[str, int], int] = {
        (kind, rank): 0 for kind, rank, _, _ in cells
    }
    for rank, count in enumerate(marked):
        count_rows["edge", rank] = count
    for rank, count in enumerate(square_counts):
        count_rows["square", rank] = count

    row_count = len(vertices) + len(count_rows)
    row_indices: list[int] = []
    column_indices: list[int] = []
    values: list[float] = []
    count_row_index = {
        key: len(vertices) + offset for offset, key in enumerate(count_rows)
    }
    for column, (kind, rank, masks, _) in enumerate(cells):
        for mask in masks:
            row_indices.append(vertex_index[mask])
            column_indices.append(column)
            values.append(1.0)
        key = kind, rank
        if key in count_row_index:
            row_indices.append(count_row_index[key])
            column_indices.append(column)
            values.append(1.0)

    matrix = coo_array(
        (np.array(values), (np.array(row_indices), np.array(column_indices))),
        shape=(row_count, len(cells)),
    ).tocsc()
    target = np.ones(row_count)
    for key, row in count_row_index.items():
        target[row] = count_rows[key]

    result = milp(
        c=np.zeros(len(cells)),
        integrality=np.ones(len(cells)),
        bounds=Bounds(np.zeros(len(cells)), np.ones(len(cells))),
        constraints=LinearConstraint(matrix, target, target),
        options={"time_limit": 300},
    )
    assert result.success and result.x is not None
    chosen = [
        cell for cell, value in zip(cells, result.x) if value > 0.5
    ]
    covered = Counter(
        mask for cell in chosen for mask in cell[2]
    )
    assert set(covered) == complement
    assert set(covered.values()) == {1}
    assert Counter(
        cell[1] for cell in chosen if cell[0] == "edge"
    ) == Counter({rank: count for rank, count in enumerate(marked) if count})
    assert Counter(
        cell[1] for cell in chosen if cell[0] == "square"
    ) == Counter(
        {rank: count for rank, count in enumerate(square_counts) if count}
    )
    return {
        "r": r,
        "terrain": len(terrain),
        "core": len(core),
        "complement": len(complement),
        "candidate_edges": sum(cell[0] == "edge" for cell in cells),
        "candidate_squares": sum(cell[0] == "square" for cell in cells),
        "solver_status": result.message,
        "chosen_edges_by_rank": dict(
            sorted(
                Counter(
                    cell[1] for cell in chosen if cell[0] == "edge"
                ).items()
            )
        ),
        "chosen_squares_by_rank": dict(
            sorted(
                Counter(
                    cell[1] for cell in chosen if cell[0] == "square"
                ).items()
            )
        ),
        "edge_coordinates": {
            str(key): value
            for key, value in sorted(
                Counter(
                    cell[3] for cell in chosen if cell[0] == "edge"
                ).items()
            )
        },
        "chosen_edge_cells": [
            {
                "rank": cell[1],
                "masks": cell[2],
                "coordinate": cell[3][0],
                "coordinate_edge": edges[cell[3][0]],
            }
            for cell in chosen
            if cell[0] == "edge"
        ],
        "chosen_square_cells": [
            {
                "rank": cell[1],
                "masks": cell[2],
                "coordinates": cell[3],
                "coordinate_edges": [edges[index] for index in cell[3]],
            }
            for cell in chosen
            if cell[0] == "square"
        ],
        "elapsed_seconds": time.perf_counter() - started,
    }


def compute(max_r: int) -> dict:
    assert 2 <= max_r <= 3
    started = time.perf_counter()
    return {
        "schema": "terrain-second-order-cube-tiling-v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "backend": "exact terrain enumeration and scipy.optimize.milp (HiGHS)",
        "python": platform.python_version(),
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "platform": platform.platform(),
        "deterministic": True,
        "scope": {"embedded_point_edge_square_partition_r": [2, max_r]},
        "conventions": {
            "points": "canonical sparse lifts of right-covered terrain graphs",
            "edges": "Boolean one-cubes indexed in rank distribution by the formal derivative of the canonical-core polynomial",
            "squares": "embedded Boolean two-cubes in the nonpath-edge flip graph",
            "rank": "minimum edge count in a Boolean cell",
        },
        "ranks": [certify_rank(r) for r in range(2, max_r + 1)],
        "elapsed_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-r", type=int, default=3)
    parser.add_argument("--compact", action="store_true")
    parser.add_argument("--output-json", type=Path)
    args = parser.parse_args()
    serialized = json.dumps(
        compute(args.max_r),
        indent=None if args.compact else 2,
    )
    if args.output_json is not None:
        args.output_json.write_text(serialized + "\n")
    else:
        print(serialized)


if __name__ == "__main__":
    main()
