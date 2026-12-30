"""Exact type-A ORT contractions for a four-line square.

The four maximal lines are obtained by joining two ``rows`` and two
``columns`` along a common path.  A state is a compatible quadruple of
quotient-closed type-A line states.  The kept-set grading counts each
interval module once, including intervals in the shared boundaries.

This module contains the generic contraction used by double-fork and
adjacent-square experiments.  Algebra-specific boundary choices belong in
the calling experiment.
"""

from __future__ import annotations

from collections import defaultdict
from functools import cache
from itertools import permutations, product
from typing import Iterable, Sequence

from subcat.ort_linear_a import ort_slots, sink_first_order, sorting_positions


Polynomial = tuple[int, ...]
Path = tuple[str, ...]
State = frozenset[Path]
BoundaryLine = tuple[Path, str]


def four_arm_double_fork_boundaries(
    a: int, b: int, c: int, d: int
) -> tuple[tuple[BoundaryLine, BoundaryLine], tuple[BoundaryLine, BoundaryLine]]:
    """Return the four ORT boundary lines of the equioriented double fork.

    The arm lengths ``(a,b,c,d)`` belong to endpoints ``(2,3,4,5)``;
    total reversal sends them to ``(d,c,b,a)``.
    """

    row_2 = tuple([f"x{i}" for i in range(a, 0, -1)] + ["2", "v", "w"])
    row_3 = tuple([f"z{i}" for i in range(b, 0, -1)] + ["3", "v", "w"])
    column_5 = tuple(["v", "w", "5"] + [f"y{i}" for i in range(1, d + 1)])
    column_4 = tuple(["v", "w", "4"] + [f"t{i}" for i in range(1, c + 1)])
    rows = (
        (row_2, "R" * (a + 2)),
        (row_3, "L" * (b + 1) + "R"),
    )
    columns = (
        (column_5, "R" * (d + 2)),
        (column_4, "R" + "L" * (c + 1)),
    )
    return rows, columns


def poly_trim(poly: Iterable[int]) -> Polynomial:
    answer = list(poly)
    while answer and answer[-1] == 0:
        answer.pop()
    return tuple(answer)


def poly_add(left: Polynomial, right: Polynomial) -> Polynomial:
    size = max(len(left), len(right))
    return poly_trim(
        (left[index] if index < len(left) else 0)
        + (right[index] if index < len(right) else 0)
        for index in range(size)
    )


def poly_sub(left: Polynomial, right: Polynomial) -> Polynomial:
    return poly_add(left, tuple(-coefficient for coefficient in right))


def poly_mul(left: Polynomial, right: Polynomial) -> Polynomial:
    if not left or not right:
        return ()
    answer = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            answer[i + j] += a * b
    return poly_trim(answer)


def poly_shift(poly: Polynomial, amount: int) -> Polynomial:
    return () if not poly else (0,) * amount + poly


def poly_exact_div(numerator: Polynomial, denominator: Polynomial) -> Polynomial:
    """Divide two integral polynomials, asserting zero integral remainder."""

    if not denominator:
        raise ZeroDivisionError("zero polynomial")
    remainder = list(poly_trim(numerator))
    denominator = poly_trim(denominator)
    if not remainder:
        return ()
    quotient = [0] * max(1, len(remainder) - len(denominator) + 1)
    while remainder and len(remainder) >= len(denominator):
        lead = remainder[-1]
        divisor = denominator[-1]
        if lead % divisor:
            raise AssertionError("polynomial quotient is not integral")
        coefficient = lead // divisor
        offset = len(remainder) - len(denominator)
        quotient[offset] += coefficient
        for index, value in enumerate(denominator):
            remainder[offset + index] -= coefficient * value
        while remainder and remainder[-1] == 0:
            remainder.pop()
    if remainder:
        raise AssertionError("polynomial division has nonzero remainder")
    return poly_trim(quotient)


def q_integer(size: int) -> Polynomial:
    return (1,) * size


def q_factorial(size: int) -> Polynomial:
    answer = (1,)
    for width in range(1, size + 1):
        answer = poly_mul(answer, q_integer(width))
    return answer


def canon_path(vertices: Sequence[str]) -> Path:
    path = tuple(vertices)
    reverse = tuple(reversed(path))
    return min(path, reverse)


