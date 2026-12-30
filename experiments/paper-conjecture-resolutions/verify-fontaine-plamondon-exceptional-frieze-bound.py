#!/usr/bin/env python3
"""Verify the Fontaine--Plamondon unitary bound in exceptional Dynkin type.

Seeds are identified by their d-vectors.  Reversing a shortest mutation path
from the all-one specialization computes the fixed initial-cluster values of
the corresponding unitary point.  The non-unitary points are generated from
the Gunawan--Muller elementary-core classification, using the all-spoke
punctured-polygon seed for the D4 and D6 cores and the four E8 interior points
listed by Zhang.  All arithmetic is exact.
"""

from __future__ import annotations

import argparse
import json
import platform
from collections import deque
from dataclasses import dataclass
from datetime import datetime, timezone
from fractions import Fraction
from itertools import combinations, permutations
from pathlib import Path
from typing import Iterable


Matrix = tuple[tuple[int, ...], ...]
Vector = tuple[int, ...]
DCluster = tuple[Vector, ...]


def mutate_matrix(matrix: Matrix, k: int) -> Matrix:
    n = len(matrix)
    out = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == k or j == k:
                out[i][j] = -matrix[i][j]
            else:
                out[i][j] = (
                    matrix[i][j]
                    + max(matrix[i][k], 0) * max(matrix[k][j], 0)
                    - max(-matrix[i][k], 0) * max(-matrix[k][j], 0)
                )
    return tuple(tuple(row) for row in out)


def mutate_dcluster(ds: DCluster, matrix: Matrix, k: int) -> DCluster:
    n = len(ds)
    positive = [0] * n
    negative = [0] * n
    for i in range(n):
        for j in range(n):
            positive[j] += max(matrix[i][k], 0) * ds[i][j]
            negative[j] += max(-matrix[i][k], 0) * ds[i][j]
    replacement = tuple(
        -ds[k][j] + max(positive[j], negative[j]) for j in range(n)
    )
    return ds[:k] + (replacement,) + ds[k + 1 :]


def initial_dcluster(n: int) -> DCluster:
    return tuple(tuple(-int(i == j) for j in range(n)) for i in range(n))


@dataclass(frozen=True)
class Seed:
    matrix: Matrix
    ds: DCluster
    parent: int | None
    mutation: int | None


def enumerate_seeds(initial: Matrix) -> list[Seed]:
    first = Seed(initial, initial_dcluster(len(initial)), None, None)
    seeds = [first]
    seen = {tuple(sorted(first.ds)): 0}
    queue = deque([0])
    while queue:
        index = queue.popleft()
        seed = seeds[index]
        for k in range(len(initial)):
            next_ds = mutate_dcluster(seed.ds, seed.matrix, k)
            key = tuple(sorted(next_ds))
            if key in seen:
                continue
            next_seed = Seed(
                mutate_matrix(seed.matrix, k), next_ds, index, k
            )
            seen[key] = len(seeds)
            seeds.append(next_seed)
            queue.append(len(seeds) - 1)
    return seeds


def mutate_values(values: tuple[Fraction, ...], matrix: Matrix, k: int):
    plus = Fraction(1)
    minus = Fraction(1)
    for i, value in enumerate(values):
        plus *= value ** max(matrix[i][k], 0)
        minus *= value ** max(-matrix[i][k], 0)
    out = list(values)
    out[k] = (plus + minus) / values[k]
    return tuple(out)


def reverse_path_values(seeds: list[Seed], index: int, terminal: Iterable[int]):
    path: list[int] = []
    while seeds[index].parent is not None:
        assert seeds[index].mutation is not None
        path.append(seeds[index].mutation)
        index = seeds[index].parent
    values = tuple(Fraction(x) for x in terminal)
    matrix = seeds[index].matrix
    # Reconstruct forward matrices, then reverse both matrix and values.
    matrices = [matrix]
    for k in reversed(path):
        matrix = mutate_matrix(matrix, k)
        matrices.append(matrix)
    assert len(values) == len(matrices[-1])
    matrix = matrices[-1]
    for k in path:
        values = mutate_values(values, matrix, k)
        matrix = mutate_matrix(matrix, k)
    assert matrix == seeds[index].matrix
    return values


