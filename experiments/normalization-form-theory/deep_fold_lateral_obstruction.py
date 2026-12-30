#!/usr/bin/env python3
"""Certify the characteristic-free lateral deep-fold obstruction.

Products are written left-to-right.  The script checks the 14-element normal
basis and an explicit integral 31-dimensional indecomposable module.  Unit
pivots make the commutant rank characteristic-independent; its full integral
kernel has one common diagonal scalar and acyclic off-diagonal support.
"""

from __future__ import annotations

from collections import defaultdict
from pathlib import Path
import sys

import sympy as sp


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.normalization_form.exact_cleaving import (  # noqa: E402
    completed_normalizer,
    target_basis,
)


OBJECTS = ("b", "x", "z")
QUIVER_ARROWS = {
    "r": ("b", "b"),
    "e": ("b", "x"),
    "l": ("x", "b"),
    "d": ("z", "x"),
    "a": ("x", "z"),
}
NORMALIZE = completed_normalizer(
    zero_words=(
        ("l", "e"),
        ("l", "r", "e"),
        ("l", "r", "r"),
        ("r", "r", "e"),
        ("r", "r", "r"),
        ("d", "l", "r"),
        ("a", "d"),
        ("d", "a"),
    ),
    rewrites=((('e', 'l'), ('r', 'r')),),
)
EXPECTED_BASIS = {
    ("b", "b"): ((), ("r",), ("r", "r")),
    ("x", "x"): ((),),
    ("z", "z"): ((),),
    ("b", "x"): (("e",), ("r", "e")),
    ("x", "b"): (("l",), ("l", "r")),
    ("z", "x"): (("d",),),
    ("z", "b"): (("d", "l"),),
    ("x", "z"): (("a",),),
    ("b", "z"): (("e", "a"), ("r", "e", "a")),
}


DIMENSIONS = {"b": 13, "x": 11, "z": 7}
ACTION_ENTRIES = {
    "r": (
        "b", "b",
        (
            (0, 1, 1), (1, 2, 1), (4, 5, 1), (6, 7, 1),
            (7, 8, 1), (9, 8, -1), (10, 11, 1), (12, 2, -1),
            (12, 3, -1), (12, 5, -1), (12, 11, -1),
        ),
    ),
    "e": (
        "b", "x",
        ((0, 0, 1), (1, 1, 1), (6, 4, 1), (7, 5, 1),
         (9, 6, 1), (12, 6, -1), (12, 7, -1)),
    ),
    "l": (
        "x", "b",
        ((0, 2, 1), (2, 3, 1), (3, 4, 1), (4, 8, 1),
         (8, 10, 1), (9, 2, -1), (9, 3, -1), (9, 11, -1),
         (10, 2, -1), (10, 3, -1), (10, 5, -1), (10, 8, -1),
         (10, 11, -1)),
    ),
    "d": ("z", "x", ((2, 2, 1), (6, 7, 1))),
    "a": (
        "x", "z",
        ((0, 0, 1), (1, 1, 1), (3, 3, 1), (4, 4, 1), (5, 5, 1)),
    ),
}


def action_matrix(source: str, target: str, entries) -> sp.Matrix:
    matrix = sp.zeros(DIMENSIONS[source], DIMENSIONS[target])
    for row, column, value in entries:
        matrix[row, column] = value
    return matrix


def variable_catalog():
    variables = []
    lookup = {}
    for vertex, dimension in DIMENSIONS.items():
        for row in range(dimension):
            for column in range(dimension):
                lookup[(vertex, row, column)] = len(variables)
                variables.append((vertex, row, column))
    return variables, lookup


def commutant_equations(actions):
    variables, lookup = variable_catalog()
    equations = []
    for label, (source, target, _) in ACTION_ENTRIES.items():
        action = actions[label]
        for row in range(DIMENSIONS[source]):
            for column in range(DIMENSIONS[target]):
                equation = {}
                for middle in range(DIMENSIONS[target]):
                    coefficient = int(action[row, middle])
                    if coefficient:
                        index = lookup[(target, middle, column)]
                        equation[index] = equation.get(index, 0) + coefficient
                for middle in range(DIMENSIONS[source]):
                    coefficient = int(action[middle, column])
                    if coefficient:
                        index = lookup[(source, row, middle)]
                        equation[index] = equation.get(index, 0) - coefficient
                if equation:
                    equations.append(equation)
    matrix = sp.MutableSparseMatrix(len(equations), len(variables), {})
    for row, equation in enumerate(equations):
        for column, coefficient in equation.items():
            matrix[row, column] = coefficient
    return sp.ImmutableSparseMatrix(matrix), variables


def unit_pivot_rank(matrix):
    rows = [
        {column: int(matrix[row, column]) for column in range(matrix.cols)
         if matrix[row, column]}
        for row in range(matrix.rows)
    ]
    active_rows = set(range(matrix.rows))
    active_columns = set(range(matrix.cols))
    pivots = []
    while True:
        selected = next(
            ((row, column, rows[row][column])
             for row in sorted(active_rows)
             for column in sorted(rows[row])
             if column in active_columns and abs(rows[row][column]) == 1),
            None,
        )
        if selected is None:
            break
        pivot_row, pivot_column, pivot = selected
        pivot_entries = dict(rows[pivot_row])
        for row in list(active_rows):
            if row == pivot_row:
                continue
            coefficient = rows[row].get(pivot_column, 0)
            if coefficient == 0:
                continue
            multiplier = coefficient * pivot
            for column, value in pivot_entries.items():
                updated = rows[row].get(column, 0) - multiplier * value
                if updated:
                    rows[row][column] = updated
                else:
                    rows[row].pop(column, None)
        active_rows.remove(pivot_row)
        active_columns.remove(pivot_column)
        pivots.append((pivot_row, pivot_column, pivot))
    remainder_nonzero = sum(
        value != 0
        for row in active_rows
        for column, value in rows[row].items()
        if column in active_columns
    )
    return pivots, remainder_nonzero


