#!/usr/bin/env python3
"""Exact Newton certificates for rank-four gaps with at most five breaks.

For each phase count h=2,...,6 and each of its 2^h parity chambers, the
rank-four gap is a polynomial of total degree at most six in the half-length
variables.  This program determines that polynomial on its degree-six
simplex, converts it to the multivariate Newton basis, and does the same after
subtracting Claim 72's proposed second-extremal gap.

Run from the repository root:

    bash tools/uv-run python \
      experiments/type-a-pretorsion-combinatorics/rank_four_phase_newton.py
"""

from __future__ import annotations

import json
import platform
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path

import numpy as np
from subcat.type_a_rank_four import (
    FOURIER_SCALE,
    alternating_gap_contribution,
    negative_phase_mask,
    scaled_fourier_terms,
    second_extremal_candidate_gap,
)


REPO = Path(__file__).resolve().parents[2]
DATA = REPO / "data/type-a-pretorsion-combinatorics/rank_four_phase_newton_v1.json"
RESULTS = REPO / "results/type-a-pretorsion-combinatorics/rank_four_phase_newton_v1.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/type-a-pretorsion-combinatorics/rank_four_phase_newton.py"
)
DEGREE = 6
PHASE_COUNTS = range(2, 7)


def simplex_indices(variable_count: int, degree: int):
    for index in product(range(degree + 1), repeat=variable_count):
        if sum(index) <= degree:
            yield index


def forward_difference(
    values: dict[tuple[int, ...], int], index: tuple[int, ...]
) -> int:
    total = 0
    for point in product(*(range(value + 1) for value in index)):
        coefficient = (-1) ** (sum(index) - sum(point))
        for upper, lower in zip(index, point, strict=True):
            coefficient *= comb(upper, lower)
        total += coefficient * values[point]
    return total


def evaluate_newton(
    indices: list[tuple[int, ...]], coefficients: list[int], point: tuple[int, ...]
) -> int:
    return sum(
        coefficient
        * np.prod(
            [comb(value, order) for value, order in zip(point, index, strict=True)],
            dtype=object,
        )
        for index, coefficient in zip(indices, coefficients, strict=True)
    )


def fourier_arrays(n: int) -> tuple[np.ndarray, np.ndarray]:
    masks, contributions = [], []
    for support, coefficient in scaled_fourier_terms(n):
        masks.append(sum(1 << (position - 1) for position in support))
        contributions.append(alternating_gap_contribution(support, coefficient))
    return np.array(masks, dtype=np.uint32), np.array(contributions, dtype=np.int64)


def scaled_gaps_for_requests(
    requests: dict[int, list[tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]]]
) -> dict[tuple[int, ...], dict[tuple[int, ...], int]]:
    values_by_chamber: dict[tuple[int, ...], dict[tuple[int, ...], int]] = defaultdict(dict)
    for n, items in sorted(requests.items()):
        masks, contributions = fourier_arrays(n)
        for parities, point, lengths in items:
            y_mask = negative_phase_mask(lengths)
            odd = np.bitwise_count(np.bitwise_and(masks, y_mask)) & 1
            values_by_chamber[parities][point] = int(
                contributions[odd.astype(bool)].sum()
            )
    return values_by_chamber


def candidate_scaled(n: int) -> int:
    # The odd parity polynomial has the harmless formal value zero at n=3;
    # the second-extremal statement itself starts at n=4.
    if n == 3:
        return 0
    value = second_extremal_candidate_gap(n)
    assert value.denominator == 1
    return FOURIER_SCALE * value.numerator