@cache
def interval_keys(vertices: Path) -> frozenset[Path]:
    return frozenset(
        canon_path(vertices[left:right])
        for left in range(len(vertices))
        for right in range(left + 1, len(vertices) + 1)
    )


@cache
def closed_codes(size: int, orientation: str) -> tuple[frozenset[tuple[int, int]], ...]:
    c_order = sink_first_order(size, orientation)
    slots = ort_slots(size, c_order)
    answer = []
    for permutation in permutations(range(1, size + 2)):
        fired = sorting_positions(permutation, c_order)
        answer.append(
            frozenset(root for position, root in slots.items() if position not in fired)
        )
    if len(answer) != len(set(answer)):
        raise AssertionError("ORT labels did not give distinct closed systems")
    return tuple(answer)


@cache
def line_family(vertices: Path, orientation: str) -> tuple[State, ...]:
    answer = tuple(
        frozenset(canon_path(vertices[left - 1 : right]) for left, right in code)
        for code in closed_codes(len(vertices), orientation)
    )
    if len(answer) != len(set(answer)):
        raise AssertionError("path labels collided inside a type-A line")
    return answer


def restrict_state(state: State, vertices: Sequence[str]) -> State:
    return state & interval_keys(tuple(vertices))


def _overlap_kernel(
    full_vertices: Path,
    orientation: str,
    row_vertices: Path,
    column_vertices: Path,
) -> dict[tuple[State, State], Polynomial]:
    answer: defaultdict[tuple[State, State], Polynomial] = defaultdict(tuple)
    for state in line_family(full_vertices, orientation):
        row_state = restrict_state(state, row_vertices)
        column_state = restrict_state(state, column_vertices)
        boundary = row_state | column_state
        key = (row_state, column_state)
        answer[key] = poly_add(
            answer[key], poly_shift((1,), len(state - boundary))
        )
    return dict(answer)


def joint_square_profile(
    rows: Sequence[BoundaryLine],
    columns: Sequence[BoundaryLine],
    common: Path,
) -> tuple[Polynomial, int]:
    """Return the exact kept-set profile and compatible boundary-tuple count."""

    if len(rows) != 2 or len(columns) != 2:
        raise ValueError("a joint square has exactly two rows and two columns")
    row_groups = []
    column_groups = []
    for vertices, orientation in rows:
        grouped: defaultdict[State, list[State]] = defaultdict(list)
        for state in line_family(vertices, orientation):
            grouped[restrict_state(state, common)].append(state)
        row_groups.append(grouped)
    for vertices, orientation in columns:
        grouped = defaultdict(list)
        for state in line_family(vertices, orientation):
            grouped[restrict_state(state, common)].append(state)
        column_groups.append(grouped)

    kernels = {}
    for row, (row_vertices, row_word) in enumerate(rows):
        for column, (column_vertices, column_word) in enumerate(columns):
            kernels[row, column] = _overlap_kernel(
                row_vertices + column_vertices[len(common) :],
                row_word + column_word[len(common) - 1 :],
                row_vertices,
                column_vertices,
            )

    profile: Polynomial = ()
    compatible = 0
    for common_state in row_groups[0]:
        for row0, row1, column0, column1 in product(
            row_groups[0][common_state],
            row_groups[1][common_state],
            column_groups[0][common_state],
            column_groups[1][common_state],
        ):
            factors = (
                kernels[0, 0].get((row0, column0), ()),
                kernels[0, 1].get((row0, column1), ()),
                kernels[1, 0].get((row1, column0), ()),
                kernels[1, 1].get((row1, column1), ()),
            )
            if any(not factor for factor in factors):
                continue
            compatible += 1
            weight = (1,)
            for factor in factors:
                weight = poly_mul(weight, factor)
            boundary_union = row0 | row1 | column0 | column1
            weight = poly_shift(weight, len(boundary_union))
            profile = poly_add(profile, weight)
    return profile, compatible


def _overlap_kernel_at_one(
    full_vertices: Path,
    orientation: str,
    row_vertices: Path,
    column_vertices: Path,
) -> dict[tuple[State, State], int]:
    answer: defaultdict[tuple[State, State], int] = defaultdict(int)
    for state in line_family(full_vertices, orientation):
        answer[
            restrict_state(state, row_vertices),
            restrict_state(state, column_vertices),
        ] += 1
    return dict(answer)


