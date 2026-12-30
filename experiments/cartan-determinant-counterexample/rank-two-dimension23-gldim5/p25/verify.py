#!/usr/bin/env python3
"""Audit the exact cover arithmetic for the D23 P25 GF(2) closure."""

from __future__ import annotations

import argparse
import collections
import json
import shlex
import sys
from pathlib import Path


GROUP_ORDER = 1_008
EXPECTED_STAGES = [
    (2, 423_801, 590),
    (3, 391_125, 906),
    (4, 834_939, 1_387),
]
EXPECTED_CATEGORIES = {
    "path_length_graded": 1_387,
    "positive_weight": 9_061,
    "qpa_residual": 2_128,
    "quadratic_top_socle": 12_264,
    "saorin_guard_only": 363,
}
EXPECTED_STRUCTURE = {
    "dimension": 23,
    "is_admissible": True,
    "loewy_length": 5,
    "qpa_row_projective_cartan": [[3, 7], [4, 9]],
    "repository_cartan": [[3, 4], [7, 9]],
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def integer_counter(mapping):
    return collections.Counter(
        {int(key): int(value) for key, value in mapping.items()}
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--homogeneous", required=True, type=Path)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--stabilizer", required=True, type=Path)
    parser.add_argument("--qpa", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    homogeneous = json.loads(args.homogeneous.read_text())
    census = json.loads(args.census.read_text())
    stabilizer = json.loads(args.stabilizer.read_text())
    qpa = json.loads(args.qpa.read_text())

    stages = homogeneous["stages"]
    require(
        [
            (
                int(row["degree"]),
                int(row["raw_flag_count"]),
                int(row["flag_orbit_count"]),
            )
            for row in stages
        ]
        == EXPECTED_STAGES,
        "the P25 homogeneous stage counts changed",
    )
    homogeneous_rows = homogeneous["terminal_representatives"]
    require(
        len(homogeneous_rows) == 1_387
        and [row["homogeneous_orbit"] for row in homogeneous_rows]
        == list(range(1, 1_388)),
        "the P25 terminal homogeneous orbit list changed",
    )
    require(
        sum(int(row["homogeneous_orbit_size"]) for row in homogeneous_rows)
        == 834_939,
        "the P25 terminal homogeneous orbit weights changed",
    )
    for row in homogeneous_rows:
        require(
            int(row["homogeneous_orbit_size"])
            * int(row["stabilizer_order"])
            == GROUP_ORDER,
            "a P25 homogeneous orbit-stabilizer identity failed",
        )
        require(
            int(row["tail_slot_dimension"]) == 8
            and int(row["tail_gauge_coset_upper_count"])
            == 2
            ** int(row["tail_gauge_quotient_dimension"]),
            "a P25 tail-gauge capacity record changed",
        )
    require(
        sum(
            int(row["tail_gauge_coset_upper_count"])
            for row in homogeneous_rows
        )
        == homogeneous["capacity"]["total_tail_gauge_cover_upper_count"]
        == 25_203,
        "the P25 homogeneous tail-gauge cover size changed",
    )
    require(
        integer_counter(
            homogeneous["capacity"]["gauge_rank_distribution"]
        )
        == {1: 16, 2: 253, 3: 40, 4: 63, 5: 400, 6: 129, 7: 473, 8: 13},
        "the P25 gauge-rank distribution changed",
    )

    census_counts = census["counts"]
    require(
        census_counts["raw_homogeneous_flags"] == 834_939
        and census_counts["homogeneous_orbits"] == 1_387
        and census_counts["tail_gauge_cover_classes"] == 25_203
        and census_counts["flat_gauge_classes"] == 25_203,
        "the P25 census scope changed",
    )
    require(
        integer_counter(census_counts["quotient_dimension_distribution"])
        == {23: 25_203},
        "the P25 QPA quotient-dimension distribution changed",
    )
    categories = census_counts["exclusive_categories"]
    require(
        categories == EXPECTED_CATEGORIES
        and sum(categories.values()) == 25_203,
        "the P25 exclusive structural partition changed",
    )
    require(
        census_counts["qpa_residual_gauge_classes"] == 2_128
        and len(census["residual_rows"]) == 2_128,
        "the P25 pre-stabilizer residual count changed",
    )
    census_orbits = census["orbit_rows"]
    require(
        len(census_orbits) == 1_387
        and [row["homogeneous_orbit"] for row in census_orbits]
        == list(range(1, 1_388)),
        "the P25 census orbit list changed",
    )
    for row in census_orbits:
        cover_size = int(row["cover_cosets"])
        require(
            sum(int(value) for value in row["category_counts"].values())
            == cover_size
            == int(row["flat_cosets"])
            == len(row["flat_rows"])
            and integer_counter(row["quotient_dimension_distribution"])
            == {23: cover_size},
            "a P25 orbit-level census partition changed",
        )

    stabilizer_counts = stabilizer["counts"]
    require(
        stabilizer_counts
        == {
            "input_residual_homogeneous_orbits": 367,
            "input_residual_gauge_classes": 2_128,
            "input_residuals_closed_by_stabilizer": 551,
            "post_stabilizer_residual_gauge_classes": 1_577,
            "post_stabilizer_residual_filtered_orbits": 1_037,
            "post_stabilizer_orbit_size_distribution": {
                "1": 767,
                "2": 157,
                "3": 1,
                "4": 103,
                "8": 7,
                "9": 1,
                "16": 1,
            },
        },
        "the P25 stabilizer counts changed",
    )
    residual_orbits = stabilizer["qpa_residual_filtered_orbits"]
    require(
        len(residual_orbits) == 1_037
        and sum(
            int(row["gauge_coset_orbit_size"]) for row in residual_orbits
        )
        == 1_577
        and 551 + 1_577 == 2_128,
        "the P25 stabilizer residual arithmetic failed",
    )
    residual_cover_keys = []
    for row in residual_orbits:
        orbit = int(row["homogeneous_orbit"])
        cover_tails = [
            int(tail) for tail in row["constituent_cover_tails"]
        ]
        require(
            len(cover_tails)
            == len(set(cover_tails))
            == int(row["gauge_coset_orbit_size"]),
            "a P25 residual filtered orbit has the wrong cover weight",
        )
        residual_cover_keys.extend((orbit, tail) for tail in cover_tails)
    require(
        len(residual_cover_keys)
        == len(set(residual_cover_keys))
        == 1_577,
        "the P25 post-stabilizer residual orbits overlap",
    )

    qpa_counts = qpa["counts"]
    require(
        qpa["outcome"]
        == "all_post_stabilizer_residuals_have_infinite_projective_dimension",
        "QPA did not record complete P25 residual closure",
    )
    require(
        qpa_counts["input_filtered_orbits"] == 1_037
        and qpa_counts["input_cover_weight"] == 1_577
        and qpa_counts["closure_orbit_distribution"]
        == {"infinite_projective_dimension_cycle": 1_037}
        and qpa_counts["closure_cover_weight_distribution"]
        == {"infinite_projective_dimension_cycle": 1_577}
        and qpa_counts["remaining_filtered_orbits"] == 0
        and qpa_counts["remaining_cover_weight"] == 0,
        "the P25 QPA closure arithmetic changed",
    )
    qpa_rows = qpa["rows"]
    require(len(qpa_rows) == 1_037, "the P25 QPA row count changed")
    for row in qpa_rows:
        cycle = row["syzygy_summand_cycle"]
        require(
            row["structure"] == EXPECTED_STRUCTURE,
            "a P25 QPA structural record changed",
        )
        require(
            row["closure"] == "infinite_projective_dimension_cycle"
            and cycle["status"] == "cycle_certified"
            and cycle["cycle_edges_reverified_as_direct_summands"] is True
            and cycle[
                "access_and_cycle_edges_reverified_as_direct_summands"
            ]
            is True,
            "a P25 QPA cycle certificate is incomplete",
        )

    structural_before_stabilizer = (
        EXPECTED_CATEGORIES["path_length_graded"]
        + EXPECTED_CATEGORIES["positive_weight"]
        + EXPECTED_CATEGORIES["quadratic_top_socle"]
        + EXPECTED_CATEGORIES["saorin_guard_only"]
    )
    require(
        structural_before_stabilizer == 23_075
        and structural_before_stabilizer + 551 + 1_577 == 25_203,
        "the P25 closure strata do not exhaust the exact cover",
    )

    output = {
        "schema": "rank-two-dimension23-p25-gf2-cover-audit-v1",
        "status": "verified-computationally",
        "command": "uv run python "
        + " ".join(shlex.quote(part) for part in sys.argv),
        "outcome": "exact_complete_gf2_p25_exclusion_for_gldim_at_most_5",
        "homogeneous": {
            "raw_flags": 834_939,
            "arrow_change_orbits": 1_387,
            "tail_gauge_cover": 25_203,
        },
        "closure_partition": {
            "structural_before_stabilizer": structural_before_stabilizer,
            "closed_by_homogeneous_stabilizer": 551,
            "closed_by_qpa_syzygy_cycles": 1_577,
            "total": 25_203,
            "remaining": 0,
        },
        "qpa": {
            "filtered_isomorphism_orbit_representatives": 1_037,
            "cover_weight": 1_577,
            "cycle_length_orbit_distribution": qpa_counts[
                "cycle_length_orbit_distribution"
            ],
            "cycle_length_cover_weight_distribution": qpa_counts[
                "cycle_length_cover_weight_distribution"
            ],
        },
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
