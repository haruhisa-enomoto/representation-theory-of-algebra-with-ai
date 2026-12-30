"""Exact profile probes for peeling one-dimensional minimal ideals.

The three algebras are small representation-finite test cases already used in
the OP thread.  In each family the distinguished paths span square-zero
minimal two-sided ideals.  We compute the Q- and S-closed profiles of the
algebra and of all quotients by sums of those ideals, then recover the faithful
annihilator cell by inclusion-exclusion.

This is a finite targeted probe, not a census.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime
from fractions import Fraction
from pathlib import Path

from subcat.nonsb_op_test import profiles


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_JSON = REPO_ROOT / "data/op-invariance/minimal_ideal_peel_probe.json"
DEFAULT_MD = REPO_ROOT / "results/op-invariance/minimal_ideal_peel_probe.md"


CASES = {
    "lollipop": {
        "vertices": ["1", "2"],
        "arrows": [("a", "1", "2"), ("x", "2", "2")],
        "mono": [["a", "x"], ["x", "x", "x"]],
        "bi": [],
    },
    "lollipop_kill_x2": {
        "vertices": ["1", "2"],
        "arrows": [("a", "1", "2"), ("x", "2", "2")],
        "mono": [["a", "x"], ["x", "x"]],
        "bi": [],
    },
    # Killing the arrow a is represented by deleting it from the presentation.
    "lollipop_kill_a": {
        "vertices": ["1", "2"],
        "arrows": [("x", "2", "2")],
        "mono": [["x", "x", "x"]],
        "bi": [],
    },
    "lollipop_kill_x2_a": {
        "vertices": ["1", "2"],
        "arrows": [("x", "2", "2")],
        "mono": [["x", "x"]],
        "bi": [],
    },
    "crossing": {
        "vertices": ["0", "1", "2", "3", "4"],
        "arrows": [
            ("a", "1", "0"),
            ("b", "2", "0"),
            ("c", "0", "3"),
            ("d", "0", "4"),
        ],
        "mono": [["a", "d"], ["b", "c"]],
        "bi": [],
    },
    "crossing_kill_ac": {
        "vertices": ["0", "1", "2", "3", "4"],
        "arrows": [
            ("a", "1", "0"),
            ("b", "2", "0"),
            ("c", "0", "3"),
            ("d", "0", "4"),
        ],
        "mono": [["a", "d"], ["b", "c"], ["a", "c"]],
        "bi": [],
    },
    "crossing_kill_bd": {
        "vertices": ["0", "1", "2", "3", "4"],
        "arrows": [
            ("a", "1", "0"),
            ("b", "2", "0"),
            ("c", "0", "3"),
            ("d", "0", "4"),
        ],
        "mono": [["a", "d"], ["b", "c"], ["b", "d"]],
        "bi": [],
    },
    "crossing_kill_ac_bd": {
        "vertices": ["0", "1", "2", "3", "4"],
        "arrows": [
            ("a", "1", "0"),
            ("b", "2", "0"),
            ("c", "0", "3"),
            ("d", "0", "4"),
        ],
        "mono": [["a", "d"], ["b", "c"], ["a", "c"], ["b", "d"]],
        "bi": [],
    },
    "bowtie": {
        "vertices": ["1", "2", "3"],
        "arrows": [
            ("a1", "1", "3"),
            ("a2", "2", "3"),
            ("a3", "3", "1"),
            ("a4", "3", "2"),
        ],
        "mono": [
            ["a1", "a4"],
            ["a2", "a3"],
            ["a3", "a1"],
            ["a4", "a2"],
        ],
        "bi": [],
    },
    "bowtie_kill_a1a3": {
        "vertices": ["1", "2", "3"],
        "arrows": [
            ("a1", "1", "3"),
            ("a2", "2", "3"),
            ("a3", "3", "1"),
            ("a4", "3", "2"),
        ],
        "mono": [
            ["a1", "a4"],
            ["a2", "a3"],
            ["a3", "a1"],
            ["a4", "a2"],
            ["a1", "a3"],
        ],
        "bi": [],
    },
    "bowtie_kill_a2a4": {
        "vertices": ["1", "2", "3"],
        "arrows": [
            ("a1", "1", "3"),
            ("a2", "2", "3"),
            ("a3", "3", "1"),
            ("a4", "3", "2"),
        ],
        "mono": [
            ["a1", "a4"],
            ["a2", "a3"],
            ["a3", "a1"],
            ["a4", "a2"],
            ["a2", "a4"],
        ],
        "bi": [],
    },
    "bowtie_kill_a1a3_a2a4": {
        "vertices": ["1", "2", "3"],
        "arrows": [
            ("a1", "1", "3"),
            ("a2", "2", "3"),
            ("a3", "3", "1"),
            ("a4", "3", "2"),
        ],
        "mono": [
            ["a1", "a4"],
            ["a2", "a3"],
            ["a3", "a1"],
            ["a4", "a2"],
            ["a1", "a3"],
            ["a2", "a4"],
        ],
        "bi": [],
    },
}


FAMILIES = {
    "lollipop": [
        "lollipop",
        "lollipop_kill_x2",
        "lollipop_kill_a",
        "lollipop_kill_x2_a",
    ],
    "crossing": [
        "crossing",
        "crossing_kill_ac",
        "crossing_kill_bd",
        "crossing_kill_ac_bd",
    ],
    "bowtie": [
        "bowtie",
        "bowtie_kill_a1a3",
        "bowtie_kill_a2a4",
        "bowtie_kill_a1a3_a2a4",
    ],
}


EXPECTED = {
    "lollipop": [1, 2, 3, 4, 4, 3, 2, 1],
    "lollipop_kill_x2": [1, 2, 3, 3, 2, 1],
    "lollipop_kill_a": [1, 2, 2, 2, 1],
    "lollipop_kill_x2_a": [1, 2, 2, 1],
    "crossing": [1, 5, 14, 30, 51, 71, 83, 82, 69, 49, 29, 14, 5, 1],
    "crossing_kill_ac": [1, 5, 14, 29, 47, 62, 68, 62, 47, 29, 14, 5, 1],
    "crossing_kill_bd": [1, 5, 14, 29, 47, 62, 68, 62, 47, 29, 14, 5, 1],
    "crossing_kill_ac_bd": [1, 5, 14, 28, 43, 53, 53, 43, 28, 14, 5, 1],
    "bowtie": [1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1],
    "bowtie_kill_a1a3": [1, 3, 7, 12, 16, 18, 16, 12, 7, 3, 1],
    "bowtie_kill_a2a4": [1, 3, 7, 12, 16, 18, 16, 12, 7, 3, 1],
    "bowtie_kill_a1a3_a2a4": [1, 3, 7, 11, 14, 14, 11, 7, 3, 1],
}


FACTORED_FAITHFUL = {
    "lollipop": "q^4 (q+1) (q^2+q+1)",
    "crossing": "q^7 (q+1)^2 (q^2+1) (q^2+q+1)",
    "bowtie": "q^7 (q^2+1) (q^2+q+1)",
}


def alternating_sum(profiles_by_case: list[list[int]]) -> list[int]:
    """Return P(empty)-P(1)-P(2)+P(12), padding by zero."""
    length = max(map(len, profiles_by_case))
    signs = [1, -1, -1, 1]
    return [
        sum(
            sign * (profile[degree] if degree < len(profile) else 0)
            for sign, profile in zip(signs, profiles_by_case, strict=True)
        )
        for degree in range(length)
    ]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--out-md", type=Path, default=DEFAULT_MD)
    parser.add_argument("--timeout", type=int, default=300)
    args = parser.parse_args()

    records: dict[str, dict] = {}
    for name, config in CASES.items():
        quotient, submodule, error = profiles(
            config, want_sub=True, timeout=args.timeout
        )
        if error is not None or quotient is None or submodule is None:
            raise RuntimeError(f"{name} failed: {error}")
        if quotient != EXPECTED[name]:
            raise AssertionError(
                f"{name} quotient-profile regression: {quotient} != {EXPECTED[name]}"
            )
        if quotient != submodule:
            raise AssertionError(f"{name} violates OP: Q={quotient}, S={submodule}")
        records[name] = {
            "presentation": config,
            "n_indec": len(quotient) - 1,
            "profile_Q": quotient,
            "profile_S": submodule,
            "number_closed": sum(quotient),
            "op_ok": True,
        }

    family_records: dict[str, dict] = {}
    for family, case_names in FAMILIES.items():
        faithful = alternating_sum(
            [records[name]["profile_Q"] for name in case_names]
        )
        if min(faithful) < 0:
            raise AssertionError(f"negative faithful coefficient for {family}: {faithful}")
        full_total = records[case_names[0]]["number_closed"]
        one_ideal_total = records[case_names[1]]["number_closed"]
        ratio = Fraction(full_total, one_ideal_total)
        family_records[family] = {
            "inclusion_exclusion_cases": case_names,
            "faithful_profile_Q_equals_S": faithful,
            "faithful_number_closed": sum(faithful),
            "faithful_factorization": FACTORED_FAITHFUL[family],
            "single_minimal_ideal_total_ratio": {
                "numerator": ratio.numerator,
                "denominator": ratio.denominator,
                "integral": ratio.denominator == 1,
            },
        }

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    command = (
        "bash tools/uv-run python "
        "experiments/op-invariance/minimal_ideal_peel_probe.py"
    )
    payload = {
        "date": now,
        "command": command,
        "field": "GF(2)",
        "module_convention": "right modules",
        "path_convention": "relation words are listed left-to-right",
        "closure_conventions": {
            "Fac": "all Hom-image spans (quotients of finite direct sums)",
            "Sub": "independent joint-kernel criterion",
        },
        "scope": (
            "three targeted representation-finite families and all four Boolean "
            "members A/I_S for sums of two displayed minimal ideals"
        ),
        "minimal_ideal_spans": {
            "lollipop": ["k*x^2", "k*a"],
            "crossing": ["k*(a c)", "k*(b d)"],
            "bowtie": ["k*(a1 a3)", "k*(a2 a4)"],
        },
        "cases": records,
        "families": family_records,
    }

    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_md.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    rows = []
    for name, record in records.items():
        rows.append(
            f"| `{name}` | {record['n_indec']} | {record['number_closed']} | "
            f"`{record['profile_Q']}` |"
        )
    family_lines = []
    for name, record in family_records.items():
        ratio = record["single_minimal_ideal_total_ratio"]
        family_lines.append(
            f"- `{name}`: faithful profile `{record['faithful_profile_Q_equals_S']}`; "
            f"factorization `{record['faithful_factorization']}`; total "
            f"`{record['faithful_number_closed']}`.  Peeling the first displayed "
            f"minimal ideal changes the total by the nonintegral ratio "
            f"`{ratio['numerator']}/{ratio['denominator']}`."
        )

    markdown = f"""# Minimal-ideal peeling probe

