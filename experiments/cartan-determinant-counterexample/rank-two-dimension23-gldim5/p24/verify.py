#!/usr/bin/env python3
"""Audit the exact empty D23 P24 homogeneous GF(2) cover."""

from __future__ import annotations

import argparse
import json
import shlex
import sys
from pathlib import Path


GROUP_ORDER = 1_008


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def weighted_count(distribution):
    return sum(
        int(multiplicity) * (GROUP_ORDER // int(stabilizer))
        for stabilizer, multiplicity in distribution.items()
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--homogeneous", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    source = json.loads(args.homogeneous.read_text())
    require(
        source["arrow_counts"] == [3, 2]
        and source["target_layers"]
        == [[3, 2], [2, 3], [4, 2], [0, 5]],
        "P24 scope changed",
    )
    stages = source["stages"]
    require(
        [row["raw_flag_count"] for row in stages]
        == [908_145, 15_099, 0]
        and [row["flag_orbit_count"] for row in stages] == [1_147, 56, 0],
        "P24 stage counts changed",
    )
    require(
        weighted_count(stages[0]["stabilizer_size_distribution"])
        == 908_145,
        "quadratic orbit weights do not recover all quadratic flags",
    )
    require(
        weighted_count(stages[1]["stabilizer_size_distribution"])
        == 15_099,
        "cubic orbit weights do not recover all cubic flags",
    )
    require(
        stages[2]["universal_dimension_distribution"]
        == {"2,4": 41, "3,4": 11, "4,4": 4}
        and stages[2]["local_choice_count_distribution"] == {"0": 56},
        "P24 quartic obstruction changed",
    )
    require(
        source["terminal_raw_flag_count"] == 0
        and source["terminal_homogeneous_orbit_count"] == 0
        and source["terminal_representatives"] == []
        and source["capacity"]["total_tail_gauge_cover_upper_count"] == 0,
        "P24 terminal cover is no longer empty",
    )

    output = {
        "schema": "rank-two-dimension23-p24-gf2-empty-cover-audit-v1",
        "status": "verified-computationally",
        "outcome": "no_p24_homogeneous_gf2_algebra_exists",
        "scope": {
            "quadratic_labelled_flags": 908_145,
            "quadratic_arrow_change_orbits": 1_147,
            "cubic_labelled_flags": 15_099,
            "cubic_arrow_change_orbits": 56,
        },
        "exact_obstruction": {
            "required_quartic_layer_dimensions": [0, 5],
            "universal_quartic_dimension_distribution": {
                "2,4": 41,
                "3,4": 11,
                "4,4": 4,
            },
            "reason": (
                "every cubic orbit has universal start-1 quartic dimension "
                "4, strictly below the required dimension 5"
            ),
        },
        "terminal_homogeneous_orbits": 0,
        "terminal_filtered_presentation_classes": 0,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
