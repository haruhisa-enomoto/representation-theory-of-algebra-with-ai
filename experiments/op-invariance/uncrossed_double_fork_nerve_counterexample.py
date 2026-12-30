"""Exact certificate for the locally-uncrossed double-fork nerve counterexample.

The six-vertex gentle tree has two trivalent dead turns joined by one arrow.
Its four maximal strings form a K2,2 rectangle.  We compute its quotient
profile in two independent ways:

1. an exact inverse-limit contraction of the four type-A ORT line systems;
2. the QPA/GF(2) trace-Horn and joint-kernel pipeline.

Run from the repository root:

    bash tools/uv-run python \
      experiments/op-invariance/uncrossed_double_fork_nerve_counterexample.py
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from itertools import permutations
from pathlib import Path

sys.path.insert(0, "lib/python")

from subcat.nonsb_op_test import op_cfg, profiles
from subcat.ort_linear_a import ort_slots, sink_first_order, sorting_positions


ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "data/op-invariance/uncrossed_double_fork_nerve_counterexample.json"
RESULT_PATH = ROOT / "results/op-invariance/uncrossed_double_fork_nerve_counterexample.md"

CONVENTIONS = (
    "Finite-dimensional right modules; kept-set grading q^{|C|}. The ORT "
    "calculation uses the four maximal hereditary type-A lines over an "
    "algebraically closed field and the direct-sum-safe clean-tree inverse "
    "limit. The independent QPA control is over GF(2), with quotient closure "
    "from arbitrary-direct-sum trace Horn rules and submodule closure from "
    "arbitrary-direct-sum joint-kernel Horn rules."
)

CONFIG = {
    "vertices": ["2", "v", "3", "w", "4", "5"],
    "arrows": [
        ("b", "2", "v"),
        ("c", "v", "3"),
        ("e", "v", "w"),
        ("f", "4", "w"),
        ("g", "w", "5"),
    ],
    "mono": [["b", "c"], ["f", "g"]],
    "bi": [],
}

LINES = {
    "W00": (("2", "v", "w", "5"), "RRR"),
    "W01": (("2", "v", "w", "4"), "RRL"),
    "W10": (("3", "v", "w", "5"), "LRR"),
    "W11": (("3", "v", "w", "4"), "LRL"),
}


def canon_path(vertices: tuple[str, ...] | list[str]) -> tuple[str, ...]:
    path = tuple(vertices)
    reverse = tuple(reversed(path))
    return min(path, reverse)


def interval_keys(vertices: tuple[str, ...]) -> frozenset[tuple[str, ...]]:
    return frozenset(
        canon_path(vertices[left:right])
        for left in range(len(vertices))
        for right in range(left + 1, len(vertices) + 1)
    )


def restrict_state(
    state: frozenset[tuple[str, ...]], vertices: tuple[str, ...]
) -> frozenset[tuple[str, ...]]:
    return state & interval_keys(vertices)


def line_family(
    vertices: tuple[str, ...], orientation: str
) -> tuple[frozenset[tuple[str, ...]], ...]:
    size = len(vertices)
    c_order = sink_first_order(size, orientation)
    slots = ort_slots(size, c_order)
    answer = []
    for permutation in permutations(range(1, size + 2)):
        fired = sorting_positions(permutation, c_order)
        code = (root for position, root in slots.items() if position not in fired)
        answer.append(
            frozenset(
                canon_path(vertices[left - 1 : right]) for left, right in code
            )
        )
    if len(answer) != 120 or len(set(answer)) != 120:
        raise AssertionError("an A4 ORT line did not produce 120 distinct states")
    return tuple(answer)


def complement(word: str) -> str:
    return "".join("L" if letter == "R" else "R" for letter in word)


def inverse_limit_profile(opposite: bool = False) -> tuple[list[int], int]:
    families = {
        name: line_family(vertices, complement(word) if opposite else word)
        for name, (vertices, word) in LINES.items()
    }

    left_0 = ("2", "v", "w")
    left_1 = ("3", "v", "w")
    right_0 = ("v", "w", "5")
    right_1 = ("v", "w", "4")

    by_left_0: defaultdict[frozenset[tuple[str, ...]], list] = defaultdict(list)
    by_right_0: defaultdict[frozenset[tuple[str, ...]], list] = defaultdict(list)
    by_left_1_right_1: defaultdict[tuple[frozenset, frozenset], list] = (
        defaultdict(list)
    )
    for state in families["W01"]:
        by_left_0[restrict_state(state, left_0)].append(state)
    for state in families["W10"]:
        by_right_0[restrict_state(state, right_0)].append(state)
    for state in families["W11"]:
        key = (
            restrict_state(state, left_1),
            restrict_state(state, right_1),
        )
        by_left_1_right_1[key].append(state)

    unions: set[frozenset[tuple[str, ...]]] = set()
    profile = [0] * 20
    compatible_tuples = 0
    for state_00 in families["W00"]:
        for state_01 in by_left_0[restrict_state(state_00, left_0)]:
            for state_10 in by_right_0[restrict_state(state_00, right_0)]:
                key = (
                    restrict_state(state_10, left_1),
                    restrict_state(state_01, right_1),
                )
                for state_11 in by_left_1_right_1[key]:
                    chosen = state_00 | state_01 | state_10 | state_11
                    profile[len(chosen)] += 1
                    unions.add(chosen)
                    compatible_tuples += 1

    if compatible_tuples != len(unions):
        raise AssertionError("two compatible line-state tuples gave one union")
    if profile[-1] != 1:
        raise AssertionError("the union has the wrong indecomposable count")
    return profile, compatible_tuples


def poly_mul(left: list[int], right: list[int]) -> list[int]:
    answer = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            answer[i + j] += x * y
    return answer


def poly_pow(poly: list[int], exponent: int) -> list[int]:
    answer = [1]
    for _ in range(exponent):
        answer = poly_mul(answer, poly)
    return answer


def q_integer(n: int) -> list[int]:
    return [1] * n


def q_factorial(n: int) -> list[int]:
    answer = [1]
    for width in range(1, n + 1):
        answer = poly_mul(answer, q_integer(width))
    return answer


def poly_sub(left: list[int], right: list[int]) -> list[int]:
    size = max(len(left), len(right))
    return [
        (left[i] if i < len(left) else 0)
        - (right[i] if i < len(right) else 0)
        for i in range(size)
    ]


def main() -> None:
    ort_profile, ort_tuples = inverse_limit_profile()
    ort_op_profile, ort_op_tuples = inverse_limit_profile(opposite=True)

    q_profile, s_profile, error = profiles(CONFIG)
    if error:
        raise RuntimeError(error)
    q_op_profile, _, op_error = profiles(op_cfg(CONFIG), want_sub=False)
    if op_error:
        raise RuntimeError(op_error)

    # Four A4 lines, four A3 row/column overlaps, common A2 core:
    # [5]!^4 [3]!/[4]!^4 = [3]![5]^4.
    nerve_profile = poly_mul(q_factorial(3), poly_pow(q_integer(5), 4))
    defect = poly_sub(q_profile, nerve_profile)
    expected_defect = [0] * 8 + [
        -coefficient
        for coefficient in poly_mul(
            poly_mul(q_integer(2), q_integer(3)), q_integer(5)
        )
    ]
    expected_defect += [0] * (len(defect) - len(expected_defect))

    checks = {
        "ort_equals_qpa_quotient": ort_profile == q_profile,
        "ort_opposite_equals_qpa_opposite": ort_op_profile == q_op_profile,
        "q_s_qop_equal": q_profile == s_profile == q_op_profile,
        "self_opposite_profile_control": ort_profile == ort_op_profile,
        "nerve_formula_fails": q_profile != nerve_profile,
        "exact_defect": defect == expected_defect,
        "nonpalindromic": q_profile != list(reversed(q_profile)),
    }
    if not all(checks.values()):
        raise AssertionError(checks)

    payload = {
        "date": "2026-07-13",
        "command": (
            "bash tools/uv-run python experiments/op-invariance/"
            "uncrossed_double_fork_nerve_counterexample.py"
        ),
        "conventions": CONVENTIONS,
        "scope": (
            "The minimal unit-arm K2,2 double fork: six vertices, five arrows, "
            "relations bc=fg=0, four maximal A4 strings, and all compatible "
            "four-line ORT states; independently, exact Q/S/Q(A^op) QPA Horn "
            "profiles over GF(2)."
        ),
        "presentation": CONFIG,
        "maximal_lines": {
            name: {"vertices": list(vertices), "orientation": word}
            for name, (vertices, word) in LINES.items()
        },
        "local_uncrossed": True,
        "indecomposable_count": len(q_profile) - 1,
        "ort_compatible_tuple_count": ort_tuples,
        "ort_opposite_compatible_tuple_count": ort_op_tuples,
        "closed_subcategory_count": sum(q_profile),
        "nerve_closed_subcategory_prediction": sum(nerve_profile),
        "profile": q_profile,
        "opposite_profile": q_op_profile,
        "submodule_profile": s_profile,
        "nerve_prediction": nerve_profile,
        "nerve_expression": "[5]!_q^4 [3]!_q / [4]!_q^4 = [3]!_q [5]_q^4",
        "defect_expression": "R_Q - R_nerve = -q^8 [2]_q [3]_q [5]_q",
        "defect": defect,
        "palindromy_witness": {"q^4": q_profile[4], "q^15": q_profile[15]},
        "checks": checks,
    }

    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    RESULT_PATH.parent.mkdir(parents=True, exist_ok=True)
    DATA_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    result = f"""# Locally uncrossed double-fork nerve counterexample

