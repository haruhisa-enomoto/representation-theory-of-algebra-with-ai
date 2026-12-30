#!/usr/bin/env python3
"""Check that forced quadratic dimensions alone do not close the live pairs.

The examples are pairs of relation subspaces R0 <= V tensor W and
R1 <= W tensor V over GF(2).  Each subspace has the smallest universally
forced dimension for the corresponding dimension-16 arrow pair, and neither
subspace contains a full left- or right-factor slice.  Consequently none of
the four A/A^op quadratic-top simple-summand tests can fire.
"""

from __future__ import annotations

from itertools import product


Vector = tuple[int, ...]
Matrix = tuple[tuple[int, ...], ...]


def flatten(matrix: Matrix) -> Vector:
    return tuple(entry for row in matrix for entry in row)


def dot(left: Vector, right: Vector) -> int:
    return sum(a * b for a, b in zip(left, right, strict=True)) % 2


def span(basis: list[Vector]) -> set[Vector]:
    if not basis:
        return {()}
    zero = (0,) * len(basis[0])
    result = {zero}
    for vector in basis:
        result |= {
            tuple(a ^ b for a, b in zip(existing, vector, strict=True))
            for existing in tuple(result)
        }
    return result


def kernel(rows: list[Vector], ambient_dimension: int) -> set[Vector]:
    return {
        vector
        for vector in product((0, 1), repeat=ambient_dimension)
        if all(dot(row, vector) == 0 for row in rows)
    }


def tensor(left: Vector, right: Vector) -> Vector:
    return tuple(a * b for a in left for b in right)


def nonzero_vectors(dimension: int):
    for vector in product((0, 1), repeat=dimension):
        if any(vector):
            yield vector


def full_slice_counts(
    relation_space: set[Vector], left_dimension: int, right_dimension: int
) -> tuple[int, int]:
    left_full = sum(
        all(
            tensor(left, right) in relation_space
            for right in product((0, 1), repeat=right_dimension)
        )
        for left in nonzero_vectors(left_dimension)
    )
    right_full = sum(
        all(
            tensor(left, right) in relation_space
            for left in product((0, 1), repeat=left_dimension)
        )
        for right in nonzero_vectors(right_dimension)
    )
    return left_full, right_full


def coordinate_form(rows: int, columns: int, row: int, column: int) -> Matrix:
    return tuple(
        tuple(int(i == row and j == column) for j in range(columns))
        for i in range(rows)
    )


def check_case(
    p: int,
    q: int,
    forms0: list[Matrix],
    forms1: list[Matrix],
) -> dict:
    ambient = p * q
    r0 = kernel([flatten(form) for form in forms0], ambient)
    r1 = kernel([flatten(form) for form in forms1], ambient)
    expected0 = ambient - 2
    expected1 = ambient - 4
    assert len(r0) == 2**expected0
    assert len(r1) == 2**expected1
    slices0 = full_slice_counts(r0, p, q)
    slices1 = full_slice_counts(r1, q, p)
    assert slices0 == (0, 0)
    assert slices1 == (0, 0)
    return {
        "arrow_pair": [p, q],
        "dim_R0": expected0,
        "dim_R1": expected1,
        "R0_nonzero_full_left_right_slices": list(slices0),
        "R1_nonzero_full_left_right_slices": list(slices1),
    }


def main() -> None:
    cases = []

    # (2,2): R0 is the common kernel of the trace and anti-trace forms;
    # R1=0 is represented as the common kernel of all four coordinates.
    cases.append(
        check_case(
            2,
            2,
            [((1, 0), (0, 1)), ((0, 1), (1, 0))],
            [coordinate_form(2, 2, i, j) for i in range(2) for j in range(2)],
        )
    )

    # (2,3): the first two rectangular forms have no common left or right
    # kernel.  Their transposes retain that property; two extra independent
    # coordinate forms give R1 the required codimension four.
    m1 = ((1, 0, 0), (0, 1, 0))
    m2 = ((0, 0, 1), (1, 0, 0))
    n1 = ((1, 0), (0, 1), (0, 0))
    n2 = ((0, 1), (0, 0), (1, 0))
    cases.append(
        check_case(
            2,
            3,
            [m1, m2],
            [n1, n2, coordinate_form(3, 2, 0, 0), coordinate_form(3, 2, 0, 1)],
        )
    )

    # (3,3): including the identity form already prevents a nonzero full
    # factor slice.  Add independent forms to obtain codimensions two/four.
    identity3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    shift3 = ((0, 1, 0), (0, 0, 1), (1, 0, 0))
    cases.append(
        check_case(
            3,
            3,
            [identity3, shift3],
            [
                identity3,
                coordinate_form(3, 3, 0, 0),
                coordinate_form(3, 3, 0, 1),
                coordinate_form(3, 3, 1, 0),
            ],
        )
    )

    for row in cases:
        print(row)


if __name__ == "__main__":
    main()
