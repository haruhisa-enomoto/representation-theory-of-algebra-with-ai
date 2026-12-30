#!/usr/bin/env python3
"""Verify the exact P3 projected-tail, grading, gauge, and transgression totals."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def total_counts(value: Any, name: str) -> int:
    require(isinstance(value, dict), f"{name} must be an object")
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


def rank_map_count(domain_dimension: int, codomain_dimension: int, rank: int) -> int:
    """Count binary matrices of fixed rank."""

    if not 0 <= rank <= min(domain_dimension, codomain_dimension):
        return 0
    numerator = 1
    denominator = 1
    for index in range(rank):
        numerator *= (
            (1 << domain_dimension) - (1 << index)
        ) * (
            (1 << codomain_dimension) - (1 << index)
        )
        denominator *= (1 << rank) - (1 << index)
    return numerator // denominator


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--boxes", type=Path, required=True)
    parser.add_argument("--gradings", type=Path, required=True)
    parser.add_argument("--gauge", type=Path, required=True)
    args = parser.parse_args()

    boxes = json.loads(args.boxes.read_text(encoding="utf-8"))
    gradings = json.loads(args.gradings.read_text(encoding="utf-8"))
    gauge = json.loads(args.gauge.read_text(encoding="utf-8"))

    for source, name in (
        (boxes, "tail boxes"),
        (gradings, "gradings"),
        (gauge, "gauge"),
    ):
        require(source["field"] == "GF(2)", f"{name}: unexpected field")
        require(source["direct_arrows"] == [3, 2], f"{name}: wrong arrows")
        require(source["profile_index"] == 3, f"{name}: wrong profile")

    require(boxes["graded_orbit_count"] == 4, "tail boxes miss an orbit")
    require(
        boxes["tail_coordinate_count_distribution"] == {"12": 4},
        "every P3 orbit must have twelve tail coordinates",
    )
    require(
        boxes["projected_tail_assignment_count_before_filtered_gauge"]
        == 4 * (1 << 12)
        == 16384,
        "projected tail assignment count mismatch",
    )
    for row in boxes["orbit_tail_boxes"]:
        require(row["tail_coordinate_count"] == 12, "tail dimension mismatch")
        require(
            row["projected_tail_assignment_count"] == 4096,
            "per-orbit tail assignment mismatch",
        )
        require(
            [block["coordinate_count"] for block in row["tail_blocks"]]
            == [4, 8],
            "quadratic-to-quartic block dimensions mismatch",
        )

    require(gradings["graded_orbit_count"] == 4, "grading misses an orbit")
    require(gradings["complete_four_orbit_scope"], "grading is only a pilot")
    require(gradings["tail_assignment_count"] == 16384, "grading scope mismatch")
    require(
        total_counts(gradings["category_counts"], "grading categories") == 16384,
        "grading categories do not exhaust assignments",
    )
    grading_sum = sum(
        (Counter(row["category_counts"]) for row in gradings["orbit_summaries"]),
        Counter(),
    )
    require(
        dict(grading_sum) == gradings["category_counts"],
        "per-orbit grading counts do not aggregate",
    )

    require(gauge["graded_orbit_count"] == 4, "gauge misses an orbit")
    require(gauge["complete_four_orbit_scope"], "gauge is only a pilot")
    require(gauge["tail_assignment_count"] == 16384, "gauge scope mismatch")
    require(gauge["tail_coset_count"] == 1280, "gauge coset count mismatch")
    require(
        total_counts(
            gauge["support_gauge_exclusive_assignment_counts"],
            "support/gauge assignment categories",
        )
        == 16384,
        "support/gauge assignment categories do not exhaust tails",
    )
    require(
        total_counts(
            gauge["support_gauge_coset_category_counts"],
            "support/gauge coset categories",
        )
        == 1280,
        "support/gauge categories do not exhaust cosets",
    )

    expected_gauge_ranks = [3, 4, 4, 4]
    require(
        [row["gauge_rank"] for row in gauge["rows"]] == expected_gauge_ranks,
        "unexpected per-orbit gauge ranks",
    )
    for row, rank in zip(gauge["rows"], expected_gauge_ranks, strict=True):
        require(
            row["tail_coset_count"] == 1 << (12 - rank),
            "per-orbit coset count disagrees with gauge rank",
        )
        require(
            row["gauge_transgression_rank"] == 1,
            "cubic-arrow gauge must have one-dimensional transgression image",
        )
        require(
            not row["transgression_constant_on_gauge_cosets"],
            "raw transgression ranks unexpectedly became gauge-invariant",
        )

    # Each orbit has the full 9-dimensional raw transgression box:
    # Hom(D0,k) has dimensions 3x1 and Hom(D1,L*) has dimensions 3x2.
    expected_rank_pairs = {
        f"{rank0},{rank1}": (
            8
            * rank_map_count(3, 1, rank0)
            * rank_map_count(3, 2, rank1)
        )
        for rank0 in (0, 1)
        for rank1 in (0, 1, 2)
    }
    require(
        gauge["assignment_transgression_rank_counts"]
        == {key: 4 * value for key, value in expected_rank_pairs.items()},
        "raw transgression rank census mismatch",
    )

    require(
        gauge["support_gauge_coset_category_counts"]
        == {
            "positive_weight": 1078,
            "residual": 195,
            "saorin_guard_only": 7,
        },
        "support/gauge coset result mismatch",
    )
    require(
        gauge["support_gauge_exclusive_assignment_counts"]
        == {
            "arrow_gauge_only": 10777,
            "positive_weight": 3694,
            "residual": 1560,
            "saorin_guard_only": 353,
        },
        "support/gauge assignment result mismatch",
    )
    require(gauge["residual_coset_count"] == 195, "residual count must stay 195")
    require(
        gauge["residual_coset_terminal_availability_counts"]
        == {
            "a_only": 22,
            "aop_only": 84,
            "both_orientations": 15,
            "constant_rank_filled": 74,
        },
        "gauge-invariant terminal annotation mismatch",
    )
    require(
        total_counts(
            gauge["residual_coset_terminal_availability_counts"],
            "residual terminal annotations",
        )
        == gauge["residual_coset_count"],
        "terminal annotations do not cover residual cosets",
    )
    require(
        gauge["constant_rank_residual_coset_count"] == 74,
        "constant-rank residual count mismatch",
    )
    require(
        len(gauge["residual_labels"]) == 195,
        "residual labels do not cover support/gauge residuals",
    )
    require(
        len(gauge["constant_rank_residual_labels"]) == 74,
        "constant-rank residual labels mismatch",
    )
    require(
        all(
            label["terminal_availability"] == "constant_rank_filled"
            and label["transgression_rank_set"] == ["1,2"]
            for label in gauge["constant_rank_residual_labels"]
        ),
        "constant-rank labels are not wholly in the filled-defect locus",
    )
    require(
        "does not exclude finite global dimension"
        in gauge["terminal_annotation_warning"],
        "terminal annotation is missing its evidence-scope warning",
    )

    print(
        json.dumps(
            {
                "projected_tail_assignments": 16384,
                "gauge_cosets": 1280,
                "positive_or_guard_cosets": 1085,
                "support_gauge_residual_cosets": 195,
                "constant_rank_residual_cosets": 74,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
