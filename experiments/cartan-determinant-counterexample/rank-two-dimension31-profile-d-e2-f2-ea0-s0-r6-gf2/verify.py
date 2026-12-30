#!/usr/bin/env python3
"""Audit the exact profile-D dimension-31 (2,2,0,0,6) closure."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any


SELECTED = (2, 2, 0, 0, 6)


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
    args = parser.parse_args()

    capacity = load(args.capacity)
    assert capacity["status"] == "verified-computationally"
    assert capacity["field"] == "GF(2)"
    assert tuple(capacity["invariant_stratum"]) == SELECTED
    assert capacity["counts"] == {
        "complete_invariant_stratum": True,
        "cubic_orbits": 32,
        "raw_quadratic_pairs": 13_561_632,
        "pairs_whose_universal_space_contains_forced": 550,
        "capacity_valid_pairs": 546,
        "homogeneous_flags": 1_554,
    }
    assert len(capacity["rows"]) == 32
    assert len({int(row["q"]) for row in capacity["rows"]}) == 32

    homogeneous = load(args.homogeneous)
    assert tuple(homogeneous["invariant_stratum"]) == SELECTED
    assert homogeneous["scope"] == {
        "cubic_orbits": 32,
        "raw_quadratic_pairs": 13_561_632,
        "pairs_containing_forced": 550,
        "capacity_valid_pairs": 546,
        "homogeneous_flags_before_stabilizer": 1_554,
        "homogeneous_flag_orbits": 362,
        "tail_gauge_classes_upper": 21_824,
    }
    assert len(homogeneous["rows"]) == 32
    assert sum(
        len(row["representatives"]) for row in homogeneous["rows"]
    ) == 362

    top_socle = load(args.top_socle)
    assert tuple(top_socle["invariant_stratum"]) == SELECTED
    assert top_socle["counts"] == {
        "homogeneous_flag_orbits": 362,
        "tail_gauge_classes": 21_824,
        "top_socle_classes": 6_372,
        "residual_classes": 15_452,
        "arrow_lift_representatives": 349_184,
        "top_socle_arrow_lift_representatives": 47_936,
        "top_side_mask_distribution": {"1": 396, "8": 5_844, "9": 132},
        "maximum_top_test_dimensions": [2, 0, 0, 2],
    }
    assert len(top_socle["rows"]) == 362

    validity = load(args.validity)
    assert tuple(validity["invariant_stratum"]) == SELECTED
    assert validity["counts"] == {
        "complete_homogeneous_box": True,
        "processed_homogeneous_flag_orbits": 362,
        "tail_gauge_classes": 21_824,
        "valid_tail_gauge_classes": 2_864,
        "valid_top_socle_classes": 224,
        "valid_residual_classes": 2_640,
    }
    assert len(validity["rows"]) == 362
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
        (16, 1, 1, 0, 31): 28,
        (64, 1, 1, 0, 31): 100,
        (64, 2, 2, 0, 31): 48,
        (64, 12, 0, 12, 34): 68,
        (64, 14, 0, 14, 34): 50,
        (64, 16, 0, 16, 34): 50,
        (64, 18, 0, 18, 34): 18,
    }

    qpa = load(args.qpa)
    assert tuple(qpa["invariant_stratum"]) == SELECTED
    assert qpa["engine"] == {
        "package": "qpa",
        "version": "0.1.0",
        "field": "GF(2)",
        "path_convention": (
            "repository left-to-right alternating paths translated by "
            "lib.cartan_rank_two.gf2_filtered_bipartite_qpa_quotient"
        ),
        "module_side": "none (quotient and Cartan filter only)",
    }
    assert qpa["counts"] == {
        "truncated_valid_classes": 2_864,
        "qpa_target_classes": 224,
        "valid_top_socle_classes": 224,
        "qpa_rejected_classes": 2_640,
    }
    alternate_signature = {
        "admissible": True,
        "dimension": 31,
        "loewy_length": 6,
        "repository_cartan": [[7, 5], [10, 9]],
    }
    assert qpa["rejection_signature_distribution"] == [
        {"signature": alternate_signature, "count": 2_640}
    ]
    assert len(qpa["rows"]) == 362
    assert sum(
        int(row["valid_tail_gauge_classes"]) for row in qpa["rows"]
    ) == 224
    assert sum(
        len(row["rejected_classes"]) for row in qpa["rows"]
    ) == 2_640
    assert all(
        {
            key: rejected[key]
            for key in (
                "dimension",
                "admissible",
                "loewy_length",
                "repository_cartan",
            )
        }
        == alternate_signature
        for row in qpa["rows"]
        for rejected in row["rejected_classes"]
    )

    assert 198 + capacity["counts"]["cubic_orbits"] == 230
    assert 252 - 230 == 22
    print(
        "verified: all 224 target-profile classes are top-socle; "
        "profile D is 230/252"
    )


if __name__ == "__main__":
    main()