def has_directed_cycle(graph) -> bool:
    state = {vertex: 0 for vertex in graph}

    def visit(vertex):
        state[vertex] = 1
        for target in graph[vertex]:
            if state[target] == 1:
                return True
            if state[target] == 0 and visit(target):
                return True
        state[vertex] = 2
        return False

    return any(state[vertex] == 0 and visit(vertex) for vertex in graph)


def topological_order(graph):
    indegree = {vertex: 0 for vertex in graph}
    for targets in graph.values():
        for target in targets:
            indegree[target] += 1
    queue = sorted(vertex for vertex, degree in indegree.items() if degree == 0)
    order = []
    while queue:
        vertex = queue.pop(0)
        order.append(vertex)
        for target in sorted(graph[vertex]):
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)
                queue.sort()
    assert len(order) == len(graph)
    return tuple(order)


def main() -> None:
    basis = target_basis(OBJECTS, QUIVER_ARROWS, NORMALIZE, expected_dimension=14)
    assert basis == EXPECTED_BASIS

    actions = {
        label: action_matrix(source, target, entries)
        for label, (source, target, entries) in ACTION_ENTRIES.items()
    }
    r, e, l, d, a = (actions[label] for label in ("r", "e", "l", "d", "a"))
    relations = {
        "le": l * e,
        "lre": l * r * e,
        "lr²": l * r * r,
        "r²e": r * r * e,
        "r³": r * r * r,
        "dlr": d * l * r,
        "ad": a * d,
        "da": d * a,
        "el-r²": e * l - r * r,
    }
    assert all(matrix.is_zero_matrix for matrix in relations.values())

    equations, variables = commutant_equations(actions)
    kernel_basis = equations.nullspace()
    assert equations.shape == (463, 339)
    assert len(kernel_basis) == 62
    assert {entry.q for vector in kernel_basis for entry in vector} == {1}
    assert {int(entry) for vector in kernel_basis for entry in vector} == {-1, 0, 1}

    kernel_matrix = sp.Matrix.hstack(*kernel_basis)
    private_coordinates = []
    for column in range(len(kernel_basis)):
        unit = tuple(1 if index == column else 0 for index in range(len(kernel_basis)))
        private_coordinates.append(next(
            row for row in range(kernel_matrix.rows)
            if tuple(kernel_matrix[row, index] for index in range(len(kernel_basis))) == unit
        ))
    assert len(set(private_coordinates)) == len(kernel_basis)

    pivots, remainder_nonzero = unit_pivot_rank(equations)
    assert len(pivots) == 277
    assert len(pivots) + len(kernel_basis) == equations.cols
    assert remainder_nonzero == 0

    diagonal_positions = [
        variables.index((vertex, index, index))
        for vertex, dimension in DIMENSIONS.items()
        for index in range(dimension)
    ]
    diagonal_profiles = {
        tuple(vector[position] for position in diagonal_positions)
        for vector in kernel_basis
    }
    assert diagonal_profiles == {(0,) * 31, (1,) * 31}

    support_graph = defaultdict(set)
    for vertex, dimension in DIMENSIONS.items():
        support_graph.update({(vertex, index): set() for index in range(dimension)})
    allowed_off_diagonal = 0
    for position, (vertex, row, column) in enumerate(variables):
        if row != column and any(vector[position] for vector in kernel_basis):
            support_graph[(vertex, row)].add((vertex, column))
            allowed_off_diagonal += 1
    assert allowed_off_diagonal == 98
    assert not has_directed_cycle(support_graph)
    order = topological_order(support_graph)
    vertex_orders = {
        vertex: tuple(index for kind, index in order if kind == vertex)
        for vertex in DIMENSIONS
    }
    assert vertex_orders == {
        "b": (0, 6, 1, 4, 7, 9, 10, 12, 2, 3, 5, 8, 11),
        "x": (3, 0, 4, 1, 5, 8, 2, 9, 10, 6, 7),
        "z": (2, 6, 3, 0, 4, 1, 5),
    }

    algebra_dimension = sum(map(len, basis.values()))
    module_dimension = sum(DIMENSIONS.values())
    missing_length_bound = max(2 * algebra_dimension, 30)
    assert (algebra_dimension, module_dimension, missing_length_bound) == (14, 31, 30)

    print("normal_basis_dimension", algebra_dimension)
    print("module_dimension_vector", tuple(DIMENSIONS.values()))
    print("relations_verified", tuple(relations))
    print("commutant_equations", equations.shape)
    print("integral_kernel_dimension", len(kernel_basis))
    print("unit_pivots", len(pivots))
    print("common_diagonal", True)
    print("allowed_off_diagonal", allowed_off_diagonal)
    print("acyclic_support", True)
    print("topological_orders", vertex_orders)
    print("finite_type_missing_length", missing_length_bound)


if __name__ == "__main__":
    main()
