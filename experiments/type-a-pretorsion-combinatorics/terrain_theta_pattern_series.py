#!/usr/bin/env python3
"""Certify the pattern-language sum for genus-one terrain graphs."""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime
import json
from pathlib import Path
import platform
import time

import sympy as sp

from subcat.terrain_theta import (
    core_decoration_series,
    expected_normalized_weights,
    normalized_weight_census,
    one_cycle_cores,
    stable_aggregate_numerator,
    word_restrictions,
)


def expression(value: sp.Expr) -> str:
    return str(sp.factor(value)).replace("**", "^")


def small_aggregate(core_size: int, b: sp.Symbol) -> sp.Expr:
    return sp.factor(
        sum(
            core_decoration_series(core, core_size, b)
            for core in one_cycle_cores(core_size)
        )
    )


def stable_aggregate(core_size: int, b: sp.Symbol) -> sp.Expr:
    return sp.factor(
        stable_aggregate_numerator(core_size, b)
        / ((1 - b) ** 2 * (1 - 2 * b) ** (core_size + 3))
    )


def audit_core_strata(
    data_path: Path, aggregates: dict[int, sp.Expr], b: sp.Symbol
) -> int:
    data = json.loads(data_path.read_text(encoding="utf-8"))
    x = sp.Symbol("x")
    outer_tree = (1 - sp.sqrt(1 - 8 * x)) / 4
    for row in data["rows"]:
        total_size = row["vertex_count"]
        for stratum in row["core_strata"]:
            core_size = stratum["core_vertex_count"]
            off_core = total_size - core_size
            series = sp.series(
                aggregates[core_size].subs(b, outer_tree),
                x,
                0,
                off_core + 1,
            ).removeO()
            predicted = int(sp.expand(series).coeff(x, off_core))
            actual = stratum["theta_outer_piece_count"]
            if predicted != actual:
                raise AssertionError(
                    (total_size, core_size, predicted, actual)
                )
    return data["rows"][-1]["vertex_count"]


