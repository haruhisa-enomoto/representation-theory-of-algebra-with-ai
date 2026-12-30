#!/usr/bin/env python3
"""Verify the complete D24 P41 GF(2) filtered closure."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--homogeneous", required=True, type=Path)
    parser.add_argument("--direct", required=True, type=Path)
    parser.add_argument("--qpa", required=True, type=Path)
    args = parser.parse_args()

    homogeneous = json.loads(args.homogeneous.read_text())
    direct = json.loads(args.direct.read_text())
    qpa = json.loads(args.qpa.read_text())

    assert len(homogeneous["profiles"]) == 1
    profile = homogeneous["profiles"][0]
    assert profile["label"] == "D24-S04-(2,2)-P41"
    assert profile["cartan"] == [[5, 6], [6, 7]]
    assert profile["source_layers"] == [
        [2, 2],
        [2, 2],
        [2, 4],
        [2, 4],
        [2, 0],
    ]
    assert profile["raw_homogeneous_flag_count"] == 105
    assert profile["arrow_change_group_order"] == 36
    assert profile["arrow_change_orbit_count"] == 10
    assert len(profile["orbit_representatives"]) == 10
    assert sum(
        int(row["tail_gauge_coset_upper_count"])
        for row in profile["orbit_representatives"]
    ) == 10_240

    expected_categories = {
        "path_length_graded": 10,
        "positive_weight": 9_693,
        "quadratic_top_socle": 537,
    }
    assert direct["counts"] == {
        "raw_homogeneous_flags": 105,
        "homogeneous_orbits": 10,
        "tail_gauge_cover_classes": 10_240,
        "truncated_dimension_distribution": {"24": 10_240},
        "flat_gauge_classes": 10_240,
        "exclusive_categories": expected_categories,
        "qpa_residual_gauge_classes": 0,
    }
    assert len(direct["orbit_rows"]) == 10
    assert direct["residual_rows"] == []

    assert qpa["engine"]["package"] == "qpa-rust"
    assert qpa["engine"]["version"] == "0.1.0"
    assert qpa["engine"]["field"] == "GF(2)"
    assert qpa["counts"] == {
        "checked_tail_classes": 10_240,
        "structure_distribution": [
            {
                "dimension": 24,
                "admissible": True,
                "loewy_length": 6,
                "repository_cartan": [[5, 6], [6, 7]],
                "count": 10_240,
            }
        ],
        "direct_exclusive_categories": expected_categories,
    }
    assert len(qpa["orbit_rows"]) == 10
    assert all(
        row["checked_tail_classes"] == 1_024
        and row["structure_distribution"]
        == [
            {
                "dimension": 24,
                "admissible": True,
                "loewy_length": 6,
                "repository_cartan": [[5, 6], [6, 7]],
                "count": 1_024,
            }
        ]
        for row in qpa["orbit_rows"]
    )

    print(
        "verified: all 10,240 P41 tail-gauge classes are admissible "
        "dimension-24 target algebras; 9,703 have positive gradings and "
        "537 have quadratic top-socle recurrences"
    )


if __name__ == "__main__":
    main()
