#!/usr/bin/env python3
"""Exact boundary-type certificate for the rank-four Fourier theorem.

Claim 62 localizes the nonclosure indicator of a four-set C to its boundary
arrow set B(C), of size at most eight.  This script exhausts the closed
order-compressed strata m=2,...,8, computes every truth table by Claim 49's
source/sink-cover criterion, and takes exact integral Walsh transforms.  It
certifies the degree-six theorem and the complete quadratic, quartic, and
sextic coefficient kernels.

Run from the repository root:

    bash tools/uv-run python \
      experiments/type-a-pretorsion-combinatorics/rank_four_boundary_fourier_types.py
"""

from __future__ import annotations

import json
import platform
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import prod
from pathlib import Path

from subcat.type_a_image_closure import (
    interval_modules,
    requirement_support,
    root_requirements,
)


REPO = Path(__file__).resolve().parents[2]
DATA = REPO / "data/type-a-pretorsion-combinatorics/rank_four_boundary_fourier_types_v1.json"
RESULTS = REPO / "results/type-a-pretorsion-combinatorics/rank_four_boundary_fourier_types_v1.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/type-a-pretorsion-combinatorics/"
    "rank_four_boundary_fourier_types.py"
)


def boundary_set(module: tuple[int, int], n: int) -> frozenset[int]:
    a, b = module
    return frozenset(
        ([a - 1] if a > 1 else []) + ([b] if b < n else [])
    )


def word_cover_masks(
    word: str, modules: tuple[tuple[int, int], ...]
) -> tuple[list[int], list[list[int]]]:
    requirements: list[int] = []
    supports: list[list[int]] = []
    for root in modules:
        universe = root_requirements(root, word)
        bit = {item: 1 << index for index, item in enumerate(sorted(universe))}
        requirements.append((1 << len(universe)) - 1)
        supports.append(
            [
                sum(bit[item] for item in requirement_support(module, root, word))
                for module in modules
            ]
        )
    return requirements, supports


def is_bad_from_masks(
    chosen: tuple[int, int, int, int],
    requirements: list[int],
    supports: list[list[int]],
) -> bool:
    chosen_set = set(chosen)
    for root, universe in enumerate(requirements):
        if root in chosen_set:
            continue
        covered = 0
        for premise in chosen:
            covered |= supports[root][premise]
        if covered == universe:
            return True
    return False


def walsh_transform(values: list[int]) -> list[int]:
    out = values[:]
    step = 1
    while step < len(out):
        for start in range(0, len(out), 2 * step):
            for offset in range(step):
                left = start + offset
                right = left + step
                a, b = out[left], out[right]
                out[left], out[right] = a + b, a - b
        step *= 2
    return out


def fraction_payload(value: Fraction) -> dict[str, int]:
    return {"numerator": value.numerator, "denominator": value.denominator}


def type_record(m: int) -> tuple[dict, list[list[int]]]:
    n = m + 1
    modules = interval_modules(n)
    full_boundary = frozenset(range(1, m + 1))
    boundaries = [boundary_set(module, n) for module in modules]
    candidates = [
        chosen
        for chosen in combinations(range(len(modules)), 4)
        if frozenset().union(*(boundaries[index] for index in chosen))
        == full_boundary
    ]
    truth_tables = [[] for _ in candidates]
    for mask in range(1 << m):
        word = "".join("R" if mask >> index & 1 else "L" for index in range(m))
        requirements, supports = word_cover_masks(word, modules)
        for index, chosen in enumerate(candidates):
            truth_tables[index].append(
                int(is_bad_from_masks(chosen, requirements, supports))
            )

    transforms = [walsh_transform(values) for values in truth_tables]
    max_degree_histogram: Counter[int] = Counter()
    for transformed in transforms:
        degrees = [
            mask.bit_count()
            for mask, numerator in enumerate(transformed)
            if numerator
        ]
        max_degree_histogram[max(degrees, default=-1)] += 1

    aggregate_sextic: dict[int, Fraction] = {}
    for target in range(1 << m):
        if target.bit_count() == 6:
            aggregate_sextic[target] = Fraction(
                sum(transformed[target] for transformed in transforms), 1 << m
            )

    assert max(max_degree_histogram) <= 6
    record = {
        "boundary_size": m,
        "candidate_four_sets": len(candidates),
        "max_local_fourier_degree_histogram": {
            str(degree): count
            for degree, count in sorted(max_degree_histogram.items())
        },
        "aggregate_sextic_by_extra_positions": [],
    }
    for target, value in sorted(aggregate_sextic.items()):
        extras = [index + 1 for index in range(m) if not (target >> index & 1)]
        record["aggregate_sextic_by_extra_positions"].append(
            {"extra_positions": extras, "coefficient": fraction_payload(value)}
        )
    return record, transforms


