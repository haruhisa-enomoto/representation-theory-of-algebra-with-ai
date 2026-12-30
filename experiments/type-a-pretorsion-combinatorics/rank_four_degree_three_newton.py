#!/usr/bin/env python3
"""Exact certificate for arbitrary-phase Newton degree-three cap positivity.

Run from the repository root:

    bash tools/uv-run python \
      experiments/type-a-pretorsion-combinatorics/rank_four_degree_three_newton.py
"""

from __future__ import annotations

import json
import platform
from functools import lru_cache
from fractions import Fraction
from itertools import product
from math import comb, factorial, prod

from subcat.type_a_rank_four import rank_four_contracted_cross_kernel, rank_four_defect_cross


COMMAND = (
    "bash tools/uv-run python "
    "experiments/type-a-pretorsion-combinatorics/"
    "rank_four_degree_three_newton.py"
)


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
        falling_binomial(offset, extra) * cap_newton(left, right, parity, 3 + extra)
        for extra in range(4)
    )


def mixed_value(left, right, groups, segments):
    # segments has four base words B0,...,B3.  Group i lies before B_i.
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
        factor = 1
        for order, coordinate in zip(orders, point, strict=True):
            factor *= comb(order, coordinate)
        value += sign * factor * function(point)
    return value


# A composition of the three groups into consecutive equal-gap packets.
packetings = (
    ((0, 1, 2),),
    ((0, 1), (2,)),
    ((0,), (1, 2)),
    ((0,), (1,), (2,)),
)
minima = {degree: None for degree in range(4)}
witnesses = {}
negative = {degree: 0 for degree in range(4)}
profile_count = 0
coefficient_count = 0
polynomials = set()
for left, right in ((1, 1), (1, 2), (2, 2)):
    for packets in packetings:
        for packet_signs in product((-1, 1), repeat=len(packets)):
            groups = [0] * 3
            nonempty_middle = set()
            for packet_index, packet in enumerate(packets):
                for group_index in packet:
                    groups[group_index] = packet_signs[packet_index]
                if packet_index:
                    nonempty_middle.add(packet[0])
            groups = tuple(groups)
            # Segment B_i is nonempty precisely when group i is the first in
            # a new packet (and B3 is always nonempty).
            protected = {
                index: groups[index - 1]
                for index in range(1, 3)
                if index in nonempty_middle
            }
            protected[3] = groups[2]
            variable_segments = tuple(sorted(protected))
            # B0 and the tail of B3 need separate zero/positive modes because
            # they determine the contracted endpoint signs.
            for left_mode in (0, 1, 2):
                for right_mode in (0, 1, 2):
                    for left_sign in ((-1, 1) if left_mode else (1,)):
                        tail_indices = tuple(
                            index for index in variable_segments if index != 3
                        )
                        for tail_signs in product((-1, 1), repeat=len(tail_indices)):
                            for right_sign in ((-1, 1) if right_mode else (1,)):
                                for middle_residues in product((0, 1), repeat=len(tail_indices)):
                                    modes = []
                                    if left_mode:
                                        modes.append((0, left_sign, left_mode))
                                    for index, sign, residue in zip(tail_indices, tail_signs, middle_residues, strict=True):
                                        modes.append((index, sign, residue))
                                    if right_mode:
                                        modes.append((3, right_sign, right_mode))
                                    profile_count += 1

                                    @lru_cache(maxsize=None)
                                    def function(point):
                                        lengths = {index: base + 2 * value for (index, _sign, base), value in zip(modes, point, strict=True)}
                                        signs = {index: sign for index, sign, _base in modes}
                                        segments = []
                                        for index in range(4):
                                            letters = ()
                                            if index == 0:
                                                if index in lengths:
                                                    letters = (signs[index],) * lengths[index]
                                            elif index in protected:
                                                letters = (protected[index],)
                                                if index in lengths:
                                                    letters += (signs[index],) * lengths[index]
                                            segments.append(letters)
                                        base_length = sum(map(len, segments))
                                        return mixed_value(left, right, groups, tuple(segments)) - target(left, right, base_length)

                                    local_polynomial = []
                                    for orders in multiindices(len(modes), 3):
                                        value = coefficient(function, orders)
                                        coefficient_count += 1
                                        degree = sum(orders)
                                        if minima[degree] is None or value < minima[degree]:
                                            minima[degree] = value
                                            witnesses[degree] = (left, right, packets, groups, modes, orders)
                                        if value < 0:
                                            negative[degree] += 1
                                        local_polynomial.append((orders, value))
                                    polynomials.add((len(modes), tuple(local_polynomial)))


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
    value = factorial(total)
    for part in parts:
        value //= factorial(part)
    return value


