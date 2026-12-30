#!/usr/bin/env python3
"""Verify the parity-cover compiler lattice and its smallest Green obstruction."""

from __future__ import annotations

import json
from functools import lru_cache
from itertools import product

import sympy as sp


SIZE = 6
MatrixTuple = tuple[tuple[int, ...], ...]

C = sp.Matrix(
    [
        [1, 0, 1, 2, 1, 1],
        [0, 1, 2, 2, 0, 0],
        [1, 1, 1, 1, 0, 0],
        [2, 1, 1, 1, 0, 1],
        [2, 0, 0, 0, 1, 2],
        [1, 0, 0, 1, 1, 1],
    ]
)


def rows(matrix: sp.Matrix) -> list[list[int]]:
    return [
        [int(matrix[row, column]) for column in range(matrix.cols)]
        for row in range(matrix.rows)
    ]


def paired_sectors(matrix: sp.Matrix) -> tuple[sp.Matrix, sp.Matrix]:
    half = matrix.rows // 2
    parallel = matrix[:half, :half]
    crossed = matrix[:half, half:]
    assert matrix[half:, :half] == crossed
    assert matrix[half:, half:] == parallel
    return parallel + crossed, parallel - crossed


def det3(matrix: tuple[tuple[int, ...], ...]) -> int:
    a, b, c = matrix[0]
    d, e, f = matrix[1]
    g, h, i = matrix[2]
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def add_twice3(
    matrix: tuple[tuple[int, ...], ...], values: tuple[int, ...]
) -> tuple[tuple[int, ...], ...]:
    return tuple(
        tuple(matrix[row][column] + 2 * values[3 * row + column] for column in range(3))
        for row in range(3)
    )


def cap_one_unsigned_targets() -> list[MatrixTuple]:
    invariant = ((3, 1, 2), (2, 1, 2), (2, 1, 1))
    anti_invariant = ((-1, -1, 0), (-2, 1, 2), (0, 1, 1))
    targets = set()
    for total_values in product((0, 1), repeat=9):
        if det3(add_twice3(invariant, total_values)) != 1:
            continue
        difference_choices = [range(-value, value + 1, 2) for value in total_values]
        for difference_values in product(*difference_choices):
            if det3(add_twice3(anti_invariant, difference_values)) != 1:
                continue
            parallel_values = tuple(
                (total + difference) // 2
                for total, difference in zip(
                    total_values, difference_values, strict=True
                )
            )
            crossed_values = tuple(
                (total - difference) // 2
                for total, difference in zip(
                    total_values, difference_values, strict=True
                )
            )
            target_rows = []
            for row in range(SIZE):
                target_row = []
                for column in range(SIZE):
                    if row < 3 and column < 3:
                        extra = parallel_values[3 * row + column]
                    elif row < 3:
                        extra = crossed_values[3 * row + column - 3]
                    elif column < 3:
                        extra = crossed_values[3 * (row - 3) + column]
                    else:
                        extra = parallel_values[3 * (row - 3) + column - 3]
                    target_row.append(int(C[row, column]) + 2 * extra)
                target_rows.append(tuple(target_row))
            targets.add(tuple(target_rows))
    return sorted(targets, key=lambda matrix: sum(map(sum, matrix)))


def parity_matrices(target: MatrixTuple) -> tuple[MatrixTuple, MatrixTuple]:
    odd = tuple(
        tuple(
            (target[row][column] - C_TUPLE[row][column]) // 2 for column in range(SIZE)
        )
        for row in range(SIZE)
    )
    even = tuple(
        tuple(C_TUPLE[row][column] + odd[row][column] for column in range(SIZE))
        for row in range(SIZE)
    )
    return even, odd


def forced_odd_loop_vertices(target: MatrixTuple) -> list[int]:
    """Return vertices where the cap-one parity data forces a Gabriel loop."""
    even, odd = parity_matrices(target)
    forced = []
    for vertex in range(SIZE):
        # Here diag(C)=1.  Thus odd[v,v]=1 gives one odd radical generator,
        # while even[v,v]=2 gives one even radical generator.  Their mixed
        # local products vanish by nilpotence.  The condition below rules out
        # every external odd two-step return through a distinct vertex.
        if odd[vertex][vertex] != 1:
            continue
        has_external_odd_return = any(
            odd[vertex][middle] * even[middle][vertex]
            + even[vertex][middle] * odd[middle][vertex]
            > 0
            for middle in range(SIZE)
            if middle != vertex
        )
        if not has_external_odd_return:
            forced.append(vertex)
    return forced


IDENTITY: MatrixTuple = tuple(
    tuple(int(row == column) for column in range(SIZE)) for row in range(SIZE)
)
C_TUPLE: MatrixTuple = tuple(
    tuple(int(C[row, column]) for column in range(SIZE)) for row in range(SIZE)
)


def subtract_column(
    matrix: MatrixTuple, source: int, target: int, sign: int
) -> MatrixTuple:
    return tuple(
        tuple(
            matrix[row][column]
            - (sign * matrix[row][source] if column == target else 0)
            for column in range(SIZE)
        )
        for row in range(SIZE)
    )


