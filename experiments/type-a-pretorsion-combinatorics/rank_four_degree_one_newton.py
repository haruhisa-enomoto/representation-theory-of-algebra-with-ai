#!/usr/bin/env python3
"""Exact certificate for arbitrary-phase Newton degree-one cap positivity.

Run from the repository root:

    bash tools/uv-run python \
      experiments/type-a-pretorsion-combinatorics/rank_four_degree_one_newton.py
"""

from __future__ import annotations

import json
import platform
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, factorial, prod

from subcat.type_a_rank_four import rank_four_contracted_cross_kernel, rank_four_defect_cross


COMMAND = (
    "bash tools/uv-run python "
    "experiments/type-a-pretorsion-combinatorics/"
    "rank_four_degree_one_newton.py"
)


DEGREE = 5


def cap_word(length):
    deviation = (1,) * 2 + (-1,) * (length - 4) + (1,) * 2
    return tuple((-1) ** (position + 1) * sign for position, sign in enumerate(deviation))


@lru_cache(maxsize=None)
def cap_newton(left, right, parity, order):
    values = [
        rank_four_defect_cross(cap_word(4 + parity + 2 * m), left, right)
        for m in range(7)
    ]
    for _ in range(order):
        values = [b - a for a, b in zip(values, values[1:])]
    return values[0]


def falling_binomial(value, order):
    numerator = 1
    for shift in range(order):
        numerator *= value - shift
    return numerator // factorial(order)


def target(left, right, length):
    parity = 1 if length % 2 else 2
    offset = (length - 4 - parity) // 2
    return sum(
        falling_binomial(offset, extra) * cap_newton(left, right, parity, 1 + extra)
        for extra in range(6)
    )


def mixed_value(left, right, group_sign, segments):
    base = tuple(letter for segment in segments for letter in segment)
    weights = rank_four_contracted_cross_kernel(left, right, base[0], base[-1])
    counts = {(): 1}
    for state, segment in enumerate(segments):
        if state:
            pair = (group_sign, -group_sign)
            updated = {}
            for pattern, multiplicity in counts.items():
                for selected in ((pair[0],), (pair[1],), pair):
                    extended = pattern + selected
                    if len(extended) <= 6:
                        updated[extended] = updated.get(extended, 0) + multiplicity
            counts = updated
        for letter in segment:
            previous = counts.copy()
            for pattern, multiplicity in previous.items():
                if len(pattern) < 6:
                    extended = pattern + (letter,)
                    counts[extended] = counts.get(extended, 0) + multiplicity
    return sum(weights.get(pattern, 0) * multiplicity for pattern, multiplicity in counts.items())


def multiindices(dimension, maximum, prefix=()):
    if dimension == 0:
        yield prefix
    elif dimension == 1:
        for value in range(maximum + 1):
            yield prefix + (value,)
    else:
        for value in range(maximum + 1):
            yield from multiindices(dimension - 1, maximum - value, prefix + (value,))


def coefficient(function, orders):
    value = 0
    for point in product(*(range(order + 1) for order in orders)):
        sign = (-1) ** sum(order - coordinate for order, coordinate in zip(orders, point, strict=True))
        factor = prod(comb(order, coordinate) for order, coordinate in zip(orders, point, strict=True))
        value += sign * factor * function(point)
    return value


