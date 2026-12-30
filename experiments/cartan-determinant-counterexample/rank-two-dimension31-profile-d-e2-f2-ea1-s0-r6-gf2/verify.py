#!/usr/bin/env python3
"""Audit the exact (2,2,1,0,6) profile-D gldim<=4 closure."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any


INVARIANT = (2, 2, 1, 0, 6)


def load(path: Path) -> dict[str, Any]:
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--capacity", type=Path, required=True)
    parser.add_argument("--homogeneous", type=Path, required=True)
    parser.add_argument("--top-socle", type=Path, required=True)
    parser.add_argument("--validity", type=Path, required=True)
    parser.add_argument("--qpa", type=Path, required=True)
    parser.add_argument("--bounded", type=Path, required=True)
    args = parser.parse_args()

    capacity = load(args.capacity)
    homogeneous = load(args.homogeneous)
    top_socle = load(args.top_socle)
    validity = load(args.validity)
    qpa = load(args.qpa)
    bounded = load(args.bounded)

    assert tuple(capacity["invariant_stratum"]) == INVARIANT
    assert capacity["counts"] == {
        "complete_invariant_stratum": True,
        "cubic_orbits": 15,
        "raw_quadratic_pairs": 6_357_015,
        "pairs_whose_universal_space_contains_forced": 3_357,
        "capacity_valid_pairs": 1_291,
        "homogeneous_flags": 1_653,
    }
    assert tuple(homogeneous["invariant_stratum"]) == INVARIANT
    assert homogeneous["scope"] == {
        "cubic_orbits": 15,
        "raw_quadratic_pairs": 6_357_015,
        "pairs_containing_forced": 3_357,
        "capacity_valid_pairs": 1_291,
        "homogeneous_flags_before_stabilizer": 1_653,
        "homogeneous_flag_orbits": 366,
        "tail_gauge_classes_upper": 28_496,
    }
    assert len(homogeneous["rows"]) == 15
    assert sum(
        len(row["representatives"]) for row in homogeneous["rows"]
    ) == 366

    assert tuple(top_socle["invariant_stratum"]) == INVARIANT
    assert top_socle["counts"] == {
        "homogeneous_flag_orbits": 366,
        "tail_gauge_classes": 28_496,
        "top_socle_classes": 8_494,
        "residual_classes": 20_002,
        "arrow_lift_representatives": 242_688,
        "top_socle_arrow_lift_representatives": 35_616,
        "top_side_mask_distribution": {"1": 1_104, "8": 7_022, "9": 368},
        "maximum_top_test_dimensions": [2, 0, 0, 2],
    }
    assert len(top_socle["rows"]) == 366

    assert tuple(validity["invariant_stratum"]) == INVARIANT
    assert validity["counts"] == {
        "complete_homogeneous_box": True,
        "processed_homogeneous_flag_orbits": 366,
        "tail_gauge_classes": 28_496,
        "valid_tail_gauge_classes": 1_368,
        "valid_top_socle_classes": 735,
        "valid_residual_classes": 633,
    }
    assert len(validity["rows"]) == 366
    assert Counter(
        (
            row["tail_gauge_classes"],
            row["valid_tail_gauge_classes"],
            row["valid_top_socle_classes"],
            row["valid_residual_classes"],
            row["zero_tail_quotient_dimension"],
        )
        for row in validity["rows"]
    ) == {
        (16, 1, 1, 0, 31): 19,
        (32, 1, 0, 1, 31): 9,
        (32, 1, 1, 0, 31): 72,
        (32, 2, 2, 0, 31): 72,
        (64, 2, 2, 0, 31): 24,
        (128, 2, 2, 0, 31): 70,
        (128, 4, 4, 0, 31): 78,
        (128, 24, 0, 24, 34): 8,
        (128, 28, 0, 28, 34): 6,
        (128, 32, 0, 32, 34): 6,
        (128, 36, 0, 36, 34): 2,
    }

    assert tuple(qpa["invariant_stratum"]) == INVARIANT
    assert qpa["engine"]["package"] == "qpa"
    assert qpa["engine"]["version"] == "0.1.0"
    assert qpa["engine"]["field"] == "GF(2)"
    assert qpa["counts"] == {
        "truncated_valid_classes": 1_368,
        "qpa_target_classes": 744,
        "valid_top_socle_classes": 735,
        "valid_residual_classes": 9,
        "qpa_rejected_classes": 624,
    }
    alternate_signature = {
        "admissible": True,
        "dimension": 31,
        "loewy_length": 6,
        "repository_cartan": [[7, 5], [10, 9]],
    }
    assert qpa["rejection_signature_distribution"] == [
        {"signature": alternate_signature, "count": 624}
    ]
    assert len(qpa["rows"]) == 366
    assert sum(
        len(row["rejected_classes"]) for row in qpa["rows"]
    ) == 624
    residual_keys = [
        (int(row["flag_index"]), int(row["q"]), int(tail))
        for row in qpa["rows"]
        for tail in row["valid_residual_class_representatives"]
    ]
    assert residual_keys == [
        (110, 271_360, 0),
        (111, 271_360, 0),
        (112, 271_360, 0),
        (220, 279_040, 0),
        (221, 279_040, 0),
        (222, 279_040, 0),
        (349, 287_232, 0),
        (350, 287_232, 0),
        (351, 287_232, 0),
    ]

    assert tuple(bounded["invariant_stratum"]) == INVARIANT
    assert bounded["bound"] == 4
    assert bounded["engine"]["package"] == "qpa-rust"
    assert bounded["engine"]["coefficient_field"] == "GF(2)"
    assert bounded["engine"]["module_side"] == "right"
    assert bounded["counts"] == {
        "qpa_target_residual_classes": 9,
        "status_distribution": {"exceeds_bound": 9},
    }
    assert [
        (int(row["flag_index"]), int(row["q"]), int(row["tail_bits"]))
        for row in bounded["rows"]
    ] == residual_keys
    assert Counter(
        tuple(row["decision"]["witness"]["omega_dimension_vector"])
        for row in bounded["rows"]
    ) == {(111, 206): 6, (171, 316): 3}
    assert all(
        row["decision"]["status"] == "exceeds_bound"
        and row["decision"]["bound"] == 4
        and row["decision"]["witness"]["simple_index"] == 0
        and row["decision"]["witness"]["omega_degree"] == 5
        and row["decision"]["witness"]["omega_is_projective"] is False
        and row["decision"]["witness"]["projective_dimension_lower_bound"] == 5
        for row in bounded["rows"]
    )

    assert 230 + capacity["counts"]["cubic_orbits"] == 245
    assert 252 - 245 == 7
    print(
        "verified: all 28,496 tails and 1,368 exact survivors audited; "
        "735 target classes are top-socle and 9 residuals have right pd >= 5; "
        "profile D is closed through 245/252 for gldim <= 4"
    )


if __name__ == "__main__":
    main()
