"""Exact linear-algebra helpers for positive path weights.

These routines depend only on integer count vectors, not on the rank of an
algebra or on QPA objects.  Rank-specific grading code may build support
patterns and use this module as the common solver boundary.
"""

from __future__ import annotations

import itertools
import math
from functools import lru_cache, reduce
from typing import Any, Iterable, Sequence

from sympy import Matrix, ilcm


CountVector = tuple[int, ...]
RelationSupport = tuple[CountVector, ...]
SupportPattern = tuple[RelationSupport, ...]
Rref = tuple[tuple[Any, ...], ...]


def equation_rref(
    support_pattern: Iterable[Sequence[Sequence[int]]],
    arrow_count: int,
) -> Rref:
    """Row-reduce the equations requiring equal weight within each support."""

    if arrow_count <= 0:
        raise ValueError("arrow_count must be positive")
    rows = []
    for support in support_pattern:
        if not support:
            continue
        if any(len(vector) != arrow_count for vector in support):
            raise ValueError("support vectors must match arrow_count")
        base = support[0]
        for vector in support[1:]:
            difference = tuple(
                vector[index] - base[index] for index in range(arrow_count)
            )
            if any(difference):
                rows.append(difference)
    if not rows:
        return ()
    reduced, _pivots = Matrix(rows).rref()
    return tuple(
        tuple(value for value in reduced.row(index))
        for index in range(reduced.rows)
        if any(reduced.row(index))
    )


@lru_cache(maxsize=None)
def positive_integral_weight(
    rref: Rref,
    arrow_count: int,
) -> tuple[int, ...] | None:
    """Find a strictly positive primitive integral solution of ``rref*w=0``."""

    if arrow_count <= 0:
        raise ValueError("arrow_count must be positive")
    if any(len(row) != arrow_count for row in rref):
        raise ValueError("RREF rows must match arrow_count")

    coefficient_rows = [list(row) for row in rref]
    right_hand_side = [0] * len(coefficient_rows)
    coefficient_rows.append([1] * arrow_count)
    right_hand_side.append(1)
    coefficient_matrix = Matrix(coefficient_rows)
    augmented = coefficient_matrix.row_join(Matrix(right_hand_side))
    rank = coefficient_matrix.rank()
    if augmented.rank() != rank:
        return None

    independent_rows = coefficient_matrix.T.rref()[1]
    equations = Matrix([coefficient_rows[index] for index in independent_rows])
    constants = Matrix([right_hand_side[index] for index in independent_rows])
    vertices = set()
    for zero_coordinates in itertools.combinations(
        range(arrow_count), arrow_count - rank
    ):
        rows = [list(equations.row(index)) for index in range(equations.rows)]
        values = list(constants)
        for coordinate in zero_coordinates:
            row = [0] * arrow_count
            row[coordinate] = 1
            rows.append(row)
            values.append(0)
        square = Matrix(rows)
        if square.rank() != arrow_count:
            continue
        solution = tuple(square.inv() * Matrix(values))
        if all(value >= 0 for value in solution):
            vertices.add(solution)
    if not vertices or any(
        all(vertex[index] == 0 for vertex in vertices) for index in range(arrow_count)
    ):
        return None

    rationals = [
        sum(vertex[index] for vertex in vertices) for index in range(arrow_count)
    ]
    common_denominator = 1
    for value in rationals:
        common_denominator = ilcm(common_denominator, int(value.q))
    integers = [int(value * common_denominator) for value in rationals]
    divisor = reduce(math.gcd, integers)
    primitive = tuple(value // divisor for value in integers)
    if not all(value > 0 for value in primitive):
        raise RuntimeError("positive-weight construction produced a zero coordinate")
    if not all(
        sum(
            coefficient * value
            for coefficient, value in zip(row, primitive, strict=True)
        )
        == 0
        for row in rref
    ):
        raise RuntimeError("positive-weight construction failed its equations")
    return primitive
