#!/usr/bin/env python3
"""Verify the arbitrary-field D20 closure by all-degree Ext transpose."""

from __future__ import annotations

import argparse
import importlib.util
import itertools
import json
import platform
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FRONTIER_PROGRAM = (
    ROOT
    / "experiments/cartan-determinant-counterexample/"
    "rank-two-dimension20-gldim5/frontier.py"
)
FRONTIER_DATA = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "rank-two-dimension20-gldim5-frontier.json"
)
P20_LABEL = "D20-direct-(3,2)-P20"
EXPECTED_LABELS = (
    "D20-direct-(2,2)-P1",
    "D20-direct-(2,2)-P4",
    "D20-direct-(2,2)-P6",
    "D20-direct-(2,2)-P22",
    "D20-direct-(2,2)-P49",
    P20_LABEL,
)
sys.path.insert(0, str(ROOT))

from lib.cartan_search import (  # noqa: E402
    IntegralLinear,
    build_finite_pd_filtration_system,
    couple_ext_transpose_filtration_systems,
    solve_filtration_system_cbc,
    solve_filtration_system_glpk,
)


def load_frontier_module():
    spec = importlib.util.spec_from_file_location(
        "d20_frontier",
        FRONTIER_PROGRAM,
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load the canonical D20 frontier program")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def add_scaled(
    answer: defaultdict[str, Fraction],
    expression: IntegralLinear,
    scalar: Fraction,
) -> None:
    answer[""] += scalar * expression.constant
    for name, coefficient in expression.coefficients.items():
        answer[name] += scalar * coefficient


def fraction_text(value: Fraction) -> str:
    return (
        str(value.numerator)
        if value.denominator == 1
        else f"{value.numerator}/{value.denominator}"
    )


