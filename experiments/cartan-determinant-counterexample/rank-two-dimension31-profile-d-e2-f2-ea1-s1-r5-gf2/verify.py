#!/usr/bin/env python3
"""Cross-check the finite artifacts for the e2/f2/e_a1/s1/r5 stratum."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "data/cartan-determinant-counterexample"
PREFIX = "rank-two-dimension31-profile-d-e2-f2-ea1-s1-r5-gf2"


def load(name: str) -> dict[str, object]:
    return json.loads((DATA / f"{PREFIX}-{name}").read_text())


def main() -> None:
    capacity = load("capacity.json")
    homogeneous = load("homogeneous.json")
    top = load("top-socle.json")
    direct = load("direct-validity.json")
    qpa_filter = load("qpa-filter.json")
    gradings = load("residual-gradings.json")

    expected_stratum = [2, 2, 1, 1, 5]
    assert all(
        row["invariant_stratum"] == expected_stratum
        for row in (
            capacity,
            homogeneous,
            top,
            direct,
            qpa_filter,
            gradings,
        )
    )
    assert capacity["counts"] == {
        "complete_invariant_stratum": True,
        "cubic_orbits": 8,
        "raw_quadratic_pairs": 3_390_408,
        "pairs_whose_universal_space_contains_forced": 6_076,
        "capacity_valid_pairs": 2_140,
        "homogeneous_flags": 3_856,
    }
    assert homogeneous["scope"] == {
        "cubic_orbits": 8,
        "raw_quadratic_pairs": 3_390_408,
        "pairs_containing_forced": 6_076,
        "capacity_valid_pairs": 2_140,
        "homogeneous_flags_before_stabilizer": 3_856,
        "homogeneous_flag_orbits": 879,
        "tail_gauge_classes_upper": 63_664,
    }
    assert top["counts"]["tail_gauge_classes"] == 63_664
    assert top["counts"]["top_socle_classes"] == 19_048
    assert top["counts"]["residual_classes"] == 44_616

    assert direct["counts"] == {
        "complete_homogeneous_box": True,
        "processed_homogeneous_flag_orbits": 879,
        "tail_gauge_classes": 63_664,
        "valid_tail_gauge_classes": 3_652,
        "valid_top_socle_classes": 1_453,
        "valid_residual_classes": 2_199,
    }
    assert qpa_filter["counts"] == {
        "truncated_valid_classes": 3_652,
        "qpa_target_classes": 1_468,
        "valid_top_socle_classes": 1_453,
        "valid_residual_classes": 15,
        "qpa_rejected_classes": 2_184,
    }
    assert qpa_filter["rejection_signature_distribution"] == [
        {
            "signature": {
                "dimension": 31,
                "admissible": True,
                "loewy_length": 6,
                "repository_cartan": [[7, 5], [10, 9]],
            },
            "count": 2_184,
        }
    ]
    assert gradings["counts"] == {
        "valid_top_socle_residual_classes": 15,
        "raw_arrow_lifts_checked": 15,
        "positive_weight_classes": 15,
        "path_length_classes": 15,
    }
    assert len(gradings["witnesses"]) == 15
    assert all(
        witness["positive_weight_witness"]["tail_bits"] == 0
        and all(
            value > 0
            for value in witness["positive_weight_witness"][
                "positive_integral_weight"
            ]
        )
        for witness in gradings["witnesses"]
    )
    assert not gradings["ungraded"]
    assert 1_468 == 1_453 + 15

    print(
        json.dumps(
            {
                "verified": True,
                "stratum": {
                    "e_rank": 2,
                    "f_rank": 2,
                    "e_a_rank": 1,
                    "intersection_rank": 1,
                    "forced_rank": 5,
                },
                "qpa_target_classes": 1_468,
                "infinite_global_dimension_classes": 1_468,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