Date: 2026-07-13

## Conventions and scope

{CONVENTIONS}

{payload['scope']}

```bash
{payload['command']}
```

## Exact result

- Indecomposables: `{payload['indecomposable_count']}`
- Quotient-closed subcategories: `{payload['closed_subcategory_count']}`
- Nerve prediction at `q=1`: `{payload['nerve_closed_subcategory_prediction']}`
- Nerve expression: `{payload['nerve_expression']}`
- Exact defect: `{payload['defect_expression']}`
- OP control: `R_Q=R_S=R_Q(A^op)` is `{checks['q_s_qop_equal']}`
- Nonpalindromic witness: `[q^4]={q_profile[4]}` and `[q^15]={q_profile[15]}`
- All checks: `{json.dumps(checks, sort_keys=True)}`

Actual profile:

`{q_profile}`

The ORT inverse-limit contraction and the independent QPA Horn calculation
agree exactly.  This is a counterexample to the locally defined uncrossed
nerve formula, not to OP.
"""
    RESULT_PATH.write_text(result, encoding="utf-8")

    print(f"conventions: {CONVENTIONS}")
    print(f"scope: {payload['scope']}")
    print(f"indecomposables={payload['indecomposable_count']}")
    print(f"closed={payload['closed_subcategory_count']}")
    print(f"nerve_closed={payload['nerve_closed_subcategory_prediction']}")
    print(f"checks={checks}")
    print(f"profile={q_profile}")
    print(f"defect={defect}")
    print(f"wrote {DATA_PATH}")
    print(f"wrote {RESULT_PATH}")


if __name__ == "__main__":
    main()
