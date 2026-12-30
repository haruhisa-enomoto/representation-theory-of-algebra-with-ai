#!/usr/bin/env python3
"""Exact certificate for arbitrary-phase Newton degree-four cap positivity.

Run from the repository root:

    bash tools/uv-run python \
      experiments/type-a-pretorsion-combinatorics/rank_four_degree_four_newton.py
"""

from __future__ import annotations

import json
import platform
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb

from subcat.type_a_rank_four import (
    rank_four_contracted_cross_kernel,
    rank_four_defect_cross,
)


COMMAND = (
    "bash tools/uv-run python "
    "experiments/type-a-pretorsion-combinatorics/"
    "rank_four_degree_four_newton.py"
)


def cap_word(length: int) -> tuple[int, ...]:
    deviation = (1,) * 2 + (-1,) * (length - 4) + (1,) * 2
    return tuple(
        (-1) ** (position + 1) * sign
        for position, sign in enumerate(deviation)
    )


@lru_cache(maxsize=None)
def cap_newton(left: int, right: int, parity: int, order: int) -> int:
    values = [
        rank_four_defect_cross(
            cap_word(4 + parity + 2 * half_length), left, right
        )
        for half_length in range(7)
    ]
    for _ in range(order):
        values = [later - earlier for earlier, later in zip(values, values[1:])]
    return values[0]


def cap_degree_four(left: int, right: int, length: int) -> int:
    parity = 1 if length % 2 else 2
    offset = (length - 4 - parity) // 2
    return (
        cap_newton(left, right, parity, 4)
        + offset * cap_newton(left, right, parity, 5)
        + offset * (offset - 1) // 2 * cap_newton(
            left, right, parity, 6
        )
    )


def mandatory_value(
    weights: dict[tuple[int, ...], int],
    group_signs: tuple[int, ...],
    base_tokens: tuple[tuple[int, int], ...],
) -> int:
    """Contract selections with four groups mandatory and base tokens fixed."""
    tokens: list[tuple[str, tuple[int, ...]]] = []
    grouped: dict[int, list[int]] = {state: [] for state in range(5)}
    for state, sign in base_tokens:
        grouped[state].append(sign)
    for state in range(5):
        tokens.extend(("base", (sign,)) for sign in grouped[state])
        if state < 4:
            sign = group_signs[state]
            tokens.append(("group", (sign, -sign)))

    counts: dict[tuple[int, ...], int] = {(): 1}
    for kind, letters in tokens:
        choices = (
            (letters,)
            if kind == "base"
            else ((letters[0],), (letters[1],), letters)
        )
        updated: dict[tuple[int, ...], int] = {}
        for pattern, multiplicity in counts.items():
            for selected in choices:
                extended = pattern + selected
                if len(extended) <= 6:
                    updated[extended] = (
                        updated.get(extended, 0) + multiplicity
                    )
        counts = updated
    return sum(
        weights.get(pattern, 0) * multiplicity
        for pattern, multiplicity in counts.items()
    )


def reduced_profile(
    left: int,
    right: int,
    last: int,
    group_signs: tuple[int, ...],
    base_signs: tuple[int, ...],
) -> tuple[int, tuple[int, ...], dict[tuple[int, int], int]]:
    weights = rank_four_contracted_cross_kernel(left, right, 1, last)
    constant = mandatory_value(weights, group_signs, ())
    linear = tuple(
        mandatory_value(
            weights, group_signs, ((state, base_signs[state]),)
        )
        for state in range(5)
    )
    quadratic = {}
    for first_state in range(5):
        for second_state in range(first_state, 5):
            quadratic[first_state, second_state] = mandatory_value(
                weights,
                group_signs,
                (
                    (first_state, base_signs[first_state]),
                    (second_state, base_signs[second_state]),
                ),
            )
    return constant, linear, quadratic


def gap(
    profile: tuple[int, tuple[int, ...], dict[tuple[int, int], int]],
    left: int,
    right: int,
    counts: tuple[int, ...],
) -> int:
    constant, linear, quadratic = profile
    value = constant + sum(
        count * coefficient
        for count, coefficient in zip(counts, linear, strict=True)
    )
    for first in range(5):
        value += comb(counts[first], 2) * quadratic[first, first]
        for second in range(first + 1, 5):
            value += (
                counts[first]
                * counts[second]
                * quadratic[first, second]
            )
    return value - cap_degree_four(left, right, sum(counts))


