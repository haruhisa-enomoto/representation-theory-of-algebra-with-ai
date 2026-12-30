#!/usr/bin/env python3
"""Audit the exact D23 P4 homogeneous and filtered GF(2) cover."""

from __future__ import annotations

import argparse
import json
import shlex
import sys
from pathlib import Path


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--homogeneous", required=True, type=Path)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    homogeneous = json.loads(args.homogeneous.read_text())
    census = json.loads(args.census.read_text())
    stages = homogeneous["stages"]
    require(
        [row["raw_flag_count"] for row in stages]
        == [41_013, 4_977, 2_205, 2_205, 2_205],
        "P4 stagewise raw flag counts changed",
    )
    representatives = homogeneous["terminal_representatives"]
    require(
        homogeneous["terminal_raw_flag_count"] == 2_205
        and homogeneous["terminal_homogeneous_orbit_count"] == 10
        and len(representatives) == 10,
        "P4 terminal homogeneous census changed",
    )
    require(
        sum(row["homogeneous_orbit_size"] for row in representatives)
        == 2_205,
        "P4 homogeneous orbit weights do not recover labelled flags",
    )
    for row in representatives:
        require(
            row["homogeneous_orbit_size"] * row["stabilizer_order"]
            == 1_008,
            "a P4 homogeneous orbit-stabilizer identity failed",
        )
        require(
            row["cubic_arrow_gauge_dimension"] == 4,
            "a P4 cubic-arrow gauge rank changed",
        )
        require(
            row["minimal_relation_dimensions"][3] == [0, 0],
            "a P4 orbit acquired a minimal quartic relation",
        )

    counts = census["counts"]
    dimensions = {
        int(key): int(value)
        for key, value in counts[
            "truncated_dimension_distribution"
        ].items()
    }
    require(
        dimensions == {18: 376, 19: 294, 20: 18, 21: 122, 23: 22}
        and sum(dimensions.values()) == 832,
        "P4 full quotient-dimension distribution changed",
    )
    require(
        counts["tail_gauge_cover_classes"] == 832
        and sum(row["cover_cosets"] for row in census["orbit_rows"])
        == 832,
        "P4 tail-gauge cover size changed",
    )
    require(
        counts["flat_gauge_classes"] == 22
        and counts["exclusive_categories"]
        == {"path_length_graded": 10, "quadratic_top_socle": 12}
        and counts["qpa_residual_gauge_classes"] == 0
        and census["residual_rows"] == [],
        "P4 structural closure partition changed",
    )
    require(
        all(row["flat_cosets"] > 0 for row in census["orbit_rows"]),
        "a P4 homogeneous orbit lost its graded flat class",
    )

    output = {
        "schema": "rank-two-dimension23-p4-gf2-cover-audit-v1",
        "status": "verified-computationally",
        "outcome": "exact_complete_gf2_p4_exclusion_for_gldim_at_most_5",
        "closure_partition": {
            "dimension_below_23": 810,
            "path_length_graded": 10,
            "quadratic_top_socle": 12,
            "total": 832,
            "remaining": 0,
        },
        "homogeneous_partition": {
            "labelled_flags": 2_205,
            "arrow_change_orbits": 10,
        },
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
