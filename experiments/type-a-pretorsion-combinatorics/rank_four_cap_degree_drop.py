#!/usr/bin/env python3
"""Exact operator certificate for the arbitrary-phase cap degree drop.

Run from the repository root:

    bash tools/uv-run python \
      experiments/type-a-pretorsion-combinatorics/rank_four_cap_degree_drop.py
"""

from __future__ import annotations

import json
import platform
from itertools import product

from subcat.type_a_rank_four import rank_four_contracted_cross_kernel


ORDER = 6
PATTERNS = tuple(
    pattern
    for size in range(ORDER + 1)
    for pattern in product((-1, 1), repeat=size)
)
INDEX = {pattern: index for index, pattern in enumerate(PATTERNS)}
COMMAND = (
    "bash tools/uv-run python "
    "experiments/type-a-pretorsion-combinatorics/"
    "rank_four_cap_degree_drop.py"
)


def add(*vectors: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(values) for values in zip(*vectors, strict=True))


def scale(vector: tuple[int, ...], scalar: int) -> tuple[int, ...]:
    return tuple(scalar * value for value in vector)


def append(vector: tuple[int, ...], letter: int) -> tuple[int, ...]:
    out = list(vector)
    for pattern, index in INDEX.items():
        if pattern and pattern[-1] == letter:
            out[index] += vector[INDEX[pattern[:-1]]]
    return tuple(out)


def derivative(vector: tuple[int, ...], letter: int) -> tuple[int, ...]:
    return add(append(vector, letter), scale(vector, -1))


def unsigned_letter(vector: tuple[int, ...]) -> tuple[int, ...]:
    return add(derivative(vector, -1), derivative(vector, 1))


def ordered_pair(vector: tuple[int, ...], first: int) -> tuple[int, ...]:
    return derivative(derivative(vector, first), -first)


def power(vector, operator, exponent):
    for _ in range(exponent):
        vector = operator(vector)
    return vector


def evaluate(vector, weights):
    return sum(
        weights[pattern] * vector[INDEX[pattern]] for pattern in PATTERNS
    )


def main() -> None:
    zero = [0] * len(PATTERNS)
    zero[INDEX[()]] = 1
    empty = tuple(zero)
    records = []
    for left, right in ((1, 1), (1, 2), (2, 1), (2, 2)):
        endpoint_records = []
        for first, last in product((-1, 1), repeat=2):
            weights = rank_four_contracted_cross_kernel(
                left, right, first, last
            )
            degree_six = evaluate(
                power(empty, unsigned_letter, 6), weights
            )
            degree_five = evaluate(
                power(empty, unsigned_letter, 5), weights
            )
            residue_values = []
            for position in range(6):
                signed = []
                for sign in (-1, 1):
                    vector = power(empty, unsigned_letter, position)
                    vector = derivative(vector, sign)
                    vector = power(
                        vector, unsigned_letter, 5 - position
                    )
                    signed.append(evaluate(vector, weights))
                assert signed[0] == signed[1]
                residue_values.append(signed[0])
            pair_values = []
            for position in range(5):
                signed = []
                for sign in (-1, 1):
                    vector = power(empty, unsigned_letter, position)
                    vector = ordered_pair(vector, sign)
                    vector = power(
                        vector, unsigned_letter, 4 - position
                    )
                    signed.append(evaluate(vector, weights))
                assert signed[0] == signed[1]
                pair_values.append(signed[0])
            endpoint_records.append(
                {
                    "first_sign": first,
                    "last_sign": last,
                    "degree_six": degree_six,
                    "degree_five": degree_five,
                    "residue_values": residue_values,
                    "pair_values": pair_values,
                }
            )
        assert all(
            record["degree_six"] == endpoint_records[0]["degree_six"]
            and record["degree_five"]
            == endpoint_records[0]["degree_five"]
            and record["residue_values"]
            == endpoint_records[0]["residue_values"]
            and record["pair_values"]
            == endpoint_records[0]["pair_values"]
            for record in endpoint_records
        )
        records.append(
            {
                "endpoint_lengths": [left, right],
                "degree_six": endpoint_records[0]["degree_six"],
                "degree_five": endpoint_records[0]["degree_five"],
                "residue_values": endpoint_records[0]["residue_values"],
                "pair_values": endpoint_records[0]["pair_values"],
            }
        )
    assert records[2] == {
        **records[1],
        "endpoint_lengths": [2, 1],
    }
    payload = {
        "name": "rank_four_cap_degree_drop_v1",
        "date": "2026-08-13",
        "agent": "codex",
        "command": COMMAND,
        "python": platform.python_version(),
        "subsequence_order": ORDER,
        "identity_cases": 4 * 4,
        "all_sign_and_position_identities_hold": True,
        "cap_difference_degree_bound": 4,
        "endpoints": records,
    }
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