def determinant(matrix: list[list[int]]) -> Fraction:
    work = [list(map(Fraction, row)) for row in matrix]
    value = Fraction(1)
    for column in range(len(work)):
        pivot = next(
            (
                row
                for row in range(column, len(work))
                if work[row][column]
            ),
            None,
        )
        if pivot is None:
            return Fraction()
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            value = -value
        pivot_value = work[column][column]
        value *= pivot_value
        for entry in range(column, len(work)):
            work[column][entry] /= pivot_value
        for row in range(column + 1, len(work)):
            factor = work[row][column]
            for entry in range(column, len(work)):
                work[row][entry] -= factor * work[column][entry]
    return value


@lru_cache(maxsize=None)
def inverse_submatrix(
    flat_hessian: tuple[int, ...], active: tuple[int, ...]
) -> tuple[tuple[Fraction, ...], ...]:
    matrix = [
        [Fraction(flat_hessian[5 * first + second]) for second in active]
        + [Fraction(first == second) for second in active]
        for first in active
    ]
    rank = len(active)
    for column in range(rank):
        pivot = next(
            row
            for row in range(column, rank)
            if matrix[row][column]
        )
        matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
        pivot_value = matrix[column][column]
        matrix[column] = [value / pivot_value for value in matrix[column]]
        for row in range(rank):
            if row == column:
                continue
            factor = matrix[row][column]
            matrix[row] = [
                value - factor * pivot_entry
                for value, pivot_entry in zip(
                    matrix[row], matrix[column], strict=True
                )
            ]
    return tuple(tuple(row[rank:]) for row in matrix)


def hessian_and_first_values(
    profile: tuple[int, tuple[int, ...], dict[tuple[int, int], int]],
    left: int,
    right: int,
    residue: tuple[int, ...],
) -> tuple[tuple[tuple[int, ...], ...], int, tuple[int, ...]]:
    base = gap(profile, left, right, residue)
    first_values = []
    for index in range(5):
        shifted = list(residue)
        shifted[index] += 2
        first_values.append(gap(profile, left, right, tuple(shifted)))
    hessian = [[0] * 5 for _ in range(5)]
    for first in range(5):
        shifted = list(residue)
        shifted[first] += 4
        hessian[first][first] = (
            gap(profile, left, right, tuple(shifted))
            - 2 * first_values[first]
            + base
        )
        for second in range(first + 1, 5):
            shifted = list(residue)
            shifted[first] += 2
            shifted[second] += 2
            value = (
                gap(profile, left, right, tuple(shifted))
                - first_values[first]
                - first_values[second]
                + base
            )
            hessian[first][second] = hessian[second][first] = value
    return tuple(map(tuple, hessian)), base, tuple(first_values)


def exact_orthant_minimum(
    hessian: tuple[tuple[int, ...], ...],
    base: int,
    first_values: tuple[int, ...],
) -> tuple[Fraction, tuple[Fraction, ...]]:
    flat = tuple(value for row in hessian for value in row)
    doubled_gradient = tuple(
        2 * (first_values[index] - base) - hessian[index][index]
        for index in range(5)
    )
    for mask in range(1 << 5):
        active = tuple(index for index in range(5) if mask >> index & 1)
        doubled_point = [Fraction() for _ in range(5)]
        if active:
            inverse = inverse_submatrix(flat, active)
            for row, index in enumerate(active):
                doubled_point[index] = -sum(
                    inverse[row][column] * doubled_gradient[other]
                    for column, other in enumerate(active)
                )
            if any(doubled_point[index] < 0 for index in active):
                continue
        inactive = tuple(
            index for index in range(5) if not (mask >> index & 1)
        )
        if any(
            doubled_gradient[index]
            + sum(
                hessian[index][other] * doubled_point[other]
                for other in active
            )
            < 0
            for index in inactive
        ):
            continue
        minimum = Fraction(
            8 * base
            + sum(
                doubled_gradient[index] * doubled_point[index]
                for index in active
            ),
            8,
        )
        return minimum, tuple(value / 2 for value in doubled_point)
    raise AssertionError("positive-definite orthant problem has no KKT point")