def p20_certificate(frontier, profile) -> dict:
    left_data = frontier.side_data(profile, "left")
    right_data = frontier.side_data(profile, "right")
    left = build_finite_pd_filtration_system(
        cartan=left_data[0],
        arrows=left_data[1],
        layers=left_data[2],
        simple=0,
        terminal_degree=5,
    )
    right = build_finite_pd_filtration_system(
        cartan=right_data[0],
        arrows=right_data[1],
        layers=right_data[2],
        simple=0,
        terminal_degree=5,
    )
    assert left is not None and right is not None
    left_rows = {row.name: row for row in left.constraints}
    right_rows = {row.name: row for row in right.constraints}

    multipliers = (
        ("omega_6_0_terminal", Fraction(-2), "="),
        ("omega_6_1_terminal", Fraction(9, 5), "="),
        ("b2_quadratic_lower", Fraction(6, 5), ">="),
        ("terminal_tail_p4_s1", Fraction(2, 5), ">="),
        ("kernel_radical_pack_t2_p2_s1", Fraction(2, 5), ">="),
        ("kernel_radical_pack_t3_p5_s1", Fraction(1, 5), ">="),
        ("kernel_upper_pack_t4_p4_s1", Fraction(-1, 5), "<="),
    )
    combined: defaultdict[str, Fraction] = defaultdict(Fraction)
    for name, multiplier, expected_sense in multipliers:
        row = left_rows[name]
        assert row.sense == expected_sense
        if row.sense == ">=":
            assert multiplier > 0
        elif row.sense == "<=":
            assert multiplier < 0
        add_scaled(combined, row.expression, multiplier)
    combined = defaultdict(
        Fraction,
        {name: value for name, value in combined.items() if value},
    )
    assert dict(combined) == {
        "": Fraction(-14, 5),
        "b_5_0": Fraction(1),
        "x_2_2_1": Fraction(-2, 5),
        "x_3_5_1": Fraction(-1, 5),
    }

    right_zero = right_rows["terminal_tail_p5_s1"]
    assert right_zero.sense == ">="
    assert right_zero.expression.constant == 0
    assert right_zero.expression.coefficients == {"b_5_0": -1}
    return {
        "profile": P20_LABEL,
        "degree": 5,
        "left_simple": 0,
        "right_simple": 0,
        "multipliers": [
            {
                "row": name,
                "multiplier": fraction_text(multiplier),
                "sense": sense,
            }
            for name, multiplier, sense in multipliers
        ],
        "combined_nonnegative_expression": {
            "constant": fraction_text(combined[""]),
            "coefficients": {
                name: fraction_text(value)
                for name, value in sorted(combined.items())
                if name
            },
        },
        "left_consequence": "beta_5^L(0,0) >= 14/5",
        "right_terminal_row": {
            "name": right_zero.name,
            "sense": right_zero.sense,
            "constant": right_zero.expression.constant,
            "coefficients": dict(right_zero.expression.coefficients),
        },
        "right_consequence": "beta_5^R(0,0) = 0",
        "contradiction": (
            "beta_5^L(0,0) = beta_5^R(0,0) by Ext^5 duality"
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    compact = json.loads(FRONTIER_DATA.read_text())
    assert compact["counts"]["input_profiles"] == 18
    assert compact["counts"]["new_statuses"] == {
        "survives_all_current_gldim5_profile_screens": 6,
        "profile_impossible_by_all_degree_tensor_overlap": 6,
        "excluded_by_odd_relation_overlap_capacity": 5,
        "profile_impossible_by_general_window_tensor_overlap": 1,
    }
    source_rows = [
        row
        for row in compact["profiles"]
        if row["new_status"]
        == "survives_all_current_gldim5_profile_screens"
    ]
    assert tuple(row["label"] for row in source_rows) == EXPECTED_LABELS

    frontier = load_frontier_module()
    profiles = {row["label"]: row for row in frontier.profiles()}
    for source in source_rows:
        profile = profiles[source["label"]]
        assert tuple(source["arrow_pair"]) == profile["arrow_pair"]
        assert source["profile_index"] == profile["profile_index"]
        assert tuple(map(tuple, source["source_layers"])) == tuple(
            profile["source_layers"]
        )
    keys = [
        (side, simple)
        for side in ("left", "right")
        for simple in range(2)
    ]
    statuses = Counter()
    rows = []
    for source in source_rows:
        profile = profiles[source["label"]]
        degree_choices = source["feasible_terminal_degrees_before_overlap"]
        combinations = []
        for degrees in itertools.product(
            *(
                degree_choices[f"{side}_S{simple}"]
                for side, simple in keys
            )
        ):
            parts = {}
            for (side, simple), degree in zip(keys, degrees, strict=True):
                cartan, arrows, layers = frontier.side_data(profile, side)
                system = build_finite_pd_filtration_system(
                    cartan=cartan,
                    arrows=arrows,
                    layers=layers,
                    simple=simple,
                    terminal_degree=degree,
                )
                if system is None:
                    raise AssertionError(
                        "a recorded feasible filtration system disappeared"
                    )
                parts[side, simple] = system

            coupled = couple_ext_transpose_filtration_systems(parts)
            glpk = solve_filtration_system_glpk(coupled)
            cbc = solve_filtration_system_cbc(coupled)
            if glpk.status != cbc.status:
                raise AssertionError("GLPK/CBC status mismatch")
            statuses[glpk.status] += 1
            combinations.append(
                {
                    "terminal_degrees": {
                        f"{side}_S{simple}": degree
                        for (side, simple), degree in zip(
                            keys,
                            degrees,
                            strict=True,
                        )
                    },
                    "status": glpk.status,
                    "variables": len(coupled.variables),
                    "constraints": len(coupled.constraints),
                }
            )
        rows.append({"label": source["label"], "combinations": combinations})

    output = {
        "scope": (
            "all terminal-degree combinations in the six arbitrary-field "
            "rank-two dimension-20 gldim<=5 profiles of Claim 129"
        ),
        "field_scope": "arbitrary",
        "conventions": {
            "module_sides": ["left", "right"],
            "simple_indices": [0, 1],
            "betti_coupling": (
                "beta_n^L(i,j)=beta_n^R(j,i), with zero beyond the "
                "terminal degree"
            ),
            "profile_layers": "source-indexed on the left",
        },
        "source": (
            "data/cartan-determinant-counterexample/"
            "rank-two-dimension20-gldim5-frontier.json"
        ),
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "rank-two-dimension20-ext-duality/verify.py --output "
            "data/cartan-determinant-counterexample/"
            "rank-two-dimension20-ext-duality-closure.json"
        ),
        "software": {
            "python": platform.python_version(),
            "glpk": "5.0",
            "cbc": "2.10.7",
        },
        "p20_rational_certificate": p20_certificate(
            frontier,
            profiles[P20_LABEL],
        ),
        "counts": {
            "profiles": len(rows),
            "terminal_degree_combinations": sum(
                len(row["combinations"]) for row in rows
            ),
            "statuses": dict(sorted(statuses.items())),
            "solver_disagreements": 0,
        },
        "rows": rows,
    }
    assert output["counts"] == {
        "profiles": 6,
        "terminal_degree_combinations": 8,
        "statuses": {"infeasible": 8},
        "solver_disagreements": 0,
    }
    serialized = json.dumps(output, indent=2) + "\n"
    args.output.write_text(serialized)
    print(
        "verified dimension-20 arbitrary-field closure: "
        "all 8 Ext-coupled terminal-degree systems are infeasible"
    )


if __name__ == "__main__":
    main()
