#!/usr/bin/env python3
"""Verify the complete D24 P142 GF(2) filtered closure."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--homogeneous", required=True, type=Path)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--cycles", required=True, type=Path)
    args = parser.parse_args()

    homogeneous = json.loads(args.homogeneous.read_text())
    census = json.loads(args.census.read_text())
    cycles = json.loads(args.cycles.read_text())

    assert len(homogeneous["profiles"]) == 1
    profile = homogeneous["profiles"][0]
    assert profile["label"] == "D24-S04-(2,2)-P142"
    assert profile["cartan"] == [[5, 6], [6, 7]]
    assert profile["source_layers"] == [[2, 2], [4, 2], [4, 4], [0, 4]]
    assert profile["raw_homogeneous_flag_count"] == 35
    assert profile["arrow_change_group_order"] == 36
    assert profile["arrow_change_orbit_count"] == 5
    assert len(profile["orbit_representatives"]) == 5
    assert sum(
        int(row["tail_gauge_coset_upper_count"])
        for row in profile["orbit_representatives"]
    ) == 140

    assert census["counts"] == {
        "raw_homogeneous_flags": 35,
        "homogeneous_orbits": 5,
        "tail_gauge_cover_classes": 140,
        "truncated_dimension_distribution": {"24": 138, "40": 2},
        "flat_gauge_classes": 138,
        "exclusive_categories": {
            "path_length_graded": 5,
            "positive_weight": 128,
            "qpa_residual": 3,
            "saorin_guard_only": 2,
        },
        "qpa_residual_gauge_classes": 3,
    }
    assert len(census["orbit_rows"]) == 5
    assert len(census["residual_rows"]) == 3

    assert cycles["engine"]["package"] == "qpa-rust"
    assert cycles["engine"]["version"] == "0.1.0"
    assert cycles["engine"]["coefficient_field"] == "GF(2)"
    assert cycles["engine"]["module_side"] == "right"
    assert cycles["counts"] == {
        "residual_classes": 3,
        "status_distribution": {"cycle_certified": 3},
    }
    assert len(cycles["rows"]) == 3
    assert [
        (
            int(row["homogeneous_orbit"]),
            int(row["canonical_tail"]),
        )
        for row in cycles["rows"]
    ] == [(3, 36), (4, 136), (5, 64)]
    assert all(
        row["dimension"] == 24
        and row["admissible"] is True
        and row["loewy_length"] == 5
        and row["repository_cartan"] == [[5, 6], [6, 7]]
        and row["certificate"]["status"] == "cycle_certified"
        and row["certificate"]["cycle_length"] == 2
        and row["certificate"][
            "access_and_cycle_edges_reverified_as_direct_summands"
        ]
        is True
        for row in cycles["rows"]
    )

    print(
        "verified: all 140 P142 tail-gauge classes covered; "
        "135 target classes close structurally, two tails have dimension 40, "
        "and all three residual target classes have reverified syzygy cycles"
    )


if __name__ == "__main__":
    main()
