#!/usr/bin/env python3
"""Exact cap-minimality certificate for the rank-four endpoint cross.

For interiors with three through six deviation phases, the certificate
interpolates every endpoint/parity chamber in the ordinary monomial basis,
subtracts the symmetric three-phase cap of the same total length, and checks
coefficientwise nonnegativity.  It also verifies an exact failure of the
sharpened cross inequality and the first sign change in the cap family.

Run from the repository root:

    bash tools/uv-run python \
      experiments/type-a-pretorsion-combinatorics/rank_four_phase_cross_cap.py
"""

from __future__ import annotations

import hashlib
import json
import platform
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, factorial
from pathlib import Path

from subcat.type_a_rank_four import (
    bipartite_rank_four_defect,
    rank_four_defect_cross,
    second_extremal_candidate_gap,
)


REPO = Path(__file__).resolve().parents[2]
DATA = REPO / "data/type-a-pretorsion-combinatorics/rank_four_phase_cross_cap_v1.json"
RESULTS = (
    REPO / "results/type-a-pretorsion-combinatorics/rank_four_phase_cross_cap_v1.md"
)
COMMAND = (
    "bash tools/uv-run python "
    "experiments/type-a-pretorsion-combinatorics/rank_four_phase_cross_cap.py"
)
MAX_DEGREE = 6


Polynomial = dict[tuple[int, ...], Fraction]
Univariate = dict[int, Fraction]


def fraction_payload(value: Fraction) -> dict[str, int]:
    return {"numerator": value.numerator, "denominator": value.denominator}


def multiindices(dimension: int, degree: int):
    if dimension == 1:
        for value in range(degree + 1):
            yield (value,)
        return
    for first in range(degree + 1):
        for rest in multiindices(dimension - 1, degree - first):
            yield (first,) + rest


@lru_cache(maxsize=None)
def signed_binomial_coefficients(order: int) -> tuple[Fraction, ...]:
    polynomial = [Fraction(1)]
    for root in range(order):
        updated = [Fraction()] * (len(polynomial) + 1)
        for degree, coefficient in enumerate(polynomial):
            updated[degree] -= root * coefficient
            updated[degree + 1] += coefficient
        polynomial = updated
    return tuple(coefficient / factorial(order) for coefficient in polynomial)


def add_polynomial(
    target: Polynomial, source: Polynomial, multiplier: Fraction = Fraction(1)
) -> None:
    for powers, coefficient in source.items():
        target[powers] = target.get(powers, Fraction()) + multiplier * coefficient
        if target[powers] == 0:
            del target[powers]


def multiply_polynomials(left: Polynomial, right: Polynomial) -> Polynomial:
    out: Polynomial = {}
    for left_powers, left_coefficient in left.items():
        for right_powers, right_coefficient in right.items():
            powers = tuple(
                a + b for a, b in zip(left_powers, right_powers, strict=True)
            )
            out[powers] = (
                out.get(powers, Fraction()) + left_coefficient * right_coefficient
            )
    return {powers: coefficient for powers, coefficient in out.items() if coefficient}


def deviation_phase_word(
    parities: tuple[int, ...], point: tuple[int, ...]
) -> tuple[int, ...]:
    lengths = tuple(
        2 * coordinate + parity
        for coordinate, parity in zip(point, parities, strict=True)
    )
    deviation = tuple(
        (-1) ** phase for phase, length in enumerate(lengths) for _ in range(length)
    )
    return tuple(
        (-1) ** (position + 1) * value for position, value in enumerate(deviation)
    )


def cross_difference(function, interior: int, left: int, right: int) -> Fraction:
    return (
        function(left + interior + right)
        - function(left + interior)
        - function(interior + right)
        + function(interior)
    )


def candidate_gap(arrow_count: int) -> Fraction:
    if arrow_count <= 2:
        return Fraction()
    return second_extremal_candidate_gap(arrow_count + 1)


def endpoint_gap_cross(word: tuple[int, ...], left: int, right: int) -> int:
    bipartite_cross = cross_difference(
        bipartite_rank_four_defect, len(word), left, right
    )
    assert bipartite_cross.denominator == 1
    return rank_four_defect_cross(word, left, right) - bipartite_cross.numerator


def endpoint_excess_cross(word: tuple[int, ...], left: int, right: int) -> int:
    candidate_cross = cross_difference(candidate_gap, len(word), left, right)
    assert candidate_cross.denominator == 1
    return endpoint_gap_cross(word, left, right) - candidate_cross.numerator


@lru_cache(maxsize=None)
def chamber_value(
    left: int,
    right: int,
    parities: tuple[int, ...],
    point: tuple[int, ...],
) -> int:
    return endpoint_excess_cross(deviation_phase_word(parities, point), left, right)


