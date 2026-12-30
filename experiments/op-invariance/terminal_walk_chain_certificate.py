"""Exact hostile control for the terminal walk-chain peeling theorem.

The algebra has three hereditary maximal walk-lines with two disjoint
two-vertex terminal overlaps.  It has both an indegree-two vertex and an
outdegree-two vertex, so neither it nor its opposite has indegree at most
one.  We compute Q, direct S, and opposite-Q profiles through the QPA/GF(2)
Horn pipeline and compare all three with the factorial-quotient prediction.

Run from the repository root:

    bash tools/uv-run python \
      experiments/op-invariance/terminal_walk_chain_certificate.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, "lib/python")

from subcat.nonsb_op_test import op_cfg, profiles


ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "data/op-invariance/terminal_walk_chain_certificate.json"
RESULT_PATH = ROOT / "results/op-invariance/terminal_walk_chain_certificate.md"

CONVENTIONS = (
    "Finite-dimensional right modules, computed over GF(2) by QPA; kept-set "
    "grading q^{|C|}; quotient closure uses arbitrary-direct-sum trace Horn "
    "rules, and submodule closure uses arbitrary-direct-sum joint-kernel Horn "
    "rules. The displayed theorem is over an algebraically closed field; this "
    "finite-field run is an independent exact control, not proof input."
)


def qfactorial(n: int) -> list[int]:
    polynomial = [1]
    for width in range(1, n + 1):
        updated = [0] * (len(polynomial) + width - 1)
        for degree, coefficient in enumerate(polynomial):
            for shift in range(width):
                updated[degree + shift] += coefficient
        polynomial = updated
    return polynomial


def multiply(left: list[int], right: list[int]) -> list[int]:
    product = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            product[i + j] += x * y
    return product


def exact_divide(numerator: list[int], denominator: list[int]) -> list[int]:
    work = numerator[:]
    quotient = [0] * (len(numerator) - len(denominator) + 1)
    for degree in range(len(quotient) - 1, -1, -1):
        coefficient = work[degree + len(denominator) - 1]
        quotient[degree] = coefficient
        for shift, value in enumerate(denominator):
            work[degree + shift] -= coefficient * value
    if any(work):
        raise AssertionError(f"non-exact polynomial division: {work}")
    return quotient


def main() -> None:
    # W1=y-a-b, W2=b-a-c-d-e, W3=e-d-x.
    # H1=a-b and H2=d-e are terminal and vertex-disjoint.
    config = {
        "vertices": ["y", "a", "b", "c", "d", "e", "x"],
        "arrows": [
            ("ya", "y", "a"),
            ("ab", "a", "b"),
            ("ac", "a", "c"),
            ("cd", "c", "d"),
            ("ed", "e", "d"),
            ("dx", "d", "x"),
        ],
        "mono": [["ya", "ac"], ["cd", "dx"]],
        "bi": [],
    }

    quotient, submodule, error = profiles(config)
    if error:
        raise RuntimeError(error)
    opposite_quotient, _, opposite_error = profiles(
        op_cfg(config), want_sub=False
    )
    if opposite_error:
        raise RuntimeError(opposite_error)

    prediction = exact_divide(
        multiply(multiply(qfactorial(4), qfactorial(6)), qfactorial(4)),
        multiply(qfactorial(3), qfactorial(3)),
    )
    checks = {
        "quotient_equals_prediction": quotient == prediction,
        "submodule_equals_prediction": submodule == prediction,
        "opposite_quotient_equals_prediction": opposite_quotient == prediction,
        "triple_profile_equal": quotient == submodule == opposite_quotient,
    }
    if not all(checks.values()):
        raise AssertionError(checks)

    payload = {
        "date": "2026-07-13",
        "conventions": CONVENTIONS,
        "scope": (
            "One seven-vertex terminal chain with maximal-line vertex lengths "
            "(3,5,3), overlap lengths (2,2), two monomial dead turns, 21 "
            "indecomposables, and exact Q/S/Q(A^op) Horn profiles."
        ),
        "command": (
            "bash tools/uv-run python "
            "experiments/op-invariance/terminal_walk_chain_certificate.py"
        ),
        "presentation": config,
        "maximal_line_vertex_lengths": [3, 5, 3],
        "overlap_vertex_lengths": [2, 2],
        "indecomposable_count": len(quotient) - 1,
        "closed_subcategory_count": sum(quotient),
        "prediction": "[4]!_q [6]!_q [4]!_q / ([3]!_q)^2",
        "profile": quotient,
        "checks": checks,
    }
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    RESULT_PATH.parent.mkdir(parents=True, exist_ok=True)
    DATA_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    result = f"""# Terminal walk-chain certificate

Date: 2026-07-13

## Conventions

{CONVENTIONS}

## Scope and command

{payload['scope']}

```bash
{payload['command']}
```

## Result

- Indecomposables: `{payload['indecomposable_count']}`
- Quotient-closed subcategories: `{payload['closed_subcategory_count']}`
- Prediction: `{payload['prediction']}`
- Exact checks: `{json.dumps(checks, sort_keys=True)}`
- Profile: `{quotient}`

All four checks pass.  This is a hostile finite control for the unbounded
proof in `2026-07-13-1340-codex-terminal-walk-chain-peeling-theorem.md`.
"""
    RESULT_PATH.write_text(result, encoding="utf-8")

    print(f"conventions: {CONVENTIONS}")
    print(f"scope: {payload['scope']}")
    print(f"indecomposables={payload['indecomposable_count']}")
    print(f"closed={payload['closed_subcategory_count']}")
    print(f"checks={checks}")
    print(f"profile={quotient}")
    print(f"wrote {DATA_PATH}")
    print(f"wrote {RESULT_PATH}")


if __name__ == "__main__":
    main()
