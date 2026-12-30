#!/usr/bin/env python3
"""Enumerate the low-dimensional three-simple Cartan/quiver necessary frontier."""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import sys
from pathlib import Path


PERMUTATIONS = tuple(itertools.permutations(range(3)))


def determinant(matrix):
    a, b, c = matrix[0]
    d, e, f = matrix[1]
    g, h, i = matrix[2]
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def compositions(total, length, prefix=()):
    if length == 1:
        yield prefix + (total,)
        return
    for value in range(total + 1):
        yield from compositions(total - value, length - 1, prefix + (value,))


def strongly_connected(matrix):
    for adjacency in (matrix, tuple(zip(*matrix))):
        seen = {0}
        stack = [0]
        while stack:
            source = stack.pop()
            for target, multiplicity in enumerate(adjacency[source]):
                if multiplicity and target not in seen:
                    seen.add(target)
                    stack.append(target)
        if len(seen) != 3:
            return False
    return True


def transform(cartan, arrows, permutation, opposite):
    cartan = tuple(
        tuple(cartan[permutation[i]][permutation[j]] for j in range(3))
        for i in range(3)
    )
    arrows = tuple(
        tuple(arrows[permutation[i]][permutation[j]] for j in range(3))
        for i in range(3)
    )
    if opposite:
        cartan = tuple(map(tuple, zip(*cartan)))
        arrows = tuple(map(tuple, zip(*arrows)))
    return cartan, arrows


def canonical(cartan, arrows):
    return min(
        transform(cartan, arrows, permutation, opposite)
        for permutation in PERMUTATIONS
        for opposite in (False, True)
    )


def euler_matrix(cartan):
    determinant_value = determinant(cartan)
    assert determinant_value == -1
    answer = []
    for i in range(3):
        row = []
        for j in range(3):
            rows = [index for index in range(3) if index != i]
            columns = [index for index in range(3) if index != j]
            minor = (
                cartan[rows[0]][columns[0]] * cartan[rows[1]][columns[1]]
                - cartan[rows[0]][columns[1]] * cartan[rows[1]][columns[0]]
            )
            row.append(((-1) ** (i + j)) * minor // determinant_value)
        answer.append(tuple(row))
    return tuple(answer)


def second_syzygies(cartan, arrows):
    left = []
    right = []
    for simple in range(3):
        left.append(
            tuple(
                sum(arrows[simple][j] * cartan[k][j] for j in range(3))
                - cartan[k][simple]
                + (k == simple)
                for k in range(3)
            )
        )
        right.append(
            tuple(
                sum(arrows[j][simple] * cartan[j][k] for j in range(3))
                - cartan[simple][k]
                + (k == simple)
                for k in range(3)
            )
        )
    return tuple(left), tuple(right)


def has_length_three_capacity(cartan, arrows):
    for a, b, c, d in itertools.product(range(3), repeat=4):
        if not (arrows[a][b] and arrows[b][c] and arrows[c][d]):
            continue
        slots = ((c, a), (d, b), (d, a))
        if all(
            cartan[target][source] >= (source == target) + arrows[source][target] + 1
            for target, source in slots
        ):
            return True
    return False


def arrow_matrices(cartan):
    positions = tuple((i, j) for i in range(3) for j in range(3) if i != j)
    capacities = tuple(cartan[j][i] for i, j in positions)
    for values in itertools.product(*(range(capacity + 1) for capacity in capacities)):
        matrix = [[0] * 3 for _ in range(3)]
        for (i, j), value in zip(positions, values, strict=True):
            matrix[i][j] = value
        matrix = tuple(map(tuple, matrix))
        if strongly_connected(matrix):
            yield matrix


def stratum(dimension):
    representatives = set()
    for values in compositions(dimension - 3, 9):
        cartan = [list(values[3 * i : 3 * i + 3]) for i in range(3)]
        for i in range(3):
            cartan[i][i] += 1
        cartan = tuple(map(tuple, cartan))
        if determinant(cartan) != -1:
            continue
        for arrows in arrow_matrices(cartan):
            left, right = second_syzygies(cartan, arrows)
            if any(min(vector) < 0 for vector in (*left, *right)):
                continue
            if not has_length_three_capacity(cartan, arrows):
                continue
            representatives.add(canonical(cartan, arrows))
    rows = []
    for cartan, arrows in sorted(representatives):
        left, right = second_syzygies(cartan, arrows)
        rows.append(
            {
                "cartan": cartan,
                "arrow_multiplicities": arrows,
                "euler_matrix_c_inverse_transpose": euler_matrix(cartan),
                "left_second_syzygy_dimensions": left,
                "right_second_syzygy_dimensions": right,
            }
        )
    return {
        "dimension": dimension,
        "pair_orbits": len(rows),
        "cartan_orbits_represented": len(
            {tuple(map(tuple, row["cartan"])) for row in rows}
        ),
        "rows": rows,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    result = {
        "schema": "cartan-three-simple-low-dimension-frontier-v1",
        "scope": {
            "dimensions": list(range(3, 12)),
            "three_split_basic_simples": True,
            "cartan_determinant": -1,
            "ordinary_quiver": "loopless and strongly connected; parallel arrows allowed",
            "necessary_filters": [
                "left and right second-syzygy dimension vectors are nonnegative",
                "the Cartan radical-layer capacities allow a nonzero length-three path",
            ],
            "equivalence": "simultaneous vertex relabeling and opposite algebra",
            "strong_connectivity_reduction": "Strongly connected components are convex and yield an iterated triangular decomposition. Finite global dimension passes to its diagonal blocks. A reducible loopless three-vertex quiver therefore has singleton blocks [1] and, if its determinant is -1, a finite-global-dimension two-vertex determinant-negative diagonal block. At total dimension at most 11 that block has dimension at most 10, contradicting the established rank-two lower bound 12.",
            "j3_capacity_rationale": "A nonzero loopless length-three path a->b->c->d has nonzero length-two subpaths a->b->c and b->c->d. Their three corner slots (c,a), (d,b), and (d,a) are distinct. Each therefore requires one Cartan dimension beyond its idempotent and arrow layers. This is necessary, not sufficient.",
        },
        "strata": [stratum(dimension) for dimension in range(3, 12)],
    }
    script_path = Path(__file__).resolve()
    result["reproduction"] = {
        "command": (
            "uv run python "
            "experiments/cartan-determinant-counterexample/"
            "three-simple-low-dimension-frontier.py "
            "--output data/cartan-determinant-counterexample/"
            "three-simple-low-dimension-frontier.json"
        ),
        "python": sys.version,
        "script_sha256": hashlib.sha256(script_path.read_bytes()).hexdigest(),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            [
                {
                    key: row[key]
                    for key in ("dimension", "pair_orbits", "cartan_orbits_represented")
                }
                for row in result["strata"]
            ]
        )
    )


if __name__ == "__main__":
    main()