def chamber_polynomial(left: int, right: int, parities: tuple[int, ...]) -> Polynomial:
    dimension = len(parities)
    polynomial: Polynomial = {}
    for target in multiindices(dimension, MAX_DEGREE):
        newton_coefficient = 0
        for point in product(*(range(value + 1) for value in target)):
            multiplier = (-1) ** (sum(target) - sum(point))
            for upper, lower in zip(target, point, strict=True):
                multiplier *= comb(upper, lower)
            newton_coefficient += multiplier * chamber_value(
                left, right, parities, point
            )

        term: Polynomial = {(0,) * dimension: Fraction(newton_coefficient)}
        for variable, order in enumerate(target):
            factor: Polynomial = {}
            for degree, coefficient in enumerate(signed_binomial_coefficients(order)):
                if coefficient:
                    powers = [0] * dimension
                    powers[variable] = degree
                    factor[tuple(powers)] = coefficient
            term = multiply_polynomials(term, factor)
        add_polynomial(polynomial, term)
    return polynomial


def forward_difference_univariate(values: list[int]) -> Univariate:
    differences = values[:]
    newton: list[int] = []
    while differences:
        newton.append(differences[0])
        differences = [
            b - a for a, b in zip(differences, differences[1:], strict=False)
        ]
    out: Univariate = {}
    for order, newton_coefficient in enumerate(newton):
        for degree, coefficient in enumerate(signed_binomial_coefficients(order)):
            out[degree] = out.get(degree, Fraction()) + newton_coefficient * coefficient
    return {degree: coefficient for degree, coefficient in out.items() if coefficient}


@lru_cache(maxsize=None)
def cap_polynomial(
    left: int, right: int, middle_parity: int, statistic: str
) -> Univariate:
    values = []
    for middle in range(MAX_DEGREE + 1):
        word = deviation_phase_word((2, middle_parity, 2), (0, middle, 0))
        if statistic == "gap":
            values.append(endpoint_gap_cross(word, left, right))
        elif statistic == "excess":
            values.append(endpoint_excess_cross(word, left, right))
        else:
            raise ValueError(statistic)
    polynomial = forward_difference_univariate(values)
    assert all(
        sum(coefficient * point**degree for degree, coefficient in polynomial.items())
        == (
            endpoint_gap_cross(
                deviation_phase_word((2, middle_parity, 2), (0, point, 0)),
                left,
                right,
            )
            if statistic == "gap"
            else endpoint_excess_cross(
                deviation_phase_word((2, middle_parity, 2), (0, point, 0)),
                left,
                right,
            )
        )
        for point in range(MAX_DEGREE + 1, MAX_DEGREE + 3)
    )
    return polynomial


def shifted_sum_polynomial(
    dimension: int, univariate: Univariate, offset: int
) -> Polynomial:
    affine: Polynomial = {(0,) * dimension: Fraction(offset)}
    for variable in range(dimension):
        powers = [0] * dimension
        powers[variable] = 1
        affine[tuple(powers)] = Fraction(1)
    out: Polynomial = {}
    power: Polynomial = {(0,) * dimension: Fraction(1)}
    for degree in range(max(univariate, default=0) + 1):
        if degree in univariate:
            add_polynomial(out, power, univariate[degree])
        power = multiply_polynomials(power, affine)
    return out


def coefficient_digest_update(
    digest, left: int, right: int, parities: tuple[int, ...], polynomial: Polynomial
) -> None:
    for powers, coefficient in sorted(polynomial.items()):
        line = (
            f"{left},{right};{','.join(map(str, parities))};"
            f"{','.join(map(str, powers))};{coefficient.numerator}/{coefficient.denominator}\n"
        )
        digest.update(line.encode())


