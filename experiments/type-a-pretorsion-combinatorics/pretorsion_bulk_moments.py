#!/usr/bin/env python3
"""Verify the first four bulk moments of the type-A pretorsion q-row.

The polynomial H_n(q)=B_(n+1)(1,q) is generated independently from its
Stieltjes continued fraction.  Its first four factorial moments are then
compared with the proved shifted-Genocchi formulas.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from fractions import Fraction
import json
from pathlib import Path
import platform
import sys
import time


ROOT = Path(__file__).resolve().parents[2]
STORED_ROWS = (
    ROOT
    / "data/type-a-pretorsion-combinatorics/middle_graded_linear_a_v1.json"
)
DATA_OUT = (
    ROOT
    / "data/type-a-pretorsion-combinatorics/pretorsion_bulk_moments_v1.json"
)
RESULT_OUT = (
    ROOT
    / "results/type-a-pretorsion-combinatorics/pretorsion_bulk_moments_v1.md"
)


def polynomial_product(left: list[int], right: list[int]) -> list[int]:
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def q_integer(size: int) -> list[int]:
    return [1] * size


def stieltjes_weight(height: int) -> list[int]:
    """Return alpha_height(q) for the Han--Zeng S-fraction."""

    if height % 2:
        size = (height + 1) // 2
        return polynomial_product(q_integer(size), q_integer(size))
    size = height // 2
    return polynomial_product(q_integer(size), q_integer(size + 1))


def add_polynomial(target: list[int], source: list[int]) -> list[int]:
    if len(target) < len(source):
        target.extend([0] * (len(source) - len(target)))
    for degree, coefficient in enumerate(source):
        target[degree] += coefficient
    return target


def q_gandhi_row(n: int) -> list[int]:
    """Return H_n(q)=B_(n+1)(1,q) by weighted Dyck-path transfer."""

    semilength = n + 1
    states: dict[int, list[int]] = {0: [1]}
    for step in range(2 * semilength):
        remaining_after = 2 * semilength - step - 1
        children: dict[int, list[int]] = {}
        for height, polynomial in states.items():
            if height + 1 <= remaining_after:
                add_polynomial(children.setdefault(height + 1, []), polynomial)
            if height:
                weighted = polynomial_product(polynomial, stieltjes_weight(height))
                add_polynomial(children.setdefault(height - 1, []), weighted)
        states = children
    assert set(states) == {0}
    return states[0]


def signed_genocchi(maximum_index: int) -> list[int]:
    """Coefficients of 2t/(exp(t)+1), in exponential normalization."""

    values = [0] * (maximum_index + 1)
    if maximum_index >= 1:
        values[1] = 1
    for n in range(2, maximum_index + 1):
        numerator = -sum(
            binomial(n, k) * values[n - k] for k in range(1, n + 1)
        )
        assert numerator % 2 == 0
        values[n] = numerator // 2
    return values


def binomial(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    result = 1
    for j in range(1, k + 1):
        result = result * (n - k + j) // j
    return result


def factorial_moment(coefficients: list[int], order: int) -> int:
    total = 0
    for degree, coefficient in enumerate(coefficients):
        falling = 1
        for j in range(order):
            falling *= degree - j
        total += falling * coefficient
    return total


def fraction_record(value: Fraction) -> dict[str, int]:
    return {"numerator": value.numerator, "denominator": value.denominator}


def compute(max_n: int) -> dict:
    started = time.perf_counter()
    genocchi = signed_genocchi(2 * max_n + 12)
    stored_payload = json.loads(STORED_ROWS.read_text(encoding="utf-8"))
    stored = {
        row["n"]: row["coefficients_low_to_high"]
        for row in stored_payload["rows"]
    }

    rows = []
    for n in range(1, max_n + 1):
        coefficients = q_gandhi_row(n)
        if n in stored:
            assert coefficients == stored[n]

        total = sum(coefficients)
        first = factorial_moment(coefficients, 1)
        second = factorial_moment(coefficients, 2)
        third = factorial_moment(coefficients, 3)
        fourth = factorial_moment(coefficients, 4)
        t_n = abs(genocchi[2 * n + 4])
        t_next = abs(genocchi[2 * n + 6])
        t_next_two = abs(genocchi[2 * n + 8])
        t_next_three = abs(genocchi[2 * n + 10])
        t_next_four = abs(genocchi[2 * n + 12])
        expected_first_numerator = t_next - (2 * n + 3) * t_n
        assert expected_first_numerator % 2 == 0
        expected_first = expected_first_numerator // 2
        expected_second_numerator = (
            3 * t_next_two
            - (14 * n + 31) * t_next
            + (12 * n * n + 46 * n + 42) * t_n
        )
        assert expected_second_numerator % 12 == 0
        expected_second = expected_second_numerator // 12
        expected_third_numerator = (
            t_next_three
            - 2 * (4 * n + 11) * t_next_two
            + (16 * n * n + 82 * n + 103) * t_next
            - 2 * (n + 3) * (2 * n + 3) * (2 * n + 5) * t_n
        )
        assert expected_third_numerator % 8 == 0
        expected_third = expected_third_numerator // 8
        expected_fourth_numerator = (
            15 * t_next_four
            - 30 * (6 * n + 19) * t_next_three
            + (620 * n * n + 3796 * n + 5727) * t_next_two
            - 20 * (2 * n + 7) * (18 * n * n + 95 * n + 122) * t_next
            + 4
            * (2 * n + 3)
            * (30 * n**3 + 285 * n * n + 895 * n + 928)
            * t_n
        )
        assert expected_fourth_numerator % 240 == 0
        expected_fourth = expected_fourth_numerator // 240

        assert total == t_n
        assert first == expected_first
        assert second == expected_second
        assert third == expected_third
        assert fourth == expected_fourth

        mean = Fraction(first, total)
        variance = Fraction(second, total) + mean - mean * mean
        rows.append(
            {
                "n": n,
                "degree": len(coefficients) - 1,
                "total": total,
                "first_factorial_moment": first,
                "second_factorial_moment": second,
                "third_factorial_moment": third,
                "fourth_factorial_moment": fourth,
                "mean": fraction_record(mean),
                "variance": fraction_record(variance),
                "stored_row_cross_check": n in stored,
            }
        )

    return {
        "schema": "pretorsion-bulk-moments-v1",
        "generated_at": datetime.now().astimezone().isoformat(),
        "agent": "codex",
        "scope": {
            "minimum_quiver_rank": 1,
            "maximum_quiver_rank": max_n,
            "stored_full_row_cross_check_maximum_rank": max(stored),
        },
        "conventions": {
            "polynomial": "H_n(q)=B_(n+1)(1,q)",
            "first_factorial_moment": "H_n'(1)",
            "second_factorial_moment": "H_n''(1)",
            "genocchi_total": "T_n=abs(G_(2n+4))",
            "coefficient_order": "low_to_high",
        },
        "verification": {
            "all_total_counts_equal_T_n": True,
            "all_first_moments_equal_shifted_Genocchi_formula": True,
            "all_second_moments_equal_shifted_Genocchi_formula": True,
            "all_third_moments_equal_shifted_Genocchi_formula": True,
            "all_fourth_moments_equal_shifted_Genocchi_formula": True,
            "all_available_stored_rows_match": True,
        },
        "rows": rows,
        "runtime_seconds": time.perf_counter() - started,
        "environment": {
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "backend": "exact Python integer arithmetic; weighted Dyck-path transfer",
            "seed": None,
        },
    }


def render_result(payload: dict) -> str:
    scope = payload["scope"]
    lines = [
        "# Computation: type-A pretorsion bulk moments",
        "",
        f"Date: {payload['generated_at']}",
        "Agent: codex",
        "Status: verified-computationally",
        "",
        "## Question and scope",
        "",
        "Verify the exact first four factorial-moment formulas for",
        "`H_n(q)=B_(n+1)(1,q)` for every quiver rank",
        f"`1<=n<={scope['maximum_quiver_rank']}`.  Full stored coefficient rows",
        f"were independently cross-checked through `n={scope['stored_full_row_cross_check_maximum_rank']}`.",
        "",
        "## Conventions and encoding",
        "",
        "The coefficient of `q^k` counts pretorsion theories with middle size",
        "`k`, conditional on the established type-A q-Gandhi identification.",
        "The verifier constructs the polynomial by the Han--Zeng weighted",
        "Dyck-path transfer, with down-step weights",
        "`alpha_(2s-1)=[s]_q^2` and `alpha_(2s)=[s]_q[s+1]_q`.",
        "",
        "## Implementation",
        "",
        "- Program: `experiments/type-a-pretorsion-combinatorics/pretorsion_bulk_moments.py`",
        "- Backend: exact Python integer arithmetic",
        f"- Python: `{payload['environment']['python']}`",
        "- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/pretorsion_bulk_moments.py --max-n 20`",
        "- Seed: none; the computation is deterministic",
        "",
        "## Output",
        "",
        "- Machine-readable artifact: `data/type-a-pretorsion-combinatorics/pretorsion_bulk_moments_v1.json`",
        "- The program is the re-verifier.",
        "",
        "## Result",
        "",
        "For every rank in the stated closed range, the exact Dyck-path rows",
        "satisfy, with `T_n=|G_(2n+4)|`,",
        "",
        "```text",
        "H_n'(1)  = (T_(n+1)-(2n+3)T_n)/2,",
        "H_n''(1) = (3T_(n+2)-(14n+31)T_(n+1)",
        "              +(12n^2+46n+42)T_n)/12.",
        "H_n'''(1) and H_n''''(1) equal the formulas recorded in Claim 17.",
        "```",
        "",
        "This is a bounded exact verification, not the all-rank proof.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=20)
    args = parser.parse_args()
    if args.max_n < 1:
        raise ValueError("--max-n must be positive")

    payload = compute(args.max_n)
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    RESULT_OUT.write_text(render_result(payload), encoding="utf-8")
    print(json.dumps(payload["verification"], indent=2))
    print(f"wrote {DATA_OUT.relative_to(ROOT)}")
    print(f"wrote {RESULT_OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
