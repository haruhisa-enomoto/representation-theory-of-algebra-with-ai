"""Verify the Boolean ownership involution and its smallest abstract obstruction.

This is a purely finite-set test.  It does not assert that the obstructing
marked interval system is realizable by a representation-finite algebra.

Run from the repository root:

    uv run python experiments/op-invariance/abstract_marked_ownership_obstruction.py
"""

from __future__ import annotations

from collections import defaultdict
from datetime import datetime
from itertools import product
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT_JSON = ROOT / "data/op-invariance/abstract_marked_ownership_obstruction.json"
OUT_MD = ROOT / "results/op-invariance/abstract_marked_ownership_obstruction.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/abstract_marked_ownership_obstruction.py"
)


def submasks(mask: int):
    current = mask
    while True:
        yield current
        if current == 0:
            return
        current = (current - 1) & mask


def interval_members(top: int, mark: int) -> tuple[int, ...]:
    lower = top ^ mark
    return tuple(sorted(lower | selected for selected in submasks(mark)))


def ownership_polynomials(marks: dict[int, int], n: int) -> list[list[int]]:
    """O_R(z): owners of R, graded by |B-R|."""
    answer = [[0] * (n + 1) for _ in range(1 << n)]
    for top, mark in marks.items():
        for member in interval_members(top, mark):
            answer[member][(top ^ member).bit_count()] += 1
    return answer


def relative_polynomials(marks: dict[int, int], n: int) -> list[list[int]]:
    """F_R(z): supersets B with sigma_B contained in R, graded by |B-R|."""
    answer = [[0] * (n + 1) for _ in range(1 << n)]
    for top, mark in marks.items():
        for prefix in submasks(top):
            if mark & ~prefix == 0:
                answer[prefix][(top ^ prefix).bit_count()] += 1
    return answer


def evaluate(coefficients: list[int], value: int) -> int:
    return sum(coefficient * value**degree for degree, coefficient in enumerate(coefficients))


def verify_involution(marks: dict[int, int], n: int) -> bool:
    ownership = ownership_polynomials(marks, n)
    relative = relative_polynomials(marks, n)
    full = (1 << n) - 1
    for value in (-3, -1, 0, 1, 2, 4):
        for prefix in range(1 << n):
            complement = full ^ prefix
            observed_ownership = evaluate(ownership[prefix], value)
            transformed_relative = 0
            observed_relative = evaluate(relative[prefix], value)
            transformed_ownership = 0
            for added in submasks(complement):
                upper = prefix | added
                degree = added.bit_count()
                transformed_relative += value**degree * evaluate(relative[upper], -value)
                transformed_ownership += value**degree * evaluate(ownership[upper], -value)
            if observed_ownership != transformed_relative:
                return False
            if observed_relative != transformed_ownership:
                return False
    return True


def interval_domain(marks: dict[int, int], n: int) -> set[int]:
    domain = set()
    for top, mark in marks.items():
        domain.update(interval_members(top, mark))
    return domain


def cross_rank_pure(plus: dict[int, int], minus: dict[int, int]) -> bool:
    for plus_top, plus_mark in plus.items():
        plus_members = set(interval_members(plus_top, plus_mark))
        for minus_top, minus_mark in minus.items():
            if plus_members.intersection(interval_members(minus_top, minus_mark)):
                if plus_top.bit_count() != minus_top.bit_count():
                    return False
    return True


def marked_polynomial(marks: dict[int, int]) -> dict[tuple[int, int], int]:
    answer: dict[tuple[int, int], int] = defaultdict(int)
    for top, mark in marks.items():
        answer[(top.bit_count(), mark.bit_count())] += 1
    return dict(answer)


def pointwise_ownership_equal(plus: dict[int, int], minus: dict[int, int], n: int) -> bool:
    return ownership_polynomials(plus, n) == ownership_polynomials(minus, n)


def mark_assignments(admissible: tuple[int, ...], n: int):
    full = (1 << n) - 1
    choices = []
    for top in admissible:
        if top in (0, full):
            choices.append((0,))
        else:
            choices.append(tuple(submasks(top)))
    for selected in product(*choices):
        yield dict(zip(admissible, selected))


def exhaustive_smallest_check(n: int) -> dict:
    """Search all systems with common tops and the actual endpoint constraints."""
    full = (1 << n) - 1
    middle = tuple(range(1, full))
    admissible_families = 0
    assignment_pairs = 0
    qualifying_pairs = 0
    counterexamples = []
    for selector in range(1 << len(middle)):
        admissible = (0,) + tuple(
            top for position, top in enumerate(middle) if selector >> position & 1
        ) + (full,)
        admissible_families += 1
        assignments = list(mark_assignments(admissible, n))
        for plus in assignments:
            plus_domain = interval_domain(plus, n)
            for minus in assignments:
                assignment_pairs += 1
                if plus_domain != interval_domain(minus, n):
                    continue
                if not cross_rank_pure(plus, minus):
                    continue
                qualifying_pairs += 1
                if marked_polynomial(plus) != marked_polynomial(minus):
                    counterexamples.append((plus, minus))
                    break
            if counterexamples:
                break
        if counterexamples:
            break
    return {
        "n": n,
        "admissible_families": admissible_families,
        "assignment_pairs": assignment_pairs,
        "qualifying_pairs": qualifying_pairs,
        "counterexample_count_before_stop": len(counterexamples),
    }


