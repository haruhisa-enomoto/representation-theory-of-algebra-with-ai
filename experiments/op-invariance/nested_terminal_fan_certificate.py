"""Exact controls for the nested terminal-fan OP theorem.

The ORT part checks the first nontrivial three-line contraction.  Two base
lines share H1=z1-...-zn, while an entering leaf shares the nested terminal
subpath H2=zc-...-zn.  The mandatory dead-turn cut is zc->z(c-1), encoded by
eta[c-2] == "L".  All such orientations are checked through n=5.

The QPA part checks three actual monomial string algebras, including a mixed
orientation for which both the algebra and its opposite have an indegree-two
vertex and a four-maximal-line fan.  Fac, Sub, and Fac(op) are compared with
the factorial formula.

Run from the repository root:
  bash tools/uv-run python \
    experiments/op-invariance/nested_terminal_fan_certificate.py
"""

from __future__ import annotations

import itertools
import json
import sys
from collections import defaultdict
from datetime import datetime
from functools import lru_cache
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))

from subcat.nonsb_op_test import op_cfg, profiles  # noqa: E402
from subcat.ort_linear_a import (  # noqa: E402
    ort_slots,
    sink_first_order,
    sorting_positions,
)

OUT_JSON = REPO_ROOT / "data" / "op-invariance" / "nested_terminal_fan_certificate.json"
OUT_MD = REPO_ROOT / "results" / "op-invariance" / "nested_terminal_fan_certificate.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/op-invariance/nested_terminal_fan_certificate.py"
)
CONVENTIONS = (
    "right modules; algebraically closed type-A ORT controls use the complement "
    "grading; QPA controls use GF(2), Fac(add C), joint-kernel Sub, and literal "
    "opposite presentations"
)


def poly_add_at(poly: list[int], degree: int, coefficient: int = 1) -> None:
    if degree >= len(poly):
        poly.extend([0] * (degree + 1 - len(poly)))
    poly[degree] += coefficient


def poly_add(left: list[int], right: list[int]) -> list[int]:
    out = [0] * max(len(left), len(right))
    for index, value in enumerate(left):
        out[index] += value
    for index, value in enumerate(right):
        out[index] += value
    return out


def poly_mul(left: list[int], right: list[int]) -> list[int]:
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return out


def q_factorial(index: int) -> list[int]:
    out = [1]
    for factor in range(1, index + 1):
        out = poly_mul(out, [1] * factor)
    return out


def exact_poly_quotient(dividend: list[int], divisor: list[int]) -> list[int]:
    quotient = [0] * (len(dividend) - len(divisor) + 1)
    remainder = dividend[:]
    for degree in range(len(quotient) - 1, -1, -1):
        coefficient = remainder[degree + len(divisor) - 1] // divisor[-1]
        quotient[degree] = coefficient
        for offset, value in enumerate(divisor):
            remainder[degree + offset] -= coefficient * value
    if any(remainder):
        raise RuntimeError("non-exact polynomial quotient")
    return quotient


def restrict_state(
    state: frozenset[tuple[int, int]], left: int, right: int
) -> frozenset[tuple[int, int]]:
    return frozenset(
        (start - left + 1, end - left + 1)
        for start, end in state
        if left <= start <= end <= right
    )


@lru_cache(maxsize=None)
def line_categories(orientation: str) -> tuple[frozenset[tuple[int, int]], ...]:
    vertex_count = len(orientation) + 1
    c_order = sink_first_order(vertex_count, orientation)
    slots = ort_slots(vertex_count, c_order)
    roots = set(slots.values())
    categories = []
    for permutation in itertools.permutations(range(1, vertex_count + 2)):
        missing = sorting_positions(permutation, c_order)
        categories.append(frozenset(roots - {slots[position] for position in missing}))
    return tuple(categories)


