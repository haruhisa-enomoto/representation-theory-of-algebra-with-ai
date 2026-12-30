#!/usr/bin/env python3
"""Exact certificate for arbitrary-phase Newton degree-two cap positivity.

Run from the repository root:

    bash tools/uv-run python \
      experiments/type-a-pretorsion-combinatorics/rank_four_degree_two_newton.py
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
    "rank_four_degree_two_newton.py"
)


DEGREE = 4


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
        falling_binomial(offset, extra) * cap_newton(left, right, parity, 2 + extra)
        for extra in range(5)
    )


def mixed_value(left, right, groups, segments):
    base = tuple(letter for segment in segments for letter in segment)
    weights = rank_four_contracted_cross_kernel(left, right, base[0], base[-1])
    counts = {(): 1}
    for state, segment in enumerate(segments):
        if state:
            sign = groups[state - 1]
            pair = (sign, -sign)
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


packetings = (((0, 1),), ((0,), (1,)))
profile_count = 0
coefficient_count = 0
minimum_constant = None
negative_constants = 0
polynomials = set()
for left, right in ((1, 1), (1, 2), (2, 2)):
    for packets in packetings:
        for packet_signs in product((-1, 1), repeat=len(packets)):
            groups = [0] * 2
            nonempty_middle = set()
            for packet_index, packet in enumerate(packets):
                for group_index in packet:
                    groups[group_index] = packet_signs[packet_index]
                if packet_index:
                    nonempty_middle.add(packet[0])
            groups = tuple(groups)
            protected = {
                index: groups[index - 1]
                for index in range(1, 2)
                if index in nonempty_middle
            }
            protected[2] = groups[1]
            middle_indices = tuple(index for index in protected if index != 2)
            for left_mode in (0, 1, 2):
                for right_mode in (0, 1, 2):
                    for left_sign in ((-1, 1) if left_mode else (1,)):
                        for middle_signs in product((-1, 1), repeat=len(middle_indices)):
                            for right_sign in ((-1, 1) if right_mode else (1,)):
                                for middle_residues in product((0, 1), repeat=len(middle_indices)):
                                    modes = []
                                    if left_mode:
                                        modes.append((0, left_sign, left_mode))
                                    for index, sign, residue in zip(middle_indices, middle_signs, middle_residues, strict=True):
                                        modes.append((index, sign, residue))
                                    if right_mode:
                                        modes.append((2, right_sign, right_mode))
                                    profile_count += 1

                                    @lru_cache(maxsize=None)
                                    def function(point):
                                        lengths = {index: base + 2 * value for (index, _sign, base), value in zip(modes, point, strict=True)}
                                        signs = {index: sign for index, sign, _base in modes}
                                        segments = []
                                        for index in range(3):
                                            letters = ()
                                            if index == 0:
                                                if index in lengths:
                                                    letters = (signs[index],) * lengths[index]
                                            elif index in protected:
                                                letters = (protected[index],)
                                                if index in lengths:
                                                    letters += (signs[index],) * lengths[index]
                                            segments.append(letters)
                                        length = sum(map(len, segments))
                                        return mixed_value(left, right, groups, tuple(segments)) - target(left, right, length)

                                    terms = []
                                    for orders in multiindices(len(modes), DEGREE):
                                        value = coefficient(function, orders)
                                        coefficient_count += 1
                                        if not any(orders):
                                            minimum_constant = value if minimum_constant is None else min(minimum_constant, value)
                                            negative_constants += value < 0
                                        terms.append((orders, value))
                                    polynomial = (len(modes), tuple(terms))
                                    polynomials.add(polynomial)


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
    for exponent in range(61):
        minimum = polya_minimum(terms, dimension, exponent)
        if minimum >= 0:
            distribution[exponent] = distribution.get(exponent, 0) + 1
            minimum_certificate = minimum if minimum_certificate is None else min(minimum_certificate, minimum)
            break
    else:
        uncertified.append((dimension, terms))

expected_distribution = {
    0: 341,
    1: 211,
    2: 35,
    3: 4,
    4: 1,
    6: 1,
    7: 1,
    8: 2,
    9: 2,
    13: 2,
}
assert profile_count == 1350
assert coefficient_count == 34566
assert minimum_constant == 116 and negative_constants == 0
assert len(polynomials) == len(homogenized) == 600
assert not uncertified
assert distribution == expected_distribution
assert minimum_certificate == Fraction(28, 3)
payload = {
    "name": "rank_four_degree_two_newton_v1",
    "date": "2026-08-13",
    "agent": "codex",
    "command": COMMAND,
    "python": platform.python_version(),
    "compatible_core_profiles": profile_count,
    "newton_coefficient_evaluations": coefficient_count,
    "minimum_core_constant": minimum_constant,
    "negative_core_constants": negative_constants,
    "distinct_homogenized_quartics": len(homogenized),
    "polya_exponent_distribution": distribution,
    "maximum_polya_exponent": max(distribution),
    "minimum_certifying_monomial_coefficient": "28/3",
    "uncertified_quartics": len(uncertified),
    "all_degree_two_newton_coefficients_nonnegative": True,
}
print(json.dumps(payload, indent=2, sort_keys=True))
