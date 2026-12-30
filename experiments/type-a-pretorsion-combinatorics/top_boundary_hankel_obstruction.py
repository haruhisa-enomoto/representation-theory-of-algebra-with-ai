#!/usr/bin/env python3
"""Exact Hankel obstruction for the bipartite top-matching sequence.

The rank-fourteen decorated-transfer certificate supplies moments A_0,...,A_14
with A_0=1.  This script computes the leading Hankel determinants by the
fraction-free Bareiss algorithm and certifies the first negative determinant.

Run from the repository root:

    bash tools/uv-run python \
      experiments/type-a-pretorsion-combinatorics/top_boundary_hankel_obstruction.py
"""

from __future__ import annotations

import json
import platform
from pathlib import Path


REPO = Path(__file__).resolve().parents[2]
SOURCE = REPO / "data/type-a-pretorsion-combinatorics/top_boundary_decorated_transfer_v1.json"
DATA = REPO / "data/type-a-pretorsion-combinatorics/top_boundary_hankel_obstruction_v1.json"
RESULTS = REPO / "results/type-a-pretorsion-combinatorics/top_boundary_hankel_obstruction_v1.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/type-a-pretorsion-combinatorics/"
    "top_boundary_hankel_obstruction.py"
)


def bareiss_determinant(matrix: list[list[int]]) -> int:
    """Return the exact determinant of an integral square matrix."""
    size = len(matrix)
    if not size:
        return 1
    work = [row[:] for row in matrix]
    sign = 1
    previous_pivot = 1
    for column in range(size - 1):
        if work[column][column] == 0:
            pivot_row = next(
                (
                    row
                    for row in range(column + 1, size)
                    if work[row][column]
                ),
                None,
            )
            if pivot_row is None:
                return 0
            work[column], work[pivot_row] = work[pivot_row], work[column]
            sign *= -1
        pivot = work[column][column]
        for row in range(column + 1, size):
            for inner_column in range(column + 1, size):
                numerator = (
                    work[row][inner_column] * pivot
                    - work[row][column] * work[column][inner_column]
                )
                assert numerator % previous_pivot == 0
                work[row][inner_column] = numerator // previous_pivot
        previous_pivot = pivot
    return sign * work[-1][-1]


def render(determinants: list[int]) -> str:
    lines = [
        "# Hankel obstruction for bipartite top-boundary matchings",
        "",
        "Let `A_0=1` and let `A_r` be the Claim 70 bipartite matching count.",
        "The table gives `Delta_m=det(A_(i+j))_(0<=i,j<m)`.",
        "",
        "| m | Delta_m | sign |",
        "|---:|---:|:---:|",
    ]
    for size, determinant in enumerate(determinants, start=1):
        sign = "+" if determinant > 0 else "0" if determinant == 0 else "-"
        lines.append(f"| {size} | {determinant} | {sign} |")
    lines.extend(
        [
            "",
            "`Delta_8<0`, so the sequence is not a Hamburger moment sequence",
            "of a positive measure and admits no positive Jacobi continued",
            "fraction/height-local positive Motzkin moment model.",
            "",
            "Command:",
            "",
            f"`{COMMAND}`",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    counts = [
        record["image_closed_matchings"] for record in source["records"]
    ]
    moments = [1] + counts
    assert len(moments) >= 15
    determinants = [
        bareiss_determinant(
            [
                [moments[row + column] for column in range(size)]
                for row in range(size)
            ]
        )
        for size in range(1, 9)
    ]
    assert determinants == [
        1,
        2,
        13,
        294,
        21413,
        2724441,
        312858666,
        -267748774128999,
    ]

    payload = {
        "name": "top_boundary_hankel_obstruction_v1",
        "date": "2026-08-12",
        "command": COMMAND,
        "python": platform.python_version(),
        "source": str(SOURCE.relative_to(REPO)),
        "scope": "leading Hankel determinants Delta_m for 1<=m<=8",
        "method": "exact integral Bareiss determinant",
        "moments": moments,
        "leading_hankel_determinants": determinants,
        "first_negative_size": 8,
    }
    DATA.parent.mkdir(parents=True, exist_ok=True)
    RESULTS.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    RESULTS.write_text(render(determinants), encoding="utf-8")
    print(f"wrote {DATA}")
    print(f"wrote {RESULTS}")


if __name__ == "__main__":
    main()