def forward_path_values(seeds: list[Seed], index: int, initial: Iterable[int]):
    path: list[int] = []
    while seeds[index].parent is not None:
        assert seeds[index].mutation is not None
        path.append(seeds[index].mutation)
        index = seeds[index].parent
    values = tuple(Fraction(x) for x in initial)
    matrix = seeds[index].matrix
    for k in reversed(path):
        values = mutate_values(values, matrix, k)
        matrix = mutate_matrix(matrix, k)
    return values


def tree_matrix(edges: Iterable[tuple[int, int]], n: int) -> Matrix:
    matrix = [[0] * n for _ in range(n)]
    for i, j in edges:
        matrix[i][j] = 1
        matrix[j][i] = -1
    return tuple(tuple(row) for row in matrix)


def alternating_tree(edges: list[tuple[int, int]], n: int) -> Matrix:
    adjacency = [[] for _ in range(n)]
    for i, j in edges:
        adjacency[i].append(j)
        adjacency[j].append(i)
    colors = [-1] * n
    colors[0] = 0
    queue = deque([0])
    while queue:
        i = queue.popleft()
        for j in adjacency[i]:
            if colors[j] < 0:
                colors[j] = 1 - colors[i]
                queue.append(j)
    oriented = [(i, j) if colors[i] == 0 else (j, i) for i, j in edges]
    return tree_matrix(oriented, n)


def dynkin(kind: str, n: int) -> Matrix:
    if kind == "A":
        edges = [(i, i + 1) for i in range(n - 1)]
    elif kind == "D":
        # Fork 0--2--3--... and 1--2.
        edges = [(0, 2), (1, 2)] + [(i, i + 1) for i in range(2, n - 1)]
    elif kind == "E":
        # Fontaine--Plamondon/Zhang numbering and the acyclic orientation
        # encoded by x_4 y_4 = x_1 x_3 + x_5.
        edges = [(0, 3), (1, 2), (2, 3)] + [
            (i, i + 1) for i in range(3, n - 1)
        ]
        return tree_matrix(edges, n)
    elif kind in {"B", "C"}:
        matrix = [list(row) for row in alternating_tree(
            [(i, i + 1) for i in range(n - 1)], n
        )]
        if kind == "B":
            # Cartan entries a_01=-1, a_10=-2.
            if matrix[0][1] > 0:
                matrix[1][0] = -2
            else:
                matrix[1][0] = 2
        else:
            # Cartan entries a_01=-2, a_10=-1.
            if matrix[0][1] > 0:
                matrix[0][1] = 2
            else:
                matrix[0][1] = -2
        return tuple(tuple(row) for row in matrix)
    elif kind == "F" and n == 4:
        # Orientation encoded by x_3 y_3 = x_2^2 + x_4.
        return ((0, 1, 0, 0), (-1, 0, 2, 0), (0, -1, 0, 1), (0, 0, -1, 0))
    elif kind == "G" and n == 2:
        return ((0, 3), (-1, 0))
    else:
        raise ValueError((kind, n))
    return alternating_tree(edges, n)


def unitary_maxima(matrix: Matrix):
    seeds = enumerate_seeds(matrix)
    points = []
    for i in range(len(seeds)):
        values = reverse_path_values(seeds, i, [1] * len(matrix))
        assert all(value.denominator == 1 for value in values)
        points.append(tuple(int(value) for value in values))
    maxima = tuple(max(point[i] for point in points) for i in range(len(matrix)))
    return seeds, set(points), maxima


def permute_matrix(matrix: Matrix, permutation: tuple[int, ...]) -> Matrix:
    return tuple(
        tuple(matrix[permutation[i]][permutation[j]] for j in range(len(matrix)))
        for i in range(len(matrix))
    )


def interior_value_charts(initial_matrix: Matrix, initial_points: list[Vector]):
    """Map every labeled exchange matrix to all interior-core value tuples."""
    n = len(initial_matrix)
    seeds = enumerate_seeds(initial_matrix)
    values_by_seed = [
        [forward_path_values(seeds, i, point) for point in initial_points]
        for i in range(len(seeds))
    ]
    for values in values_by_seed:
        assert all(v.denominator == 1 and v >= 2 for row in values for v in row)
    charts: dict[Matrix, set[Vector]] = {}
    for seed, rows in zip(seeds, values_by_seed):
        for permutation in permutations(range(n)):
            matrix = permute_matrix(seed.matrix, permutation)
            target = charts.setdefault(matrix, set())
            for row in rows:
                target.add(tuple(int(row[permutation[i]]) for i in range(n)))
    return charts


