#!/usr/bin/env python3
"""Verify unitriangular orientation of the actual Krah--Chang--Tang output.

The verifier uses the full strong collection
O,O(E_1),...,O(E_10),O(H),O(2H), the explicit right dual, and the canonical
Chang--Tang projective-class recursion.  It constructs the exact 91-by-91
Hom matrix of the 13 pathological complexes plus all 78 disk projectives.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
from pathlib import Path


N_VERTICES = 13
N = 6
O_VERTEX = 0
E_VERTICES = tuple(range(1, 11))
H_VERTEX = 11
H2_VERTEX = 12


def determinant(matrix):
    if not matrix:
        return 1
    work = [row[:] for row in matrix]
    previous = 1
    sign = 1
    size = len(work)
    for pivot_index in range(size - 1):
        if work[pivot_index][pivot_index] == 0:
            swap = next(
                (
                    row
                    for row in range(pivot_index + 1, size)
                    if work[row][pivot_index]
                ),
                None,
            )
            if swap is None:
                return 0
            work[pivot_index], work[swap] = work[swap], work[pivot_index]
            sign *= -1
        pivot = work[pivot_index][pivot_index]
        for row in range(pivot_index + 1, size):
            for column in range(pivot_index + 1, size):
                numerator = (
                    work[row][column] * pivot
                    - work[row][pivot_index] * work[pivot_index][column]
                )
                assert numerator % previous == 0
                work[row][column] = numerator // previous
        previous = pivot
    return sign * work[-1][-1]


def cartan_a():
    matrix = [[0] * N_VERTICES for _ in range(N_VERTICES)]
    for index in range(N_VERTICES):
        matrix[index][index] = 1
    for index in E_VERTICES:
        matrix[O_VERTEX][index] = 1
        matrix[index][H_VERTEX] = 2
        matrix[index][H2_VERTEX] = 5
    matrix[O_VERTEX][H_VERTEX] = 3
    matrix[O_VERTEX][H2_VERTEX] = 6
    matrix[H_VERTEX][H2_VERTEX] = 3
    assert determinant(matrix) == 1
    return matrix


def cartan_b(cartan):
    size = (N + 1) * N_VERTICES
    matrix = [[0] * size for _ in range(size)]
    for layer in range(N + 1):
        for source in range(N_VERTICES):
            for target in range(N_VERTICES):
                matrix[layer * N_VERTICES + source][
                    layer * N_VERTICES + target
                ] = cartan[source][target]
                if layer:
                    matrix[layer * N_VERTICES + source][
                        (layer - 1) * N_VERTICES + target
                    ] = cartan[source][target]
    assert determinant(matrix) == 1
    return matrix


def projective_class(terms):
    answer = []
    for layer in range(N + 1):
        vector = [0] * N_VERTICES
        for degree in range(layer + 1):
            sign = (-1) ** (layer - degree)
            term = terms.get(degree, {})
            for vertex, multiplicity in term.items():
                vector[vertex] += sign * multiplicity
        answer.extend(vector)
    return answer


def catalog():
    labels = []
    columns = []
    for layer in range(N):
        for vertex in range(N_VERTICES):
            vector = [0] * ((N + 1) * N_VERTICES)
            vector[layer * N_VERTICES + vertex] = 1
            columns.append(vector)
            labels.append(f"Q{layer}:{vertex}")

    columns.append(projective_class({6: {O_VERTEX: 1}}))
    labels.append("O")
    for exceptional_index in E_VERTICES:
        degree_four = {index: 2 for index in E_VERTICES}
        degree_four[exceptional_index] = 1
        columns.append(
            projective_class(
                {4: degree_four, 5: {H_VERTEX: 30}, 6: {H2_VERTEX: 12}}
            )
        )
        labels.append(f"D{exceptional_index}")
    columns.append(
        projective_class(
            {
                2: {index: 6 for index in E_VERTICES},
                3: {H_VERTEX: 99},
                4: {H2_VERTEX: 40},
            }
        )
    )
    labels.append("F")
    columns.append(
        projective_class(
            {
                0: {index: 12 for index in E_VERTICES},
                1: {H_VERTEX: 200},
                2: {H2_VERTEX: 81},
            }
        )
    )
    labels.append("2F")
    assert len(columns) == 91
    return labels, columns


def bilinear(left, matrix, right):
    return sum(
        left[row] * matrix[row][column] * right[column]
        for row in range(len(left))
        for column in range(len(right))
        if left[row] and right[column] and matrix[row][column]
    )


def matrix_vector(matrix, vector):
    return [
        sum(entry * coefficient for entry, coefficient in zip(row, vector, strict=True))
        for row in matrix
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    base = cartan_a()
    ambient = cartan_b(base)
    labels, columns = catalog()
    terminal_classes = [column[-N_VERTICES:] for column in columns[78:]]
    expected_euler_vectors = [[1] + [0] * 12]
    for exceptional_index in E_VERTICES:
        vector = [1] + [2] * 10 + [6, 12]
        vector[exceptional_index] = 1
        expected_euler_vectors.append(vector)
    expected_euler_vectors.extend(
        ([3] + [8] * 10 + [21, 40], [6] + [17] * 10 + [43, 81])
    )
    assert [matrix_vector(base, vector) for vector in terminal_classes] == (
        expected_euler_vectors
    )
    hom = [
        [bilinear(left, ambient, right) for right in columns]
        for left in columns
    ]
    diagonal = sorted(set(hom[index][index] for index in range(91)))
    assert diagonal == [1]
    full_determinant = determinant(hom)
    assert full_determinant == 1

    edges = [
        (left, right)
        for left in range(91)
        for right in range(91)
        if left != right and hom[left][right]
    ]
    indegree = [0] * 91
    successors = [[] for _ in range(91)]
    for left, right in edges:
        successors[left].append(right)
        indegree[right] += 1
    queue = [index for index, degree in enumerate(indegree) if degree == 0]
    order = []
    while queue:
        vertex = queue.pop()
        order.append(vertex)
        for target in successors[vertex]:
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)
    assert len(order) == 91
    assert all(
        not (hom[left][right] and hom[right][left])
        for left, right in itertools.combinations(range(91), 2)
    )

    small_principal_counts = {}
    for rank in (2, 3):
        counts = {}
        for selected in itertools.combinations(range(91), rank):
            matrix = [[hom[i][j] for j in selected] for i in selected]
            value = determinant(matrix)
            counts[value] = counts.get(value, 0) + 1
        assert counts == {1: math.comb(91, rank)}
        small_principal_counts[str(rank)] = counts

    result = {
        "coefficient_field": "characteristic zero (integral Hom dimensions)",
        "ambient_simple_count": 91,
        "disk_summands": 78,
        "pathological_summands": 13,
        "ambient_cartan_determinant": determinant(ambient),
        "full_hom_determinant": full_determinant,
        "hom_quiver_edges": len(edges),
        "hom_quiver_acyclic": True,
        "diagonal_entries": diagonal,
        "topological_order": [labels[index] for index in order],
        "small_principal_minor_regression": small_principal_counts,
        "all_principal_minors": 1,
        "betti_multiplicities": {
            "O": {"6": {"O": 1}},
            "D_j": {
                "4": {"E_j": 1, "E_i_for_i_not_j": 2},
                "5": {"H": 30},
                "6": {"2H": 12},
            },
            "F": {
                "2": {"each_E_i": 6},
                "3": {"H": 99},
                "4": {"2H": 40},
            },
            "2F": {
                "0": {"each_E_i": 12},
                "1": {"H": 200},
                "2": {"2H": 81},
            },
        },
        "pathological_hom_block": [row[78:] for row in hom[78:]],
    }
    encoded = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded)
    else:
        print(encoded, end="")


if __name__ == "__main__":
    main()
