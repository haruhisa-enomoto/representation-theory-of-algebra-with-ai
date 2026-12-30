"""Exact ORT certificate for the parabolic gate lemma and two-walk formula.

For every oriented overlap on e <= 4 vertices, entering arm length 0 <= k <= 2,
and leaving arm length 1 <= m <= 2, this script checks three statements.

1. If w labels an ORT category on the entering line and u is the standardized
   subword of w on its terminal e+1 values, then the restriction states F_w
   and E_u admit exactly the same exterior root subsets on the leaving line.
2. The exact graded two-walk contraction is
      [e+k+1]!_q [e+m+1]!_q / [e+1]!_q.

The calculation uses the exact type-A ORT sorting-word dictionary.  It is a
bounded certificate and not an input to the general sorting-network proof.

Run from repository root:
  bash tools/uv-run python \
    experiments/op-invariance/parabolic_gate_twowalk_certificate.py
"""

from __future__ import annotations

import itertools
import json
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))

from subcat.ort_linear_a import (  # noqa: E402
    length,
    ort_slots,
    sink_first_order,
    sorting_positions,
)

OUT_JSON = REPO_ROOT / "data" / "op-invariance" / "parabolic_gate_twowalk_certificate.json"
OUT_MD = REPO_ROOT / "results" / "op-invariance" / "parabolic_gate_twowalk_certificate.md"
CONVENTIONS = (
    "right modules; ORT complement convention |C_w|=D-length(w); "
    "R^k is the equioriented entering arm, L^m the equioriented "
    "leaving arm; exterior support means the exact set of kept roots "
    "meeting the leaving arm"
)
SCOPE = (
    "all 15 oriented overlaps on 1<=e<=4 vertices, 0<=k<=2, "
    "1<=m<=2 (90 exact contractions)"
)


def poly_add_at(poly: list[int], degree: int, coefficient: int = 1) -> None:
    if degree >= len(poly):
        poly.extend([0] * (degree + 1 - len(poly)))
    poly[degree] += coefficient


def poly_mul(left: list[int], right: list[int]) -> list[int]:
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def q_factorial(n: int) -> list[int]:
    result = [1]
    for factor in range(1, n + 1):
        result = poly_mul(result, [1] * factor)
    return result


def exact_poly_quotient(dividend: list[int], divisor: list[int]) -> list[int]:
    quotient = [0] * (len(dividend) - len(divisor) + 1)
    remainder = dividend[:]
    for degree in range(len(quotient) - 1, -1, -1):
        coefficient = remainder[degree + len(divisor) - 1] // divisor[-1]
        quotient[degree] = coefficient
        for j, value in enumerate(divisor):
            remainder[degree + j] -= coefficient * value
    if any(remainder):
        raise RuntimeError("non-exact polynomial quotient")
    return quotient


def line_data(prefix: str, overlap: str, overlap_offset: int):
    """Return exact normalized fibers, exterior supports, and label states."""
    orientation = prefix + overlap
    vertex_count = len(orientation) + 1
    c_order = sink_first_order(vertex_count, orientation)
    slots = ort_slots(vertex_count, c_order)
    roots = set(slots.values())
    indecomposable_count = vertex_count * (vertex_count + 1) // 2
    fibers: dict[frozenset[tuple[int, int]], list[int]] = defaultdict(list)
    supports: dict[
        frozenset[tuple[int, int]], set[frozenset[tuple[int, int]]]
    ] = defaultdict(set)
    labels = {}

    for permutation in itertools.permutations(range(1, vertex_count + 2)):
        missing = sorting_positions(permutation, c_order)
        kept = roots - {slots[position] for position in missing}
        state = frozenset(
            (left - overlap_offset, right - overlap_offset)
            for left, right in kept
            if left > overlap_offset
        )
        exterior = frozenset(
            (left, right) for left, right in kept if left <= overlap_offset
        )
        normalized_degree = (
            indecomposable_count - length(permutation) - len(state)
        )
        poly_add_at(fibers[state], normalized_degree)
        supports[state].add(exterior)
        labels[permutation] = state

    return dict(fibers), dict(supports), labels


def contraction(
    direct: dict[frozenset[tuple[int, int]], list[int]],
    inverse: dict[frozenset[tuple[int, int]], list[int]],
) -> list[int]:
    if set(direct) != set(inverse):
        raise RuntimeError("line restrictions have different overlap states")
    result: list[int] = []
    for state in direct:
        product = poly_mul(direct[state], inverse[state])
        for degree, coefficient in enumerate(product):
            poly_add_at(result, degree + len(state), coefficient)
    return result


