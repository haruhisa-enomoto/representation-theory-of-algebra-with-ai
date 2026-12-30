#!/usr/bin/env python3
"""Exact symbolic seven-phase cap certificate for rank-four BIP-I.

The contracted rank-four cross has subsequence order six.  On a fixed phase
parity chamber, a phase of length ``2*a+epsilon`` is processed by the
nilpotent transfer for one alternating pair.  This constructs the chamber
polynomial directly in the multivariate Newton basis, converts it exactly to
ordinary monomials, and subtracts the symmetric three-phase cap of equal
total length.

Run from the repository root:

    bash tools/uv-run python \
      experiments/type-a-pretorsion-combinatorics/rank_four_seven_phase_cap.py
"""

from __future__ import annotations

import hashlib
import json
import platform
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import factorial

from subcat.type_a_rank_four import (
    rank_four_contracted_cross_kernel,
    rank_four_defect_cross,
)


ORDER = 6
PHASES = 7
ENDPOINTS = ((1, 1), (1, 2), (2, 2))
PATTERNS = tuple(
    pattern
    for size in range(ORDER + 1)
    for pattern in product((-1, 1), repeat=size)
)
PATTERN_INDEX = {pattern: index for index, pattern in enumerate(PATTERNS)}
COMMAND = (
    "bash tools/uv-run python "
    "experiments/type-a-pretorsion-combinatorics/"
    "rank_four_seven_phase_cap.py"
)


def append_letter(vector: tuple[int, ...], letter: int) -> tuple[int, ...]:
    """Apply the scattered-subsequence transfer for one letter."""
    out = list(vector)
    for pattern, index in PATTERN_INDEX.items():
        if pattern and pattern[-1] == letter:
            out[index] += vector[PATTERN_INDEX[pattern[:-1]]]
    return tuple(out)


def append_pair(vector: tuple[int, ...], first: int) -> tuple[int, ...]:
    return append_letter(append_letter(vector, first), -first)


def subtract_vectors(
    left: tuple[int, ...], right: tuple[int, ...]
) -> tuple[int, ...]:
    return tuple(a - b for a, b in zip(left, right, strict=True))


def append_residue(
    vector: tuple[int, ...], first: int, parity: int
) -> tuple[int, ...]:
    vector = append_letter(vector, first)
    if parity == 2:
        vector = append_letter(vector, -first)
    return vector


def newton_subsequence_vectors(parities: tuple[int, ...]):
    """Return all order-six subsequence counts in the phase variables."""
    zero = [0] * len(PATTERNS)
    zero[PATTERN_INDEX[()]] = 1
    polynomials = {(): tuple(zero)}
    position_parity = 0
    for phase, parity in enumerate(parities):
        first = -1 if (position_parity + phase) % 2 == 0 else 1
        updated = {}
        for powers, vector in polynomials.items():
            differences = [vector]
            for _ in range(1, ORDER - sum(powers) + 1):
                previous = differences[-1]
                differences.append(
                    subtract_vectors(append_pair(previous, first), previous)
                )
            for order, difference in enumerate(differences):
                updated[powers + (order,)] = append_residue(
                    difference, first, parity
                )
        polynomials = updated
        position_parity ^= parity % 2
    return polynomials


@lru_cache(maxsize=None)
def signed_binomial_coefficients(order: int) -> tuple[Fraction, ...]:
    polynomial = [Fraction(1)]
    for root in range(order):
        updated = [Fraction()] * (len(polynomial) + 1)
        for degree, coefficient in enumerate(polynomial):
            updated[degree] -= root * coefficient
            updated[degree + 1] += coefficient
        polynomial = updated
    return tuple(coefficient / factorial(order) for coefficient in polynomial)


def newton_to_ordinary(newton: dict[tuple[int, ...], int]):
    ordinary: dict[tuple[int, ...], Fraction] = {}
    for orders, coefficient in newton.items():
        terms = {(0,) * len(orders): Fraction(coefficient)}
        for variable, order in enumerate(orders):
            expanded: dict[tuple[int, ...], Fraction] = {}
            for powers, old_coefficient in terms.items():
                for degree, factor in enumerate(
                    signed_binomial_coefficients(order)
                ):
                    if not factor:
                        continue
                    new_powers = list(powers)
                    new_powers[variable] += degree
                    key = tuple(new_powers)
                    expanded[key] = (
                        expanded.get(key, Fraction())
                        + old_coefficient * factor
                    )
            terms = expanded
        for powers, term_coefficient in terms.items():
            ordinary[powers] = (
                ordinary.get(powers, Fraction()) + term_coefficient
            )
    return {
        powers: coefficient
        for powers, coefficient in ordinary.items()
        if coefficient
    }


def word_from_phases(lengths: tuple[int, ...]) -> tuple[int, ...]:
    deviation = tuple(
        (-1) ** phase
        for phase, length in enumerate(lengths)
        for _ in range(length)
    )
    return tuple(
        (-1) ** (position + 1) * letter
        for position, letter in enumerate(deviation)
    )


def interpolate_univariate(values: list[int]) -> dict[int, Fraction]:
    differences = values[:]
    newton = []
    while differences:
        newton.append(differences[0])
        differences = [
            right - left
            for left, right in zip(differences, differences[1:])
        ]
    out: dict[int, Fraction] = {}
    for order, coefficient in enumerate(newton):
        for degree, factor in enumerate(signed_binomial_coefficients(order)):
            out[degree] = out.get(degree, Fraction()) + coefficient * factor
    return {degree: coefficient for degree, coefficient in out.items() if coefficient}


