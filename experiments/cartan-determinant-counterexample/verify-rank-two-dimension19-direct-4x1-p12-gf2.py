#!/usr/bin/env python3
"""Verify the compact P12 GF(2) cross-check summary."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SUMMARY = (
    ROOT
    / "data"
    / "cartan-determinant-counterexample"
    / "rank-two-dimension19-direct-4x1-p12-gf2-summary.json"
)


def require(condition: bool, message: str) -> None:
    """Raise a focused verification error when an invariant fails."""

    if not condition:
        raise ValueError(message)


def integer_mapping(value: Any, name: str) -> dict[int, int]:
    """Validate and normalize a JSON integer-to-integer mapping."""

    require(isinstance(value, dict), f"{name} must be an object")
    answer = {}
    for key, count in value.items():
        require(
            isinstance(key, str) and key.isdigit(),
            f"{name} keys must be nonnegative integer strings",
        )
        require(
            isinstance(count, int) and not isinstance(count, bool) and count >= 0,
            f"{name} values must be nonnegative integers",
        )
        answer[int(key)] = count
    return answer


def category_total(value: Any, name: str) -> int:
    """Validate and total a category-count object."""

    require(isinstance(value, dict) and value, f"{name} must be a nonempty object")
    require(
        all(
            isinstance(count, int)
            and not isinstance(count, bool)
            and count >= 0
            for count in value.values()
        ),
        f"{name} values must be nonnegative integers",
    )
    return sum(value.values())


def verify(summary: dict[str, Any]) -> dict[str, int]:
    """Check the compact arithmetic and group-action invariants."""

    require(
        summary.get("schema")
        == "cartan-determinant-p12-gf2-crosscheck-summary-v1",
        "unexpected summary schema",
    )
    scope = summary["scope"]
    require(scope["field"] == "GF(2)", "unexpected coefficient field")
    require(scope["direct_arrows"] == [4, 1], "unexpected direct-arrow pair")
    require(scope["profile_index"] == 12, "unexpected profile index")
    require(scope["layers"][0] == [4, 1], "degree-one layer mismatch")

    flags = summary["homogeneous_flags"]
    stages = integer_mapping(flags["stage_counts_by_degree"], "stage counts")
    require(tuple(sorted(stages)) == (1, 2, 3, 4, 5), "stage degrees mismatch")
    raw_count = flags["raw_flag_count"]
    require(stages[max(stages)] == raw_count, "final stage/raw count mismatch")

    orbits = summary["arrow_change_orbits"]
    require(orbits["group"] == "GL(4,2)", "unexpected arrow-change group")
    require(orbits["group_order"] == 20160, "incorrect GL(4,2) order")
    orbit_sizes = integer_mapping(
        orbits["orbit_size_distribution"],
        "orbit-size distribution",
    )
    require(
        sum(orbit_sizes.values()) == orbits["orbit_count"],
        "orbit multiplicities do not sum to the orbit count",
    )
    require(
        sum(size * count for size, count in orbit_sizes.items()) == raw_count,
        "weighted orbit sizes do not exhaust the raw flags",
    )
    require(
        all(orbits["group_order"] % size == 0 for size in orbit_sizes),
        "an orbit size does not divide the group order",
    )

    tails = summary["projected_tail_box"]
    tail_dimensions = integer_mapping(
        tails["tail_coordinate_count_distribution"],
        "tail-coordinate distribution",
    )
    require(
        sum(tail_dimensions.values()) == orbits["orbit_count"],
        "tail boxes do not cover all homogeneous orbits",
    )
    assignment_count = tails["assignment_count"]
    require(
        sum((1 << dimension) * count for dimension, count in tail_dimensions.items())
        == assignment_count,
        "tail-coordinate boxes do not produce the recorded assignment count",
    )

    support = summary["support_screen"]["category_counts"]
    require(
        category_total(support, "support categories") == assignment_count,
        "support categories do not exhaust the tail assignments",
    )

    gauge = summary["filtered_arrow_gauge"]
    ranks = integer_mapping(
        gauge["gauge_rank_distribution"],
        "gauge-rank distribution",
    )
    require(
        sum(ranks.values()) == orbits["orbit_count"],
        "gauge ranks do not cover all homogeneous orbits",
    )
    require(
        ranks == {3: orbits["orbit_count"]},
        "the compact coset check expects uniform gauge rank three",
    )
    require(
        category_total(
            gauge["exclusive_assignment_counts"],
            "exclusive gauge assignment categories",
        )
        == assignment_count,
        "exclusive gauge categories do not exhaust the assignments",
    )
    require(
        gauge["exclusive_assignment_counts"]["positive_weight"]
        == support["positive_weight"],
        "positive-weight count changed across the gauge pass",
    )
    require(
        gauge["exclusive_assignment_counts"]["saorin_guard_only"]
        == support["saorin_guard_only"],
        "Saorin-only count changed across the gauge pass",
    )
    expected_cosets = assignment_count >> 3
    require(
        assignment_count % (1 << 3) == 0,
        "assignment count is not divisible by the uniform gauge-orbit size",
    )
    require(gauge["coset_count"] == expected_cosets, "incorrect gauge-coset count")
    require(
        category_total(gauge["coset_category_counts"], "gauge coset categories")
        == gauge["coset_count"],
        "gauge coset categories do not exhaust the cosets",
    )
    require(
        gauge["residual_coset_count"]
        == gauge["coset_category_counts"]["residual"],
        "residual coset count mismatch",
    )
    require(
        gauge["exclusive_assignment_counts"]["residual"]
        == (1 << 3) * gauge["residual_coset_count"],
        "residual assignments are not full rank-three gauge orbits",
    )

    return {
        "raw_homogeneous_flags": raw_count,
        "homogeneous_orbits": orbits["orbit_count"],
        "tail_assignments": assignment_count,
        "gauge_cosets": gauge["coset_count"],
        "residual_gauge_cosets": gauge["residual_coset_count"],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("summary", nargs="?", type=Path, default=DEFAULT_SUMMARY)
    args = parser.parse_args()
    source = json.loads(args.summary.read_text(encoding="utf-8"))
    print(json.dumps(verify(source), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
