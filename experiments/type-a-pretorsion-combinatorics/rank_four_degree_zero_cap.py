#!/usr/bin/env python3
"""Exact certificate for the degree-zero arbitrary-phase cap comparison.

Run from the repository root:

    bash tools/uv-run python \
      experiments/type-a-pretorsion-combinatorics/rank_four_degree_zero_cap.py
"""

from __future__ import annotations

import json
import platform
from fractions import Fraction
from math import comb

from subcat.type_a_rank_four import rank_four_defect_cross


COMMAND = (
    "bash tools/uv-run python "
    "experiments/type-a-pretorsion-combinatorics/"
    "rank_four_degree_zero_cap.py"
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


def excess(h, left, right):
    actual = word_from_phases((1,) * h)
    cap = word_from_phases((2, h - 4, 2))
    return (
        rank_four_defect_cross(actual, left, right)
        - rank_four_defect_cross(cap, left, right)
    )


def newton(values):
    differences = list(map(Fraction, values))
    out = []
    while differences:
        out.append(differences[0])
        differences = [
            later - earlier
            for earlier, later in zip(differences, differences[1:])
        ]
    return out


records = []
for left, right in ((1, 1), (1, 2), (2, 2)):
    for parity, base in ((1, 5), (0, 6)):
        values = [excess(base + 2 * m, left, right) for m in range(8)]
        coefficients = newton(values)
        while coefficients and coefficients[-1] == 0:
            coefficients.pop()
        assert all(coefficient > 0 for coefficient in coefficients)
        assert all(
            sum(coefficient * comb(m, order) for order, coefficient in enumerate(coefficients))
            == excess(base + 2 * m, left, right)
            for m in range(8, 13)
        )
        records.append(
            {
                "endpoint_lengths": [left, right],
                "phase_count_parity": parity,
                "base_phase_count": base,
                "newton_coefficients": [
                    coefficient.numerator for coefficient in coefficients
                ],
            }
        )

expected = [
    [5834, 20202, 37163, 40535, 26314, 9447, 1450],
    [13308, 35175, 54863, 52673, 30866, 10172, 1450],
    [15117, 48316, 84062, 87971, 55292, 19331, 2900],
    [33113, 82074, 122301, 113395, 64595, 20781, 2900],
    [37321, 112993, 188119, 190010, 115967, 39536, 5800],
    [80399, 189184, 271001, 243414, 135010, 42436, 5800],
]
assert [record["newton_coefficients"] for record in records] == expected
payload = {
    "name": "rank_four_degree_zero_cap_v1",
    "date": "2026-08-13",
    "agent": "codex",
    "command": COMMAND,
    "python": platform.python_version(),
    "parity_polynomials": records,
    "minimum_newton_coefficient": 1450,
    "all_newton_coefficients_positive": True,
    "all_degree_zero_cap_constants_nonnegative": True,
}
print(json.dumps(payload, indent=2, sort_keys=True))