profile_count = 0
coefficient_count = 0
minimum_constant = None
negative_constants = 0
polynomials = set()
polynomial_witnesses = {}
negative_constant_witnesses = []
for left, right in ((1, 1), (1, 2), (2, 2)):
    for group_sign in (-1, 1):
        for left_mode in (0, 1, 2):
            for right_mode in (0, 1, 2):
                for left_sign in ((-1, 1) if left_mode else (1,)):
                    for right_sign in ((-1, 1) if right_mode else (1,)):
                        modes = []
                        if left_mode:
                            modes.append((0, left_sign, left_mode))
                        if right_mode:
                            modes.append((1, right_sign, right_mode))
                        profile_count += 1

                        @lru_cache(maxsize=None)
                        def function(point):
                            lengths = {index: base + 2 * value for (index, _sign, base), value in zip(modes, point, strict=True)}
                            signs = {index: sign for index, sign, _base in modes}
                            left_segment = (signs[0],) * lengths[0] if 0 in lengths else ()
                            right_segment = (group_sign,)
                            if 1 in lengths:
                                right_segment += (signs[1],) * lengths[1]
                            segments = (left_segment, right_segment)
                            length = len(left_segment) + len(right_segment)
                            return mixed_value(left, right, group_sign, segments) - target(left, right, length)

                        terms = []
                        for orders in multiindices(len(modes), DEGREE):
                            value = coefficient(function, orders)
                            coefficient_count += 1
                            if not any(orders):
                                minimum_constant = value if minimum_constant is None else min(minimum_constant, value)
                                negative_constants += value < 0
                                if value < 0:
                                    negative_constant_witnesses.append(
                                        (left, right, group_sign, modes, value)
                                    )
                            terms.append((orders, value))
                        polynomial = (len(modes), tuple(terms))
                        polynomials.add(polynomial)
                        polynomial_witnesses.setdefault(
                            polynomial, (left, right, group_sign, modes)
                        )


@lru_cache(maxsize=None)
def binomial_monomials(order):
    coefficients = [Fraction(1)]
    for root in range(order):
        updated = [Fraction()] * (len(coefficients) + 1)
        for degree, value in enumerate(coefficients):
            updated[degree] -= root * value
            updated[degree + 1] += value
        coefficients = updated
    return tuple(value / factorial(order) for value in coefficients)


def homogenized_terms(dimension, newton_terms):
    ordinary = {}
    for orders, coefficient_value in newton_terms:
        expanded = {(0,) * dimension: Fraction(coefficient_value)}
        for variable, order in enumerate(orders):
            updated = {}
            for powers, value in expanded.items():
                for degree, factor in enumerate(binomial_monomials(order)):
                    if factor:
                        new_powers = list(powers)
                        new_powers[variable] += degree
                        key = tuple(new_powers)
                        updated[key] = updated.get(key, Fraction()) + value * factor
            expanded = updated
        for powers, value in expanded.items():
            ordinary[powers] = ordinary.get(powers, Fraction()) + value
    return tuple(
        ((DEGREE - sum(powers),) + powers, value * prod(factorial(power) for power in (DEGREE - sum(powers),) + powers))
        for powers, value in sorted(ordinary.items())
        if value
    )


homogenized = {(dimension + 1, homogenized_terms(dimension, terms)) for dimension, terms in polynomials}
homogenized_witnesses = {
    (dimension + 1, homogenized_terms(dimension, terms)): polynomial_witnesses[(dimension, terms)]
    for dimension, terms in polynomials
}
homogenized_originals = {
    (dimension + 1, homogenized_terms(dimension, terms)): (dimension, terms)
    for dimension, terms in polynomials
}


def compositions(total, parts, prefix=()):
    if parts == 0:
        if total == 0:
            yield prefix
    elif parts == 1:
        yield prefix + (total,)
    else:
        for value in range(total + 1):
            yield from compositions(total - value, parts - 1, prefix + (value,))


def multinomial(total, parts):
    return factorial(total) // prod(factorial(part) for part in parts)


def polya_minimum(terms, dimension, exponent):
    minimum = None
    for beta in compositions(exponent + DEGREE, dimension):
        value = Fraction()
        for alpha, scaled_coefficient in terms:
            remainder = tuple(b - a for a, b in zip(alpha, beta, strict=True))
            if min(remainder) >= 0:
                ordinary = Fraction(scaled_coefficient) / prod(factorial(order) for order in alpha)
                value += ordinary * multinomial(exponent, remainder)
        minimum = value if minimum is None else min(minimum, value)
    return minimum


distribution = {}
uncertified = []
minimum_certificate = None
for dimension, terms in homogenized:
    for exponent in range(101):
        minimum = polya_minimum(terms, dimension, exponent)
        if minimum >= 0:
            distribution[exponent] = distribution.get(exponent, 0) + 1
            minimum_certificate = minimum if minimum_certificate is None else min(minimum_certificate, minimum)
            break
    else:
        uncertified.append((dimension, terms, homogenized_witnesses[(dimension, terms)]))