def nonnegative(matrix: MatrixTuple) -> bool:
    return all(value >= 0 for row in matrix for value in row)


def compatible(unsigned: MatrixTuple, signed: MatrixTuple) -> bool:
    return all(
        abs(signed[row][column]) <= unsigned[row][column]
        and (signed[row][column] - unsigned[row][column]) % 2 == 0
        for row in range(SIZE)
        for column in range(SIZE)
    )


@lru_cache(maxsize=None)
def has_simultaneous_green_word(unsigned: MatrixTuple, signed: MatrixTuple) -> bool:
    if unsigned == IDENTITY:
        return signed == IDENTITY
    candidates = []
    for source in range(SIZE):
        for target in range(SIZE):
            if source == target:
                continue
            previous_unsigned = subtract_column(unsigned, source, target, 1)
            if not nonnegative(previous_unsigned):
                continue
            for sign in (1, -1):
                previous_signed = subtract_column(signed, source, target, sign)
                if compatible(previous_unsigned, previous_signed):
                    candidates.append((previous_unsigned, previous_signed))
    return any(has_simultaneous_green_word(*candidate) for candidate in candidates)


def verify() -> dict[str, object]:
    odd = sp.zeros(SIZE)
    for row, column in (
        (0, 2),
        (1, 1),
        (1, 5),
        (2, 5),
        (3, 5),
        (4, 2),
        (4, 4),
        (5, 2),
    ):
        odd[row, column] = 1
    even = C + odd
    unsigned = even + odd
    assert even - odd == C
    assert sum(unsigned) == 46

    signed_plus, signed_minus = paired_sectors(C)
    unsigned_plus, unsigned_minus = paired_sectors(unsigned)
    assert signed_plus.det() == signed_minus.det() == -1
    assert unsigned_plus.det() == unsigned_minus.det() == 1

    cover = even.row_join(odd).col_join(odd.row_join(even))
    assert cover.det() == 1
    assert sum(cover) == 92
    parity_plus, parity_minus = paired_sectors(cover)
    assert parity_plus == unsigned
    assert parity_minus == C

    representatives = [0, 1, 2, 6, 7, 8]
    partners = [3, 4, 5, 9, 10, 11]
    order = representatives + partners
    q_ordered_cover = cover.extract(order, order)
    q_plus, q_minus = paired_sectors(q_ordered_cover)
    assert q_plus.det() == q_minus.det() == -1

    cap_one_targets = cap_one_unsigned_targets()
    assert len(cap_one_targets) == 135
    euler_diagonal_one_targets = []
    for target in cap_one_targets:
        target_matrix = sp.Matrix(target)
        if list(target_matrix.inv().T.diagonal()) == [1] * SIZE:
            euler_diagonal_one_targets.append(target)
    assert (
        tuple(tuple(int(value) for value in row) for row in rows(unsigned))
        == (euler_diagonal_one_targets[0])
    )
    forced_loop_targets = [
        target for target in cap_one_targets if forced_odd_loop_vertices(target)
    ]
    preferred_target = tuple(
        tuple(int(value) for value in row) for row in rows(unsigned)
    )
    assert forced_odd_loop_vertices(preferred_target) == [1, 4]
    assert len(forced_loop_targets) == 10
    assert all(
        forced_odd_loop_vertices(target) == [1, 4]
        for target in euler_diagonal_one_targets
    )
    simultaneous = [
        target
        for target in cap_one_targets
        if has_simultaneous_green_word(target, C_TUPLE)
    ]
    assert not simultaneous

    return {
        "signed_cartan": rows(C),
        "preferred_unsigned_cartan": rows(unsigned),
        "unsigned_dimension": int(sum(unsigned)),
        "unsigned_euler_diagonal": [
            int(value) for value in unsigned.inv().T.diagonal()
        ],
        "signed_q_sector_determinants": [
            int(signed_plus.det()),
            int(signed_minus.det()),
        ],
        "unsigned_q_sector_determinants": [
            int(unsigned_plus.det()),
            int(unsigned_minus.det()),
        ],
        "odd_path_matrix": rows(odd),
        "parity_cover_rank": 12,
        "parity_cover_dimension": int(sum(cover)),
        "parity_cover_determinant": int(cover.det()),
        "parity_cover_q_sector_determinants": [int(q_plus.det()), int(q_minus.det())],
        "cap_one_unsigned_targets": len(cap_one_targets),
        "minimum_cap_one_unsigned_dimension": min(
            sum(map(sum, target)) for target in cap_one_targets
        ),
        "cap_one_euler_diagonal_one_targets": len(euler_diagonal_one_targets),
        "cap_one_forced_loop_targets": len(forced_loop_targets),
        "cap_one_loop_screen_survivors": len(cap_one_targets)
        - len(forced_loop_targets),
        "preferred_forced_odd_loop_vertices": forced_odd_loop_vertices(
            preferred_target
        ),
        "smallest_euler_diagonal_one_target": (
            [list(row) for row in euler_diagonal_one_targets[0]]
            if euler_diagonal_one_targets
            else None
        ),
        "cap_one_simultaneous_green_words": len(simultaneous),
        "reverse_factor_states": has_simultaneous_green_word.cache_info().currsize,
    }


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
