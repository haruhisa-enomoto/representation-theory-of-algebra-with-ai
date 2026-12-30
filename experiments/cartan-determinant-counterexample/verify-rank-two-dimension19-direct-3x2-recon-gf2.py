#!/usr/bin/env python3
"""Verify the compact invariants of the direct-(3,2) GF(2) reconnaissance."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "cartan-determinant-counterexample"
DEFAULT_COUNTS = (
    DATA / "rank-two-dimension19-direct-3x2-flag-counts-gf2.json"
)
DEFAULT_PILOT = (
    DATA / "rank-two-dimension19-direct-3x2-p3-homogeneous-orbits-gf2.json"
)
DEFAULT_AUDIT = (
    ROOT
    / "data"
    / "cartan-determinant-counterexample"
    / "rank-two-dimension19-profile-audit.json"
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def gaussian_binomial(ambient_dimension: int, target_dimension: int) -> int:
    if not 0 <= target_dimension <= ambient_dimension:
        return 0
    target_dimension = min(target_dimension, ambient_dimension - target_dimension)
    numerator = 1
    denominator = 1
    for index in range(target_dimension):
        numerator *= (1 << (ambient_dimension - index)) - 1
        denominator *= (1 << (target_dimension - index)) - 1
    return numerator // denominator


def integer_distribution(value: Any, name: str) -> dict[int, int]:
    require(isinstance(value, dict), f"{name} must be an object")
    answer = {}
    for key, count in value.items():
        require(
            isinstance(key, str) and key.isdigit(),
            f"{name} keys must be integer strings",
        )
        require(
            isinstance(count, int) and not isinstance(count, bool) and count >= 0,
            f"{name} values must be nonnegative integers",
        )
        answer[int(key)] = count
    return answer


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--counts", type=Path, default=DEFAULT_COUNTS)
    parser.add_argument("--pilot", type=Path, default=DEFAULT_PILOT)
    parser.add_argument("--audit", type=Path, default=DEFAULT_AUDIT)
    args = parser.parse_args()

    counts = json.loads(args.counts.read_text(encoding="utf-8"))
    pilot = json.loads(args.pilot.read_text(encoding="utf-8"))
    audit = json.loads(args.audit.read_text(encoding="utf-8"))

    require(counts["field"] == "GF(2)", "unexpected coefficient field")
    require(counts["direct_arrows"] == [3, 2], "unexpected arrow pair")
    require(
        counts["group"]["name"] == "GL(3,2) x GL(2,2)",
        "unexpected arrow-change group",
    )
    require(counts["group"]["order"] == 1008, "incorrect product-group order")
    require(
        counts["group"]["generator_closure_order"] == 1008,
        "generator closure did not recover the full group",
    )

    rows = counts["profiles"]
    require(
        [row["profile_index"] for row in rows] == list(range(1, 10)),
        "count artifact does not contain the nine ordered profiles",
    )
    audit_rows = audit["profiles"]["3,2"]
    require(len(audit_rows) == 9, "source audit no longer has nine profiles")
    for row, audit_row in zip(rows, audit_rows, strict=True):
        require(row["layers"] == audit_row["layers"], "audit layer mismatch")
        stage2 = row["stages"]["2"]
        degree2 = row["layers"][1]
        expected_stage2 = gaussian_binomial(6, degree2[0]) * gaussian_binomial(
            6,
            degree2[1],
        )
        require(
            stage2["raw_flag_count"] == expected_stage2,
            f"profile {row['profile_index']} quadratic count mismatch",
        )
        final_stage = row["stages"][str(row["last_nonzero_degree"])]
        require(
            final_stage["raw_flag_count"] == row["raw_homogeneous_flag_count"],
            f"profile {row['profile_index']} terminal count mismatch",
        )
        require(
            row["realized_over_gf2"]
            == (row["raw_homogeneous_flag_count"] > 0),
            f"profile {row['profile_index']} realization flag mismatch",
        )

    require(
        {
            row["profile_index"]
            for row in rows
            if not row["realized_over_gf2"]
        }
        == {4},
        "the exact empty-profile set is not {4}",
    )

    pilot_row = pilot["profiles"][0]
    require(pilot_row["profile_index"] == 3, "pilot is not profile 3")
    require(
        pilot_row["raw_homogeneous_flag_count"] == rows[2][
            "raw_homogeneous_flag_count"
        ],
        "pilot/count raw total mismatch",
    )
    orbit_sizes = integer_distribution(
        pilot_row["terminal_orbit_size_distribution"],
        "pilot orbit-size distribution",
    )
    require(
        sum(orbit_sizes.values()) == pilot_row["terminal_flag_orbit_count"] == 4,
        "pilot orbit multiplicities do not give four orbits",
    )
    require(
        sum(size * count for size, count in orbit_sizes.items()) == 567,
        "pilot orbit sizes do not exhaust the 567 flags",
    )
    require(
        all(1008 % size == 0 for size in orbit_sizes),
        "a pilot orbit size does not divide the group order",
    )
    representatives = pilot_row["terminal_orbit_representatives"]
    require(len(representatives) == 4, "pilot representative count mismatch")
    require(
        all(
            row["orbit_size"] * row["stabilizer_order"] == 1008
            for row in representatives
        ),
        "pilot representative orbit-stabilizer mismatch",
    )

    bfs = pilot_row["generator_bfs_verification"]
    require(bfs["generator_count"] == 5, "unexpected BFS generator count")
    require(bfs["full_flag_count"] == 567, "BFS did not cover all pilot flags")
    require(bfs["orbit_count"] == 4, "BFS orbit count mismatch")
    require(
        bfs["orbit_size_distribution"]
        == pilot_row["terminal_orbit_size_distribution"],
        "BFS and stabilizer-chain orbit distributions disagree",
    )
    require(
        bfs["transformation_count"] == 5 * 567,
        "BFS transformation count mismatch",
    )

    print(
        json.dumps(
            {
                "verified_profile_count": 9,
                "empty_profile_indices": [4],
                "profile_3_raw_flags": 567,
                "profile_3_orbits": 4,
                "profile_3_generator_transformations": 2835,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
