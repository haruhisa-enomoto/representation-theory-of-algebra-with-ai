#!/usr/bin/env python3
"""Exact endpoint-cross test for the sharp rank-four phase inequality.

The endpoint blocks are alternating of lengths one or two and repeat the
adjacent interior endpoint direction, as they do at deviation-phase
boundaries.  Every binary interior word through length fourteen is exhausted.

Run from the repository root:

    bash tools/uv-run python \
      experiments/type-a-pretorsion-combinatorics/rank_four_endpoint_cross.py
"""

from __future__ import annotations

import json
import platform
from functools import lru_cache
from pathlib import Path

from subcat.type_a_rank_four import (
    FOURIER_SCALE,
    scaled_fourier_terms,
    second_extremal_candidate_gap,
    walsh_transform,
)


REPO = Path(__file__).resolve().parents[2]
DATA = REPO / "data/type-a-pretorsion-combinatorics/rank_four_endpoint_cross_v1.json"
RESULTS = REPO / "results/type-a-pretorsion-combinatorics/rank_four_endpoint_cross_v1.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/type-a-pretorsion-combinatorics/rank_four_endpoint_cross.py"
)
MAX_INTERIOR_LENGTH = 14


@lru_cache(maxsize=None)
def gap_table(length: int) -> tuple[tuple[int, ...], int]:
    fourier = [0] * (1 << length)
    for support, coefficient in scaled_fourier_terms(length + 1):
        mask = sum(1 << (position - 1) for position in support)
        fourier[mask] = coefficient
    values = walsh_transform(fourier)
    alternating_mask = sum(
        1 << (position - 1)
        for position in range(1, length + 1)
        if position % 2
    )
    base = values[alternating_mask]
    return tuple(value - base for value in values), base


def word_mask(word: tuple[int, ...]) -> int:
    return sum(1 << position for position, value in enumerate(word) if value == -1)


def rank_four_gap(word: tuple[int, ...]) -> int:
    values, _ = gap_table(len(word))
    return values[word_mask(word)]


def alternating_ending(length: int, last: int) -> tuple[int, ...]:
    return tuple(
        last * (-1) ** (length - 1 - position) for position in range(length)
    )


def alternating_starting(length: int, first: int) -> tuple[int, ...]:
    return tuple(first * (-1) ** position for position in range(length))


def endpoint_cross(word: tuple[int, ...], left: int, right: int) -> int:
    prefix = alternating_ending(left, word[0])
    suffix = alternating_starting(right, word[-1])
    return (
        rank_four_gap(prefix + word + suffix)
        - rank_four_gap(prefix + word)
        - rank_four_gap(word + suffix)
        + rank_four_gap(word)
    )


def scaled_candidate_for_length(length: int) -> int:
    n = length + 1
    if n <= 3:
        return 0
    value = second_extremal_candidate_gap(n)
    assert value.denominator == 1
    return FOURIER_SCALE * value.numerator


def candidate_cross(interior: int, left: int, right: int) -> int:
    return (
        scaled_candidate_for_length(left + interior + right)
        - scaled_candidate_for_length(left + interior)
        - scaled_candidate_for_length(interior + right)
        + scaled_candidate_for_length(interior)
    )


def mask_word(mask: int, length: int) -> tuple[int, ...]:
    return tuple(-1 if mask >> position & 1 else 1 for position in range(length))


def main() -> None:
    records = []
    for left in (1, 2):
        for right in (1, 2):
            for length in range(1, MAX_INTERIOR_LENGTH + 1):
                cross_values = []
                excess_values = []
                for mask in range(1 << length):
                    word = mask_word(mask, length)
                    cross = endpoint_cross(word, left, right)
                    cross_values.append(cross)
                    excess_values.append(
                        cross - candidate_cross(length, left, right)
                    )
                minimum_cross = min(cross_values)
                minimum_excess = min(excess_values)
                assert minimum_cross > 0
                assert minimum_excess > 0
                records.append(
                    {
                        "left_endpoint_length": left,
                        "right_endpoint_length": right,
                        "interior_length": length,
                        "interior_words": 1 << length,
                        "minimum_cross_scaled": minimum_cross,
                        "minimum_cross": minimum_cross // FOURIER_SCALE,
                        "minimum_excess_scaled": minimum_excess,
                        "minimum_excess": minimum_excess // FOURIER_SCALE,
                        "cross_minimizer_count": cross_values.count(minimum_cross),
                        "excess_minimizer_count": excess_values.count(minimum_excess),
                    }
                )

    payload = {
        "name": "rank_four_endpoint_cross_v1",
        "date": "2026-08-12",
        "agent": "codex",
        "command": COMMAND,
        "python": platform.python_version(),
        "scale": FOURIER_SCALE,
        "scope": (
            "all four endpoint-length pairs in {1,2}^2 and every binary "
            "interior word of length 1 through 14"
        ),
        "records": records,
    }
    DATA.parent.mkdir(parents=True, exist_ok=True)
    RESULTS.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps(payload, indent=1) + "\n")

    lines = [
        "# Rank-four endpoint-cross certificate",
        "",
        f"- Command: `{COMMAND}`",
        f"- Python: `{payload['python']}`.",
        f"- Scope: {payload['scope']}.",
        "- Every defect cross-difference is strictly positive.",
        "- Every cross-difference remains strictly positive after subtracting the Claim 72 first-gap cross-difference.",
        "",
        "| endpoint lengths | interior length | words | minimum cross | minimum excess |",
        "|:---:|---:|---:|---:|---:|",
    ]
    for row in records:
        lines.append(
            f"| {row['left_endpoint_length']},{row['right_endpoint_length']} | "
            f"{row['interior_length']} | {row['interior_words']} | "
            f"{row['minimum_cross']} | {row['minimum_excess']} |"
        )
    RESULTS.write_text("\n".join(lines) + "\n")
    print(json.dumps({"scope": payload["scope"], "records": records}, indent=1))


if __name__ == "__main__":
    main()
