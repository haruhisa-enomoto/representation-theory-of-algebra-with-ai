#!/usr/bin/env python3
"""Audit the exact (1,1,1,0,3) profile-D gldim<=4 closure."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any


INVARIANT = (1, 1, 1, 0, 3)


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
    "pairs_whose_universal_space_contains_forced": 100_905,
    "capacity_valid_pairs": 1_505,
    "homogeneous_flags": 5_615,
}
assert tuple(homogeneous["invariant_stratum"]) == INVARIANT
assert homogeneous["scope"] == {
    "cubic_orbits": 1,
    "raw_quadratic_pairs": 31_499_937,
    "pairs_containing_forced": 100_905,
    "capacity_valid_pairs": 1_505,
    "homogeneous_flags_before_stabilizer": 5_615,
    "homogeneous_flag_orbits": 510,
    "tail_gauge_classes_upper": 47_936,
}
assert len(homogeneous["rows"]) == 1
assert homogeneous["rows"][0]["q"] == 256
assert homogeneous["rows"][0]["cubic_orbit_size"] == 210
assert homogeneous["rows"][0]["q_stabilizer_order"] == 192
assert len(homogeneous["rows"][0]["representatives"]) == 510


# The preliminary top-socle test partitions every tail-gauge class.
assert tuple(top_socle["invariant_stratum"]) == INVARIANT
assert top_socle["counts"] == {
    "homogeneous_flag_orbits": 510,
    "tail_gauge_classes": 47_936,
    "top_socle_classes": 15_816,
    "residual_classes": 32_120,
    "arrow_lift_representatives": 446_208,
    "top_socle_arrow_lift_representatives": 72_984,
    "top_side_mask_distribution": {
        "1": 2_424,
        "8": 12_584,
        "9": 808,
    },
    "maximum_top_test_dimensions": [2, 0, 0, 2],
}
assert len(top_socle["rows"]) == 510


# Exact maintained ideals inspect the complete 47,936-class box.
assert tuple(direct["invariant_stratum"]) == INVARIANT
assert direct["counts"] == {
    "complete_homogeneous_box": True,
    "processed_homogeneous_flag_orbits": 510,
    "tail_gauge_classes": 47_936,
    "valid_tail_gauge_classes": 4_018,
    "valid_top_socle_classes": 980,
    "valid_residual_classes": 3_038,
}
assert len(direct["rows"]) == 510
assert Counter(
    int(row["tail_gauge_classes"]) for row in direct["rows"]
) == {16: 10, 32: 101, 64: 186, 128: 171, 256: 42}
assert sum(
    int(row["tail_gauge_classes"]) for row in direct["rows"]
) == 47_936
assert sum(
    int(row["valid_tail_gauge_classes"]) for row in direct["rows"]
) == 4_018
assert sum(
    int(row["valid_top_socle_classes"]) for row in direct["rows"]
) == 980
assert sum(
    int(row["valid_residual_classes"]) for row in direct["rows"]
) == 3_038


# QPA accepts every top-socle survivor, rejects 3,032 residuals for the
# alternate Cartan profile, and leaves precisely six target residuals.
assert tuple(qpa["invariant_stratum"]) == INVARIANT
assert qpa["engine"]["package"] == "qpa"
assert qpa["engine"]["version"] == "0.1.0"
assert qpa["engine"]["field"] == "GF(2)"
assert qpa["counts"] == {
    "truncated_valid_classes": 4_018,
    "qpa_target_classes": 986,
    "valid_top_socle_classes": 980,
    "valid_residual_classes": 6,
    "qpa_rejected_classes": 3_032,
}
alternate_signature = {
    "admissible": True,
    "dimension": 31,
    "loewy_length": 6,
    "repository_cartan": [[7, 5], [10, 9]],
}
assert qpa["rejection_signature_distribution"] == [
    {"signature": alternate_signature, "count": 3_032}
]
assert len(qpa["rows"]) == 510
assert sum(len(row["rejected_classes"]) for row in qpa["rows"]) == 3_032
assert direct["counts"]["valid_residual_classes"] == (
    qpa["counts"]["valid_residual_classes"]
    + qpa["counts"]["qpa_rejected_classes"]
)
residual_keys = [
    (int(row["flag_index"]), int(row["q"]), int(tail))
    for row in qpa["rows"]
    for tail in row["valid_residual_class_representatives"]
]
assert residual_keys == [
    (505, 256, 0),
    (505, 256, 4),
    (506, 256, 0),
    (506, 256, 4),
    (509, 256, 0),
    (510, 256, 0),
]


# Every genuine residual has a nonzero, nonprojective right Omega^5.
assert tuple(bounded["invariant_stratum"]) == INVARIANT
assert bounded["bound"] == 4
assert bounded["engine"]["package"] == "qpa-rust"
assert bounded["engine"]["version"] == "0.1.0"
assert bounded["engine"]["coefficient_field"] == "GF(2)"
assert bounded["engine"]["module_side"] == "right"
assert bounded["counts"] == {
    "qpa_target_residual_classes": 6,
    "status_distribution": {"exceeds_bound": 6},
}
assert [
    (int(row["flag_index"]), int(row["q"]), int(row["tail_bits"]))
    for row in bounded["rows"]
] == residual_keys
assert Counter(
    tuple(row["decision"]["witness"]["omega_dimension_vector"])
    for row in bounded["rows"]
) == {(111, 206): 3, (171, 316): 3}
assert all(
    row["decision"]["status"] == "exceeds_bound"
    and row["decision"]["bound"] == 4
    and row["decision"]["witness"]["simple_index"] == 0
    and row["decision"]["witness"]["omega_degree"] == 5
    and row["decision"]["witness"]["omega_is_projective"] is False
    and row["decision"]["witness"][
        "projective_dimension_lower_bound"
    ]
    == 5
    for row in bounded["rows"]
)


# One more cubic type closes from the exact 245/252 boundary.
assert 245 + capacity["counts"]["cubic_orbits"] == 246
assert 252 - 246 == 6

print(
    "verified: all 47,936 tails and 4,018 exact survivors audited; "
    "980 target classes are top-socle and 6 residuals have right pd >= 5; "
    "profile D is closed through 246/252 for gldim <= 4"
)