Date: `{now}`

Command: `{command}`

Conventions: right modules over `GF(2)`; relation words are written in
left-to-right path order.  Fac uses all Hom-image spans (quotients of finite
direct sums), and Sub uses the independent joint-kernel criterion.

This is a targeted finite probe, not a census.  In the lollipop the displayed
minimal ideals are `k*x^2` and `k*a`; in the crossing they are `k*(a c)` and
`k*(b d)`; in the bowtie they are `k*(a1 a3)` and `k*(a2 a4)`.  Each is a
one-dimensional square-zero two-sided socle ideal.

Every computed quotient satisfies `Q(q)=S(q)`.

| case | indecomposables | closed sets | common Q/S profile |
|---|---:|---:|---|
{chr(10).join(rows)}

The faithful annihilator cell is recovered exactly as
`R(A)-R(A/I_1)-R(A/I_2)+R(A/(I_1+I_2))`:

{chr(10).join(family_lines)}

Interpretation: quotient-minimal induction localizes any possible OP discrepancy
to the faithful intersection of all minimal-ideal boundaries, but it cannot peel
a minimal ideal by a universal integral polynomial factor.  Indeed, if
`R_A(q)=f(q)R_{{A/I}}(q)` with `f in Z[q]`, evaluation at `q=1` would make the
displayed total ratio an integer.  The ratios above rule this out already in
these tiny OP-positive examples.  The inclusion-exclusion formula remains exact;
using quotient OP on its nonempty terms merely returns the faithful reformulation
and is therefore not an induction proof by itself.
"""
    args.out_md.write_text(markdown, encoding="utf-8")

    print(
        json.dumps(
            {
                "cases": {
                    name: record["number_closed"] for name, record in records.items()
                },
                "families": family_records,
                "all_op_ok": True,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
