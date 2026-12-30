#!/usr/bin/env python3
"""Verify the second-order Genocchi-core refinement in finite rank.

The path-edge-free terrain polynomial is computed from the second-kind
q-Gandhi recurrence.  The canonical Genocchi core is computed independently
from the first-kind Stieltjes fraction.  A contracted Motzkin model provides
a second check on the terrain rows in the recorded range.
"""

from __future__ import annotations

import argparse
from datetime import datetime
import json
from math import comb
from pathlib import Path
import platform
import time


Polynomial = list[int]
BivariatePolynomial = dict[tuple[int, int], int]


def trim(row: Polynomial) -> Polynomial:
    while len(row) > 1 and row[-1] == 0:
        row.pop()
    return row


def add(left: Polynomial, right: Polynomial) -> Polynomial:
    return trim(
        [
            (left[i] if i < len(left) else 0)
            + (right[i] if i < len(right) else 0)
            for i in range(max(len(left), len(right)))
        ]
    )


def subtract(left: Polynomial, right: Polynomial) -> Polynomial:
    return trim(
        [
            (left[i] if i < len(left) else 0)
            - (right[i] if i < len(right) else 0)
            for i in range(max(len(left), len(right)))
        ]
    )


def multiply(left: Polynomial, right: Polynomial) -> Polynomial:
    result = [0] * (len(left) + len(right) - 1)
    for i, left_coefficient in enumerate(left):
        for j, right_coefficient in enumerate(right):
            result[i + j] += left_coefficient * right_coefficient
    return trim(result)


def derivative(row: Polynomial) -> Polynomial:
    return [degree * row[degree] for degree in range(1, len(row))] or [0]


def evaluate_at_minus_one(row: Polynomial) -> int:
    return sum(
        coefficient * (-1) ** degree
        for degree, coefficient in enumerate(row)
    )


def derivative_at_minus_one(row: Polynomial) -> int:
    return evaluate_at_minus_one(derivative(row))


def shift_q(row: Polynomial, amount: int = 1) -> Polynomial:
    return [0] * amount + row


def divide_one_plus_q(row: Polynomial) -> Polynomial:
    if row == [0]:
        return [0]
    quotient: Polynomial = []
    previous = 0
    for coefficient in row[:-1]:
        current = coefficient - previous
        quotient.append(current)
        previous = current
    assert row[-1] == previous
    return trim(quotient or [0])


def second_kind_next(poly: BivariatePolynomial) -> BivariatePolynomial:
    result: BivariatePolynomial = {}
    for (x_degree, q_degree), coefficient in poly.items():
        for new_x_degree in range(x_degree + 1):
            power = x_degree - new_x_degree + 1
            for q_increment in range(power + 1):
                key = (new_x_degree + q_increment, q_degree + q_increment)
                result[key] = result.get(key, 0) + coefficient * comb(
                    power, q_increment
                )
    return result


def second_kind_at_one(index: int) -> Polynomial:
    poly: BivariatePolynomial = {(0, 0): 1}
    for _ in range(1, index):
        poly = second_kind_next(poly)
    maximum = max(q_degree for _, q_degree in poly)
    row = [0] * (maximum + 1)
    for (_, q_degree), coefficient in poly.items():
        row[q_degree] += coefficient
    return trim(row)


def terrain_rank_polynomial(vertex_count: int) -> Polynomial:
    row = second_kind_at_one(vertex_count)
    for _ in range(vertex_count - 1):
        row = divide_one_plus_q(row)
    return row


def q_integer(length: int) -> Polynomial:
    return [1] * length


def q2_integer(length: int) -> Polynomial:
    result = [0] * (2 * length - 1)
    for degree in range(0, len(result), 2):
        result[degree] = 1
    return result


def second_kind_base_weight(index: int) -> Polynomial:
    if index % 2:
        half = (index + 1) // 2
        return multiply(q_integer(2 * half - 1), q2_integer(half))
    half = index // 2
    return multiply(q2_integer(half), q_integer(2 * half + 1))


def first_kind_weight(height: int) -> Polynomial:
    if height % 2:
        half = (height + 1) // 2
        return multiply(q_integer(half), q_integer(half))
    half = height // 2
    return multiply(q_integer(half), q_integer(half + 1))


def first_kind_at_one(index: int) -> Polynomial:
    if index == 0:
        return [1]
    states: dict[int, Polynomial] = {0: [1]}
    for step in range(2 * index):
        remaining = 2 * index - step - 1
        children: dict[int, Polynomial] = {}
        for height, row in states.items():
            if height + 1 <= remaining:
                children[height + 1] = add(children.get(height + 1, [0]), row)
            if height:
                weighted = multiply(row, first_kind_weight(height))
                children[height - 1] = add(
                    children.get(height - 1, [0]), weighted
                )
        states = children
    assert set(states) == {0}
    return states[0]


def canonical_rank_polynomial(r: int) -> Polynomial:
    first_kind = first_kind_at_one(r - 1)
    result = [0] * (r + 2 * (len(first_kind) - 1))
    for degree, coefficient in enumerate(first_kind):
        result[r - 1 + 2 * degree] = coefficient
    return trim(result)


