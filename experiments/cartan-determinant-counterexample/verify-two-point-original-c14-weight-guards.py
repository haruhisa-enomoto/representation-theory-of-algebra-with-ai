#!/usr/bin/env python3
"""Verify stored high-coordinate weight and recursive-guard certificates."""

from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter
from pathlib import Path


EXPECTED = {
    14: {
        "points": 14584,
        "categories": {
            "positive_weight": 13630,
            "saorin_guard_only": 343,
            "neither": 611,
        },
    },
    15: {
        "points": 26264,
        "categories": {
            "positive_weight": 25878,
            "saorin_guard_only": 102,
            "neither": 284,
        },
    },
    16: {
        "points": 5836,
        "categories": {
            "positive_weight": 5630,
            "saorin_guard_only": 98,
            "neither": 108,
        },
    },
    18: {
        "points": 165032,
        "categories": {
            "positive_weight": 161001,
            "saorin_guard_only": 1274,
            "neither": 2757,
        },
    },
    19: {
        "points": 40640,
        "categories": {
            "positive_weight": 40453,
            "saorin_guard_only": 89,
            "neither": 98,
        },
    },
    21: {
        "points": 163372,
        "categories": {
            "positive_weight": 162266,
            "saorin_guard_only": 457,
            "neither": 649,
        },
    },
}


def dot(vector, weight):
    return sum(left * right for left, right in zip(vector, weight, strict=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    source = json.loads(args.input.read_text())
    coordinate_count = source["scope"]["coordinate_count"]
    assert coordinate_count in EXPECTED
    assert source["schema"] == (
        f"cartan-two-point-original-c{coordinate_count}-positive-weights-gf2-v1"
    )
    categories = Counter()
    ordinary = 0
    total = 0
    for pattern in source["support_patterns"]:
        supports = pattern["relation_arrow_count_supports"]
        point_count = pattern["point_count"]
        total += point_count
        ordinary += pattern["ordinary_homogeneous_point_count"]
        weight = pattern["positive_integral_weight"]
        guard = pattern["saorin_guard_sequence"]
        if weight is not None:
            assert all(value > 0 for value in weight)
            for relation in supports:
                assert len({dot(vector, weight) for vector in relation}) == 1
            category = "positive_weight"
        elif guard is not None:
            category = "saorin_guard_only"
        else:
            category = "neither"
        categories[category] += point_count

        if guard is None:
            continue
        relation_pairs = [
            pair
            for relation in supports
            for pair in itertools.combinations(relation, 2)
        ]
        active = list(range(4))
        for step in guard:
            assert step["active_generators"] == active
            step_weight = step["nonnegative_integral_weight"]
            assert all(value >= 0 for value in step_weight)
            removed = [index for index, value in enumerate(step_weight) if value > 0]
            assert removed == step["removed_positive_weight_generators"]
            assert removed
            active_set = set(active)
            internal = [
                pair
                for pair in relation_pairs
                if all(
                    all(
                        count == 0
                        for index, count in enumerate(vector)
                        if index not in active_set
                    )
                    for vector in pair
                )
            ]
            assert len(internal) == step["internal_relation_pair_count"]
            for pair in internal:
                assert dot(pair[0], step_weight) == dot(pair[1], step_weight)
            active = [index for index in active if index not in removed]
        assert not active

    totals = source["totals"]
    assert total == totals["admissible_det_minus_one_points"] == EXPECTED[
        coordinate_count
    ]["points"]
    assert ordinary == totals["ordinary_path_length_homogeneous_det_minus_one_points"]
    assert categories["positive_weight"] == totals[
        "positive_weight_det_minus_one_points"
    ]
    assert categories["saorin_guard_only"] == totals[
        "saorin_guard_only_det_minus_one_points"
    ]
    assert categories["neither"] == totals["neither_det_minus_one_points"]
    assert dict(categories) == EXPECTED[coordinate_count]["categories"]
    print(json.dumps({"verified_points": total, "categories": dict(categories)}))


if __name__ == "__main__":
    main()
