#!/usr/bin/env python3
"""Exact rank-four orientation/Fourier census through A_7.

For every orientation of A_4,...,A_7, count non-image-closed four-element
sets of interval modules using Claim 49's source/sink-cover criterion, then
compute the exact Walsh--Fourier expansion in the arrow signs.  This is the
finite certificate for the first sextic orientation interaction at A_7.

Run from the repository root:

    bash tools/uv-run python \
      experiments/type-a-pretorsion-combinatorics/rank_four_orientation_fourier.py
"""

from __future__ import annotations

import json
import platform
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path

from subcat.type_a_image_closure import (
    interval_modules,
    requirement_support,
    root_requirements,
)


REPO = Path(__file__).resolve().parents[2]
DATA = REPO / "data/type-a-pretorsion-combinatorics/rank_four_orientation_fourier_v1.json"
RESULTS = REPO / "results/type-a-pretorsion-combinatorics/rank_four_orientation_fourier_v1.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/type-a-pretorsion-combinatorics/"
    "rank_four_orientation_fourier.py"
)


def rank_four_defect(word: str) -> int:
    """Count four-sets failing image closure for the given orientation."""
    modules = interval_modules(len(word) + 1)
    requirements: list[int] = []
    supports: list[list[int]] = []
    for root in modules:
        universe = root_requirements(root, word)
        bit = {item: 1 << index for index, item in enumerate(sorted(universe))}
        requirements.append((1 << len(universe)) - 1)
        supports.append(
            [
                sum(bit[item] for item in requirement_support(module, root, word))
                for module in modules
            ]
        )

    defect = 0
    for chosen in combinations(range(len(modules)), 4):
        chosen_set = set(chosen)
        for root in range(len(modules)):
            if root in chosen_set:
                continue
            covered = 0
            for premise in chosen:
                covered |= supports[root][premise]
            if covered == requirements[root]:
                defect += 1
                break
    return defect


def fraction_payload(value: Fraction) -> dict[str, int]:
    return {"numerator": value.numerator, "denominator": value.denominator}


def orientation_record(n: int) -> dict:
    ell = n - 1
    words = [
        "".join("R" if mask >> index & 1 else "L" for index in range(ell))
        for mask in range(1 << ell)
    ]
    values = [rank_four_defect(word) for word in words]
    by_word = dict(zip(words, values, strict=True))
    total = comb(n * (n + 1) // 2, 4)

    # Global arrow reversal is exact duality and must preserve the defect.
    opposite = str.maketrans("LR", "RL")
    assert all(by_word[word] == by_word[word.translate(opposite)] for word in words)

    coefficients = []
    degree_counts: dict[int, int] = {}
    for subset_mask in range(1 << ell):
        numerator = 0
        for word_mask, value in enumerate(values):
            sign = -1 if (word_mask & subset_mask).bit_count() % 2 else 1
            numerator += sign * value
        coefficient = Fraction(numerator, 1 << ell)
        if not coefficient:
            continue
        support = [index + 1 for index in range(ell) if subset_mask >> index & 1]
        degree = len(support)
        degree_counts[degree] = degree_counts.get(degree, 0) + 1
        coefficients.append(
            {"support": support, "coefficient": fraction_payload(coefficient)}
        )

    assert all(degree % 2 == 0 for degree in degree_counts)
    alternating = ("LR" * n)[:ell]
    reversed_alternating = alternating.translate(opposite)
    minimum = min(values)
    minimizers = sorted(word for word in words if by_word[word] == minimum)
    assert minimizers == sorted([alternating, reversed_alternating])

    return {
        "n": n,
        "four_sets": total,
        "defect_by_orientation": by_word,
        "minimum_defect": minimum,
        "maximum_defect": max(values),
        "minimizers": minimizers,
        "nonzero_fourier_coefficients_by_degree": degree_counts,
        "fourier_coefficients": coefficients,
    }


def main() -> None:
    records = [orientation_record(n) for n in range(4, 8)]
    expected_alternating = {4: 21, 5: 248, 6: 1488, 7: 6120}
    expected_linear = {4: 78, 5: 648, 6: 3255, 7: 12145}
    for record in records:
        n = record["n"]
        assert record["minimum_defect"] == expected_alternating[n]
        assert record["defect_by_orientation"]["L" * (n - 1)] == expected_linear[n]

    a7 = records[-1]
    top = next(
        item
        for item in a7["fourier_coefficients"]
        if item["support"] == [1, 2, 3, 4, 5, 6]
    )
    assert top["coefficient"] == {"numerator": 3, "denominator": 32}

    payload = {
        "name": "rank_four_orientation_fourier_v1",
        "date": "2026-08-12",
        "command": COMMAND,
        "python": platform.python_version(),
        "scope": "every orientation of A_4 through A_7",
        "method": "Claim 49 exact source/sink-cover criterion on all four-sets",
        "sign_convention": "x_i=+1 for L and -1 for R",
        "records": records,
    }
    DATA.parent.mkdir(parents=True, exist_ok=True)
    RESULTS.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps(payload, indent=1) + "\n")

    lines = [
        "# Exact rank-four orientation Fourier census",
        "",
        f"- Command: `{COMMAND}`",
        f"- Python: `{payload['python']}`",
        f"- Scope: {payload['scope']}.",
        f"- Method: {payload['method']}.",
        "- Sign convention: `x_i=+1` for `L`, `x_i=-1` for `R`.",
        "- Global arrow reversal and the endpoint calibration values passed.",
        "",
        "| n | minimum defect | maximum defect | minimizers | Fourier degrees (nonzero counts) |",
        "|---:|---:|---:|:---|:---|",
    ]
    for record in records:
        degrees = ", ".join(
            f"{degree}:{count}"
            for degree, count in sorted(
                (int(key), value)
                for key, value in record["nonzero_fourier_coefficients_by_degree"].items()
            )
        )
        lines.append(
            f"| {record['n']} | {record['minimum_defect']} | "
            f"{record['maximum_defect']} | {', '.join(record['minimizers'])} | "
            f"{degrees} |"
        )
    lines.extend(
        [
            "",
            "For `A_7`, the coefficient on the full sextic support",
            "`x_1x_2x_3x_4x_5x_6` is exactly `3/32` (Walsh numerator `6`).",
            "Thus the rank-four defect is not a quartic function of the arrows.",
        ]
    )
    RESULTS.write_text("\n".join(lines) + "\n")
    print(f"wrote {DATA.relative_to(REPO)}")
    print(f"wrote {RESULTS.relative_to(REPO)}")


if __name__ == "__main__":
    main()
