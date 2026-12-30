#!/usr/bin/env python3
"""Verify stable Newton positivity for top coefficients of q-Gandhi rows.

The calculation uses the exact defect/state recurrence obtained by reversing
both q-degree and terminal x-degree in

    B_(t+1)(x,q) = Delta_q(x^2 B_t(x,q)).

It does not enumerate pretorsion theories or terrain graphs.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from fractions import Fraction
import json
from math import comb
from pathlib import Path
import platform
import time


ROOT = Path(__file__).resolve().parents[2]
MIDDLE_DATA = (
    ROOT
    / "data/type-a-pretorsion-combinatorics/middle_graded_linear_a_v1.json"
)


def defect_table(max_n: int, max_k: int) -> list[list[int]]:
    """Return c[n][k]=[q^(binom(n+1,2)-k)] B_(n+1)(1,q)."""

    # At time t, states[s][k] is the coefficient whose x-degree is t-s
    # and whose q-degree is binom(t+1,2)-k.
    states = {0: [1] + [0] * max_k}
    rows = [[1] + [0] * max_k]
    for t in range(1, max_n + 1):
        out = {state: [0] * (max_k + 1) for state in range(max_k + 1)}
        for old_state, coefficients in states.items():
            for old_defect, value in enumerate(coefficients):
                if not value:
                    continue
                for new_state in range(old_state, max_k + 1):
                    for increment in range(
                        new_state,
                        min(max_k - old_defect, t) + 1,
                    ):
                        multiplicity = comb(
                            t - increment + new_state - old_state,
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
    result = []
    current = values
    while current:
        result.append(current[0])
        current = [
            current[index + 1] - current[index]
            for index in range(len(current) - 1)
        ]
    return result


def evaluate_newton(coefficients: list[int], argument: int) -> int:
    return sum(
        coefficient * comb(argument, degree)
        for degree, coefficient in enumerate(coefficients)
    )


def explicit_formula(n: int, defect: int) -> Fraction:
    formulas = {
        0: Fraction(1),
        1: Fraction(2 * n),
        2: Fraction((n - 1) * (2 * n + 3)),
        3: Fraction((2 * n + 1) * (2 * n * n + 2 * n - 9), 3),
        4: Fraction(n * (2 * n + 3) * (2 * n * n + 3 * n - 17), 6),
        5: Fraction(
            (n + 2) * (2 * n + 3) * (2 * n**3 + 3 * n * n - 29 * n + 15),
            15,
        ),
        6: Fraction(
            (n - 1)
            * (
                8 * n**5
                + 68 * n**4
                + 58 * n**3
                - 617 * n * n
                - 1515 * n
                - 720
            ),
            90,
        ),
    }
    return formulas[defect]


def compute(max_n: int, max_k: int) -> dict:
    started = time.perf_counter()
    assert max_n >= 2 * max_k - 1
    table = defect_table(max_n, max_k)

    stored = json.loads(MIDDLE_DATA.read_text(encoding="utf-8"))
    for row in stored["rows"]:
        n = row["n"]
        coefficients = row["coefficients_low_to_high"]
        maximum = min(max_k, len(coefficients) - 1)
        assert all(
            table[n][defect] == coefficients[-1 - defect]
            for defect in range(maximum + 1)
        )

    newton_rows = []
    for defect in range(max_k + 1):
        base_rank = max(0, defect - 1)
        interpolation_values = [
            table[n][defect]
            for n in range(base_rank, base_rank + defect + 1)
        ]
        newton = forward_coefficients(interpolation_values)
        assert all(coefficient >= 0 for coefficient in newton)
        assert newton[-1] == 2**defect
        assert all(
            table[n][defect]
            == evaluate_newton(newton, n - base_rank)
            for n in range(base_rank, max_n + 1)
        )
        if defect <= 6:
            assert all(
                explicit_formula(n, defect).denominator == 1
                and explicit_formula(n, defect).numerator == table[n][defect]
                for n in range(base_rank, max_n + 1)
            )
        newton_rows.append(
            {
                "deficiency_k": defect,
                "stable_from_quiver_rank": base_rank,
                "basis": "binomial(n-k+1,j)" if defect else "1",
                "coefficients_low_to_high_j": newton,
            }
        )

    return {
        "schema": "pretorsion-top-stability-v1",
        "generated_at": datetime.now().astimezone().isoformat(),
        "agent": "codex",
        "method": "exact reversed q-degree/x-state recurrence for first-kind q-Gandhi polynomials",
        "scope": {
            "maximum_quiver_rank": max_n,
            "maximum_deficiency": max_k,
            "stored_full_q_gandhi_cross_check_maximum_rank": max(
                row["n"] for row in stored["rows"]
            ),
        },
        "software": {
            "python": platform.python_version(),
            "platform": platform.platform(),
        },
        "assertions": {
            "stability_from_n_equals_k_minus_1": True,
            "newton_coefficients_nonnegative_integers": True,
            "top_newton_coefficient_equals_2_to_k": True,
            "explicit_formulas_through_k_6_match": True,
            "stored_full_q_gandhi_rows_match": True,
        },
        "newton_rows": newton_rows,
        "elapsed_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=30)
    parser.add_argument("--max-k", type=int, default=12)
    args = parser.parse_args()
    if not 1 <= args.max_k <= 16:
        raise SystemExit("use 1 <= max-k <= 16")
    if not 2 * args.max_k - 1 <= args.max_n <= 60:
        raise SystemExit("use 2*max-k-1 <= max-n <= 60")
    print(json.dumps(compute(args.max_n, args.max_k), indent=2))


if __name__ == "__main__":
    main()