def evaluate_newton(terms, point):
    return sum(
        value
        * prod(comb(coordinate, order) for coordinate, order in zip(point, orders, strict=True))
        for orders, value in terms
    )


shift_distribution = {}
shift_uncertified = []
shift_minimum_certificate = None
shift_count = 0
for homogeneous_dimension, homogeneous_terms, _witness in uncertified:
    dimension, original_terms = homogenized_originals[
        (homogeneous_dimension, homogeneous_terms)
    ]
    for shifted_variable in range(dimension):
        def shifted_function(point):
            shifted = list(point)
            shifted[shifted_variable] += 1
            return evaluate_newton(original_terms, tuple(shifted))

        shifted_terms = tuple(
            (orders, coefficient(shifted_function, orders))
            for orders in multiindices(dimension, DEGREE)
        )
        shifted_homogeneous = homogenized_terms(dimension, shifted_terms)
        shift_count += 1
        for exponent in range(101):
            minimum = polya_minimum(
                shifted_homogeneous, dimension + 1, exponent
            )
            if minimum >= 0:
                shift_distribution[exponent] = (
                    shift_distribution.get(exponent, 0) + 1
                )
                shift_minimum_certificate = (
                    minimum
                    if shift_minimum_certificate is None
                    else min(shift_minimum_certificate, minimum)
                )
                break
        else:
            shift_uncertified.append(
                (dimension, original_terms, shifted_variable)
            )


def witness_word(witness, point):
    _left, _right, group_sign, modes = witness
    lengths = {
        index: base + 2 * value
        for (index, _sign, base), value in zip(modes, point, strict=True)
    }
    signs = {index: sign for index, sign, _base in modes}
    left_segment = (
        (signs[0],) * lengths[0] if 0 in lengths else ()
    )
    right_segment = (group_sign,)
    if 1 in lengths:
        right_segment += (signs[1],) * lengths[1]
    return left_segment + right_segment


def deviation_phase_count(word):
    deviation = tuple(
        (-1) ** (position + 1) * sign
        for position, sign in enumerate(word)
    )
    return 1 + sum(
        first != second
        for first, second in zip(deviation, deviation[1:])
    )


exceptional_phase_checks = 0
for _homogeneous_dimension, _homogeneous_terms, witness in uncertified:
    assert len(witness[3]) == 1
    assert deviation_phase_count(witness_word(witness, (0,))) == 1
    assert deviation_phase_count(witness_word(witness, (1,))) == 3
    exceptional_phase_checks += 2

assert profile_count == 150
assert coefficient_count == 2310
assert minimum_constant == -527 and negative_constants == 12
assert len(polynomials) == len(homogenized) == 64
assert distribution == {0: 60}
assert minimum_certificate == Fraction(581, 60)
assert len(uncertified) == shift_count == 4
assert shift_distribution == {0: 4}
assert shift_minimum_certificate == Fraction(581, 60)
assert not shift_uncertified
assert exceptional_phase_checks == 8
payload = {
    "name": "rank_four_degree_one_newton_v1",
    "date": "2026-08-13",
    "agent": "codex",
    "command": COMMAND,
    "python": platform.python_version(),
    "compatible_core_profiles": profile_count,
    "newton_coefficient_evaluations": coefficient_count,
    "distinct_homogenized_quintics": len(homogenized),
    "globally_nonnegative_quintics": distribution[0],
    "exceptional_univariate_quintics": len(uncertified),
    "shifted_nonnegative_quintics": shift_distribution[0],
    "exceptional_phase_checks": exceptional_phase_checks,
    "minimum_core_constant": minimum_constant,
    "negative_core_constants": negative_constants,
    "minimum_certifying_monomial_coefficient": "581/60",
    "all_degree_one_newton_coefficients_nonnegative": True,
}
print(json.dumps(payload, indent=2, sort_keys=True))
