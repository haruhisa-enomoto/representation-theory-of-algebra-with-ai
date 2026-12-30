#!/usr/bin/env python3
"""Audit the exact (1,2,0,0,4) profile-D closure."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any


INVARIANT = (1, 2, 0, 0, 4)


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


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--capacity", type=Path, required=True)
parser.add_argument("--homogeneous", type=Path, required=True)
parser.add_argument("--top-socle", type=Path, required=True)
parser.add_argument("--validity", type=Path, required=True)
parser.add_argument("--qpa", type=Path, required=True)
parser.add_argument("--gradings", type=Path, required=True)
parser.add_argument("--bounded", type=Path, required=True)
args = parser.parse_args()

capacity = load(args.capacity)
homogeneous = load(args.homogeneous)
top_socle = load(args.top_socle)
direct = load(args.validity)
qpa = load(args.qpa)
gradings = load(args.gradings)
bounded = load(args.bounded)


# Re-audit the complete three-type input.
assert tuple(capacity["invariant_stratum"]) == INVARIANT
assert capacity["counts"] == {
    "complete_invariant_stratum": True,
    "cubic_orbits": 3,
    "raw_quadratic_pairs": 23_066_883,
    "pairs_whose_universal_space_contains_forced": 46_221,
    "capacity_valid_pairs": 2_469,
    "homogeneous_flags": 6_795,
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
    (4_608, 420, 1_217, 3_135),
    (5_120, 2_520, 35, 525),
    (8_448, 210, 1_217, 3_135),
]

assert tuple(homogeneous["invariant_stratum"]) == INVARIANT
assert homogeneous["scope"] == {
    "cubic_orbits": 3,
    "raw_quadratic_pairs": 23_066_883,
    "pairs_containing_forced": 46_221,
    "capacity_valid_pairs": 2_469,
    "homogeneous_flags_before_stabilizer": 6_795,
    "homogeneous_flag_orbits": 1_018,
    "tail_gauge_classes_upper": 79_840,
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
    (4_608, 420, 96, 489, 37_152),
    (5_120, 2_520, 16, 279, 22_976),
    (8_448, 210, 192, 250, 19_712),
]


# The preliminary top-socle test partitions every tail-gauge class.
assert tuple(top_socle["invariant_stratum"]) == INVARIANT
assert top_socle["counts"] == {
    "homogeneous_flag_orbits": 1_018,
    "tail_gauge_classes": 79_840,
    "top_socle_classes": 27_188,
    "residual_classes": 52_652,
    "arrow_lift_representatives": 880_384,
    "top_socle_arrow_lift_representatives": 152_056,
    "top_side_mask_distribution": {
        "1": 4_620,
        "8": 21_028,
        "9": 1_540,
    },
    "maximum_top_test_dimensions": [2, 0, 0, 2],
}
assert len(top_socle["rows"]) == 1_018
assert aggregate(
    top_socle["rows"],
    "tail_gauge_classes",
    "top_socle_classes",
    "residual_classes",
) == {
    4_608: (489, 37_152, 11_676, 25_476),
    5_120: (279, 22_976, 9_334, 13_642),
    8_448: (250, 19_712, 6_178, 13_534),
}


# Exact maintained ideals inspect the complete 79,840-class box.
assert tuple(direct["invariant_stratum"]) == INVARIANT
assert direct["counts"] == {
    "complete_homogeneous_box": True,
    "processed_homogeneous_flag_orbits": 1_018,
    "tail_gauge_classes": 79_840,
    "valid_tail_gauge_classes": 5_020,
    "valid_top_socle_classes": 1_870,
    "valid_residual_classes": 3_150,
}
assert len(direct["rows"]) == 1_018
assert Counter(
    int(row["tail_gauge_classes"]) for row in direct["rows"]
) == {32: 211, 64: 472, 128: 335}
assert Counter(
    int(row["zero_tail_quotient_dimension"]) for row in direct["rows"]
) == {31: 856, 34: 162}
assert aggregate(
    direct["rows"],
    "tail_gauge_classes",
    "valid_tail_gauge_classes",
    "valid_top_socle_classes",
    "valid_residual_classes",
) == {
    4_608: (489, 37_152, 2_694, 780, 1_914),
    5_120: (279, 22_976, 838, 694, 144),
    8_448: (250, 19_712, 1_488, 396, 1_092),
}


# Untruncated QPA accepts every top-socle survivor and ten residuals.
assert tuple(qpa["invariant_stratum"]) == INVARIANT
assert qpa["engine"]["package"] == "qpa"
assert qpa["engine"]["version"] == "0.1.0"
assert qpa["engine"]["field"] == "GF(2)"
assert qpa["counts"] == {
    "truncated_valid_classes": 5_020,
    "qpa_target_classes": 1_880,
    "valid_top_socle_classes": 1_870,
    "valid_residual_classes": 10,
    "qpa_rejected_classes": 3_140,
}
assert qpa["rejection_signature_distribution"] == [
    {
        "signature": {
            "admissible": True,
            "dimension": 31,
            "loewy_length": 6,
            "repository_cartan": [[7, 5], [10, 9]],
        },
        "count": 3_140,
    }
]
assert len(qpa["rows"]) == 1_018
assert aggregate(
    qpa["rows"],
    "truncated_valid_classes",
    "valid_tail_gauge_classes",
    "valid_top_socle_classes",
    "valid_residual_classes",
) == {
    4_608: (489, 2_694, 786, 780, 6),
    5_120: (279, 838, 694, 694, 0),
    8_448: (250, 1_488, 400, 396, 4),
}
residual_keys = [
    (int(row["flag_index"]), int(row["q"]), int(tail))
    for row in qpa["rows"]
    for tail in row["valid_residual_class_representatives"]
]
assert residual_keys == [
    (481, 4_608, 0),
    (482, 4_608, 0),
    (483, 4_608, 0),
    (487, 4_608, 0),
    (488, 4_608, 0),
    (489, 4_608, 0),
    (1_015, 8_448, 0),
    (1_016, 8_448, 0),
    (1_017, 8_448, 0),
    (1_018, 8_448, 0),
]


# Every genuine residual is zero-tail and hence path-length graded.
assert tuple(gradings["invariant_stratum"]) == INVARIANT
assert gradings["counts"] == {
    "valid_top_socle_residual_classes": 10,
    "raw_arrow_lifts_checked": 10,
    "positive_weight_classes": 10,
    "path_length_classes": 10,
}
grading_keys = [
    (
        int(row["flag_index"]),
        int(row["q"]),
        int(row["canonical_tail_bits"]),
    )
    for row in gradings["witnesses"]
]
assert grading_keys == residual_keys
assert gradings["ungraded"] == []
assert all(
    int(row["positive_weight_witness"]["tail_bits"]) == 0
    and row["positive_weight_witness"]["positive_integral_weight"]
    == [1, 1, 1, 1, 1, 1]
    for row in gradings["witnesses"]
)


# Structural closure leaves no class for the bounded right-resolution gate.
assert tuple(bounded["invariant_stratum"]) == INVARIANT
assert bounded["bound"] == 4
assert bounded["engine"]["package"] == "qpa-rust"
assert bounded["engine"]["version"] == "0.1.0"
assert bounded["engine"]["coefficient_field"] == "GF(2)"
assert bounded["engine"]["module_side"] == "right"
assert bounded["counts"] == {
    "qpa_target_residual_classes": 10,
    "positive_weight_classes": 10,
    "bounded_resolution_classes": 0,
    "status_distribution": {},
}
assert bounded["rows"] == []


# Three more cubic types close permanently from the exact 247/252 boundary.
assert 247 + capacity["counts"]["cubic_orbits"] == 250
assert 252 - 250 == 2

print(
    "verified: all 79,840 tails and 5,020 exact survivors audited; "
    "1,870 target classes are top-socle and all 10 target residuals are "
    "path-length graded; profile D is permanently closed through 250/252"
)