def polya_minimum(terms, dimension, exponent):
    minimum = None
    witness = None
    for beta in compositions(exponent + 3, dimension):
        value = Fraction()
        for alpha, coefficient_value in terms:
            remainder = tuple(b - a for a, b in zip(alpha, beta, strict=True))
            if min(remainder) < 0:
                continue
            ordinary = Fraction(coefficient_value)
            for order in alpha:
                ordinary /= factorial(order)
            value += ordinary * multinomial(exponent, remainder)
        if minimum is None or value < minimum:
            minimum = value
            witness = beta
    return minimum, witness


@lru_cache(maxsize=None)
def binomial_monomials(order):
    coefficients = [Fraction(1)]
    for root in range(order):
        updated = [Fraction()] * (len(coefficients) + 1)
        for degree, value in enumerate(coefficients):
            updated[degree] -= root * value
            updated[degree + 1] += value
        coefficients = updated
    divisor = factorial(order)
    return tuple(value / divisor for value in coefficients)


def homogenized_terms(dimension, newton_terms):
    ordinary = {(0,) * dimension: Fraction()}
    for orders, coefficient_value in newton_terms:
        expanded = {(0,) * dimension: Fraction(coefficient_value)}
        for variable, order in enumerate(orders):
            updated = {}
            for powers, value in expanded.items():
                for degree, factor in enumerate(binomial_monomials(order)):
                    if not factor:
                        continue
                    new_powers = list(powers)
                    new_powers[variable] += degree
                    key = tuple(new_powers)
                    updated[key] = updated.get(key, Fraction()) + value * factor
            expanded = updated
        for powers, value in expanded.items():
            ordinary[powers] = ordinary.get(powers, Fraction()) + value
    homogeneous = []
    for powers, value in ordinary.items():
        if value:
            homogeneous.append(((3 - sum(powers),) + powers, value))
    return tuple(sorted(homogeneous))


homogenized = {
    (
        dimension + 1,
        tuple(
            (
                powers,
                value * prod(factorial(power) for power in powers),
            )
            for powers, value in homogenized_terms(dimension, terms)
        ),
    )
    for dimension, terms in polynomials
}
full_polya_exponents = {}
full_polya_global_minimum = None
uncertified = []
for dimension, terms in homogenized:
    for exponent in range(31):
        minimum, beta = polya_minimum(terms, dimension, exponent)
        if minimum >= 0:
            full_polya_exponents[exponent] = full_polya_exponents.get(exponent, 0) + 1
            if full_polya_global_minimum is None or minimum < full_polya_global_minimum:
                full_polya_global_minimum = minimum
            break
    else:
        uncertified.append((dimension, terms))
expected_distribution = {
    0: 1162,
    1: 1260,
    2: 967,
    3: 1203,
    4: 438,
    5: 51,
    6: 23,
    7: 34,
    8: 6,
    9: 7,
    10: 2,
    11: 1,
    12: 1,
    14: 1,
    15: 1,
    18: 1,
    19: 2,
}
assert profile_count == 12150
assert coefficient_count == 320262
assert minima[0] == 166 and negative[0] == 0
assert len(polynomials) == len(homogenized) == 5160
assert not uncertified
assert full_polya_exponents == expected_distribution
assert full_polya_global_minimum == 0
payload = {
    "name": "rank_four_degree_three_newton_v1",
    "date": "2026-08-13",
    "agent": "codex",
    "command": COMMAND,
    "python": platform.python_version(),
    "compatible_core_profiles": profile_count,
    "newton_coefficient_evaluations": coefficient_count,
    "minimum_core_constant": minima[0],
    "negative_core_constants": negative[0],
    "distinct_homogenized_cubics": len(homogenized),
    "polya_exponent_distribution": full_polya_exponents,
    "maximum_polya_exponent": max(full_polya_exponents),
    "minimum_certifying_monomial_coefficient": str(
        full_polya_global_minimum
    ),
    "uncertified_cubics": len(uncertified),
    "all_degree_three_newton_coefficients_nonnegative": True,
}
print(json.dumps(payload, indent=2, sort_keys=True))