def local_distribution(
    transforms: list[list[int]], target: int, denominator: int
) -> Counter[Fraction]:
    return Counter(
        Fraction(transformed[target], denominator)
        for transformed in transforms
        if transformed[target]
    )


Polynomial = dict[tuple[int, ...], Fraction]


def aggregate_kernel(
    transforms_by_m: dict[int, list[list[int]]], support_size: int
) -> dict[tuple[int, ...], Fraction]:
    """Binomial-basis kernel indexed by counts in the support gaps."""
    kernel: dict[tuple[int, ...], Fraction] = {}
    for m in range(support_size, 9):
        transforms = transforms_by_m[m]
        for target in range(1 << m):
            if target.bit_count() != support_size:
                continue
            positions = [index for index in range(m) if target >> index & 1]
            gaps = tuple(
                [positions[0]]
                + [
                    positions[index + 1] - positions[index] - 1
                    for index in range(support_size - 1)
                ]
                + [m - 1 - positions[-1]]
            )
            kernel[gaps] = Fraction(
                sum(transformed[target] for transformed in transforms), 1 << m
            )
    return kernel


def multiply_polynomials(left: Polynomial, right: Polynomial) -> Polynomial:
    out: Polynomial = {}
    for left_exponents, left_coefficient in left.items():
        for right_exponents, right_coefficient in right.items():
            exponents = tuple(
                a + b for a, b in zip(left_exponents, right_exponents, strict=True)
            )
            out[exponents] = (
                out.get(exponents, Fraction())
                + left_coefficient * right_coefficient
            )
    return {exponents: coefficient for exponents, coefficient in out.items() if coefficient}


def binomial_polynomial(variable: int, degree: int, variable_count: int) -> Polynomial:
    coefficients = [Fraction(1)]
    for root in range(degree):
        updated = [Fraction()] * (len(coefficients) + 1)
        for exponent, coefficient in enumerate(coefficients):
            updated[exponent] -= root * coefficient
            updated[exponent + 1] += coefficient
        coefficients = updated
    divisor = 1
    for value in range(2, degree + 1):
        divisor *= value
    out: Polynomial = {}
    for exponent, coefficient in enumerate(coefficients):
        if coefficient:
            powers = [0] * variable_count
            powers[variable] = exponent
            out[tuple(powers)] = coefficient / divisor
    return out


def kernel_polynomial(kernel: dict[tuple[int, ...], Fraction]) -> Polynomial:
    variable_count = len(next(iter(kernel)))
    out: Polynomial = {}
    for gaps, coefficient in kernel.items():
        term: Polynomial = {(0,) * variable_count: coefficient}
        for variable, degree in enumerate(gaps):
            term = multiply_polynomials(
                term, binomial_polynomial(variable, degree, variable_count)
            )
        for exponents, value in term.items():
            out[exponents] = out.get(exponents, Fraction()) + value
    return {exponents: coefficient for exponents, coefficient in out.items() if coefficient}


