#!/usr/bin/env python3
"""Audit the exact (1,1,1,1,2) profile-D gldim<=4 closure."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any


INVARIANT = (1, 1, 1, 1, 2)


def load(path: Path) -> dict[str, Any]:
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)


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
direct = load(args.validity)
qpa = load(args.qpa)
bounded = load(args.bounded)


# Re-audit the complete one-type input.
assert tuple(capacity["invariant_stratum"]) == INVARIANT
assert capacity["counts"] == {
    "complete_invariant_stratum": True,
    "cubic_orbits": 1,
    "raw_quadratic_pairs": 31_499_937,
    "pairs_whose_universal_space_contains_forced": 7_688_961,
    "capacity_valid_pairs": 19_705,
    "homogeneous_flags": 100_863,
}
assert tuple(homogeneous["invariant_stratum"]) == INVARIANT
assert homogeneous["scope"] == {
    "cubic_orbits": 1,
    "raw_quadratic_pairs": 31_499_937,
    "pairs_containing_forced": 7_688_961,
    "capacity_valid_pairs": 19_705,
    "homogeneous_flags_before_stabilizer": 100_863,
    "homogeneous_flag_orbits": 714,
    "tail_gauge_classes_upper": 68_448,
}
assert len(homogeneous["rows"]) == 1
assert homogeneous["rows"][0]["q"] == 512
assert homogeneous["rows"][0]["cubic_orbit_size"] == 15
assert homogeneous["rows"][0]["q_stabilizer_order"] == 2_688
assert len(homogeneous["rows"][0]["representatives"]) == 714


# The preliminary top-socle test partitions every tail-gauge class.
assert tuple(top_socle["invariant_stratum"]) == INVARIANT
assert top_socle["counts"] == {
    "homogeneous_flag_orbits": 714,
    "tail_gauge_classes": 68_448,
    "top_socle_classes": 22_826,
    "residual_classes": 45_622,
    "arrow_lift_representatives": 628_992,
    "top_socle_arrow_lift_representatives": 105_576,
    "top_side_mask_distribution": {
        "1": 3_582,
        "8": 18_050,
        "9": 1_194,
    },
    "maximum_top_test_dimensions": [2, 0, 0, 2],
}
assert len(top_socle["rows"]) == 714


# Exact maintained ideals inspect the complete 68,448-class box.
assert tuple(direct["invariant_stratum"]) == INVARIANT
assert direct["counts"] == {
    "complete_homogeneous_box": True,
    "processed_homogeneous_flag_orbits": 714,
    "tail_gauge_classes": 68_448,
    "valid_tail_gauge_classes": 18_288,
    "valid_top_socle_classes": 7_064,
    "valid_residual_classes": 11_224,
}
assert len(direct["rows"]) == 714
assert Counter(
    int(row["tail_gauge_classes"]) for row in direct["rows"]
) == {32: 105, 64: 273, 128: 300, 256: 36}
assert Counter(
    (
        int(row["tail_gauge_classes"]),
        int(row["zero_tail_quotient_dimension"]),
    )
    for row in direct["rows"]
) == {
    (32, 32): 49,
    (32, 35): 56,
    (64, 32): 208,
    (64, 35): 65,
    (128, 32): 144,
    (128, 35): 156,
    (256, 32): 8,
    (256, 35): 28,
}
assert sum(
    int(row["tail_gauge_classes"]) for row in direct["rows"]
) == 68_448
assert sum(
    int(row["valid_tail_gauge_classes"]) for row in direct["rows"]
) == 18_288
assert sum(
    int(row["valid_top_socle_classes"]) for row in direct["rows"]
) == 7_064
assert sum(
    int(row["valid_residual_classes"]) for row in direct["rows"]
) == 11_224


# Untruncated QPA accepts only two target-profile classes, both top-socle.
assert tuple(qpa["invariant_stratum"]) == INVARIANT
assert qpa["engine"]["package"] == "qpa"
assert qpa["engine"]["version"] == "0.1.0"
assert qpa["engine"]["field"] == "GF(2)"
assert qpa["counts"] == {
    "truncated_valid_classes": 18_288,
    "qpa_target_classes": 2,
    "valid_top_socle_classes": 2,
    "qpa_rejected_classes": 18_286,
}
assert int(qpa["counts"].get("valid_residual_classes", 0)) == 0
assert qpa["rejection_signature_distribution"] == [
    {
        "signature": {
            "admissible": False,
            "dimension": None,
            "loewy_length": None,
            "repository_cartan": None,
        },
        "count": 1_653,
    },
    {
        "signature": {
            "admissible": True,
            "dimension": 31,
            "loewy_length": 6,
            "repository_cartan": [[6, 6], [10, 9]],
        },
        "count": 2_325,
    },
    {
        "signature": {
            "admissible": True,
            "dimension": 31,
            "loewy_length": 6,
            "repository_cartan": [[7, 6], [9, 9]],
        },
        "count": 11_064,
    },
    {
        "signature": {
            "admissible": True,
            "dimension": 32,
            "loewy_length": 7,
            "repository_cartan": [[6, 6], [10, 10]],
        },
        "count": 3_169,
    },
    {
        "signature": {
            "admissible": True,
            "dimension": 32,
            "loewy_length": 7,
            "repository_cartan": [[7, 6], [10, 9]],
        },
        "count": 75,
    },
]
assert len(qpa["rows"]) == 714
target_keys = [
    (int(row["flag_index"]), int(row["q"]), int(tail))
    for row in qpa["rows"]
    for tail in row["valid_class_representatives"]
]
assert target_keys == [(24, 512, 128), (27, 512, 128)]
assert all(
    not row["valid_residual_class_representatives"]
    for row in qpa["rows"]
)


# The bounded-resolution input is exactly empty: every genuine target class
# was already closed permanently by the top-socle obstruction.
assert tuple(bounded["invariant_stratum"]) == INVARIANT
assert bounded["bound"] == 4
assert bounded["engine"]["package"] == "qpa-rust"
assert bounded["engine"]["version"] == "0.1.0"
assert bounded["engine"]["coefficient_field"] == "GF(2)"
assert bounded["engine"]["module_side"] == "right"
assert bounded["counts"] == {
    "qpa_target_residual_classes": 0,
    "status_distribution": {},
}
assert bounded["rows"] == []


# One more cubic type closes from the exact 246/252 boundary.
assert 246 + capacity["counts"]["cubic_orbits"] == 247
assert 252 - 247 == 5

print(
    "verified: all 68,448 tails and 18,288 exact survivors audited; "
    "the only 2 target classes are top-socle and no bounded-resolution "
    "residual remains; profile D is closed through 247/252 for gldim <= 4"
)