def phase_certificate(phase_count: int) -> tuple[dict, dict]:
    indices = list(simplex_indices(phase_count, DEGREE))
    requests: dict[
        int, list[tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]]
    ] = defaultdict(list)
    for parities in product((1, 2), repeat=phase_count):
        for point in indices:
            lengths = tuple(
                2 * value + parity
                for value, parity in zip(point, parities, strict=True)
            )
            requests[sum(lengths) + 1].append((parities, point, lengths))
    values_by_chamber = scaled_gaps_for_requests(requests)

    chambers = []
    summary = {
        "phase_count": phase_count,
        "break_count": phase_count - 1,
        "parity_chambers": 1 << phase_count,
        "determining_points_per_chamber": len(indices),
        "gap_minimum_newton_coefficient": None,
        "gap_zero_newton_coefficients": 0,
        "excess_minimum_newton_coefficient": None,
        "excess_zero_newton_coefficients": 0,
        "minimum_excess_constant": None,
    }
    for parities, values in sorted(values_by_chamber.items()):
        gap_coefficients = [forward_difference(values, index) for index in indices]
        excess_values = {
            point: value - candidate_scaled(
                sum(
                    2 * coordinate + parity
                    for coordinate, parity in zip(point, parities, strict=True)
                )
                + 1
            )
            for point, value in values.items()
        }
        excess_coefficients = [
            forward_difference(excess_values, index) for index in indices
        ]
        assert min(gap_coefficients) >= 0
        assert min(excess_coefficients) >= 0
        excess_constant = excess_coefficients[0]
        if phase_count >= 3:
            assert excess_constant > 0

        summary["gap_minimum_newton_coefficient"] = min(
            gap_coefficients
            if summary["gap_minimum_newton_coefficient"] is None
            else gap_coefficients + [summary["gap_minimum_newton_coefficient"]]
        )
        summary["gap_zero_newton_coefficients"] += gap_coefficients.count(0)
        summary["excess_minimum_newton_coefficient"] = min(
            excess_coefficients
            if summary["excess_minimum_newton_coefficient"] is None
            else excess_coefficients + [summary["excess_minimum_newton_coefficient"]]
        )
        summary["excess_zero_newton_coefficients"] += excess_coefficients.count(0)
        summary["minimum_excess_constant"] = min(
            excess_constant
            if summary["minimum_excess_constant"] is None
            else summary["minimum_excess_constant"],
            excess_constant,
        )
        chambers.append(
            {
                "parities": "".join("O" if value == 1 else "E" for value in parities),
                "gap_newton_coefficients": gap_coefficients,
                "second_gap_excess_newton_coefficients": excess_coefficients,
            }
        )

    # One exact degree-seven axis check in every variable and parity chamber.
    outside_requests: dict[
        int, list[tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]]
    ] = defaultdict(list)
    for parities in product((1, 2), repeat=phase_count):
        for axis in range(phase_count):
            point = tuple(7 if index == axis else 0 for index in range(phase_count))
            lengths = tuple(
                2 * value + parity
                for value, parity in zip(point, parities, strict=True)
            )
            outside_requests[sum(lengths) + 1].append((parities, point, lengths))
    outside_values = scaled_gaps_for_requests(outside_requests)
    chamber_lookup = {
        tuple(1 if value == "O" else 2 for value in chamber["parities"]): chamber
        for chamber in chambers
    }
    outside_checks = 0
    for parities, values in outside_values.items():
        chamber = chamber_lookup[parities]
        for point, actual in values.items():
            predicted = evaluate_newton(
                indices, chamber["gap_newton_coefficients"], point
            )
            assert predicted == actual
            outside_checks += 1
    summary["outside_degree_seven_axis_checks"] = outside_checks

    return {
        "phase_count": phase_count,
        "degree": DEGREE,
        "newton_index_order": [list(index) for index in indices],
        "chambers": chambers,
    }, summary


def main() -> None:
    certificates, summaries = [], []
    for phase_count in PHASE_COUNTS:
        certificate, summary = phase_certificate(phase_count)
        certificates.append(certificate)
        summaries.append(summary)

    payload = {
        "name": "rank_four_phase_newton_v1",
        "date": "2026-08-12",
        "agent": "codex",
        "command": COMMAND,
        "python": platform.python_version(),
        "numpy": np.__version__,
        "scale": FOURIER_SCALE,
        "scope": "all parity chambers with two through six alternating phases",
        "method": "Claim 64 scaled Fourier kernel and exact degree-six Newton interpolation",
        "summaries": summaries,
        "certificates": certificates,
    }
    DATA.parent.mkdir(parents=True, exist_ok=True)
    RESULTS.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps(payload, separators=(",", ":")) + "\n")

    lines = [
        "# Rank-four alternating-phase Newton certificate",
        "",
        f"- Command: `{COMMAND}`",
        f"- Python: `{payload['python']}`; NumPy: `{payload['numpy']}`.",
        f"- Scope: {payload['scope']}.",
        "- Every rank-four gap Newton coefficient is nonnegative.",
        "- After subtracting Claim 72's second-extremal candidate, every Newton coefficient remains nonnegative.",
        "- For three through six phases the excess constant is strictly positive, so equality is impossible.",
        "",
        "| phases | breaks | parity chambers | coefficients/chamber | gap zeros | excess zeros | minimum excess constant | outside checks |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in summaries:
        lines.append(
            f"| {row['phase_count']} | {row['break_count']} | {row['parity_chambers']} | "
            f"{row['determining_points_per_chamber']} | {row['gap_zero_newton_coefficients']} | "
            f"{row['excess_zero_newton_coefficients']} | {row['minimum_excess_constant']} | "
            f"{row['outside_degree_seven_axis_checks']} |"
        )
    RESULTS.write_text("\n".join(lines) + "\n")
    print(json.dumps({"summaries": summaries}, indent=1))


if __name__ == "__main__":
    main()
