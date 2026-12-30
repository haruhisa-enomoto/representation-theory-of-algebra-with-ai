#!/usr/bin/env python3
"""Exact total subsequence kernels in ranks two through four.

For Claim 65's universal kernel K_(r,m), compute

    S_(r,m) = sum_(u in {L,R}^m) K_(r,m)(u)

in every closed stratum m<=2r for r=2,3,4.  Each K-value is evaluated by
Claim 49's exact source/sink-cover criterion.

Run from the repository root:

    bash tools/uv-run python \
      experiments/type-a-pretorsion-combinatorics/fixed_rank_orientation_kernel_sums.py
"""

from __future__ import annotations

import json
import platform
from functools import reduce
from itertools import combinations
from operator import or_
from pathlib import Path

from subcat.type_a_image_closure import (
    interval_modules,
    requirement_support,
    root_requirements,
)


REPO = Path(__file__).resolve().parents[2]
DATA = REPO / "data/type-a-pretorsion-combinatorics/fixed_rank_orientation_kernel_sums_v1.json"
RESULTS = REPO / "results/type-a-pretorsion-combinatorics/fixed_rank_orientation_kernel_sums_v1.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/type-a-pretorsion-combinatorics/"
    "fixed_rank_orientation_kernel_sums.py"
)


def boundary_set(module: tuple[int, int], n: int) -> frozenset[int]:
    a, b = module
    return frozenset(
        ([a - 1] if a > 1 else []) + ([b] if b < n else [])
    )


def cover_masks(
    word: str, modules: tuple[tuple[int, int], ...]
) -> tuple[list[int], list[list[int]]]:
    requirements: list[int] = []
    supports: list[list[int]] = []
    for root in modules:
        universe = root_requirements(root, word)
        bits = {item: 1 << index for index, item in enumerate(sorted(universe))}
        requirements.append((1 << len(universe)) - 1)
        supports.append(
            [
                sum(bits[item] for item in requirement_support(module, root, word))
                for module in modules
            ]
        )
    return requirements, supports


def is_nonclosed(
    chosen: tuple[int, ...], requirements: list[int], supports: list[list[int]]
) -> bool:
    chosen_set = set(chosen)
    for root, universe in enumerate(requirements):
        if root in chosen_set:
            continue
        covered = reduce(or_, (supports[root][item] for item in chosen), 0)
        if covered == universe:
            return True
    return False


def kernel_sum(rank: int, boundary_size: int) -> tuple[int, int]:
    n = boundary_size + 1
    modules = interval_modules(n)
    boundaries = [boundary_set(module, n) for module in modules]
    full_boundary = frozenset(range(1, boundary_size + 1))
    candidates = [
        chosen
        for chosen in combinations(range(len(modules)), rank)
        if frozenset().union(*(boundaries[item] for item in chosen))
        == full_boundary
    ]
    total = 0
    for mask in range(1 << boundary_size):
        word = "".join(
            "R" if mask >> index & 1 else "L"
            for index in range(boundary_size)
        )
        requirements, supports = cover_masks(word, modules)
        total += sum(
            is_nonclosed(chosen, requirements, supports) for chosen in candidates
        )
    return len(candidates), total


def valuation_two(value: int) -> int:
    if value <= 0:
        raise ValueError("valuation is defined here only for positive integers")
    return (value & -value).bit_length() - 1


def main() -> None:
    expected = {
        2: [0, 0, 2, 8, 8],
        3: [0, 0, 6, 94, 404, 680, 400],
        4: [0, 0, 6, 326, 3636, 16598, 37086, 40592, 17496],
    }
    records = []
    for rank in (2, 3, 4):
        strata = []
        for boundary_size in range(2 * rank + 1):
            candidate_count, total_kernel = kernel_sum(rank, boundary_size)
            strata.append(
                {
                    "boundary_size": boundary_size,
                    "boundary_full_rank_sets": candidate_count,
                    "kernel_sum": total_kernel,
                }
            )
        values = [item["kernel_sum"] for item in strata]
        assert values == expected[rank]
        valuation_shift = min(
            2 * rank - boundary_size + valuation_two(value)
            for boundary_size, value in enumerate(values)
            if value
        )
        records.append(
            {
                "rank": rank,
                "strata": strata,
                "valuation_shift": valuation_shift,
                "stable_orientation_sum_power": f"2^(n-1-{2 * rank}+{valuation_shift})",
            }
        )

    payload = {
        "name": "fixed_rank_orientation_kernel_sums_v1",
        "date": "2026-08-12",
        "command": COMMAND,
        "python": platform.python_version(),
        "scope": "all boundary-full kernel strata m<=2r for r=2,3,4",
        "method": "Claim 49 exact source/sink-cover criterion for every kernel word",
        "records": records,
    }
    DATA.parent.mkdir(parents=True, exist_ok=True)
    RESULTS.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps(payload, indent=1) + "\n")

    lines = [
        "# Fixed-rank orientation-kernel sums",
        "",
        f"- Command: `{COMMAND}`",
        f"- Python: `{payload['python']}`",
        f"- Scope: {payload['scope']}.",
        f"- Method: {payload['method']}.",
        "",
        "| rank r | S_(r,0),...,S_(r,2r) | valuation shift nu_r | stable divisibility |",
        "|---:|:---|---:|:---|",
    ]
    for record in records:
        values = [item["kernel_sum"] for item in record["strata"]]
        exponent = {
            2: "2^(n-2)",
            3: "2^(n-3)",
            4: "2^(n-6)",
        }[record["rank"]]
        lines.append(
            f"| {record['rank']} | {values} | {record['valuation_shift']} | "
            f"{exponent} |"
        )
    RESULTS.write_text("\n".join(lines) + "\n")
    print(f"wrote {DATA.relative_to(REPO)}")
    print(f"wrote {RESULTS.relative_to(REPO)}")


if __name__ == "__main__":
    main()
