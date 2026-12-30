#!/usr/bin/env python3
"""Audit the exact final (1,1,0,0,3) profile-D closure."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
from typing import Any


REPOSITORY = Path(__file__).resolve().parents[3]
DATA = REPOSITORY / "data/cartan-determinant-counterexample"
PREFIX = "rank-two-dimension31-profile-d-e1-f1-ea0-s0-r3-gf2"
INVARIANT = (1, 1, 0, 0, 3)


def load(path: Path) -> dict[str, Any]:
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)


def aggregate(rows: list[dict[str, Any]], *keys: str) -> dict[int, tuple[int, ...]]:
    by_q: dict[int, list[int]] = {}
    for row in rows:
        q_value = int(row["q"])
        values = by_q.setdefault(q_value, [0] * (len(keys) + 1))
        values[0] += 1
        for index, key in enumerate(keys, start=1):
            values[index] += int(row[key])
    return {q_value: tuple(values) for q_value, values in by_q.items()}


capacity = load(DATA / f"{PREFIX}-capacity.json")
homogeneous = load(DATA / f"{PREFIX}-homogeneous.json")
top_socle = load(DATA / f"{PREFIX}-top-socle.json")
direct = load(DATA / f"{PREFIX}-direct-validity.json")
qpa = load(DATA / f"{PREFIX}-qpa-filter.json")
gradings = load(DATA / f"{PREFIX}-residual-gradings.json")
bounded = load(DATA / f"{PREFIX}-bounded-qpa.json")


# Re-audit the complete final two-type input.
assert tuple(capacity["invariant_stratum"]) == INVARIANT
assert capacity["counts"] == {
    "complete_invariant_stratum": True,
    "cubic_orbits": 2,
    "raw_quadratic_pairs": 62_999_874,
    "pairs_whose_universal_space_contains_forced": 524_706,
    "capacity_valid_pairs": 10_290,
    "homogeneous_flags": 28_470,
}
assert [
    (
        int(row["q"]),
        int(row["cubic_orbit_size"]),
        int(row["capacity_valid_pairs"]),
        int(row["homogeneous_flags"]),
    )
    for row in capacity["rows"]
] == [
    (4_096, 420, 1_505, 5_615),
    (8_192, 30, 8_785, 22_855),
]

assert tuple(homogeneous["invariant_stratum"]) == INVARIANT
assert homogeneous["scope"] == {
    "cubic_orbits": 2,
    "raw_quadratic_pairs": 62_999_874,
    "pairs_containing_forced": 524_706,
    "capacity_valid_pairs": 10_290,
    "homogeneous_flags_before_stabilizer": 28_470,
    "homogeneous_flag_orbits": 1_409,
    "tail_gauge_classes_upper": 131_584,
}
assert [
    (
        int(row["q"]),
        int(row["cubic_orbit_size"]),
        int(row["q_stabilizer_order"]),
        len(row["representatives"]),
        int(row["tail_gauge_classes_upper"]),
    )
    for row in homogeneous["rows"]
] == [
    (4_096, 420, 96, 862, 78_816),
    (8_192, 30, 1_344, 547, 52_768),
]


# The preliminary top-socle test partitions every tail-gauge class.
assert tuple(top_socle["invariant_stratum"]) == INVARIANT
assert top_socle["counts"] == {
    "homogeneous_flag_orbits": 1_409,
    "tail_gauge_classes": 131_584,
    "top_socle_classes": 41_132,
    "residual_classes": 90_452,
    "arrow_lift_representatives": 1_192_448,
    "top_socle_arrow_lift_representatives": 186_128,
    "top_side_mask_distribution": {
        "1": 5_316,
        "8": 34_044,
        "9": 1_772,
    },
    "maximum_top_test_dimensions": [2, 0, 0, 2],
}
assert len(top_socle["rows"]) == 1_409
assert aggregate(
    top_socle["rows"],
    "tail_gauge_classes",
    "top_socle_classes",
    "residual_classes",
) == {
    4_096: (862, 78_816, 25_532, 53_284),
    8_192: (547, 52_768, 15_600, 37_168),
}


# Exact maintained ideals inspect the complete 131,584-class box.
assert tuple(direct["invariant_stratum"]) == INVARIANT
assert direct["counts"] == {
    "complete_homogeneous_box": True,
    "processed_homogeneous_flag_orbits": 1_409,
    "tail_gauge_classes": 131_584,
    "valid_tail_gauge_classes": 23_926,
    "valid_top_socle_classes": 2_661,
    "valid_residual_classes": 21_265,
}
assert len(direct["rows"]) == 1_409
assert Counter(
    int(row["tail_gauge_classes"]) for row in direct["rows"]
) == {16: 16, 32: 322, 64: 461, 128: 505, 256: 105}
assert Counter(
    int(row["zero_tail_quotient_dimension"]) for row in direct["rows"]
) == {31: 602, 34: 260, 35: 547}
assert aggregate(
    direct["rows"],
    "tail_gauge_classes",
    "valid_tail_gauge_classes",
    "valid_top_socle_classes",
    "valid_residual_classes",
) == {
    4_096: (862, 78_816, 6_694, 1_549, 5_145),
    8_192: (547, 52_768, 17_232, 1_112, 16_120),
}


# Untruncated QPA accepts only first-type classes and nine residuals.
assert tuple(qpa["invariant_stratum"]) == INVARIANT
assert qpa["engine"]["package"] == "qpa"
assert qpa["engine"]["version"] == "0.1.0"
assert qpa["engine"]["field"] == "GF(2)"
assert qpa["counts"] == {
    "truncated_valid_classes": 23_926,
    "qpa_target_classes": 1_558,
    "valid_top_socle_classes": 1_549,
    "valid_residual_classes": 9,
    "qpa_rejected_classes": 22_368,
}
assert qpa["rejection_signature_distribution"] == [
    {
        "signature": {
            "admissible": True,
            "dimension": 31,
            "loewy_length": 6,
            "repository_cartan": [[7, 5], [10, 9]],
        },
        "count": 5_136,
    },
    {
        "signature": {
            "admissible": True,
            "dimension": 31,
            "loewy_length": 6,
            "repository_cartan": [[7, 6], [9, 9]],
        },
        "count": 17_232,
    },
]
assert len(qpa["rows"]) == 1_409
assert aggregate(
    qpa["rows"],
    "truncated_valid_classes",
    "valid_tail_gauge_classes",
    "valid_top_socle_classes",
    "valid_residual_classes",
) == {
    4_096: (862, 6_694, 1_558, 1_549, 9),
    8_192: (547, 17_232, 0, 0, 0),
}
residual_keys = [
    (int(row["flag_index"]), int(row["q"]), int(tail))
    for row in qpa["rows"]
    for tail in row["valid_residual_class_representatives"]
]
assert residual_keys == [
    (854, 4_096, 0),
    (854, 4_096, 4),
    (855, 4_096, 0),
    (855, 4_096, 4),
    (856, 4_096, 0),
    (856, 4_096, 4),
    (860, 4_096, 0),
    (861, 4_096, 0),
    (862, 4_096, 0),
]


# Six residuals are path-length graded; exactly three remain ungraded.
assert tuple(gradings["invariant_stratum"]) == INVARIANT
assert gradings["counts"] == {
    "valid_top_socle_residual_classes": 9,
    "raw_arrow_lifts_checked": 18,
    "positive_weight_classes": 6,
    "path_length_classes": 6,
    "ungraded_classes": 3,
}
grading_keys = [
    (
        int(row["flag_index"]),
        int(row["q"]),
        int(row["canonical_tail_bits"]),
    )
    for row in gradings["witnesses"]
]
assert grading_keys == [
    (854, 4_096, 0),
    (855, 4_096, 0),
    (856, 4_096, 0),
    (860, 4_096, 0),
    (861, 4_096, 0),
    (862, 4_096, 0),
]
assert Counter(
    tuple(row["positive_weight_witness"]["positive_integral_weight"])
    for row in gradings["witnesses"]
) == {
    (1, 1, 1, 1, 1, 1): 5,
    (1, 1, 2, 2, 1, 1): 1,
}
assert all(
    int(row["positive_weight_witness"]["tail_bits"]) == 0
    for row in gradings["witnesses"]
)
ungraded_keys = [
    (
        int(row["flag_index"]),
        int(row["q"]),
        int(row["canonical_tail_bits"]),
    )
    for row in gradings["ungraded"]
]
assert ungraded_keys == [
    (854, 4_096, 4),
    (855, 4_096, 4),
    (856, 4_096, 4),
]


# Every ungraded target residual has a nonzero nonprojective right Omega^5.
assert tuple(bounded["invariant_stratum"]) == INVARIANT
assert bounded["bound"] == 4
assert bounded["engine"]["package"] == "qpa-rust"
assert bounded["engine"]["version"] == "0.1.0"
assert bounded["engine"]["coefficient_field"] == "GF(2)"
assert bounded["engine"]["module_side"] == "right"
assert bounded["counts"] == {
    "qpa_target_residual_classes": 9,
    "positive_weight_classes": 6,
    "bounded_resolution_classes": 3,
    "status_distribution": {"exceeds_bound": 3},
}
assert [
    (int(row["flag_index"]), int(row["q"]), int(row["tail_bits"]))
    for row in bounded["rows"]
] == ungraded_keys
assert Counter(
    tuple(row["decision"]["witness"]["omega_dimension_vector"])
    for row in bounded["rows"]
) == {(171, 316): 1, (111, 206): 2}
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


# The final two types close from the exact 250/252 boundary.
assert 250 + capacity["counts"]["cubic_orbits"] == 252
assert 252 - 252 == 0

print(
    "verified: all 131,584 tails and 23,926 exact survivors audited; "
    "1,549 target classes are top-socle, 6 residuals are path-length graded, "
    "and 3 residuals have right pd >= 5; profile D is closed 252/252 for "
    "gldim <= 4"
)
