#!/usr/bin/env python3
"""Audit the four quadratic-top tests on existing dimension-16 monomial data."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path


TARGET_DIAGONALS = [3, 5]


def repository_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / "pyproject.toml").exists() and (parent / "threads").is_dir():
            return parent
    raise RuntimeError("repository root not found")


ROOT = repository_root()


def is_dimension16_target(cartan: list[list[int]]) -> bool:
    return (
        sorted([cartan[0][0], cartan[1][1]]) == TARGET_DIAGONALS
        and cartan[0][1] == 4
        and cartan[1][0] == 4
    )


def quadratic_top_hits(row: dict, forward: int, backward: int) -> tuple[bool, ...]:
    arrow_index = {
        chr(ord("a") + index): index for index in range(forward + backward)
    }
    forward_arrows = set(range(forward))
    backward_arrows = set(range(forward, forward + backward))
    relations_forward = set()
    relations_backward = set()
    for tip_string in row["minimal_tips"]:
        tip = tuple(arrow_index[name] for name in tip_string.split("*"))
        if len(tip) != 2:
            continue
        left, right = tip
        if left in forward_arrows and right in backward_arrows:
            relations_forward.add((left, right))
        elif left in backward_arrows and right in forward_arrows:
            relations_backward.add((left, right))

    full_backward_left = {
        arrow
        for arrow in backward_arrows
        if all((arrow, other) in relations_backward for other in forward_arrows)
    }
    full_forward_left = {
        arrow
        for arrow in forward_arrows
        if all((arrow, other) in relations_forward for other in backward_arrows)
    }
    full_forward_right = {
        arrow
        for arrow in forward_arrows
        if all((other, arrow) in relations_backward for other in backward_arrows)
    }
    full_backward_right = {
        arrow
        for arrow in backward_arrows
        if all((other, arrow) in relations_forward for other in forward_arrows)
    }

    # First two entries are the two vertices for A; last two are for A^op.
    return (
        any(right in full_backward_left for _, right in relations_forward),
        any(right in full_forward_left for _, right in relations_backward),
        any(left in full_forward_right for left, _ in relations_forward),
        any(left in full_backward_right for left, _ in relations_backward),
    )


def audit_rows(rows: list[dict], forward: int, backward: int) -> dict:
    selected = [row for row in rows if is_dimension16_target(row["cartan_matrix"])]
    patterns = Counter(
        quadratic_top_hits(row, forward, backward) for row in selected
    )
    survivors = sum(count for pattern, count in patterns.items() if not any(pattern))
    return {
        "arrow_pair": [forward, backward],
        "target_orbits": len(selected),
        "orbits_hit_in_A_or_Aop": len(selected) - survivors,
        "orbits_avoiding_all_four_tests": survivors,
        "four_test_pattern_counts": {
            "".join("1" if value else "0" for value in pattern): count
            for pattern, count in sorted(patterns.items())
        },
    }


def main() -> None:
    original = json.loads(
        (ROOT / "data/cartan-determinant-counterexample/"
         "two-point-monomial-seed-frontier-gf2.json").read_text()
    )
    original_22 = [
        row
        for row in original["seed_orbits"]
        if (row["forward_arrow_count"], row["backward_arrow_count"]) == (2, 2)
    ]
    omitted = json.loads(
        (
            ROOT
            / "data/cartan-determinant-counterexample/"
            "omitted-two-point-monomial-gf2.json"
        ).read_text()
    )
    strata = {
        (row["forward_arrow_count"], row["backward_arrow_count"]): row["orbits"]
        for row in omitted["strata"]
    }
    rows_23 = strata[(2, 3)]
    rows_33 = strata[(3, 3)]

    audits = [
        audit_rows(original_22, 2, 2),
        audit_rows(rows_23, 2, 3),
        audit_rows(rows_33, 3, 3),
    ]
    assert [(row["target_orbits"], row["orbits_avoiding_all_four_tests"])
            for row in audits] == [(116, 63), (312, 9), (584, 0)]
    print(json.dumps(audits, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
