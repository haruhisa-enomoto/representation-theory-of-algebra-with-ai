#!/usr/bin/env python3
"""Verify the exact empty binary covers for dimension-24 profiles P8/P109."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


EXPECTED = {
    "D24-S04-(2,2)-P8": {
        "layers": [[2, 2], [1, 2], [2, 2], [1, 3], [1, 1], [1, 1], [1, 1], [1, 0]],
        "stage_counts": [1, 525, 0, 0, 0, 0, 0, 0],
        "failure_degree": 3,
        "failure_parents": 525,
    },
    "D24-S04-(2,2)-P109": {
        "layers": [[2, 2], [3, 2], [2, 2], [1, 2], [2, 2], [0, 2]],
        "stage_counts": [1, 525, 9_885, 4_113, 0, 0],
        "failure_degree": 5,
        "failure_parents": 4_113,
    },
}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()

    data = json.loads(args.input.read_text())
    assert data["schema"] == "rank-two-dimension24-gldim5-gf2-cost-v1"
    assert data["status"] == "verified-computationally"
    assert data["dimension"] == 24
    assert data["materialize_limit"] == 20_000
    profiles = {row["label"]: row for row in data["profiles"]}
    assert profiles.keys() == EXPECTED.keys()

    for label, expected in EXPECTED.items():
        row = profiles[label]
        assert row["cartan"] == [[5, 6], [6, 7]]
        assert row["arrow_pair"] == [2, 2]
        assert row["source_layers"] == expected["layers"]
        assert row["completed"] is True
        assert row["raw_homogeneous_flag_count"] == 0
        assert row["first_unmaterialized_count"] is None
        assert row["arrow_change_group_order"] == 36
        assert row["arrow_change_orbit_count"] == 0
        assert row["orbit_representatives"] == []
        assert [stage["raw_output_count"] for stage in row["stages"]] == (
            expected["stage_counts"]
        )
        failure = row["stages"][expected["failure_degree"] - 1]
        assert failure["raw_output_count"] == 0
        assert failure["choice_count_distribution"] == {
            "0": expected["failure_parents"]
        }

    print(
        "verified: D24 P8 fails at degree 3 and P109 fails at degree 5; "
        "both binary homogeneous covers are empty"
    )


if __name__ == "__main__":
    main()