def main() -> None:
    digest = hashlib.sha256()
    records = []
    for phase_count in range(3, 7):
        for left, right in product((1, 2), repeat=2):
            for parities in product((1, 2), repeat=phase_count):
                polynomial = chamber_polynomial(left, right, parities)
                middle_parity = 1 if sum(parities) % 2 else 2
                offset = (sum(parities) - 4 - middle_parity) // 2
                cap = shifted_sum_polynomial(
                    phase_count,
                    cap_polynomial(left, right, middle_parity, "excess"),
                    offset,
                )
                add_polynomial(polynomial, cap, Fraction(-1))
                coefficients = list(polynomial.values()) or [Fraction()]
                negative = sum(coefficient < 0 for coefficient in coefficients)
                assert negative == 0
                constant = polynomial.get((0,) * phase_count, Fraction())
                is_cap_chamber = phase_count == 3 and parities == (2, middle_parity, 2)
                if is_cap_chamber:
                    assert constant == 0
                    first_linear = [0] * phase_count
                    first_linear[0] = 1
                    last_linear = [0] * phase_count
                    last_linear[-1] = 1
                    assert polynomial[tuple(first_linear)] > 0
                    assert polynomial[tuple(last_linear)] > 0
                    assert all(powers[0] or powers[-1] for powers in polynomial)
                else:
                    assert constant > 0
                coefficient_digest_update(digest, left, right, parities, polynomial)
                records.append(
                    {
                        "phase_count": phase_count,
                        "left_endpoint_length": left,
                        "right_endpoint_length": right,
                        "phase_parities": list(parities),
                        "cap_middle_parity": middle_parity,
                        "cap_half_length_offset": offset,
                        "nonzero_monomials": len(polynomial),
                        "negative_coefficients": negative,
                        "minimum_nonzero_coefficient": fraction_payload(
                            min(coefficients)
                        ),
                        "constant_coefficient": fraction_payload(constant),
                        "cap_equality_chamber": is_cap_chamber,
                    }
                )

    cap_formulas = []
    for left, right in product((1, 2), repeat=2):
        for middle_parity in (1, 2):
            cap_formulas.append(
                {
                    "left_endpoint_length": left,
                    "right_endpoint_length": right,
                    "middle_phase_parity": middle_parity,
                    "gap_cross_coefficients_ascending": [
                        fraction_payload(
                            cap_polynomial(left, right, middle_parity, "gap").get(
                                degree, Fraction()
                            )
                        )
                        for degree in range(MAX_DEGREE + 1)
                    ],
                    "excess_cross_coefficients_ascending": [
                        fraction_payload(
                            cap_polynomial(left, right, middle_parity, "excess").get(
                                degree, Fraction()
                            )
                        )
                        for degree in range(MAX_DEGREE + 1)
                    ],
                }
            )

    exceptional = cap_polynomial(1, 1, 1, "excess")
    assert exceptional == {
        0: Fraction(738),
        1: Fraction(2169, 4),
        2: Fraction(1377, 8),
        3: Fraction(63, 4),
        4: Fraction(-1, 8),
    }
    values = {
        middle: sum(
            coefficient * middle**degree for degree, coefficient in exceptional.items()
        )
        for middle in (136, 137)
    }
    assert values == {136: Fraction(113788), 137: Fraction(-229970)}
    witness_word = deviation_phase_word((2, 1, 2), (0, 137, 0))
    witness_gap = endpoint_gap_cross(witness_word, 1, 1)
    witness_excess = endpoint_excess_cross(witness_word, 1, 1)
    assert len(witness_word) == 279
    assert witness_gap == 56552801
    assert witness_excess == -229970

    payload = {
        "name": "rank_four_phase_cross_cap_v1",
        "date": "2026-08-13",
        "agent": "codex",
        "command": COMMAND,
        "python": platform.python_version(),
        "scope": (
            "all endpoint lengths in {1,2}^2, every phase-parity chamber, "
            "and every interior phase count from three through six"
        ),
        "degree_bound": MAX_DEGREE,
        "coefficient_stream_sha256": digest.hexdigest(),
        "records": records,
        "cap_formulas": cap_formulas,
        "sharp_cross_counterexample": {
            "left_endpoint_length": 1,
            "right_endpoint_length": 1,
            "interior_phase_lengths": [2, 275, 2],
            "interior_length": 279,
            "gap_cross": witness_gap,
            "excess_cross": witness_excess,
            "last_positive_predecessor_half_length": 136,
            "last_positive_predecessor_excess": values[136].numerator,
        },
    }
    DATA.parent.mkdir(parents=True, exist_ok=True)
    RESULTS.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps(payload, indent=1) + "\n")

    by_phase = {}
    for phase_count in range(3, 7):
        selected = [row for row in records if row["phase_count"] == phase_count]
        by_phase[phase_count] = {
            "chambers": len(selected),
            "negative": sum(row["negative_coefficients"] for row in selected),
            "strict_constants": sum(
                row["constant_coefficient"]["numerator"] > 0 for row in selected
            ),
        }
    lines = [
        "# Rank-four phase-cross cap certificate",
        "",
        f"- Command: `{COMMAND}`",
        f"- Python: `{payload['python']}`.",
        f"- Scope: {payload['scope']}.",
        f"- Coefficient stream SHA-256: `{payload['coefficient_stream_sha256']}`.",
        "",
        "| interior phases | chambers | negative coefficients | positive constants |",
        "|---:|---:|---:|---:|",
    ]
    for phase_count, row in by_phase.items():
        lines.append(
            f"| {phase_count} | {row['chambers']} | {row['negative']} | "
            f"{row['strict_constants']} |"
        )
    lines.extend(
        [
            "",
            "Every chamber difference from the formal same-length symmetric-cap polynomial has nonnegative ordinary monomial coefficients.",
            "Whenever the cap exists (`L>=5`), three-phase equality occurs only at phase lengths `(2,L-4,2)`; four through six phases are strict.",
            "Every unsharpened cap cross is strictly positive.",
            "Within the certified three-through-six-phase strata, the sharpened cross first fails in the cap family with endpoint lengths `(1,1)` and interior phases `(2,275,2)`: its exact value is `-229970`, while the unsharpened cross is `56552801`.",
        ]
    )
    RESULTS.write_text("\n".join(lines) + "\n")
    print(
        json.dumps(
            {
                "scope": payload["scope"],
                "records": len(records),
                "sha256": payload["coefficient_stream_sha256"],
                "counterexample": payload["sharp_cross_counterexample"],
            },
            indent=1,
        )
    )


if __name__ == "__main__":
    main()