def endpoint_factor(variable_count: int) -> Polynomial:
    left = {(0,) * variable_count: Fraction(1)}
    left_power = [0] * variable_count
    left_power[0] = 1
    left[tuple(left_power)] = Fraction(1)
    right = {(0,) * variable_count: Fraction(1)}
    right_power = [0] * variable_count
    right_power[-1] = 1
    right[tuple(right_power)] = Fraction(1)
    return multiply_polynomials(left, right)


def scaled_expected(
    base: dict[tuple[int, ...], int], denominator: int, sign: int = 1
) -> Polynomial:
    polynomial = {
        exponents: Fraction(sign * coefficient, denominator)
        for exponents, coefficient in base.items()
    }
    return multiply_polynomials(endpoint_factor(len(next(iter(base)))), polynomial)


PAIR_BASE = {
    (4, 0, 0): 186,
    (3, 1, 0): 250,
    (3, 0, 1): 575,
    (3, 0, 0): 2944,
    (2, 2, 0): 820,
    (2, 1, 1): 700,
    (2, 1, 0): 3150,
    (2, 0, 2): 820,
    (2, 0, 1): 7175,
    (2, 0, 0): 14506,
    (1, 3, 0): 420,
    (1, 2, 1): 1170,
    (1, 2, 0): 5480,
    (1, 1, 2): 700,
    (1, 1, 1): 5950,
    (1, 1, 0): 12920,
    (1, 0, 3): 575,
    (1, 0, 2): 7175,
    (1, 0, 1): 27840,
    (1, 0, 0): 25564,
    (0, 4, 0): 390,
    (0, 3, 1): 420,
    (0, 3, 0): 1740,
    (0, 2, 2): 820,
    (0, 2, 1): 5480,
    (0, 2, 0): 7410,
    (0, 1, 3): 250,
    (0, 1, 2): 3150,
    (0, 1, 1): 12920,
    (0, 1, 0): 11580,
    (0, 0, 4): 186,
    (0, 0, 3): 2944,
    (0, 0, 2): 14506,
    (0, 0, 1): 25564,
    (0, 0, 0): 11520,
}


QUARTIC_BASE = {
    (2, 0, 0, 0, 0): 22,
    (1, 1, 0, 0, 0): 18,
    (1, 0, 1, 0, 0): 66,
    (1, 0, 0, 1, 0): 66,
    (1, 0, 0, 0, 1): 75,
    (1, 0, 0, 0, 0): 374,
    (0, 2, 0, 0, 0): 54,
    (0, 1, 1, 0, 0): 12,
    (0, 1, 0, 1, 0): 108,
    (0, 1, 0, 0, 1): 66,
    (0, 1, 0, 0, 0): 258,
    (0, 0, 2, 0, 0): 78,
    (0, 0, 1, 1, 0): 12,
    (0, 0, 1, 0, 1): 66,
    (0, 0, 1, 0, 0): 426,
    (0, 0, 0, 2, 0): 54,
    (0, 0, 0, 1, 1): 18,
    (0, 0, 0, 1, 0): 258,
    (0, 0, 0, 0, 2): 22,
    (0, 0, 0, 0, 1): 374,
    (0, 0, 0, 0, 0): 1056,
}


LINEAR_CAPACITY_BASE = {
    (0, 4, 0): 750,
    (1, 3, 0): 300,
    (0, 3, 1): 300,
    (0, 3, 0): 3980,
    (2, 2, 0): 1420,
    (1, 2, 1): 1530,
    (1, 2, 0): 12320,
    (0, 2, 2): 1420,
    (0, 2, 1): 12320,
    (0, 2, 0): 18330,
    (3, 1, 0): 310,
    (2, 1, 1): 860,
    (2, 1, 0): 7090,
    (1, 1, 2): 860,
    (1, 1, 1): 11870,
    (1, 1, 0): 37120,
    (0, 1, 3): 310,
    (0, 1, 2): 7090,
    (0, 1, 1): 37120,
    (0, 1, 0): 40300,
    (4, 0, 0): 462,
    (3, 0, 1): 1375,
    (3, 0, 0): 8068,
    (2, 0, 2): 1940,
    (2, 0, 1): 19935,
    (2, 0, 0): 42962,
    (1, 0, 3): 1375,
    (1, 0, 2): 19935,
    (1, 0, 1): 82640,
    (1, 0, 0): 78108,
    (0, 0, 4): 462,
    (0, 0, 3): 8068,
    (0, 0, 2): 42962,
    (0, 0, 1): 78108,
    (0, 0, 0): 34560,
}


