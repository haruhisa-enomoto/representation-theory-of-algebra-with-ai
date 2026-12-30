#!/usr/bin/env python3
"""Verify the durable certificates closing dimension-19 profile P5 over GF(2)."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "cartan-determinant-counterexample"
TARGET_CARTAN = [[4, 3], [7, 5]]


def load(name: str) -> dict:
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def main() -> None:
    homogeneous = load(
        "rank-two-dimension19-2x2-p5-homogeneous-gf2.json"
    )
    profile = homogeneous["profiles"]
    assert len(profile) == 1
    profile = profile[0]
    assert profile["profile"] == "P5"
    assert profile["raw_homogeneous_flag_count"] == 927
    assert profile["arrow_change_orbit_count"] == 39

    gradings = load(
        "rank-two-dimension19-2x2-p5-tail-gradings-gf2.json"
    )
    rows = gradings["rows"]
    assert len(rows) == 78
    assert Counter(row["category"] for row in rows) == {
        "positive_weight": 67,
        "saorin_guard_only": 7,
        "neither": 4,
    }
    assert all(
        row["category"] == "positive_weight"
        for row in rows
        if row["tail_bits"] == 0
    )
    residual_indices = {
        row["graded_orbit_index"]
        for row in rows
        if row["category"] == "neither"
    }
    assert residual_indices == {20, 31, 37, 39}

    gauge = load(
        "rank-two-dimension19-2x2-p5-arrow-lift-gauge-gf2.json"
    )
    gauge_by_orbit = {
        row["graded_orbit_index"]: row for row in gauge["rows"]
    }
    assert Counter(row["gauge_rank"] for row in gauge["rows"]) == {
        0: 9,
        1: 30,
    }
    for orbit_index in (20, 37, 39):
        row = gauge_by_orbit[orbit_index]
        assert row["gauge_rank"] == 1
        assert row["canonical_tail_bits"] == [0]
    orbit31 = gauge_by_orbit[31]
    assert orbit31["gauge_rank"] == 0
    assert orbit31["canonical_tail_bits"] == [0, 1]

    qpa = load(
        "rank-two-dimension19-2x2-p5-orbit31-gf2-python-qpa.json"
    )
    assert qpa["dimension"] == 19
    assert qpa["repository_cartan"] == TARGET_CARTAN
    assert qpa["is_admissible"] is True
    assert qpa["loewy_length"] == 5
    recurrence = qpa["simple_resolution"]["recurrence"]
    assert recurrence == {
        "qpa_direct_summand_test": True,
        "simple_index": 0,
        "source_depth": 3,
        "source_dimension_vector": [9, 18],
        "target_depth": 5,
        "target_dimension_vector": [36, 66],
    }

    expected_syzygies = [
        [1, 0],
        [3, 7],
        [3, 3],
        [9, 18],
        [12, 18],
        [36, 66],
    ]
    for suffix in ("gf2", "gf3", "gf5", "q"):
        probe = load(
            "rank-two-dimension19-2x2-p5-integral-normal-form-"
            f"{suffix}-python-qpa.json"
        )
        assert probe["dimension"] == 19
        assert probe["repository_cartan"] == TARGET_CARTAN
        assert probe["is_admissible"] is True
        assert probe["loewy_length"] == 5
        assert probe["syzygy_dimensions"] == expected_syzygies
        assert probe["omega3_is_summand_omega5"] is True

    print("verified P5 homogeneous flags: 927 fixed-label, 39 arrow orbits")
    print("verified P5 filtered cover: 78 records")
    print("closed by 67 gradings, 7 Saorin guards, 3 gauges, 1 QPA recurrence")
    print("integral residual recurrence also reproduced over GF(3), GF(5), and Q")


if __name__ == "__main__":
    main()
