#!/usr/bin/env python3
"""Recover fixed codiagonal polynomials of the pretorsion Newton triangle.

The all-rank finite-loss theorem says that, for fixed h,

    a[k,k-h] / 2^k

is a polynomial in k of degree h.  This verifier interpolates the first six
such polynomials from the exact Newton triangle and checks every additional
stored value.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from fractions import Fraction
from math import factorial
import json
from pathlib import Path
import platform
import time


ROOT = Path(__file__).resolve().parents[2]
STABILITY_DATA = (
    ROOT
    / "data/type-a-pretorsion-combinatorics/pretorsion_top_stability_v1.json"
)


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
    for i, first in enumerate(left):
        for j, second in enumerate(right):
            result[i + j] += first * second
    return result


def scale(poly: list[Fraction], scalar: Fraction) -> list[Fraction]:
    return [scalar * value for value in poly]


def interpolate(points: list[tuple[int, Fraction]]) -> list[Fraction]:
    result = [Fraction(0)]
    for x_value, y_value in points:
        numerator = [Fraction(1)]
        denominator = Fraction(1)
        for other_x, _other_y in points:
            if other_x == x_value:
                continue
            numerator = multiply(numerator, [Fraction(-other_x), Fraction(1)])
            denominator *= x_value - other_x
        result = add(result, scale(numerator, y_value / denominator))
    return result


def evaluate(poly: list[Fraction], argument: int) -> Fraction:
    result = Fraction(0)
    for coefficient in reversed(poly):
        result = result * argument + coefficient
    return result


EXPECTED_SCALED = {
    0: [1],
    1: [-7, 7],
    2: [54, -125, 49],
    3: [-396, 1913, -1596, 343],
    4: [456, -28286, 39875, -17542, 2401],
    5: [131760, 365238, -929755, 643475, -176645, 16807],
}


def compute(max_h: int) -> dict:
    started = time.perf_counter()
    payload = json.loads(STABILITY_DATA.read_text(encoding="utf-8"))
    newton = {
        row["deficiency_k"]: row["coefficients_low_to_high_j"]
        for row in payload["newton_rows"]
    }
    maximum_k = max(newton)

    rows = []
    for depth in range(max_h + 1):
        points = [
            (defect, Fraction(newton[defect][defect - depth], 2**defect))
            for defect in range(max(depth, 1), max(depth, 1) + depth + 1)
        ]
        if depth == 0:
            points = [(1, Fraction(1))]
        polynomial = interpolate(points)
        assert len(polynomial) - 1 == depth
        assert all(
            evaluate(polynomial, defect)
            == Fraction(newton[defect][defect - depth], 2**defect)
            for defect in range(max(depth, 1), maximum_k + 1)
        )
        scale_factor = 4**depth * factorial(depth)
        scaled = [coefficient * scale_factor for coefficient in polynomial]
        assert all(value.denominator == 1 for value in scaled)
        scaled_integers = [value.numerator for value in scaled]
        assert scaled_integers == EXPECTED_SCALED[depth]
        assert scaled_integers[-1] == 7**depth
        rows.append(
            {
                "codiagonal_depth_h": depth,
                "identity": "a_(k,k-h)=2^k R_h(k)",
                "valid_from_k": depth,
                "R_h_coefficients_low_to_high": [str(value) for value in polynomial],
                "scale_factor_4_to_h_times_h_factorial": scale_factor,
                "scaled_integer_coefficients_low_to_high": scaled_integers,
            }
        )

    return {
        "schema": "pretorsion-newton-codiagonals-v1",
        "generated_at": datetime.now().astimezone().isoformat(),
        "agent": "codex",
        "method": "exact rational interpolation after the proved finite-loss degree bound",
        "scope": {
            "minimum_codiagonal_depth": 0,
            "maximum_codiagonal_depth": max_h,
            "stored_newton_maximum_deficiency": maximum_k,
        },
        "software": {
            "python": platform.python_version(),
            "platform": platform.platform(),
        },
        "assertions": {
            "all_additional_stored_values_match": True,
            "degree_equals_codiagonal_depth": True,
            "scaled_leading_coefficient_equals_7_to_h": True,
        },
        "rows": rows,
        "elapsed_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-h", type=int, default=5)
    args = parser.parse_args()
    if not 0 <= args.max_h <= 5:
        raise SystemExit("use 0 <= max-h <= 5")
    print(json.dumps(compute(args.max_h), indent=2))


if __name__ == "__main__":
    main()