def joint_square_count_at_one(
    rows: Sequence[BoundaryLine],
    columns: Sequence[BoundaryLine],
    common: Path,
) -> int:
    """Evaluate the contraction at q=1 using a factorized four-cycle sum."""

    row_groups = []
    column_groups = []
    for vertices, orientation in rows:
        grouped: defaultdict[State, list[State]] = defaultdict(list)
        for state in line_family(vertices, orientation):
            grouped[restrict_state(state, common)].append(state)
        row_groups.append(grouped)
    for vertices, orientation in columns:
        grouped = defaultdict(list)
        for state in line_family(vertices, orientation):
            grouped[restrict_state(state, common)].append(state)
        column_groups.append(grouped)

    kernels = {}
    for row, (row_vertices, row_word) in enumerate(rows):
        for column, (column_vertices, column_word) in enumerate(columns):
            kernels[row, column] = _overlap_kernel_at_one(
                row_vertices + column_vertices[len(common) :],
                row_word + column_word[len(common) - 1 :],
                row_vertices,
                column_vertices,
            )

    answer = 0
    for common_state in row_groups[0]:
        for column0 in column_groups[0][common_state]:
            for column1 in column_groups[1][common_state]:
                first = sum(
                    kernels[0, 0].get((row, column0), 0)
                    * kernels[0, 1].get((row, column1), 0)
                    for row in row_groups[0][common_state]
                )
                second = sum(
                    kernels[1, 0].get((row, column0), 0)
                    * kernels[1, 1].get((row, column1), 0)
                    for row in row_groups[1][common_state]
                )
                answer += first * second
    return answer


def poly_evaluate(poly: Polynomial, value: int) -> int:
    answer = 0
    for coefficient in reversed(poly):
        answer = answer * value + coefficient
    return answer


def joint_square_evaluations(
    rows: Sequence[BoundaryLine],
    columns: Sequence[BoundaryLine],
    common: Path,
    values: Sequence[int],
) -> dict[int, int]:
    """Evaluate the profile at several integer q-values by four-cycle factoring.

    This avoids forming the global polynomial and reuses the four graded line
    kernels for every requested value.
    """

    row_groups = []
    column_groups = []
    for vertices, orientation in rows:
        grouped: defaultdict[State, list[State]] = defaultdict(list)
        for state in line_family(vertices, orientation):
            grouped[restrict_state(state, common)].append(state)
        row_groups.append(grouped)
    for vertices, orientation in columns:
        grouped = defaultdict(list)
        for state in line_family(vertices, orientation):
            grouped[restrict_state(state, common)].append(state)
        column_groups.append(grouped)

    polynomial_kernels = {}
    for row, (row_vertices, row_word) in enumerate(rows):
        for column, (column_vertices, column_word) in enumerate(columns):
            polynomial_kernels[row, column] = _overlap_kernel(
                row_vertices + column_vertices[len(common) :],
                row_word + column_word[len(common) - 1 :],
                row_vertices,
                column_vertices,
            )

    answers = {}
    for value in values:
        kernels = {
            key: {boundary: poly_evaluate(poly, value) for boundary, poly in kernel.items()}
            for key, kernel in polynomial_kernels.items()
        }
        answer = 0
        for common_state in row_groups[0]:
            for column0 in column_groups[0][common_state]:
                for column1 in column_groups[1][common_state]:
                    first = sum(
                        value ** len(row - common_state)
                        * kernels[0, 0].get((row, column0), 0)
                        * kernels[0, 1].get((row, column1), 0)
                        for row in row_groups[0][common_state]
                    )
                    second = sum(
                        value ** len(row - common_state)
                        * kernels[1, 0].get((row, column0), 0)
                        * kernels[1, 1].get((row, column1), 0)
                        for row in row_groups[1][common_state]
                    )
                    boundary_degree = (
                        len(common_state)
                        + len(column0 - common_state)
                        + len(column1 - common_state)
                    )
                    answer += value**boundary_degree * first * second
        answers[value] = answer
    return answers