def compute(through: int, audit_data: Path | None) -> dict:
    if through < 7:
        raise ValueError("the stable theta table requires --through at least 7")
    started = time.perf_counter()
    b = sp.Symbol("B")
    a = 1 - b
    p = 1 - 2 * b
    h = a**2 + b**2

    aggregates = {core_size: small_aggregate(core_size, b) for core_size in range(4, 7)}
    rows = []
    for core_size in range(7, through + 1):
        cores = one_cycle_cores(core_size)
        actual = normalized_weight_census(core_size, b)
        expected = expected_normalized_weights(core_size, b)
        if actual != expected:
            raise AssertionError((core_size, actual, expected))
        cross_profile = Counter(
            len(word_restrictions(core, core_size)[2]) for core in cores
        )
        if cross_profile != Counter({0: len(cores) - 2, 1: 2}):
            raise AssertionError((core_size, cross_profile))
        aggregate_from_table = sp.factor(
            sum(weight * multiplicity for weight, multiplicity in actual.items())
            / (a**2 * p ** (core_size + 3))
        )
        aggregate = stable_aggregate(core_size, b)
        if sp.cancel(aggregate_from_table - aggregate) != 0:
            raise AssertionError((core_size, aggregate_from_table, aggregate))
        aggregates[core_size] = aggregate
        rows.append(
            {
                "core_vertex_count": core_size,
                "core_count": len(cores),
                "cross_gap_obstruction_profile": {
                    str(key): value for key, value in sorted(cross_profile.items())
                },
                "normalized_weight_type_count": len(actual),
                "stable_table_verified": True,
            }
        )

    n = sp.Symbol("r", integer=True, positive=True)
    normalized_table = [
        {"weight": "a p", "multiplicity": "2"},
        {"weight": "a p h", "multiplicity": "2"},
        {"weight": "a^2", "multiplicity": "1+binom(r-5,2)"},
        {"weight": "a^2 h", "multiplicity": "r-3"},
        {"weight": "a^3 p", "multiplicity": "2(r-5)"},
        {"weight": "a^4", "multiplicity": "(r-4)(r-3)"},
        {"weight": "a^6", "multiplicity": "r(r-3)/2"},
        {"weight": "p h", "multiplicity": "2"},
        {"weight": "a^2 p", "multiplicity": "2(r-6)"},
        {"weight": "a^2 p h", "multiplicity": "2"},
        {"weight": "a^4 p", "multiplicity": "2(r-4)"},
        {"weight": "h", "multiplicity": "r-5"},
    ]

    numerator = stable_aggregate_numerator(n, b)
    x = b * p
    sum_n0 = b**6 / a
    sum_n1 = 7 * b**6 / a + b**7 / a**2
    sum_n2 = 49 * b**6 / a + 15 * b**7 / a**2 + 2 * b**8 / a**3
    numerator_in_n = sp.Poly(numerator, n)
    tail = sp.cancel(
        (
            numerator_in_n.coeff_monomial(n**2) * sum_n2
            + numerator_in_n.coeff_monomial(n) * sum_n1
            + numerator_in_n.coeff_monomial(1) * sum_n0
        )
        / (a**2 * p**4)
    )
    theta_outer = sp.factor(
        x**3 * aggregates[4]
        + x**4 * aggregates[5]
        + x**5 * aggregates[6]
        + tail
    )
    theta_outer_target = sp.factor(
        b**3 * (4 - 15 * b + 26 * b**2 - 26 * b**3 + 12 * b**4)
        / (a**4 * p**4)
    )
    if sp.cancel(theta_outer - theta_outer_target) != 0:
        raise AssertionError((theta_outer, theta_outer_target))

    genus_one = sp.factor(theta_outer * p / (a**2 * (1 - 4 * b)))
    old_genus_one = sp.factor(
        b**3
        * (4 - 3 * b + 5 * b**2 + 2 * b**3 - b**5 - b**6)
        / (a**3 * p**3 * (1 - 4 * b))
    )
    correction = sp.factor(genus_one - old_genus_one)
    expected_correction = sp.factor(
        b**11 * (2 - b) / (a**6 * p**3 * (1 - 4 * b))
    )
    if sp.cancel(correction - expected_correction) != 0:
        raise AssertionError((correction, expected_correction))

    ordinary_x = sp.Symbol("x")
    outer_tree = (1 - sp.sqrt(1 - 8 * ordinary_x)) / 4
    genus_one_series = sp.series(
        genus_one.subs(b, outer_tree), ordinary_x, 0, 12
    ).removeO()
    predicted_next = int(sp.expand(genus_one_series).coeff(ordinary_x, 11))

    audited_through = None
    if audit_data is not None:
        audited_through = audit_core_strata(audit_data, aggregates, b)

    return {
        "schema": "terrain-theta-pattern-series-v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "backend": "exact symbolic theta-template and forbidden-subsequence scan",
        "python": platform.python_version(),
        "sympy": sp.__version__,
        "platform": platform.platform(),
        "deterministic": True,
        "scope": {
            "stable_template_table_checked": [7, through],
            "canonical_core_strata_audited_through": audited_through,
        },
        "coordinates": {"a": "1-B", "p": "1-2B", "h": "a^2+B^2"},
        "normalized_weight_table": normalized_table,
        "stable_aggregate_numerator": expression(numerator),
        "small_core_aggregates": {
            str(core_size): expression(aggregates[core_size])
            for core_size in range(4, 7)
        },
        "theta_outer_piece_formula": expression(theta_outer),
        "genus_one_formula": expression(genus_one),
        "old_conjecture_correction": expression(correction),
        "first_new_prediction": {
            "genus_one_coefficient": "[x^11] A_1(x)",
            "value": predicted_next,
            "difference_from_old_conjecture": 2,
        },
        "rows": rows,
        "elapsed_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--through", type=int, default=14)
    parser.add_argument("--audit-core-strata", type=Path)
    parser.add_argument("--output-json", type=Path)
    args = parser.parse_args()
    result = compute(args.through, args.audit_core_strata)
    serialized = json.dumps(result, indent=2, sort_keys=True)
    if args.output_json:
        args.output_json.parent.mkdir(parents=True, exist_ok=True)
        args.output_json.write_text(serialized + "\n", encoding="utf-8")
    else:
        print(serialized)


if __name__ == "__main__":
    main()