@lru_cache(maxsize=None)
def raw_cap_polynomial(left: int, right: int, middle_parity: int):
    values = [
        rank_four_defect_cross(
            word_from_phases((2, 2 * middle + middle_parity, 2)), left, right
        )
        for middle in range(7)
    ]
    return interpolate_univariate(values)


def subtract_shifted_cap(
    ordinary: dict[tuple[int, ...], Fraction],
    parities: tuple[int, ...],
    left: int,
    right: int,
) -> None:
    middle_parity = 1 if sum(parities) % 2 else 2
    cap = raw_cap_polynomial(left, right, middle_parity)
    offset = (sum(parities) - 4 - middle_parity) // 2
    dimension = len(parities)
    affine = [(offset, (0,) * dimension)] + [
        (
            1,
            tuple(
                1 if index == variable else 0 for index in range(dimension)
            ),
        )
        for variable in range(dimension)
    ]
    powers = {(0,) * dimension: Fraction(1)}
    for degree in range(max(cap) + 1):
        multiplier = cap.get(degree, Fraction())
        for exponent, coefficient in powers.items():
            ordinary[exponent] = (
                ordinary.get(exponent, Fraction()) - multiplier * coefficient
            )
        expanded: dict[tuple[int, ...], Fraction] = {}
        for exponent, coefficient in powers.items():
            for scalar, unit in affine:
                new_exponent = tuple(
                    a + b for a, b in zip(exponent, unit, strict=True)
                )
                expanded[new_exponent] = (
                    expanded.get(new_exponent, Fraction())
                    + coefficient * scalar
                )
        powers = expanded
    for powers in list(ordinary):
        if not ordinary[powers]:
            del ordinary[powers]


def chamber_polynomial(
    parities: tuple[int, ...], left: int, right: int
) -> dict[tuple[int, ...], Fraction]:
    vectors = newton_subsequence_vectors(parities)
    minimal_word = word_from_phases(parities)
    weights = rank_four_contracted_cross_kernel(
        left, right, minimal_word[0], minimal_word[-1]
    )
    newton = {
        powers: sum(
            weights[pattern] * vector[PATTERN_INDEX[pattern]]
            for pattern in PATTERNS
        )
        for powers, vector in vectors.items()
    }
    ordinary = newton_to_ordinary(newton)
    subtract_shifted_cap(ordinary, parities, left, right)
    return ordinary


def fraction_text(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def main() -> None:
    digest = hashlib.sha256()
    endpoint_records = []
    total_chambers = 0
    total_coefficients = 0
    global_minimum: Fraction | None = None
    global_constant: Fraction | None = None
    for left, right in ENDPOINTS:
        endpoint_minimum: Fraction | None = None
        endpoint_constant: Fraction | None = None
        endpoint_coefficients = 0
        for parities in product((1, 2), repeat=PHASES):
            polynomial = chamber_polynomial(parities, left, right)
            assert polynomial
            assert max(map(sum, polynomial)) <= 4
            assert all(coefficient >= 0 for coefficient in polynomial.values())
            constant = polynomial[(0,) * PHASES]
            assert constant > 0
            minimum = min(polynomial.values())
            endpoint_minimum = (
                minimum
                if endpoint_minimum is None
                else min(endpoint_minimum, minimum)
            )
            endpoint_constant = (
                constant
                if endpoint_constant is None
                else min(endpoint_constant, constant)
            )
            endpoint_coefficients += len(polynomial)
            for powers, coefficient in sorted(polynomial.items()):
                digest.update(
                    (
                        f"{left},{right};{','.join(map(str, parities))};"
                        f"{','.join(map(str, powers))};"
                        f"{coefficient.numerator}/{coefficient.denominator}\n"
                    ).encode()
                )
            total_chambers += 1
            total_coefficients += len(polynomial)
        assert endpoint_minimum is not None and endpoint_constant is not None
        global_minimum = (
            endpoint_minimum
            if global_minimum is None
            else min(global_minimum, endpoint_minimum)
        )
        global_constant = (
            endpoint_constant
            if global_constant is None
            else min(global_constant, endpoint_constant)
        )
        endpoint_records.append(
            {
                "endpoint_lengths": [left, right],
                "parity_chambers": 2**PHASES,
                "nonzero_coefficients": endpoint_coefficients,
                "minimum_coefficient": fraction_text(endpoint_minimum),
                "minimum_constant": fraction_text(endpoint_constant),
            }
        )
    payload = {
        "name": "rank_four_seven_phase_cap_v1",
        "date": "2026-08-13",
        "agent": "codex",
        "command": COMMAND,
        "python": platform.python_version(),
        "phase_count": PHASES,
        "endpoint_types_checked": [list(pair) for pair in ENDPOINTS],
        "reflection_supplies_endpoint_type": [2, 1],
        "parity_chambers": total_chambers,
        "ordinary_degree_bound": 4,
        "all_coefficients_nonnegative": True,
        "all_constants_strictly_positive": True,
        "nonzero_coefficients": total_coefficients,
        "minimum_coefficient": fraction_text(global_minimum),
        "minimum_constant": fraction_text(global_constant),
        "coefficient_sha256": digest.hexdigest(),
        "endpoints": endpoint_records,
    }
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
