#!/usr/bin/env python3
"""Arithmetic and scope checks for the compressed P5/P6 GF(2) outputs."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "cartan-determinant-counterexample"
EXPECTED = {
    "rank-two-dimension19-direct-3x2-p5-distinct-gf2-screen.json": {
        "profile": "P5",
        "exterior": "distinct",
        "flags": 357,
        "orbits": 30,
        "tail_classes": 111,
        "prefilter": {
            "path_length_graded": 30,
            "positive_weight_beyond_path_length": 53,
            "quadratic_self_summand": 25,
            "residual_after_defining_weight_and_self_summand": 3,
        },
        "qpa": {
            "qpa_saorin_guard_only": 1,
            "uncovered_after_qpa_guard": 2,
        },
        "self_nonexclusive": 103,
        "self_sides": {
            "A:S0": 0,
            "A:S1": 81,
            "Aop:S0": 57,
            "Aop:S1": 0,
        },
    },
    "rank-two-dimension19-direct-3x2-p5-repeated-gf2-screen.json": {
        "profile": "P5",
        "exterior": "repeated",
        "flags": 7031,
        "orbits": 408,
        "tail_classes": 1246,
        "prefilter": {
            "path_length_graded": 408,
            "positive_weight_beyond_path_length": 634,
            "quadratic_self_summand": 192,
            "residual_after_defining_weight_and_self_summand": 12,
        },
        "qpa": {
            "qpa_saorin_guard_only": 7,
            "uncovered_after_qpa_guard": 5,
        },
        "self_nonexclusive": 1151,
        "self_sides": {
            "A:S0": 331,
            "A:S1": 888,
            "Aop:S0": 406,
            "Aop:S1": 674,
        },
    },
    "rank-two-dimension19-direct-3x2-p6-repeated-gf2-screen.json": {
        "profile": "P6",
        "exterior": "repeated",
        "flags": 3699,
        "orbits": 228,
        "tail_classes": 6352,
        "prefilter": {
            "path_length_graded": 228,
            "positive_weight_beyond_path_length": 5925,
            "quadratic_self_summand": 27,
            "residual_after_defining_weight_and_self_summand": 172,
        },
        "qpa": {
            "qpa_saorin_guard_only": 29,
            "uncovered_after_qpa_guard": 143,
        },
        "self_nonexclusive": 3391,
        "self_sides": {
            "A:S0": 1312,
            "A:S1": 2092,
            "Aop:S0": 188,
            "Aop:S1": 1588,
        },
    },
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-directory", type=Path, default=DATA)
    args = parser.parse_args()

    total_classes = 0
    total_uncovered = 0
    for filename, expected in EXPECTED.items():
        result = json.loads(
            (args.data_directory / filename).read_text(encoding="utf-8")
        )
        assert result["field"] == "GF(2)"
        assert result["profile"] == expected["profile"]
        assert result["pure_q_exterior"] == expected["exterior"]
        assert result["raw_homogeneous_flag_count"] == expected["flags"]
        assert result["homogeneous_orbit_count"] == expected["orbits"]
        assert (
            sum(
                int(size) * count
                for size, count in result[
                    "orbit_size_distribution"
                ].items()
            )
            == expected["flags"]
        )
        assert (
            result[
                "tail_gauge_class_count_over_homogeneous_representatives"
            ]
            == expected["tail_classes"]
        )
        assert result["screen_category_counts"] == expected["prefilter"]
        assert sum(expected["prefilter"].values()) == expected["tail_classes"]
        assert result["screen_nonexclusive_counts"][
            "some_gauge_quadratic_self_summand"
        ] == expected["self_nonexclusive"]
        assert (
            result["self_summand_side_hit_counts_nonexclusive"]
            == expected["self_sides"]
        )
        assert result["qpa_gauge_class_category_counts"] == expected["qpa"]
        assert (
            sum(expected["qpa"].values())
            == expected["prefilter"][
                "residual_after_defining_weight_and_self_summand"
            ]
        )
        assert (
            sum(result["qpa_raw_presentation_category_counts"].values())
            == result["qpa_raw_gauge_representative_count"]
        )
        assert len(result["qpa_uncovered_records"]) == expected["qpa"][
            "uncovered_after_qpa_guard"
        ]
        assert result["qpa_presentations_dimension_checked"] == 19
        total_classes += expected["tail_classes"]
        total_uncovered += expected["qpa"][
            "uncovered_after_qpa_guard"
        ]
    assert total_classes == 7709
    assert total_uncovered == 150
    print(
        "verified three compressed GF(2) outputs: "
        "7709 tail-gauge classes, 150 post-screen residual records"
    )


if __name__ == "__main__":
    main()
