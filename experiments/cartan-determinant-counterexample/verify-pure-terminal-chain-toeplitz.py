#!/usr/bin/env python3
"""Exact checks for the pure terminal-chain Toeplitz reduction.

The structural checks are finite regression probes.  The arbitrary-rank block
splitting is proved in the accompanying note rather than certified symbolically
by this script.
"""

from __future__ import annotations

from itertools import product

import sympy as sp


def bareiss_determinant(matrix: list[list[int]]) -> int:
    size = len(matrix)
    if size == 0:
        return 1
    work = [row[:] for row in matrix]
    sign = 1
    previous = 1
    for pivot_index in range(size - 1):
        pivot_row = next(
            (row for row in range(pivot_index, size) if work[row][pivot_index]),
            None,
        )
        if pivot_row is None:
            return 0
        if pivot_row != pivot_index:
            work[pivot_index], work[pivot_row] = (
                work[pivot_row],
                work[pivot_index],
            )
            sign = -sign
        pivot = work[pivot_index][pivot_index]
        for row in range(pivot_index + 1, size):
            for column in range(pivot_index + 1, size):
                numerator = (
                    work[row][column] * pivot
                    - work[row][pivot_index] * work[pivot_index][column]
                )
                assert numerator % previous == 0
                work[row][column] = numerator // previous
            work[row][pivot_index] = 0
        previous = pivot
    return sign * work[-1][-1]


def relation(coefficients: tuple[int, ...]) -> list[list[int]]:
    rank = len(coefficients) + 1

    def coefficient(offset: int) -> int:
        if offset in (0, 1):
            return 1
        if offset >= 2:
            return -coefficients[offset - 2]
        return -coefficients[-offset - 1]

    return [
        [coefficient(column - row) for column in range(rank)]
        for row in range(rank)
    ]


def reversal(rank: int) -> sp.Matrix:
    return sp.Matrix(
        rank,
        rank,
        lambda row, column: int(row + column == rank - 1),
    )


def splitting_basis(rank: int) -> tuple[sp.Matrix, int]:
    columns: list[list[int]] = []
    if rank % 2:
        middle = rank // 2
        for index in range(middle + 1):
            vector = [0] * rank
            vector[index] = 1
            if rank - 1 - index != index:
                vector[rank - 1 - index] = 1
            columns.append(vector)
        cut = len(columns)
        for index in range(1, middle + 1):
            vector = [0] * rank
            vector[index] = 1
            vector[rank - index] = -1
            columns.append(vector)
    else:
        middle = rank // 2
        for index in range(middle):
            vector = [0] * rank
            vector[index] = 1
            vector[rank - 1 - index] = -1
            columns.append(vector)
        cut = len(columns)
        for index in range(1, middle + 1):
            vector = [0] * rank
            vector[index] = 1
            if rank - index != index:
                vector[rank - index] = 1
            columns.append(vector)
    return sp.Matrix.hstack(*(sp.Matrix(column) for column in columns)), cut


def inverse_columns_at_det_minus_one(
    matrix: list[list[int]],
) -> list[list[int]]:
    rank = len(matrix)
    columns: list[list[int]] = []
    for column in range(rank):
        inverse_column: list[int] = []
        for row in range(rank):
            minor = [
                [matrix[i][k] for k in range(rank) if k != row]
                for i in range(rank)
                if i != column
            ]
            cofactor = (-1 if (column + row) % 2 else 1) * bareiss_determinant(
                minor
            )
            inverse_column.append(-cofactor)
        columns.append(inverse_column)
    return columns


def structural_checks() -> None:
    for rank in range(2, 13):
        coefficients = tuple((3 * index + rank) % 5 for index in range(rank - 1))
        relation_matrix = sp.Matrix(relation(coefficients))
        reverse = reversal(rank)
        hankel = reverse * relation_matrix
        assert hankel == hankel.T

        basis, cut = splitting_basis(rank)
        assert abs(int(basis.det())) == 1
        split = basis.T * hankel * basis
        assert split[:cut, cut:] == sp.zeros(cut, rank - cut)
        assert split[cut:, :cut] == sp.zeros(rank - cut, cut)
        if rank >= 3:
            smaller_relation = sp.Matrix(relation(coefficients[:-1]))
            smaller_basis, smaller_cut = splitting_basis(rank - 1)
            smaller_split = (
                smaller_basis.T
                * reversal(rank - 1)
                * smaller_relation
                * smaller_basis
            )
            assert split[cut:, cut:] == smaller_split[:smaller_cut, :smaller_cut]
        assert int(relation_matrix.det()) == (
            (-1) ** (rank * (rank - 1) // 2)
            * int(split[:cut, :cut].det())
            * int(split[cut:, cut:].det())
        )

        shift = sp.zeros(rank)
        for column in range(1, rank):
            shift[column - 1, column] = 1
        domain = shift.T * shift
        assert relation_matrix * domain == relation_matrix.T * shift
        if relation_matrix.det() != 0:
            cosquare = relation_matrix.T.inv() * relation_matrix
            assert cosquare[:, 1:] == shift[:, 1:]
            assert sp.factor(cosquare.det()) == 1
            assert cosquare[rank - 1, 0] == (-1) ** (rank - 1)
            variable = sp.Symbol("t")
            characteristic = cosquare.charpoly(variable).as_expr()
            reciprocal = sp.expand(
                variable**rank * characteristic.subs(variable, 1 / variable)
            )
            assert sp.expand(
                reciprocal - (-1) ** rank * characteristic
            ) == 0


def bounded_first_column_checks() -> None:
    scopes = (
        (5, 6, 10),
        (6, 6, 13),
        (7, 4, 51),
        (8, 3, 43),
        (9, 2, 84),
        (10, 2, 112),
    )
    for rank, cap, expected_negative in scopes:
        determinant_negative = 0
        eligible = 0
        for coefficients in product(range(cap + 1), repeat=rank - 1):
            relation_matrix = relation(coefficients)
            if bareiss_determinant(relation_matrix) != -1:
                continue
            determinant_negative += 1
            inverse_columns = inverse_columns_at_det_minus_one(relation_matrix)
            eligible += sum(
                all(value >= 0 for value in column) and column[index] >= 1
                for index, column in enumerate(inverse_columns)
            )
        assert determinant_negative == expected_negative
        assert eligible == 0


if __name__ == "__main__":
    structural_checks()
    bounded_first_column_checks()
    print("pure terminal-chain Toeplitz verifier: PASS")