def evaluate_polynomial(polynomial: Polynomial, values: tuple[int, ...]) -> Fraction:
    return sum(
        coefficient
        * prod(value**exponent for value, exponent in zip(values, exponents, strict=True))
        for exponents, coefficient in polynomial.items()
    )


def quartic_pair_load(
    pair_polynomial: Polynomial,
    quartic_polynomial: Polynomial,
    p: int,
    e: int,
    q: int,
) -> tuple[Fraction, Fraction]:
    """Return A_ij and one third of all incident quartic magnitudes."""
    pair = evaluate_polynomial(pair_polynomial, (p, e, q))
    first = p + 1
    second = p + e + 2
    arrow_count = p + e + q + 2
    remaining = [
        position
        for position in range(1, arrow_count + 1)
        if position not in {first, second}
    ]
    load = Fraction()
    for extra in combinations(remaining, 2):
        support = sorted((first, second, *extra))
        gaps = (
            support[0] - 1,
            support[1] - support[0] - 1,
            support[2] - support[1] - 1,
            support[3] - support[2] - 1,
            arrow_count - support[3],
        )
        load -= evaluate_polynomial(quartic_polynomial, gaps) / 3
    return pair, load


def main() -> None:
    high_degree_records = []
    transforms_by_m: dict[int, list[list[int]]] = {}
    for m in range(2, 9):
        record, transforms = type_record(m)
        transforms_by_m[m] = transforms
        if m >= 6:
            high_degree_records.append(record)

    assert [record["candidate_four_sets"] for record in high_degree_records] == [
        1065,
        525,
        105,
    ]
    assert [
        record["max_local_fourier_degree_histogram"]
        for record in high_degree_records
    ] == [
        {"-1": 244, "0": 21, "2": 483, "4": 298, "6": 19},
        {"-1": 91, "0": 8, "2": 206, "4": 182, "6": 38},
        {"-1": 14, "2": 34, "4": 38, "6": 19},
    ]

    three_over_32 = Fraction(3, 32)
    aggregates = {
        m: {
            tuple(item["extra_positions"]): Fraction(
                item["coefficient"]["numerator"],
                item["coefficient"]["denominator"],
            )
            for item in record["aggregate_sextic_by_extra_positions"]
        }
        for m, record in zip((6, 7, 8), high_degree_records, strict=True)
    }
    assert aggregates[6] == {(): three_over_32}
    assert aggregates[7][(1,)] == three_over_32
    assert aggregates[7][(7,)] == three_over_32
    assert all(
        value == 0
        for extras, value in aggregates[7].items()
        if extras not in {(1,), (7,)}
    )
    assert aggregates[8][(1, 8)] == three_over_32
    assert all(
        value == 0
        for extras, value in aggregates[8].items()
        if extras != (1, 8)
    )

    expected_residue = Counter(
        {
            Fraction(1, 8): 1,
            Fraction(1, 16): 2,
            Fraction(-1, 16): 3,
            Fraction(1, 32): 7,
            Fraction(-1, 32): 6,
        }
    )
    residue_distributions = {
        "m6_no_extras": local_distribution(
            transforms_by_m[6], (1 << 6) - 1, 1 << 6
        ),
        "m7_extra_left": local_distribution(
            transforms_by_m[7], ((1 << 7) - 1) ^ 1, 1 << 7
        ),
        "m7_extra_right": local_distribution(
            transforms_by_m[7], ((1 << 7) - 1) ^ (1 << 6), 1 << 7
        ),
        "m8_extra_both": local_distribution(
            transforms_by_m[8], ((1 << 8) - 1) ^ 1 ^ (1 << 7), 1 << 8
        ),
    }
    assert all(value == expected_residue for value in residue_distributions.values())

    kernels = {
        support_size: aggregate_kernel(transforms_by_m, support_size)
        for support_size in (2, 4, 6)
    }
    assert len(kernels[2]) == 84
    assert len(kernels[4]) == 126
    assert len(kernels[6]) == 36
    assert all(value > 0 for value in kernels[2].values() if value)
    assert all(value < 0 for value in kernels[4].values() if value)
    assert sum(value != 0 for value in kernels[2].values()) == 70
    assert sum(value != 0 for value in kernels[4].values()) == 61
    assert sum(value != 0 for value in kernels[6].values()) == 4

    pair_polynomial = kernel_polynomial(kernels[2])
    quartic_polynomial = kernel_polynomial(kernels[4])
    sextic_polynomial = kernel_polynomial(kernels[6])
    assert pair_polynomial == scaled_expected(PAIR_BASE, 7680)
    assert quartic_polynomial == scaled_expected(QUARTIC_BASE, 384, sign=-1)
    sextic_base = {(0,) * 7: 3}
    assert sextic_polynomial == scaled_expected(sextic_base, 32)

    constant_kernel = {
        m: Fraction(
            sum(transformed[0] for transformed in transforms_by_m[m]), 1 << m
        )
        for m in range(2, 9)
    }
    assert constant_kernel == {
        2: Fraction(3, 2),
        3: Fraction(163, 4),
        4: Fraction(909, 4),
        5: Fraction(8299, 16),
        6: Fraction(18543, 32),
        7: Fraction(2537, 8),
        8: Fraction(2187, 32),
    }

    linear_capacity_polynomial = scaled_expected(LINEAR_CAPACITY_BASE, 23040)
    for p in range(7):
        for e in range(7):
            for q in range(7):
                pair, quartic_load = quartic_pair_load(
                    pair_polynomial, quartic_polynomial, p, e, q
                )
                capacity = pair - quartic_load
                assert capacity == evaluate_polynomial(
                    linear_capacity_polynomial, (p, e, q)
                )
                assert capacity > 0

    kernel_payload = {}
    for support_size, kernel in kernels.items():
        kernel_payload[str(support_size)] = {
            "gap_variable_count": support_size + 1,
            "total_entries": len(kernel),
            "nonzero_entries": sum(value != 0 for value in kernel.values()),
            "sign_of_nonzero_entries": {2: "positive", 4: "negative", 6: "positive"}[
                support_size
            ],
            "entries": [
                {
                    "gap_counts": list(gaps),
                    "coefficient": fraction_payload(value),
                }
                for gaps, value in sorted(kernel.items())
                if value
            ],
        }

    payload = {
        "name": "rank_four_boundary_fourier_types_v1",
        "date": "2026-08-12",
        "command": COMMAND,
        "python": platform.python_version(),
        "scope": (
            "all order-compressed four-set boundary types with 2 through 8 "
            "distinct boundary arrows"
        ),
        "method": (
            "Claim 49 exact source/sink-cover truth tables and integral "
            "Walsh transforms"
        ),
        "high_degree_records": high_degree_records,
        "universal_nonzero_sextic_residue": {
            "coefficient_sum": fraction_payload(three_over_32),
            "local_distribution": [
                {
                    "coefficient": fraction_payload(coefficient),
                    "multiplicity": multiplicity,
                }
                for coefficient, multiplicity in sorted(expected_residue.items())
            ],
        },
        "support_kernels": kernel_payload,
        "fourier_constant_binomial_kernel": {
            str(boundary_size): fraction_payload(value)
            for boundary_size, value in constant_kernel.items()
        },
        "factored_kernel_formulas": {
            "quadratic": "(g0+1)(g2+1) P2(g0,g1,g2)/7680",
            "quartic": "-(g0+1)(g4+1) P4(g0,g1,g2,g3,g4)/384",
            "sextic": "3(g0+1)(g6+1)/32",
            "P2_monomials": [
                {"exponents": list(exponents), "coefficient": coefficient}
                for exponents, coefficient in sorted(PAIR_BASE.items(), reverse=True)
            ],
            "P4_monomials": [
                {"exponents": list(exponents), "coefficient": coefficient}
                for exponents, coefficient in sorted(QUARTIC_BASE.items(), reverse=True)
            ],
            "linear_pair_capacity": (
                "(g0+1)(g2+1) C(g0,g1,g2)/23040; all coefficients of C positive"
            ),
            "linear_pair_capacity_monomials": [
                {"exponents": list(exponents), "coefficient": coefficient}
                for exponents, coefficient in sorted(
                    LINEAR_CAPACITY_BASE.items(), reverse=True
                )
            ],
        },
    }
    DATA.parent.mkdir(parents=True, exist_ok=True)
    RESULTS.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps(payload, indent=1) + "\n")

    lines = [
        "# Rank-four boundary Fourier types",
        "",
        f"- Command: `{COMMAND}`",
        f"- Python: `{payload['python']}`",
        f"- Scope: {payload['scope']}.",
        f"- Method: {payload['method']}.",
        "- Every local nonclosure indicator has Fourier degree at most six.",
        "- All global quadratic coefficients are positive, all quartic coefficients are negative, and all sextic coefficients are positive.",
        "",
        "| boundary size | four-set types | maximum local degree histogram | nonzero aggregate sextic placements |",
        "|---:|---:|:---|:---|",
    ]
    for record in high_degree_records:
        histogram = ", ".join(
            f"{degree}:{count}"
            for degree, count in record["max_local_fourier_degree_histogram"].items()
        )
        placements = []
        for item in record["aggregate_sextic_by_extra_positions"]:
            coefficient = item["coefficient"]
            if coefficient["numerator"]:
                placements.append(
                    f"{item['extra_positions']} -> "
                    f"{coefficient['numerator']}/{coefficient['denominator']}"
                )
        lines.append(
            f"| {record['boundary_size']} | {record['candidate_four_sets']} | "
            f"{histogram} | {'; '.join(placements)} |"
        )
    lines.extend(
        [
            "",
            "The unique nonzero aggregate residue is `3/32`: with seven",
            "boundary positions the extra point must be at an exterior end,",
            "and with eight positions the two extras must occupy both exterior",
            "ends.  Each residue is the same signed collection of 19 local",
            "types: `1*(1/8)+2*(1/16)-3*(1/16)+7*(1/32)-6*(1/32)=3/32`.",
            "",
            "The exact binomial-gap kernels simplify to",
            "`(g0+1)(g2+1)P2/7680`, `-(g0+1)(g4+1)P4/384`, and",
            "`3(g0+1)(g6+1)/32` in Fourier degrees two, four, and six.",
            "Every monomial coefficient of `P2` and `P4` is strictly positive;",
            "their complete coefficient lists are stored in the JSON certificate.",
            "The Fourier constant is `sum_(m=2)^8 kappa_m binom(n-1,m)`,",
            "where `kappa_m` is `3/2,163/4,909/4,8299/16,18543/32,2537/8,2187/32`.",
            "The linear-word charging capacity is",
            "`(g0+1)(g2+1)C(g0,g1,g2)/23040>0`; the JSON certificate stores",
            "the 35 strictly positive coefficients of `C` and verifies the",
            "pair-versus-incident-quartic identity on an exact unisolvent grid.",
        ]
    )
    RESULTS.write_text("\n".join(lines) + "\n")
    print(f"wrote {DATA.relative_to(REPO)}")
    print(f"wrote {RESULTS.relative_to(REPO)}")


if __name__ == "__main__":
    main()