def target(e: int, k: int, m: int) -> list[int]:
    numerator = poly_mul(q_factorial(e + k + 1), q_factorial(e + m + 1))
    return exact_poly_quotient(numerator, q_factorial(e + 1))


def main() -> None:
    print(f"conventions: {CONVENTIONS}")
    print(f"scope: {SCOPE}")
    rows = []
    for e in range(1, 5):
        for overlap_tuple in itertools.product("RL", repeat=e - 1):
            overlap = "".join(overlap_tuple)
            _, _, overlap_labels = line_data("", overlap, 0)
            for k in range(0, 3):
                direct_fibers, _, direct_labels = line_data("R" * k, overlap, k)
                for m in range(1, 3):
                    inverse_fibers, inverse_supports, _ = line_data(
                        "L" * m, overlap, m
                    )
                    gate_failures = 0
                    source_deletion_failures = 0
                    outgoing_cut_rows = frozenset(
                        (left, right)
                        for left in range(2, e + 1)
                        if overlap[left - 2] == "L"
                        for right in range(left, e + 1)
                    )
                    for permutation, direct_state in direct_labels.items():
                        parabolic_pattern = tuple(
                            value - k for value in permutation if value > k
                        )
                        overlap_state = overlap_labels[parabolic_pattern]
                        if not (direct_state ^ overlap_state) <= outgoing_cut_rows:
                            source_deletion_failures += 1
                        if inverse_supports[direct_state] != inverse_supports[overlap_state]:
                            gate_failures += 1

                    actual = contraction(direct_fibers, inverse_fibers)
                    expected = target(e, k, m)
                    row = {
                        "overlap_vertices": e,
                        "overlap_orientation": overlap,
                        "entering_arm": k,
                        "leaving_arm": m,
                        "overlap_states": len(inverse_fibers),
                        "direct_categories": sum(
                            sum(poly) for poly in direct_fibers.values()
                        ),
                        "leaving_categories": sum(
                            sum(poly) for poly in inverse_fibers.values()
                        ),
                        "gate_failures": gate_failures,
                        "source_deletion_failures": source_deletion_failures,
                        "profile_identity": actual == expected,
                        "profile": actual,
                    }
                    rows.append(row)
                    print(
                        f"e={e} overlap={overlap or '(point)'} k={k} m={m} "
                        f"source_deletion_failures={source_deletion_failures} "
                        f"gate_failures={gate_failures} profile={actual == expected}"
                    )

    payload = {
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M JST"),
        "command": "bash tools/uv-run python experiments/op-invariance/"
        "parabolic_gate_twowalk_certificate.py",
        "conventions": CONVENTIONS,
        "scope": SCOPE,
        "all_gate_checks_pass": all(row["gate_failures"] == 0 for row in rows),
        "all_source_deletion_checks_pass": all(
            row["source_deletion_failures"] == 0 for row in rows
        ),
        "all_profile_checks_pass": all(row["profile_identity"] for row in rows),
        "rows": rows,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    OUT_MD.write_text(
        "\n".join(
            [
                "# Parabolic gate and two-walk certificate",
                "",
                f"Date: {payload['created_at']}",
                "",
                "Script: `experiments/op-invariance/parabolic_gate_twowalk_certificate.py`.",
                "",
                f"Scope: {payload['scope']}.",
                "",
                f"Conventions: {payload['conventions']}.",
                "",
                f"All exact parabolic-gate checks pass: **{payload['all_gate_checks_pass']}**.",
                "All outgoing-cut source-deletion checks pass: "
                f"**{payload['all_source_deletion_checks_pass']}**.",
                f"All exact graded profile checks pass: **{payload['all_profile_checks_pass']}**.",
                "",
                "For each direct ORT label `w`, the checker standardizes its",
                "terminal `e+1` values to the left-parabolic component `u`.",
                "It then compares the literal sets of allowable leaving-arm",
                "exterior root subsets over `C_w|overlap` and `C_u`; equality",
                "is stronger than equality of their fiber polynomials.",
                "",
                "The independently contracted profile is checked against",
                "",
                "```text",
                "[e+k+1]!_q [e+m+1]!_q / [e+1]!_q.",
                "```",
                "",
                "This is a bounded exact Weyl-group certificate, not the proof",
                "of the unbounded parabolic gate lemma.",
                "",
            ]
        )
    )
    print(f"wrote {OUT_JSON}")
    print(f"wrote {OUT_MD}")


if __name__ == "__main__":
    main()
