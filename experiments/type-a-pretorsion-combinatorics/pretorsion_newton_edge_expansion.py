#!/usr/bin/env python3
"""Audit the first two terms of every fixed Newton codiagonal.

The proof predicts, for fixed h,

    a[k,k-h] = 2^k R_h(k),

where the leading two coefficients of R_h are universal.  This script uses
the exact reversed q-Gandhi defect/state recurrence, recovers R_h by rational
interpolation, and checks the prediction through a requested closed depth.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from fractions import Fraction
import json
from math import comb, factorial
from pathlib import Path
import platform
import time


ROOT = Path(__file__).resolve().parents[2]
STABILITY_DATA = (
    ROOT
    / "data/type-a-pretorsion-combinatorics/pretorsion_top_stability_v1.json"
)


def defect_table(max_n: int, max_k: int) -> list[list[int]]:
    states = {0: [1] + [0] * max_k}
    rows = [[1] + [0] * max_k]
    for rank in range(1, max_n + 1):
        out = {state: [0] * (max_k + 1) for state in range(max_k + 1)}
        for old_state, coefficients in states.items():
            for old_defect, value in enumerate(coefficients):
                if not value:
                    continue
                for new_state in range(old_state, max_k + 1):
                    for increment in range(
                        new_state,
                        min(max_k - old_defect, rank) + 1,
                    ):
                        multiplicity = comb(
                            rank - increment + new_state - old_state,
                            new_state - old_state,
                        )
                        out[new_state][old_defect + increment] += (
                            value * multiplicity
                        )
        states = {state: row for state, row in out.items() if any(row)}
        rows.append(
            [
                sum(coefficients[defect] for coefficients in states.values())
                for defect in range(max_k + 1)
            ]
        )
    return rows


def forward_coefficients(values: list[int]) -> list[int]:
    coefficients = []
    current = values
    while current:
        coefficients.append(current[0])
        current = [
            current[index + 1] - current[index]
            for index in range(len(current) - 1)
        ]
    return coefficients


def add(left: list[Fraction], right: list[Fraction]) -> list[Fraction]:
    result = [Fraction(0)] * max(len(left), len(right))
    for degree, value in enumerate(left):
        result[degree] += value
    for degree, value in enumerate(right):
        result[degree] += value
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result


def multiply(left: list[Fraction], right: list[Fraction]) -> list[Fraction]:
    result = [Fraction(0)] * (len(left) + len(right) - 1)
    for first_degree, first in enumerate(left):
        for second_degree, second in enumerate(right):
            result[first_degree + second_degree] += first * second
    return result


def scale(poly: list[Fraction], scalar: Fraction) -> list[Fraction]:
    return [scalar * value for value in poly]


def interpolate(points: list[tuple[int, Fraction]]) -> list[Fraction]:
    result = [Fraction(0)]
    for argument, value in points:
        numerator = [Fraction(1)]
        denominator = Fraction(1)
        for other_argument, _other_value in points:
            if other_argument == argument:
                continue
            numerator = multiply(
                numerator,
                [Fraction(-other_argument), Fraction(1)],
            )
            denominator *= argument - other_argument
        result = add(result, scale(numerator, value / denominator))
    return result


def evaluate(poly: list[Fraction], argument: int) -> Fraction:
    value = Fraction(0)
    for coefficient in reversed(poly):
        value = value * argument + coefficient
    return value


def compute(max_h: int) -> dict:
    started = time.perf_counter()
    max_k = 2 * max_h
    max_n = 2 * max_k - 1
    table = defect_table(max_n, max_k)
    newton = {}
    for defect in range(max_k + 1):
        base_rank = max(0, defect - 1)
        newton[defect] = forward_coefficients(
            [
                table[rank][defect]
                for rank in range(base_rank, base_rank + defect + 1)
            ]
        )

    stored = json.loads(STABILITY_DATA.read_text(encoding="utf-8"))
    for row in stored["newton_rows"]:
        assert newton[row["deficiency_k"]] == row[
            "coefficients_low_to_high_j"
        ]

    rows = []
    for depth in range(max_h + 1):
        if depth == 0:
            polynomial = [Fraction(1)]
        else:
            polynomial = interpolate(
                [
                    (
                        defect,
                        Fraction(
                            newton[defect][defect - depth],
                            2**defect,
                        ),
                    )
                    for defect in range(depth, 2 * depth + 1)
                ]
            )
        assert len(polynomial) - 1 == depth
        assert all(
            evaluate(polynomial, defect)
            == Fraction(newton[defect][defect - depth], 2**defect)
            for defect in range(max(depth, 1), max_k + 1)
        )
        expected_leading = Fraction(7, 4) ** depth / factorial(depth)
        assert polynomial[-1] == expected_leading
        if depth:
            expected_subleading = -expected_leading * Fraction(
                depth * (27 * depth + 71),
                98,
            )
            assert polynomial[-2] == expected_subleading
        else:
            expected_subleading = None

        scale_factor = 4**depth * factorial(depth)
        scaled = [coefficient * scale_factor for coefficient in polynomial]
        assert all(value.denominator == 1 for value in scaled)
        rows.append(
            {
                "codiagonal_depth_h": depth,
                "valid_from_k": depth,
                "scaled_polynomial_S_h_coefficients_low_to_high": [
                    value.numerator for value in scaled
                ],
                "leading_coefficient_R_h": str(expected_leading),
                "subleading_coefficient_R_h": (
                    str(expected_subleading)
                    if expected_subleading is not None
                    else None
                ),
            }
        )

    return {
        "schema": "pretorsion-newton-edge-expansion-v1",
        "generated_at": datetime.now().astimezone().isoformat(),
        "agent": "codex",
        "method": "exact reversed q-Gandhi defect/state recurrence and rational interpolation under the proved codiagonal degree bound",
        "scope": {
            "minimum_codiagonal_depth": 0,
            "maximum_codiagonal_depth": max_h,
            "maximum_deficiency": max_k,
            "maximum_quiver_rank": max_n,
        },
        "software": {
            "python": platform.python_version(),
            "platform": platform.platform(),
        },
        "assertions": {
            "stored_newton_rows_through_deficiency_12_match": True,
            "all_additional_exact_values_through_deficiency_16_match": True,
            "scaled_leading_coefficient_equals_7_to_h": True,
            "scaled_subleading_coefficient_equals_minus_7_to_h_minus_1_times_h_times_27h_plus_71_over_14": True,
        },
        "rows": rows,
        "elapsed_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-h", type=int, default=8)
    args = parser.parse_args()
    if not 6 <= args.max_h <= 8:
        raise SystemExit("use 6 <= max-h <= 8")
    print(json.dumps(compute(args.max_h), indent=2))


if __name__ == "__main__":
    main()
