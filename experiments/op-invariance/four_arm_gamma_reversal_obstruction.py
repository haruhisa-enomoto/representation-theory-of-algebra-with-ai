"""Exact q=1 obstruction to a six-state reversal transfer.

The four-arm double-fork ORT contraction splits over the six quotient-closed
states of its common A2.  This script computes those six contributions for
all Boolean arm tuples and tests whether total reversal can act on the
contribution vector through a fixed linear, affine, weighted, or grouped
six-state operation.

Run from the repository root:

    bash tools/uv-run python \
      experiments/op-invariance/four_arm_gamma_reversal_obstruction.py

Use ``--write`` to refresh the paired JSON and Markdown artifacts.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from functools import cache
from itertools import product
from pathlib import Path

import sympy as sp

sys.path.insert(0, "lib/python")

from subcat.ort_square import (  # noqa: E402
    _overlap_kernel_at_one,
    four_arm_double_fork_boundaries,
    line_family,
    restrict_state,
)


ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "data/op-invariance/four_arm_gamma_reversal_obstruction.json"
RESULT_PATH = ROOT / "results/op-invariance/four_arm_gamma_reversal_obstruction.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/op-invariance/four_arm_gamma_reversal_obstruction.py"
)
CONVENTIONS = (
    "Finite-dimensional right modules over an algebraically closed field; "
    "quotient closure means Fac(add C), including direct-sum quotients; "
    "q=1 is the total number of ORT quotient-closed systems."
)
LABELS = ("vew", "ve", "vw", "w", "v", "0")


def label(state) -> str:
    names = {tuple(path) for path in state}
    return (
        "".join(
            marker
            for marker, path in (
                ("v", ("v",)),
                ("e", ("v", "w")),
                ("w", ("w",)),
            )
            if path in names
        )
        or "0"
    )


@cache
def contributions(pars: tuple[int, int, int, int]) -> dict[str, int]:
    rows, columns = four_arm_double_fork_boundaries(*pars)
    common = ("v", "w")
    row_groups = []
    column_groups = []
    for vertices, orientation in rows:
        grouped = defaultdict(list)
        for state in line_family(vertices, orientation):
            grouped[restrict_state(state, common)].append(state)
        row_groups.append(grouped)
    for vertices, orientation in columns:
        grouped = defaultdict(list)
        for state in line_family(vertices, orientation):
            grouped[restrict_state(state, common)].append(state)
        column_groups.append(grouped)

    kernels = {}
    for row, (row_vertices, row_word) in enumerate(rows):
        for column, (column_vertices, column_word) in enumerate(columns):
            kernels[row, column] = _overlap_kernel_at_one(
                row_vertices + column_vertices[len(common) :],
                row_word + column_word[len(common) - 1 :],
                row_vertices,
                column_vertices,
            )

    answer = {}
    for gamma in row_groups[0]:
        total = 0
        for column0 in column_groups[0][gamma]:
            for column1 in column_groups[1][gamma]:
                first = sum(
                    kernels[0, 0].get((row, column0), 0)
                    * kernels[0, 1].get((row, column1), 0)
                    for row in row_groups[0][gamma]
                )
                second = sum(
                    kernels[1, 0].get((row, column0), 0)
                    * kernels[1, 1].get((row, column1), 0)
                    for row in row_groups[1][gamma]
                )
                total += first * second
        answer[label(gamma)] = total
    if set(answer) != set(LABELS):
        raise AssertionError("the common A2 did not produce the six expected states")
    return answer


def vector(pars: tuple[int, int, int, int]) -> list[int]:
    values = contributions(pars)
    return [values[key] for key in LABELS]


def build_payload() -> dict:
    cases = list(product(range(2), repeat=4))
    rows = [vector(case) for case in cases]
    reverse_rows = [vector(tuple(reversed(case))) for case in cases]
    x = sp.Matrix(rows)
    y = sp.Matrix(reverse_rows)
    differences = y - x
    ones = sp.ones(len(cases), 1)

    if any(sum(left) != sum(right) for left, right in zip(rows, reverse_rows)):
        raise AssertionError("Boolean reversal totals changed")
    if x.rank() != 6 or x.row_join(y).rank() != 11:
        raise AssertionError("the linear-transfer rank obstruction changed")
    if x.row_join(ones).rank() != 7 or x.row_join(ones).row_join(y).rank() != 12:
        raise AssertionError("the affine-transfer rank obstruction changed")
    if differences.rank() != 5:
        raise AssertionError("the difference space is no longer the sum-zero hyperplane")
    nullspace = differences.nullspace()
    if len(nullspace) != 1 or nullspace[0] != sp.ones(6, 1):
        raise AssertionError("the total is no longer the unique linear gamma invariant")

    relation_cases = ((0, 0, 0, 0), (0, 0, 1, 0), (1, 0, 0, 0))
    relation_coefficients = (-5106, 30, 683)
    relation_indices = [cases.index(case) for case in relation_cases]
    source_relation = (
        sp.Matrix(1, 3, relation_coefficients) * x[relation_indices, :]
    )
    reverse_relation = (
        sp.Matrix(1, 3, relation_coefficients) * y[relation_indices, :]
    )
    expected_residual = [
        2_479_296,
        -579_864,
        -766_128,
        -196_908,
        -743_688,
        -192_708,
    ]
    if any(source_relation) or list(reverse_relation) != expected_residual:
        raise AssertionError("the three-case exact certificate changed")

    adjoint_case = (1, 0, 0, 0)
    adjoint_source = vector(adjoint_case)
    adjoint_reverse = vector(tuple(reversed(adjoint_case)))
    if set(adjoint_source) & set(adjoint_reverse):
        raise AssertionError("the diagonal weighted-adjoint obstruction disappeared")

    return {
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "q_specialization": 1,
        "labels": list(LABELS),
        "boolean_cases": {
            ",".join(map(str, case)): {
                "contributions": row,
                "reversed_contributions": reverse,
                "total": sum(row),
            }
            for case, row, reverse in zip(cases, rows, reverse_rows)
        },
        "ranks": {
            "X": x.rank(),
            "X_join_Y": x.row_join(y).rank(),
            "X_join_ones": x.row_join(ones).rank(),
            "X_join_ones_join_Y": x.row_join(ones).row_join(y).rank(),
            "reversal_difference": differences.rank(),
        },
        "unique_linear_gamma_invariant": [int(value) for value in nullspace[0]],
        "three_case_certificate": {
            "cases": [list(case) for case in relation_cases],
            "coefficients": list(relation_coefficients),
            "source_combination": [int(value) for value in source_relation],
            "reversed_combination": [int(value) for value in reverse_relation],
        },
        "weighted_adjoint_certificate": {
            "case": list(adjoint_case),
            "source_diagonal": adjoint_source,
            "reversed_diagonal": adjoint_reverse,
            "common_eigenvalues": [],
        },
    }


def markdown(payload: dict) -> str:
    ranks = payload["ranks"]
    certificate = payload["three_case_certificate"]
    adjoint = payload["weighted_adjoint_certificate"]
    return f"""# Four-arm six-state reversal obstruction