def directed_cycle(n: int) -> Matrix:
    matrix = [[0] * n for _ in range(n)]
    for i in range(n):
        j = (i + 1) % n
        matrix[i][j] = 1
        matrix[j][i] = -1
    return tuple(tuple(row) for row in matrix)


def d_interior_charts(n: int):
    proper_divisors = [a for a in range(2, n) if n % a == 0]
    return interior_value_charts(
        directed_cycle(n), [tuple([a] * n) for a in proper_divisors]
    )


def fold_matrix_pair(matrix: Matrix, a: int, b: int) -> Matrix | None:
    """Fold a simply-laced seed invariant under swapping ``a`` and ``b``."""
    if matrix[a][b] or matrix[b][a]:
        return None
    n = len(matrix)
    for i in range(n):
        if i not in (a, b) and (
            matrix[a][i] != matrix[b][i] or matrix[i][a] != matrix[i][b]
        ):
            return None
    rest = [i for i in range(n) if i not in (a, b)]
    out = [[0] * (n - 1) for _ in range(n - 1)]
    for u, i in enumerate(rest, start=1):
        out[0][u] = matrix[a][i] + matrix[b][i]
        out[u][0] = matrix[i][a]
    for u, i in enumerate(rest, start=1):
        for v, j in enumerate(rest, start=1):
            out[u][v] = matrix[i][j]
    return tuple(tuple(row) for row in out)


def b_interior_charts(n: int):
    """Charts for the unique interior B_n frieze when n+1 is a square."""
    k = int((n + 1) ** 0.5)
    assert k * k == n + 1 and k >= 2
    dseeds = enumerate_seeds(directed_cycle(n + 1))
    dvalues = [forward_path_values(dseeds, i, [k] * (n + 1)) for i in range(len(dseeds))]
    charts: dict[Matrix, set[Vector]] = {}
    for seed, values in zip(dseeds, dvalues):
        assert all(v.denominator == 1 and v >= 2 for v in values)
        for a, b in combinations(range(n + 1), 2):
            folded = fold_matrix_pair(seed.matrix, a, b)
            if folded is None or values[a] != values[b]:
                continue
            rest = [i for i in range(n + 1) if i not in (a, b)]
            row = (int(values[a]),) + tuple(int(values[i]) for i in rest)
            for permutation in permutations(range(n)):
                matrix = permute_matrix(folded, permutation)
                charts.setdefault(matrix, set()).add(
                    tuple(row[permutation[i]] for i in range(n))
                )
    return charts


def extension_points(matrix: Matrix, core_charts: list[tuple[str, dict[Matrix, set[Vector]]]]):
    seeds, unitary, maxima = unitary_maxima(matrix)
    n = len(matrix)
    all_points = set(unitary)
    by_core = {name: set() for name, _charts in core_charts}
    for seed_index, seed in enumerate(seeds):
        for name, charts in core_charts:
            rank = len(next(iter(charts))) if charts else 0
            for remaining in combinations(range(n), rank):
                core_rows = charts.get(induced_matrix(seed.matrix, remaining))
                if not core_rows:
                    continue
                for core_row in core_rows:
                    terminal = [1] * n
                    for i, value in zip(remaining, core_row):
                        terminal[i] = value
                    values = reverse_path_values(seeds, seed_index, terminal)
                    assert all(value.denominator == 1 for value in values)
                    point = tuple(int(value) for value in values)
                    by_core[name].add(point)
                    all_points.add(point)
    observed = tuple(max(point[i] for point in all_points) for i in range(n))
    return seeds, unitary, maxima, all_points, by_core, observed


def induced_matrix(matrix: Matrix, indices: tuple[int, ...]) -> Matrix:
    return tuple(tuple(matrix[i][j] for j in indices) for i in indices)


