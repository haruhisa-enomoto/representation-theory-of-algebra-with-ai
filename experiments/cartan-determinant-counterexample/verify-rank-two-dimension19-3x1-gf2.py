#!/usr/bin/env python3
"""Verify the durable dimension-19 direct-(3,1) GF(2) certificates."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "cartan-determinant-counterexample"


def load(name: str) -> dict:
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def main() -> None:
    homogeneous = load("rank-two-dimension19-3x1-homogeneous-gf2.json")
    profiles = {
        row["profile_index"]: row for row in homogeneous["profiles"]
    }
    assert set(profiles) == {
        1,
        2,
        3,
        6,
        7,
        8,
        9,
        10,
        11,
        12,
        13,
        14,
        15,
        16,
        17,
        18,
        19,
        20,
        21,
        22,
    }
    assert {
        index for index, row in profiles.items() if not row["realized_over_gf2"]
    } == {2, 6, 8, 16, 19}
    expected_census = {
        1: (21, 1, 128),
        3: (21, 1, 64),
        7: (7, 1, 16),
        9: (63, 2, 384),
        10: (441, 9, 320),
        11: (567, 10, 240),
        12: (63, 2, 24),
        13: (21, 1, 128),
        14: (2079, 53, 848),
        15: (3675, 100, 800),
        17: (3255, 36, 1152),
        18: (3255, 36, 144),
        20: (9555, 96, 1536),
        21: (244125, 1843, 3686),
        22: (8575, 114, 456),
    }
    for index, (raw, orbits, tails) in expected_census.items():
        row = profiles[index]
        assert row["raw_homogeneous_flag_count"] == raw
        assert row["arrow_change_orbit_count"] == orbits
        assert (
            row["projected_tail_assignment_count_before_filtered_gauge"]
            == tails
        )

    gradings = load(
        "rank-two-dimension19-3x1-six-profile-gradings-gf2.json"
    )
    expected_gradings = {
        "9": (384, 124, 5, 255),
        "10": (320, 168, 1, 151),
        "11": (240, 144, 5, 91),
        "13": (128, 28, 5, 95),
        "17": (1152, 436, 7, 709),
        "22": (456, 359, 9, 88),
    }
    for key, (total, positive, guard, neither) in expected_gradings.items():
        row = gradings["profile_counts"][key]
        assert row["assignment_count"] == total
        assert row["category_counts"] == {
            "neither": neither,
            "positive_weight": positive,
            "saorin_guard_only": guard,
        }

    gauge = load(
        "rank-two-dimension19-3x1-five-short-arrow-gauge-gf2.json"
    )
    expected_exclusive = {
        "9": (124, 5, 95, 160),
        "11": (144, 5, 75, 16),
        "13": (28, 5, 31, 64),
        "17": (436, 7, 193, 516),
        "22": (359, 9, 88, 0),
    }
    for key, (positive, guard, gauge_only, residual) in expected_exclusive.items():
        counts = gauge["profile_counts"][key]["exclusive_assignment_counts"]
        expected = {
            "arrow_gauge_only": gauge_only,
            "positive_weight": positive,
            "saorin_guard_only": guard,
        }
        if residual:
            expected["residual"] = residual
        assert counts == expected

    p9 = load("rank-two-dimension19-3x1-p09-qpa-summary-gf2.json")
    assert p9["case_count"] == 20
    assert p9["category_counts"] == {
        "recurrence_certified": 10,
        "structural_invalid": 10,
    }
    assert p9["recurrence_depth_counts"] == {"0->2": 3, "2->4": 7}
    assert p9["bounded_unresolved_count"] == 0

    p11_p13 = load(
        "rank-two-dimension19-3x1-p11-p13-qpa-summary-gf2.json"
    )
    assert p11_p13["case_count"] == 10
    assert p11_p13["category_counts"] == {
        "recurrence_certified": 9,
        "structural_invalid": 1,
    }
    assert p11_p13["bounded_unresolved_count"] == 0
    profile_categories = Counter(
        (row["profile_index"], row["category"])
        for row in p11_p13["cases"]
    )
    assert profile_categories == Counter(
        {
            (11, "recurrence_certified"): 1,
            (11, "structural_invalid"): 1,
            (13, "recurrence_certified"): 8,
        }
    )

    print("verified 20 structural-residual profiles and 15 realized GF(2) cells")
    print("verified six-profile grading census: 2,680 projected tail records")
    print("verified exact short-profile gauge and complete P22 coverage")
    print("verified 30 targeted QPA cases: 19 recurrences, 11 invalid, 0 bounded")


if __name__ == "__main__":
    main()