- Command: `{payload['command']}`
- Conventions: {payload['conventions']}
- Scope: exact `q=1` ORT contractions for all `16` arm tuples in `{{0,1}}^4`.
- Common-state order: `{', '.join(payload['labels'])}`.

## Result

Let `X` have rows `c(a,b,c,d)` and let `Y` have rows
`c(d,c,b,a)`.  Exact ranks are

```text
rank X                 = {ranks['X']}
rank [X|Y]             = {ranks['X_join_Y']}
rank [X|1]             = {ranks['X_join_ones']}
rank [X|1|Y]           = {ranks['X_join_ones_join_Y']}
rank (Y-X)             = {ranks['reversal_difference']}.
```

Thus no arm-independent linear or affine map sends every six-state
contribution vector to its reversed vector.  The right kernel of `Y-X` is
exactly `span((1,1,1,1,1,1))`; total summation is the only fixed linear
gamma weighting, so no proper state grouping is reversal invariant on this
scope.

The small exact inconsistency certificate is

```text
cases        = {certificate['cases']}
coefficients = {certificate['coefficients']}
source sum   = {certificate['source_combination']}
reverse sum  = {certificate['reversed_combination']}.
```

For the single case `{adjoint['case']}`, the source and reversed diagonal
sector operators have disjoint spectra:

```text
source   = {adjoint['source_diagonal']}
reversed = {adjoint['reversed_diagonal']}.
```

Therefore `diag(c)^T B = B diag(c_rev)` forces `B=0`; even a degenerate
fixed sectorwise weighted-adjoint pairing is impossible for that case.
These statements obstruct a six-common-state mechanism only.  They do not
contradict aggregate reversal equality or a transform on a larger/growing
channel space.
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    payload = build_payload()
    if args.write:
        DATA_PATH.write_text(json.dumps(payload, indent=2) + "\n")
        RESULT_PATH.write_text(markdown(payload))
    print(markdown(payload))


if __name__ == "__main__":
    main()
