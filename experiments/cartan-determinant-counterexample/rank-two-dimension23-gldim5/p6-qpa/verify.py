#!/usr/bin/env python3
"""Audit the exact cover arithmetic for the D23 P6 GF(2) closure."""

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
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--stabilizer", required=True, type=Path)
    parser.add_argument("--qpa", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    census = json.loads(args.census.read_text())
    stabilizer = json.loads(args.stabilizer.read_text())
    qpa = json.loads(args.qpa.read_text())

    census_counts = census["counts"]
    require(
        census_counts["tail_gauge_coset_upper_bound"] == 2304,
        "P6 tail-gauge cover size changed",
    )
    dimension_counts = {
        int(key): int(value)
        for key, value in census_counts[
            "truncated_dimension_distribution"
        ].items()
    }
    require(
        dimension_counts == {21: 1032, 22: 1092, 23: 180},
        "P6 dimension distribution changed",
    )
    categories = census_counts["exclusive_categories"]
    require(
        sum(categories.values()) == 180
        and categories["qpa_residual"] == 32,
        "P6 flat-class partition changed",
    )
    require(
        len(census["residual_rows"]) == 32
        and {
            row["homogeneous_orbit"] for row in census["residual_rows"]
        }
        == {2},
        "P6 residual localization changed",
    )

    stabilizer_counts = stabilizer["counts"]
    require(
        stabilizer_counts["homogeneous_stabilizer_order"] == 16
        and stabilizer_counts["cover_gauge_classes"] == 512,
        "orbit-2 stabilizer scope changed",
    )
    filtered_orbits = stabilizer["filtered_isomorphism_orbits"]
    cover_occurrences = [
        int(tail)
        for row in filtered_orbits
        for tail in row["constituent_cover_tails"]
    ]
    require(
        len(cover_occurrences) == len(set(cover_occurrences)) == 512,
        "stabilizer orbits do not partition the 512-class cover",
    )
    for row in filtered_orbits:
        require(
            row["gauge_coset_orbit_size"]
            * row["tail_coset_stabilizer_size"]
            == 16,
            "a tail orbit-stabilizer identity failed",
        )
    residual_orbits = stabilizer["qpa_residual_filtered_orbits"]
    require(
        len(residual_orbits) == 3
        and sorted(
            row["gauge_coset_orbit_size"] for row in residual_orbits
        )
        == [1, 2, 4],
        "post-stabilizer residual orbit weights changed",
    )
    require(
        stabilizer_counts["input_qpa_residual_cover_classes"] == 32
        and stabilizer_counts["input_residuals_closed_by_stabilizer"] == 25
        and stabilizer_counts[
            "post_stabilizer_qpa_residual_cover_classes"
        ]
        == 7,
        "stabilizer residual arithmetic changed",
    )

    qpa_counts = qpa["counts"]
    qpa_rows = qpa["rows"]
    require(
        qpa["outcome"]
        == "exact_complete_gf2_p6_exclusion_for_global_dimension_at_most_5",
        "QPA did not record complete P6 closure",
    )
    require(
        qpa_counts["input_qpa_residual_filtered_orbits"] == 3
        and qpa_counts["input_qpa_residual_cover_weight"] == 7
        and qpa_counts["remaining_after_qpa_filtered_orbits"] == 0
        and qpa_counts["remaining_after_qpa_cover_weight"] == 0,
        "QPA cover arithmetic changed",
    )
    require(
        {
            row["canonical_tail"] for row in residual_orbits
        }
        == {row["canonical_tail"] for row in qpa_rows},
        "QPA representatives do not match stabilizer representatives",
    )
    for row in qpa_rows:
        structure = row["structure"]
        cycle = row["syzygy_summand_cycle"]
        require(
            structure
            == {
                "dimension": 23,
                "is_admissible": True,
                "loewy_length": 6,
                "qpa_row_projective_cartan": [[3, 7], [4, 9]],
                "repository_cartan": [[3, 4], [7, 9]],
            },
            "a QPA structural record changed",
        )
        require(
            row["closure"] == "infinite_projective_dimension_cycle"
            and cycle["status"] == "cycle_certified"
            and cycle["cycle_length"] == 2
            and cycle["cycle_edges_reverified_as_direct_summands"] is True
            and cycle[
                "access_and_cycle_edges_reverified_as_direct_summands"
            ]
            is True,
            "a QPA cycle certificate is incomplete",
        )

    below_target = dimension_counts[21] + dimension_counts[22]
    structural_before_stabilizer = (
        census_counts["flat_gauge_cosets"] - categories["qpa_residual"]
    )
    stabilizer_closure = stabilizer_counts[
        "input_residuals_closed_by_stabilizer"
    ]
    qpa_closure = qpa_counts["input_qpa_residual_cover_weight"]
    require(
        below_target
        + structural_before_stabilizer
        + stabilizer_closure
        + qpa_closure
        == census_counts["tail_gauge_coset_upper_bound"],
        "the four closure strata do not exhaust P6",
    )

    output = {
        "schema": "rank-two-dimension23-p6-gf2-cover-audit-v1",
        "status": "verified-computationally",
        "outcome": "exact_complete_gf2_p6_exclusion_for_gldim_at_most_5",
        "closure_partition": {
            "dimension_below_23": below_target,
            "structural_before_stabilizer": structural_before_stabilizer,
            "closed_by_homogeneous_stabilizer": stabilizer_closure,
            "closed_by_qpa_cycle": qpa_closure,
            "total": census_counts["tail_gauge_coset_upper_bound"],
            "remaining": 0,
        },
        "qpa_representatives": [
            {
                "canonical_tail": row["canonical_tail"],
                "cover_weight": row["stabilizer_cover_weight"],
                "cycle_length": row["syzygy_summand_cycle"][
                    "cycle_length"
                ],
            }
            for row in qpa_rows
        ],
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