def e_type_all_points(
    n: int,
    charts4: dict[Matrix, set[Vector]],
    charts6: dict[Matrix, set[Vector]],
):
    matrix = dynkin("E", n)
    seeds, unitary, maxima = unitary_maxima(matrix)
    all_points = set(unitary)
    by_core = {"D4": set(), "D6": set(), "E8": set()}
    candidates = [(4, charts4)]
    if n >= 6:
        candidates.append((6, charts6))
    for seed_index, seed in enumerate(seeds):
        for rank, charts in candidates:
            for remaining in combinations(range(n), rank):
                core_rows = charts.get(induced_matrix(seed.matrix, remaining))
                if not core_rows:
                    continue
                for core_row in core_rows:
                    terminal = [1] * n
                    for i, value in zip(remaining, core_row):
                        terminal[i] = value
                    values = reverse_path_values(seeds, seed_index, terminal)
                    assert all(value.denominator == 1 for value in values)
                    point = tuple(int(value) for value in values)
                    by_core[f"D{rank}"].add(point)
                    all_points.add(point)
    if n == 8:
        e8_points = {
            (6, 4, 11, 29, 21, 13, 5, 2),
            (5, 3, 8, 29, 18, 7, 3, 2),
            (6, 3, 11, 41, 16, 7, 5, 3),
            (7, 4, 15, 41, 18, 13, 8, 3),
        }
        for point in e8_points:
            for seed_index in range(len(seeds)):
                values = forward_path_values(seeds, seed_index, point)
                assert all(value.denominator == 1 and value >= 2 for value in values)
        by_core["E8"].update(e8_points)
        all_points.update(e8_points)
    observed = tuple(max(point[i] for point in all_points) for i in range(n))
    return seeds, unitary, maxima, all_points, by_core, observed


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(
            "data/paper-conjecture-resolutions/"
            "fontaine-plamondon-exceptional-frieze-bound.json"
        ),
    )
    args = parser.parse_args()

    sanity_expected = {
        ("A", 2): 5,
        ("A", 3): 14,
        ("D", 4): 50,
        ("D", 5): 182,
    }
    sanity = {}
    for key, count in sanity_expected.items():
        matrix = dynkin(*key)
        seeds, points, maxima = unitary_maxima(matrix)
        assert len(seeds) == count
        assert len(points) == count
        sanity[f"{key[0]}{key[1]}"] = {
            "clusters": len(seeds),
            "unitary_points": len(points),
            "nodewise_maxima": list(maxima),
        }

    charts4 = d_interior_charts(4)
    charts6 = d_interior_charts(6)
    e_expected = {
        6: (833, 868, {"D4": 35, "D6": 0, "E8": 0}),
        7: (4160, 4400, {"D4": 220, "D6": 20, "E8": 0}),
        8: (25080, 26952, {"D4": 1596, "D6": 272, "E8": 4}),
    }
    types = {}
    for n, (unitary_count, total_count, core_counts) in e_expected.items():
        seeds, unitary, maxima, all_points, by_core, observed = e_type_all_points(
            n, charts4, charts6
        )
        observed_core_counts = {key: len(value) for key, value in by_core.items()}
        assert len(seeds) == unitary_count
        assert len(unitary) == unitary_count
        assert len(all_points) == total_count
        assert observed_core_counts == core_counts
        assert observed == maxima
        types[f"E{n}"] = {
            "clusters_and_unitary_points": unitary_count,
            "all_frieze_points": total_count,
            "nonunitary_extensions_by_core": observed_core_counts,
            "unitary_nodewise_maxima": list(maxima),
            "all_frieze_nodewise_maxima": list(observed),
        }

    b3_charts = b_interior_charts(3)
    seeds, unitary, maxima, all_points, by_core, observed = extension_points(
        dynkin("F", 4), [("B3", b3_charts)]
    )
    assert len(seeds) == 105
    assert len(unitary) == 105
    assert len(all_points) == 112
    assert {key: len(value) for key, value in by_core.items()} == {"B3": 7}
    assert observed == maxima
    types["F4"] = {
        "clusters_and_unitary_points": len(unitary),
        "all_frieze_points": len(all_points),
        "nonunitary_extensions_by_core": {"B3": len(by_core["B3"])},
        "unitary_nodewise_maxima": list(maxima),
        "all_frieze_nodewise_maxima": list(observed),
    }

    result = {
        "status": "verified",
        "scope": ["E6", "E7", "E8", "F4"],
        "claim": (
            "For every positive integral frieze of exceptional Dynkin type "
            "E6, E7, E8, or F4, its value at each fixed Dynkin node is at "
            "most the maximum at that node among unitary friezes."
        ),
        "arithmetic": "exact Python integers and fractions",
        "python": platform.python_version(),
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "sanity_checks": sanity,
        "elementary_core_charts": {
            "D4_labeled_exchange_matrices": len(charts4),
            "D6_labeled_exchange_matrices": len(charts6),
            "B3_labeled_exchange_matrices": len(b3_charts),
        },
        "types": types,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