def motzkin_terrain_rank_polynomial(r: int) -> Polynomial:
    """Contract the paired second-kind S-fraction to even Motzkin length."""
    length = 2 * (r - 1)
    states: dict[int, Polynomial] = {0: [1]}
    for step in range(length):
        remaining = length - step - 1
        children: dict[int, Polynomial] = {}
        for height, row in states.items():
            if height + 1 <= remaining:
                children[height + 1] = add(
                    children.get(height + 1, [0]), row
                )
            if height <= remaining:
                level_weight = multiply(
                    [1, 1], second_kind_base_weight(height + 1)
                )
                children[height] = add(
                    children.get(height, [0]), multiply(row, level_weight)
                )
            if height:
                down_weight = shift_q(
                    multiply(
                        second_kind_base_weight(height),
                        second_kind_base_weight(height + 1),
                    )
                )
                children[height - 1] = add(
                    children.get(height - 1, [0]),
                    multiply(row, down_weight),
                )
        states = children
    assert set(states) == {0}
    return states[0]


def substitute_q_squared(row: Polynomial) -> Polynomial:
    result = [0] * (2 * len(row) - 1)
    for degree, coefficient in enumerate(row):
        result[2 * degree] = coefficient
    return trim(result)


def scaled_canonical_weight(height: int) -> Polynomial:
    return shift_q(substitute_q_squared(first_kind_weight(height)))


def verify_first_jet_weights(maximum_height: int) -> None:
    for height in range(1, maximum_height + 1):
        contracted = shift_q(
            multiply(
                second_kind_base_weight(height),
                second_kind_base_weight(height + 1),
            )
        )
        canonical = scaled_canonical_weight(height)
        assert evaluate_at_minus_one(contracted) == evaluate_at_minus_one(
            canonical
        )
        assert derivative_at_minus_one(contracted) == 2 * (
            derivative_at_minus_one(canonical)
        )


def certify_rank(r: int) -> dict:
    terrain = terrain_rank_polynomial(2 * r)
    core = canonical_rank_polynomial(r)
    first_remainder = subtract(terrain, core)
    first_quotient = divide_one_plus_q(first_remainder)
    marked_core = derivative(core)
    second_remainder = subtract(first_quotient, marked_core)
    second_quotient = divide_one_plus_q(second_remainder)

    assert multiply([1, 1], first_quotient) == first_remainder
    assert multiply([1, 1], second_quotient) == second_remainder
    assert multiply([1, 1], multiply([1, 1], second_quotient)) == subtract(
        terrain,
        add(core, multiply([1, 1], marked_core)),
    )
    assert min(first_quotient) >= 0
    assert min(second_quotient) >= 0
    assert derivative_at_minus_one(terrain) == 2 * derivative_at_minus_one(
        core
    )
    assert evaluate_at_minus_one(first_quotient) == derivative_at_minus_one(
        core
    )
    return {
        "r": r,
        "vertex_count": 2 * r,
        "terrain_degree": len(terrain) - 1,
        "core_degree": len(core) - 1,
        "terrain_count": sum(terrain),
        "core_count": sum(core),
        "marked_core_count": sum(marked_core),
        "first_quotient_count": sum(first_quotient),
        "second_quotient_count": sum(second_quotient),
        "first_quotient_minimum_coefficient": min(first_quotient),
        "second_quotient_minimum_coefficient": min(second_quotient),
        "terrain_derivative_at_minus_one": derivative_at_minus_one(terrain),
        "core_derivative_at_minus_one": derivative_at_minus_one(core),
        "second_quotient_at_minus_one": evaluate_at_minus_one(
            second_quotient
        ),
        "second_quotient_degree": len(second_quotient) - 1,
        "second_quotient_coefficients": second_quotient,
        "second_quotient_prefix": second_quotient[:10],
        "second_quotient_suffix": second_quotient[-10:],
    }


def compute(max_r: int) -> dict:
    started = time.perf_counter()
    assert 1 <= max_r <= 20
    motzkin_cross_check_through = min(max_r, 8)
    for r in range(1, motzkin_cross_check_through + 1):
        assert motzkin_terrain_rank_polynomial(r) == terrain_rank_polynomial(
            2 * r
        )
    verify_first_jet_weights(2 * max_r)
    rows = [certify_rank(r) for r in range(1, max_r + 1)]
    return {
        "schema": "terrain-second-order-core-v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "backend": "exact first- and second-kind q-Gandhi recurrences and contracted Motzkin paths",
        "python": platform.python_version(),
        "platform": platform.platform(),
        "deterministic": True,
        "scope": {
            "coefficientwise_second_quotient_r": [1, max_r],
            "independent_motzkin_cross_check_r": [
                1,
                motzkin_cross_check_through,
            ],
            "contracted_weight_first_jet_height": [1, 2 * max_r],
        },
        "identity": "P_(2r)=C_r+(1+q)C_r'+(1+q)^2 D_r",
        "conventions": {
            "P_(2r)": "edge-rank polynomial of path-edge-free terrain graphs on [2r]",
            "C_r": "q^(r-1) B_(r-1)(1,q^2), the canonical sparse-lift rank polynomial",
            "prime": "formal derivative with respect to q",
        },
        "rows": rows,
        "elapsed_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-r", type=int, default=20)
    parser.add_argument("--compact", action="store_true")
    parser.add_argument("--output-json", type=Path)
    args = parser.parse_args()
    serialized = json.dumps(
        compute(args.max_r),
        indent=None if args.compact else 2,
    )
    if args.output_json is not None:
        args.output_json.write_text(serialized + "\n")
    else:
        print(serialized)


if __name__ == "__main__":
    main()
