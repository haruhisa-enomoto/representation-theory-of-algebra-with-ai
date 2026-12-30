#!/usr/bin/env python3
"""Verify the first four bulk moments of the image-closed type-A q-row."""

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
    / "data/type-a-pretorsion-combinatorics/image_closed_q_gandhi_v1.json"
)
DATA_OUT = (
    ROOT
    / "data/type-a-pretorsion-combinatorics/image_closed_bulk_moments_v1.json"
)
RESULT_OUT = (
    ROOT
    / "results/type-a-pretorsion-combinatorics/image_closed_bulk_moments_v1.md"
)


def polynomial_product(left: list[int], right: list[int]) -> list[int]:
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def add_polynomial(target: list[int], source: list[int]) -> list[int]:
    if len(target) < len(source):
        target.extend([0] * (len(source) - len(target)))
    for degree, coefficient in enumerate(source):
        target[degree] += coefficient
    return target


def second_kind_weight(height: int) -> list[int]:
    """Han--Zeng weight beta_h(q) for C_(n+1)(1,q)."""

    size = (height + 1) // 2 if height % 2 else height // 2
    base = polynomial_product([1] * size, [1] * (size + 1))
    return base if height % 2 else [0] + base


def image_closed_row(n: int) -> list[int]:
    """Return C_(n+1)(1,q) by the weighted Dyck-path transfer."""

    states: dict[int, list[int]] = {0: [1]}
    for step in range(2 * n):
        remaining_after = 2 * n - step - 1
        children: dict[int, list[int]] = {}
        for height, polynomial in states.items():
            if height + 1 <= remaining_after:
                add_polynomial(children.setdefault(height + 1, []), polynomial)
            if height:
                weighted = polynomial_product(
                    polynomial, second_kind_weight(height)
                )
                add_polynomial(children.setdefault(height - 1, []), weighted)
        states = children
    assert set(states) == {0}
    return states[0]


def median_total(n: int) -> int:
    """Return C_(n+1)(1,1), the image-closed total in quiver rank n."""

    states = {0: 1}
    for step in range(2 * n):
        remaining_after = 2 * n - step - 1
        children: dict[int, int] = {}
        for height, count in states.items():
            if height + 1 <= remaining_after:
                children[height + 1] = children.get(height + 1, 0) + count
            if height:
                size = (height + 1) // 2 if height % 2 else height // 2
                weight = size * (size + 1)
                children[height - 1] = (
                    children.get(height - 1, 0) + weight * count
                )
        states = children
    assert set(states) == {0}
    return states[0]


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


def expected_moments(n: int, totals: dict[int, int]) -> tuple[int, ...]:
    s0 = totals[n]
    s1 = totals[n + 1]
    s2 = totals[n + 2]
    s3 = totals[n + 3]
    s4 = totals[n + 4]

    first_numerator = s1 - (n + 2) * s0
    assert first_numerator % 2 == 0
    first = first_numerator // 2

    second_numerator = (
        3 * s2 - 8 * (n + 3) * s1 + (n + 3) * (3 * n + 8) * s0
    )
    assert second_numerator % 12 == 0
    second = second_numerator // 12

    third_numerator = (
        s3
        - (5 * n + 18) * s2
        + (n + 4) * (5 * n + 17) * s1
        - (n + 3) * (n + 4) ** 2 * s0
    )
    assert third_numerator % 8 == 0
    third = third_numerator // 8

    fourth_numerator = (
        15 * s4
        - 120 * (n + 4) * s3
        + 2 * (115 * n * n + 973 * n + 2022) * s2
        - 8 * (15 * n**3 + 200 * n * n + 879 * n + 1272) * s1
        + (n + 5)
        * (15 * n**3 + 195 * n * n + 830 * n + 1152)
        * s0
    )
    assert fourth_numerator % 240 == 0
    fourth = fourth_numerator // 240
    return first, second, third, fourth


def compute(max_n: int) -> dict:
    started = time.perf_counter()
    stored_payload = json.loads(STORED_ROWS.read_text(encoding="utf-8"))
    stored = {
        row["n"]: row["q_coefficients_at_x_1_low_to_high"]
        for row in stored_payload["rows"]
    }
    totals = {n: median_total(n) for n in range(max_n + 5)}

    rows = []
    for n in range(1, max_n + 1):
        coefficients = image_closed_row(n)
        if n in stored:
            assert coefficients == stored[n]

        actual = tuple(factorial_moment(coefficients, j) for j in range(1, 5))
        expected = expected_moments(n, totals)
        assert actual == expected
        total = sum(coefficients)
        assert total == totals[n]

        mean = Fraction(actual[0], total)
        variance = Fraction(actual[1], total) + mean - mean * mean
        rows.append(
            {
                "n": n,
                "degree": len(coefficients) - 1,
                "total": total,
                "factorial_moments_orders_1_to_4": list(actual),
                "mean": fraction_record(mean),
                "variance": fraction_record(variance),
                "stored_row_cross_check": n in stored,
            }
        )

    return {
        "schema": "image-closed-bulk-moments-v1",
        "generated_at": datetime.now().astimezone().isoformat(),
        "agent": "codex",
        "scope": {
            "minimum_quiver_rank": 1,
            "maximum_quiver_rank": max_n,
            "stored_full_row_cross_check_maximum_rank": max(stored),
        },
        "conventions": {
            "polynomial": "R_n(q)=C_(n+1)(1,q)",
            "total": "S_n=R_n(1)=H_(2n+3), a median Genocchi number",
            "coefficient_order": "low_to_high",
        },
        "verification": {
            "all_total_counts_equal_median_Genocchi_Dyck_totals": True,
            "all_first_four_moments_equal_shifted_median_Genocchi_formulas": True,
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
    return "\n".join(
        [
            "# Computation: image-closed type-A bulk moments",
            "",
            f"Date: {payload['generated_at']}",
            "Agent: codex",
            "Status: verified-computationally",
            "",
            "## Question and scope",
            "",
            "Verify the four shifted-median-Genocchi factorial-moment formulas",
            f"for every `1<=n<={scope['maximum_quiver_rank']}`.  Earlier stored",
            f"full coefficient rows are cross-checked through `n={scope['stored_full_row_cross_check_maximum_rank']}`.",
            "",
            "## Conventions and encoding",
            "",
            "The coefficient of `q^k` in `R_n(q)=C_(n+1)(1,q)` counts",
            "image-closed subcategories of `mod kA_n` with `k` indecomposables.",
            "The verifier uses the second-kind Han--Zeng S-fraction weights",
            "`beta_(2s-1)=[s]_q[s+1]_q` and",
            "`beta_(2s)=q[s]_q[s+1]_q`.",
            "",
            "## Implementation",
            "",
            "- Program: `experiments/type-a-pretorsion-combinatorics/image_closed_bulk_moments.py`",
            "- Backend: exact Python integer arithmetic",
            f"- Python: `{payload['environment']['python']}`",
            "- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/image_closed_bulk_moments.py --max-n 20`",
            "- Seed: none; the computation is deterministic",
            "",
            "## Output",
            "",
            "- Machine-readable artifact: `data/type-a-pretorsion-combinatorics/image_closed_bulk_moments_v1.json`",
            "- The program is the re-verifier.",
            "",
            "## Result",
            "",
            "All four exact formulas hold throughout the stated closed range.",
            "The full coefficient rows agree with the earlier safe-start-transfer",
            "artifact throughout its stored range.  This is a bounded exact",
            "verification; the all-rank result is supplied by the rational-summand proof.",
            "",
        ]
    )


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
