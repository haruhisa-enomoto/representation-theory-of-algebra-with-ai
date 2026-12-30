#!/usr/bin/env python3
"""Audit the profile-D dimension-31 e2/f3/e_a0/s0/r7 artifacts."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "data/cartan-determinant-counterexample"
PREFIX = "rank-two-dimension31-profile-d-e2-f3-ea0-s0-r7-gf2"
SELECTED = (2, 3, 0, 0, 7)
TAIL_SIGNATURE = {
    "minimal_relation_counts": [[0, 0], [4, 2], [1, 11]],
    "tail_slots": 10,
    "arrow_lift_gauge_rank": 5,
    "tail_quotient_dimension": 5,
    "count": 1,
}


def load(name: str) -> dict[str, Any]:
    with (DATA / f"{PREFIX}-{name}.json").open(encoding="utf-8") as stream:
        return json.load(stream)


capacity = load("capacity")
homogeneous = load("homogeneous")
top_socle = load("top-socle")
direct = load("direct-validity")
qpa = load("qpa-filter")

# Capacity enumeration of the selected complete cubic stratum.
assert capacity["status"] == "verified-computationally"
assert capacity["field"] == "GF(2)"
assert tuple(capacity["invariant_stratum"]) == SELECTED
assert capacity["counts"] == {
    "complete_invariant_stratum": True,
    "cubic_orbits": 70,
    "raw_quadratic_pairs": 7_063_350,
    "pairs_whose_universal_space_contains_forced": 46,
    "capacity_valid_pairs": 46,
    "homogeneous_flags": 46,
}
capacity_rows = capacity["rows"]
assert len(capacity_rows) == 70
assert all(row["raw_quadratic_pairs"] == 100_905 for row in capacity_rows)
assert Counter(row["capacity_valid_pairs"] for row in capacity_rows) == {
    0: 24,
    1: 46,
}
assert Counter(
    (row["cubic_orbit_size"], row["capacity_valid_pairs"])
    for row in capacity_rows
) == {
    (5_040, 1): 38,
    (2_520, 1): 8,
    (40_320, 0): 18,
    (20_160, 0): 6,
}

# Stabilizers do not merge any of the 46 flags; each surviving flag has the
# same five-dimensional tail quotient.
assert tuple(homogeneous["invariant_stratum"]) == SELECTED
assert homogeneous["scope"] == {
    "cubic_orbits": 70,
    "raw_quadratic_pairs": 7_063_350,
    "pairs_containing_forced": 46,
    "capacity_valid_pairs": 46,
    "homogeneous_flags_before_stabilizer": 46,
    "homogeneous_flag_orbits": 46,
    "tail_gauge_classes_upper": 1_472,
}
homogeneous_rows = homogeneous["rows"]
assert len(homogeneous_rows) == 70
assert Counter(
    (row["homogeneous_flag_orbits"], row["tail_gauge_classes_upper"])
    for row in homogeneous_rows
) == {(0, 0): 24, (1, 32): 46}
for row in homogeneous_rows:
    if row["homogeneous_flag_orbits"]:
        assert row["tail_distribution_on_orbit_representatives"] == [
            TAIL_SIGNATURE
        ]
    else:
        assert row["tail_distribution_on_orbit_representatives"] == []

# The inexpensive top-socle test partitions all provisional tail classes.
assert tuple(top_socle["invariant_stratum"]) == SELECTED
assert top_socle["counts"] == {
    "homogeneous_flag_orbits": 46,
    "tail_gauge_classes": 1_472,
    "top_socle_classes": 598,
    "residual_classes": 874,
    "arrow_lift_representatives": 47_104,
    "top_socle_arrow_lift_representatives": 9_568,
    "top_side_mask_distribution": {"1": 138, "8": 414, "9": 46},
    "maximum_top_test_dimensions": [2, 0, 0, 2],
}
assert len(top_socle["rows"]) == 46
assert all(
    (
        row["tail_gauge_classes"],
        row["top_socle_classes"],
        row["residual_classes"],
    )
    == (32, 13, 19)
    for row in top_socle["rows"]
)

# Exact two-sided ideals through degree five leave only the zero-tail class.
assert tuple(direct["invariant_stratum"]) == SELECTED
assert direct["counts"] == {
    "complete_homogeneous_box": True,
    "processed_homogeneous_flag_orbits": 46,
    "tail_gauge_classes": 1_472,
    "valid_tail_gauge_classes": 46,
    "valid_top_socle_classes": 46,
    "valid_residual_classes": 0,
}
assert len(direct["rows"]) == 46
assert all(
    (
        row["tail_gauge_classes"],
        row["zero_tail_quotient_dimension"],
        row["valid_tail_gauge_classes"],
        row["valid_top_socle_classes"],
        row["valid_residual_classes"],
        row["valid_class_representatives"],
    )
    == (32, 31, 1, 1, 0, [0])
    for row in direct["rows"]
)

# The untruncated QPA rebuild accepts every exact survivor in the target box.
assert tuple(qpa["invariant_stratum"]) == SELECTED
assert qpa["engine"]["package"] == "qpa"
assert qpa["engine"]["version"] == "0.1.0"
assert qpa["engine"]["field"] == "GF(2)"
assert qpa["counts"] == {
    "truncated_valid_classes": 46,
    "qpa_target_classes": 46,
    "valid_top_socle_classes": 46,
    "qpa_rejected_classes": 0,
}
assert qpa["rejection_signature_distribution"] == []
assert len(qpa["rows"]) == 46
assert all(
    (
        row["truncated_valid_classes"],
        row["valid_tail_gauge_classes"],
        row["valid_top_socle_classes"],
        row["valid_residual_classes"],
        row["valid_class_representatives"],
        row["rejected_classes"],
    )
    == (1, 1, 1, 0, [0], [])
    for row in qpa["rows"]
)

# This closes 70 more cubic types after the previously closed 128.
assert 128 + len(capacity_rows) == 198
assert 252 - 198 == 54

print(
    "verified: selected stratum (2,3,0,0,7) closes 70 cubic types; "
    "46 QPA target algebras are all top-socle, leaving 54/252 profile-D types"
)