def normalized_fibers(
    orientation: str, overlap_left: int, overlap_right: int
) -> dict[frozenset[tuple[int, int]], list[int]]:
    fibers: dict[frozenset[tuple[int, int]], list[int]] = defaultdict(list)
    for category in line_categories(orientation):
        state = restrict_state(category, overlap_left, overlap_right)
        poly_add_at(fibers[state], len(category) - len(state))
    return dict(fibers)


def nested_three_line_profile(
    overlap_orientation: str, nested_start: int
) -> list[int]:
    overlap_vertices = len(overlap_orientation) + 1
    nested_vertices = overlap_vertices - nested_start + 1

    # x->z1 and z1->y are written with x,y first, hence R and L.
    entering = normalized_fibers("R" + overlap_orientation, 2, overlap_vertices + 1)
    leaving = normalized_fibers("L" + overlap_orientation, 2, overlap_vertices + 1)
    inner_orientation = "R" + overlap_orientation[nested_start - 1 :]
    inner = normalized_fibers(inner_orientation, 2, nested_vertices + 1)

    result: list[int] = []
    if set(entering) != set(leaving):
        raise RuntimeError("base-line restrictions disagree")
    for outer_state, entering_poly in entering.items():
        nested_state = restrict_state(
            outer_state, nested_start, overlap_vertices
        )
        term = poly_mul(poly_mul(entering_poly, leaving[outer_state]), inner[nested_state])
        shifted = [0] * len(outer_state) + term
        result = poly_add(result, shifted)
    return result


def nested_three_line_target(overlap_vertices: int, nested_vertices: int) -> list[int]:
    numerator = poly_mul(
        poly_mul(q_factorial(overlap_vertices + 2), q_factorial(overlap_vertices + 2)),
        q_factorial(nested_vertices + 2),
    )
    denominator = poly_mul(
        q_factorial(overlap_vertices + 1), q_factorial(nested_vertices + 1)
    )
    return exact_poly_quotient(numerator, denominator)


QPA_CASES = {
    "nested_432": {
        "vertices": ["0", "1", "2", "3", "x", "y"],
        "arrows": [
            ("a", "0", "1"),
            ("b", "1", "2"),
            ("c", "2", "3"),
            ("u", "x", "2"),
            ("v", "y", "1"),
        ],
        "mono": [["u", "c"], ["v", "b"]],
        "bi": [],
        "line_vertices": (4, 4, 3),
        "overlap_vertices": (3, 2),
    },
    "nested_554_mixed": {
        "vertices": ["0", "1", "2", "3", "4", "x", "y"],
        "arrows": [
            ("a", "0", "1"),
            ("b", "2", "1"),
            ("c", "2", "3"),
            ("d", "3", "4"),
            ("u", "x", "3"),
            ("v", "y", "2"),
        ],
        "mono": [["u", "d"], ["v", "c"]],
        "bi": [],
        "line_vertices": (5, 5, 4),
        "overlap_vertices": (4, 3),
    },
    "nested_5543_four_line": {
        "vertices": ["0", "1", "2", "3", "4", "x", "y", "z"],
        "arrows": [
            ("a", "0", "1"),
            ("b", "1", "2"),
            ("c", "2", "3"),
            ("d", "3", "4"),
            ("u", "x", "3"),
            ("v", "y", "2"),
            ("w", "z", "1"),
        ],
        "mono": [["u", "d"], ["v", "c"], ["w", "b"]],
        "bi": [],
        "line_vertices": (5, 5, 4, 3),
        "overlap_vertices": (4, 3, 2),
    },
}


def factorial_target(
    line_vertices: tuple[int, ...], overlap_vertices: tuple[int, ...]
) -> list[int]:
    numerator = [1]
    denominator = [1]
    for size in line_vertices:
        numerator = poly_mul(numerator, q_factorial(size + 1))
    for size in overlap_vertices:
        denominator = poly_mul(denominator, q_factorial(size + 1))
    return exact_poly_quotient(numerator, denominator)


