#!/usr/bin/env python3
"""Exact certificate for endpoint cross gaps with one or two interior phases.

Run from the repository root:

    bash tools/uv-run python \
      experiments/type-a-pretorsion-combinatorics/rank_four_small_phase_cross.py
"""

from __future__ import annotations

import json
import platform
from functools import lru_cache
from itertools import product
from math import comb

from subcat.type_a_rank_four import bipartite_rank_four_defect, rank_four_defect_cross


COMMAND = (
    "bash tools/uv-run python "
    "experiments/type-a-pretorsion-combinatorics/"
    "rank_four_small_phase_cross.py"
)


def word_from_phases(lengths):
    deviation = tuple(
        (-1) ** phase
        for phase, length in enumerate(lengths)
        for _ in range(length)
    )
    return tuple(
        (-1) ** (position + 1) * sign
        for position, sign in enumerate(deviation)
    )


def bip_cross(middle, left, right):
    return (
        bipartite_rank_four_defect(left + middle + right)
        - bipartite_rank_four_defect(left + middle)
        - bipartite_rank_four_defect(middle + right)
        + bipartite_rank_four_defect(middle)
    )


def cross_gap(lengths, left, right):
    return (
        rank_four_defect_cross(word_from_phases(lengths), left, right)
        - bip_cross(sum(lengths), left, right)
    )


def multiindices(dimension, maximum, prefix=()):
    if dimension == 1:
        for value in range(maximum + 1):
            yield prefix + (value,)
    else:
        for value in range(maximum + 1):
            yield from multiindices(
                dimension - 1, maximum - value, prefix + (value,)
            )


def coefficient(function, orders):
    value = 0
    for point in product(*(range(order + 1) for order in orders)):
        sign = (-1) ** sum(
            order - coordinate
            for order, coordinate in zip(orders, point, strict=True)
        )
        factor = 1
        for order, coordinate in zip(orders, point, strict=True):
            factor *= comb(order, coordinate)
        value += sign * factor * function(point)
    assert value.denominator == 1
    return value.numerator


records = []
for phase_count in (1, 2):
    for left, right in ((1, 1), (1, 2), (2, 2)):
        minimum = None
        witness = None
        negative = 0
        zero = 0
        minimum_constant = None
        for parities in product((1, 2), repeat=phase_count):
            @lru_cache(maxsize=None)
            def function(point):
                lengths = tuple(
                    parity + 2 * value
                    for parity, value in zip(parities, point, strict=True)
                )
                return cross_gap(lengths, left, right)

            for orders in multiindices(phase_count, 6):
                value = coefficient(function, orders)
                if minimum is None or value < minimum:
                    minimum = value
                    witness = (parities, orders)
                negative += value < 0
                zero += value == 0
                if not any(orders):
                    minimum_constant = (
                        value
                        if minimum_constant is None
                        else min(minimum_constant, value)
                    )
        records.append(
            {
                "interior_phase_count": phase_count,
                "endpoint_lengths": [left, right],
                "minimum_coefficient": minimum,
                "minimum_constant": minimum_constant,
                "negative_coefficients": negative,
                "zero_coefficients": zero,
            }
        )

assert [record["minimum_constant"] for record in records] == [
    51,
    194,
    531,
    289,
    856,
    2067,
]
assert all(record["negative_coefficients"] == 0 for record in records)
payload = {
    "name": "rank_four_small_phase_cross_v1",
    "date": "2026-08-13",
    "agent": "codex",
    "command": COMMAND,
    "python": platform.python_version(),
    "families": records,
    "minimum_constant": 51,
    "all_newton_coefficients_nonnegative": True,
    "all_cross_gaps_strictly_positive": True,
}
print(json.dumps(payload, indent=2, sort_keys=True))