def fmt(mask: int, n: int) -> list[int]:
    return [element for element in range(n) if mask >> element & 1]


def clean_marks(marks: dict[int, int], n: int) -> list[dict]:
    return [
        {
            "top": fmt(top, n),
            "mark": fmt(mark, n),
            "lower": fmt(top ^ mark, n),
        }
        for top, mark in sorted(marks.items())
    ]


def clean_polynomial(polynomial: dict[tuple[int, int], int]) -> list[dict]:
    return [
        {"top_rank": rank, "mark_size": mark_size, "count": count}
        for (rank, mark_size), count in sorted(polynomial.items())
    ]


def render_markdown(document: dict) -> str:
    witness = document["n3_witness"]
    lines = [
        "# Abstract mandatory-mark ownership obstruction",
        "",
        f"Date: `{document['date']}`",
        "",
        f"Command: `{document['command']}`",
        "",
        "## Scope",
        "",
        document["scope"],
        "",
        "## Exact checks",
        "",
    ]
    for key, value in document["checks"].items():
        lines.append(f"- `{key}`: `{value}`")
    lines.extend([
        "",
        "The exhaustive searches impose a common admissible top set containing "
        "the empty and full packets, with empty marks at both endpoints. They "
        "then require equal interval unions and rank-pure plus/minus "
        "intersections. No unequal marked polynomial occurs on ground size at "
        "most two.",
        "",
        "## Ground-three witness",
        "",
        "The common admissible tops are `empty`, `{0,1}`, `{0,2}`, and "
        "`{0,1,2}`. The two marked systems are:",
        "",
        "| side | top | mark | lower |",
        "|---|---|---|---|",
    ])
    for side in ("plus", "minus"):
        for row in witness[f"{side}_cells"]:
            lines.append(
                f"| {side} | `{row['top']}` | `{row['mark']}` | `{row['lower']}` |"
            )
    lines.extend([
        "",
        f"Both interval unions are `{witness['common_domain']}` and every "
        "cross-intersection is rank-pure, but the marked polynomials differ:",
        "",
        f"- plus: `{witness['plus_polynomial_display']}`",
        f"- minus: `{witness['minus_polynomial_display']}`",
        "",
        "At the member `{0}`, the plus side has two rank-two owners while the "
        "minus side has one. Thus overlap ownership, not the common union or "
        "rank purity, is the missing datum.",
        "",
        "This witness is abstract. No algebra or tau-category realization is "
        "claimed.",
    ])
    return "\n".join(lines)


def main() -> None:
    n = 3
    empty = 0
    b01 = (1 << 0) | (1 << 1)
    b02 = (1 << 0) | (1 << 2)
    full = (1 << n) - 1
    plus = {empty: 0, b01: 1 << 1, b02: 1 << 2, full: 0}
    minus = {empty: 0, b01: 0, b02: 1 << 2, full: 0}

    plus_domain = interval_domain(plus, n)
    minus_domain = interval_domain(minus, n)
    plus_polynomial = marked_polynomial(plus)
    minus_polynomial = marked_polynomial(minus)
    plus_ownership = ownership_polynomials(plus, n)
    minus_ownership = ownership_polynomials(minus, n)

    small_checks = [exhaustive_smallest_check(size) for size in (0, 1, 2)]
    checks = {
        "boolean_involution_plus": verify_involution(plus, n),
        "boolean_involution_minus": verify_involution(minus, n),
        "n_le_2_exhaustive_no_counterexample": all(
            row["counterexample_count_before_stop"] == 0 for row in small_checks
        ),
        "n3_common_domain": plus_domain == minus_domain,
        "n3_cross_rank_pure": cross_rank_pure(plus, minus),
        "n3_marked_polynomials_differ": plus_polynomial != minus_polynomial,
        "n3_pointwise_ownership_differs": plus_ownership != minus_ownership,
        "n3_member_0_multiplicity_2_vs_1": (
            sum(plus_ownership[1]) == 2 and sum(minus_ownership[1]) == 1
        ),
    }
    if not all(checks.values()):
        raise AssertionError(checks)

    witness = {
        "common_admissible_tops": [fmt(top, n) for top in sorted(plus)],
        "plus_cells": clean_marks(plus, n),
        "minus_cells": clean_marks(minus, n),
        "common_domain": [fmt(member, n) for member in sorted(plus_domain)],
        "plus_polynomial": clean_polynomial(plus_polynomial),
        "minus_polynomial": clean_polynomial(minus_polynomial),
        "plus_polynomial_display": "1 + 2 q^2 t + q^3",
        "minus_polynomial_display": "1 + q^2(1+t) + q^3",
        "member_0_plus_ownership": plus_ownership[1],
        "member_0_minus_ownership": minus_ownership[1],
    }
    document = {
        "name": "abstract_marked_ownership_obstruction",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "scope": (
            "Pure finite marked Boolean interval systems. The endpoint "
            "constraints model the mandatory-mark setting, but no categorical "
            "or algebra realization of the obstruction is asserted."
        ),
        "small_ground_exhaustion": small_checks,
        "n3_witness": witness,
        "checks": checks,
    }
    OUT_JSON.write_text(json.dumps(document, indent=2) + "\n")
    OUT_MD.write_text(render_markdown(document) + "\n")
    print(json.dumps(checks, indent=2))
    print("small_ground_exhaustion", json.dumps(small_checks))


if __name__ == "__main__":
    main()