def fraction_text(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def serialized_witness(value):
    if isinstance(value, Fraction):
        return fraction_text(value)
    if isinstance(value, tuple):
        return [serialized_witness(entry) for entry in value]
    return value


def verify_kernel_symmetries() -> int:
    checks = 0
    for left, right in ((1, 1), (1, 2), (2, 1), (2, 2)):
        for first, last in product((-1, 1), repeat=2):
            weights = rank_four_contracted_cross_kernel(
                left, right, first, last
            )
            complemented = rank_four_contracted_cross_kernel(
                left, right, -first, -last
            )
            reversed_weights = rank_four_contracted_cross_kernel(
                right, left, last, first
            )
            for pattern, value in weights.items():
                assert value == complemented[tuple(-sign for sign in pattern)]
                assert value == reversed_weights[pattern[::-1]]
                checks += 2
    return checks


def main() -> None:
    symmetry_checks = verify_kernel_symmetries()
    profiles = 0
    residue_chambers = 0
    neighbor_checks = 0
    unique_hessians: set[tuple[int, ...]] = set()
    leading_minor_checks = 0
    minimum_shifted_leading_minor: Fraction | None = None
    global_orthant_minimum: Fraction | None = None
    orthant_witness = None
    global_lattice_minimum: int | None = None
    lattice_witness = None

    for left, right in ((1, 1), (1, 2), (2, 2)):
        for last in (-1, 1):
            for group_signs in product((-1, 1), repeat=4):
                for base_signs in product((-1, 1), repeat=5):
                    current_profile = reduced_profile(
                        left, right, last, group_signs, base_signs
                    )
                    profiles += 1
                    for residue in product((0, 1), repeat=5):
                        residue_chambers += 1
                        hessian, base, first_values = hessian_and_first_values(
                            current_profile, left, right, residue
                        )
                        flat_hessian = tuple(
                            value for row in hessian for value in row
                        )
                        if flat_hessian not in unique_hessians:
                            unique_hessians.add(flat_hessian)
                            shifted = [
                                [
                                    hessian[first][second]
                                    - (100 if first == second else 0)
                                    for second in range(5)
                                ]
                                for first in range(5)
                            ]
                            for size in range(1, 6):
                                minor = determinant(
                                    [row[:size] for row in shifted[:size]]
                                )
                                assert minor > 0
                                leading_minor_checks += 1
                                if (
                                    minimum_shifted_leading_minor is None
                                    or minor < minimum_shifted_leading_minor
                                ):
                                    minimum_shifted_leading_minor = minor

                        minimum, point = exact_orthant_minimum(
                            hessian, base, first_values
                        )
                        assert minimum >= Fraction(-33, 2)
                        if (
                            global_orthant_minimum is None
                            or minimum < global_orthant_minimum
                        ):
                            global_orthant_minimum = minimum
                            orthant_witness = (
                                (left, right),
                                last,
                                group_signs,
                                base_signs,
                                residue,
                                point,
                            )

                        neighbors = []
                        for coordinate in point:
                            floor_value = (
                                coordinate.numerator // coordinate.denominator
                            )
                            ceil_value = -(
                                (-coordinate.numerator)
                                // coordinate.denominator
                            )
                            neighbors.append(
                                tuple(sorted({floor_value, ceil_value}))
                            )
                        for lattice_point in product(*neighbors):
                            assert all(value >= 0 for value in lattice_point)
                            counts = tuple(
                                residue[index] + 2 * lattice_point[index]
                                for index in range(5)
                            )
                            value = gap(
                                current_profile, left, right, counts
                            )
                            assert value >= 0
                            neighbor_checks += 1
                            if (
                                global_lattice_minimum is None
                                or value < global_lattice_minimum
                            ):
                                global_lattice_minimum = value
                                lattice_witness = (
                                    (left, right),
                                    last,
                                    group_signs,
                                    base_signs,
                                    residue,
                                    lattice_point,
                                )

    assert profiles == 3072
    assert residue_chambers == 98304
    assert len(unique_hessians) == 48
    assert global_orthant_minimum == Fraction(-33, 2)
    assert global_lattice_minimum == 0
    payload = {
        "name": "rank_four_degree_four_newton_v1",
        "date": "2026-08-13",
        "agent": "codex",
        "command": COMMAND,
        "python": platform.python_version(),
        "kernel_symmetry_checks": symmetry_checks,
        "reduced_profiles": profiles,
        "parity_residue_chambers": residue_chambers,
        "unique_hessians": len(unique_hessians),
        "hessian_lower_bound": 100,
        "shifted_leading_principal_minor_checks": leading_minor_checks,
        "minimum_shifted_leading_principal_minor": fraction_text(
            minimum_shifted_leading_minor
        ),
        "exact_orthant_minimum": fraction_text(global_orthant_minimum),
        "orthant_witness": serialized_witness(orthant_witness),
        "lattice_neighbor_checks": neighbor_checks,
        "exact_lattice_minimum": global_lattice_minimum,
        "lattice_witness": serialized_witness(lattice_witness),
        "all_degree_four_newton_coefficients_nonnegative": True,
    }
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