def main() -> None:
    print(f"conventions: {CONVENTIONS}")
    ort_rows = []
    for overlap_vertices in range(2, 6):
        for orientation_tuple in itertools.product("RL", repeat=overlap_vertices - 1):
            orientation = "".join(orientation_tuple)
            for nested_start in range(2, overlap_vertices + 1):
                if orientation[nested_start - 2] != "L":
                    continue
                nested_vertices = overlap_vertices - nested_start + 1
                actual = nested_three_line_profile(orientation, nested_start)
                expected = nested_three_line_target(overlap_vertices, nested_vertices)
                row = {
                    "overlap_vertices": overlap_vertices,
                    "overlap_orientation": orientation,
                    "nested_start": nested_start,
                    "nested_vertices": nested_vertices,
                    "profile": actual,
                    "target": expected,
                    "match": actual == expected,
                }
                ort_rows.append(row)
                print(
                    f"ORT e={overlap_vertices} eta={orientation} p={nested_start} "
                    f"match={row['match']}"
                )

    qpa_rows = []
    for name, source in QPA_CASES.items():
        cfg = {
            key: source[key] for key in ("vertices", "arrows", "mono", "bi")
        }
        profile_q, profile_s, error = profiles(cfg, want_sub=True)
        profile_op, _, opposite_error = profiles(op_cfg(cfg), want_sub=False)
        target = factorial_target(
            source["line_vertices"], source["overlap_vertices"]
        )
        row = {
            "case": name,
            "presentation": cfg,
            "line_vertices": source["line_vertices"],
            "overlap_vertices": source["overlap_vertices"],
            "error": error,
            "opposite_error": opposite_error,
            "profile_Q": profile_q,
            "profile_S": profile_s,
            "profile_Q_op": profile_op,
            "target": target,
            "match": error is None
            and opposite_error is None
            and profile_q == profile_s == profile_op == target,
        }
        qpa_rows.append(row)
        print(f"QPA {name} match={row['match']}")

    payload = {
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M JST"),
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "ort_scope": (
            "all 49 orientation-compatible nested three-line contractions "
            "with 2<=|H1|<=5, one-vertex exterior arms, and every H2 terminal "
            "subpath whose attachment cut points out of H2"
        ),
        "qpa_scope": (
            "three fixed monomial string algebras over GF(2), with 17, 24, "
            "and 27 indecomposables; the last has four maximal lines"
        ),
        "all_ort_checks_pass": all(row["match"] for row in ort_rows),
        "all_qpa_checks_pass": all(row["match"] for row in qpa_rows),
        "ort_rows": ort_rows,
        "qpa_rows": qpa_rows,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    OUT_MD.write_text(
        "\n".join(
            [
                "# Nested terminal-fan certificate",
                "",
                f"Date: {payload['created_at']}",
                "",
                f"Script: `experiments/op-invariance/{Path(__file__).name}`.",
                "",
                f"Command: `{COMMAND}`.",
                "",
                f"Conventions: {CONVENTIONS}.",
                "",
                f"ORT scope: {payload['ort_scope']}.",
                "",
                f"All ORT tensor checks pass: **{payload['all_ort_checks_pass']}**.",
                "",
                f"QPA scope: {payload['qpa_scope']}.",
                "",
                f"All QPA Fac/Sub/Fac(op) checks pass: **{payload['all_qpa_checks_pass']}**.",
                "",
                "The ORT contraction retains the full state on the larger overlap",
                "until the nested leaf is attached; it is not a product of scalar",
                "one-interface fibers.  The QPA controls enumerate actual modules",
                "and use direct-sum-safe Fac and joint-kernel Sub closure.",
                "",
                "| case | indecomposables | closed sets | exact match |",
                "|---|---:|---:|:---:|",
            ]
            + [
                f"| {row['case']} | {len(row['target']) - 1} | "
                f"{sum(row['target'])} | {row['match']} |"
                for row in qpa_rows
            ]
            + [""]
        )
    )


if __name__ == "__main__":
    main()
