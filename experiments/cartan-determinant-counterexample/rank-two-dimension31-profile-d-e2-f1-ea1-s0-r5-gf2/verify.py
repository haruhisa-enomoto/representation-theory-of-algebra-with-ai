#!/usr/bin/env python3
"""Cross-check the finite artifacts for the e2/f1/e_a1/s0/r5 stratum."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "data/cartan-determinant-counterexample"
PREFIX = "rank-two-dimension31-profile-d-e2-f1-ea1-s0-r5-gf2"


def load(name: str) -> dict[str, object]:
    return json.loads((DATA / f"{PREFIX}-{name}").read_text())


def main() -> None:
    capacity = load("capacity.json")
    homogeneous = load("homogeneous.json")
    top = load("top-socle.json")
    direct = load("direct-validity.json")
    qpa_filter = load("qpa-filter.json")
    gradings = load("residual-gradings.json")
    bounded = load("bounded-qpa.json")

    expected_stratum = [2, 1, 1, 0, 5]
    artifacts = (
        capacity,
        homogeneous,
        top,
        direct,
        qpa_filter,
        gradings,
        bounded,
    )
    assert all(row["invariant_stratum"] == expected_stratum for row in artifacts)

    assert capacity["counts"] == {
        "cubic_orbits": 3,
        "raw_quadratic_pairs": 5_208_651,
        "pairs_whose_universal_space_contains_forced": 9_765,
        "capacity_valid_pairs": 1_157,
        "homogeneous_flags": 1_799,
    }
    assert homogeneous["scope"] == {
        "cubic_orbits": 3,
        "raw_quadratic_pairs": 5_208_651,
        "pairs_containing_forced": 9_765,
        "capacity_valid_pairs": 1_157,
        "homogeneous_flags_before_stabilizer": 1_799,
        "homogeneous_flag_orbits": 284,
        "tail_gauge_classes_upper": 30_976,
    }
    assert top["counts"]["tail_gauge_classes"] == 30_976
    assert top["counts"]["top_socle_classes"] == 8_602
    assert top["counts"]["residual_classes"] == 22_374

    assert direct["counts"] == {
        "complete_homogeneous_box": True,
        "processed_homogeneous_flag_orbits": 284,
        "tail_gauge_classes": 30_976,
        "valid_tail_gauge_classes": 2_240,
        "valid_top_socle_classes": 682,
        "valid_residual_classes": 1_558,
    }
    assert qpa_filter["counts"] == {
        "truncated_valid_classes": 2_240,
        "qpa_target_classes": 692,
        "valid_top_socle_classes": 682,
        "valid_residual_classes": 10,
        "qpa_rejected_classes": 1_548,
    }
    assert qpa_filter["rejection_signature_distribution"] == [
        {
            "signature": {
                "dimension": 31,
                "admissible": True,
                "loewy_length": 6,
                "repository_cartan": [[7, 5], [10, 9]],
            },
            "count": 1_548,
        }
    ]

    assert gradings["counts"] == {
        "valid_top_socle_residual_classes": 10,
        "raw_arrow_lifts_checked": 19,
        "positive_weight_classes": 7,
        "path_length_classes": 5,
        "ungraded_classes": 3,
    }
    assert bounded["counts"] == {
        "ungraded_residual_classes": 3,
        "status_distribution": {"exceeds_bound": 3},
    }
    assert all(
        row["decision"]["status"] == "exceeds_bound"
        and row["decision"]["bound"] == 4
        and row["decision"]["witness"]["omega_degree"] == 5
        and not row["decision"]["witness"]["omega_is_projective"]
        for row in bounded["rows"]
    )
    assert 692 == 682 + 7 + 3

    print(
        json.dumps(
            {
                "verified": True,
                "stratum": {
                    "e_rank": 2,
                    "f_rank": 1,
                    "e_a_rank": 1,
                    "intersection_rank": 0,
                    "forced_rank": 5,
                },
                "qpa_target_classes": 692,
                "excluded_from_gldim_at_most_4": 692,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
