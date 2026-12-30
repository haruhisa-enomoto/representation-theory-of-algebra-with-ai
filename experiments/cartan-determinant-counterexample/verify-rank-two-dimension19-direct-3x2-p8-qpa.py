#!/usr/bin/env python3
"""Verify P8 structural cases, the depth-four closure, and repeat witnesses."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


PAIRS = (
    (22, 7),
    (22, 11),
    (22, 13),
    (24, 13),
    (25, 19),
    (25, 21),
    (25, 22),
    (25, 23),
    (25, 36),
    (25, 37),
    (25, 39),
)
TARGET_CARTAN = [[4, 3], [7, 5]]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--reduction", required=True, type=Path)
    parser.add_argument("--structural-result", required=True, type=Path)
    parser.add_argument("--pilot-result", required=True, type=Path)
    parser.add_argument("--depth4-result", required=True, type=Path)
    parser.add_argument("--repeat-result", required=True, type=Path)
    args = parser.parse_args()
    reduction = json.loads(args.reduction.read_text(encoding="utf-8"))
    structural = json.loads(
        args.structural_result.read_text(encoding="utf-8")
    )
    pilot = json.loads(args.pilot_result.read_text(encoding="utf-8"))
    depth4 = json.loads(args.depth4_result.read_text(encoding="utf-8"))
    repeated = json.loads(args.repeat_result.read_text(encoding="utf-8"))

    require(
        structural["scope"]["selected_orbit_tail_pairs"]
        == [list(pair) for pair in PAIRS],
        "structural QPA run does not cover the eleven live P8 classes",
    )
    require(
        structural["status_counts"] == {"structurally_valid_not_screened": 11},
        "P8 structural status counts changed",
    )
    require(len(structural["cases"]) == 11, "P8 structural case count changed")
    for class_index, case in enumerate(structural["cases"], start=1):
        pair = (case["graded_orbit_index"], case["canonical_tail_bits"])
        require(pair == PAIRS[class_index - 1], "P8 case order changed")
        require(
            case["filtered_isomorphism_class_index"] == class_index,
            "P8 class index changed",
        )
        require(
            case["dimension"] == 19
            and case["is_admissible"] is True
            and case["repository_cartan"] == TARGET_CARTAN
            and case["loewy_length"] == 5
            and case["all_structural_checks"] is True,
            "a P8 presentation failed its structural checks",
        )
        expected_relations = 10 if class_index <= 4 else 9
        require(
            case["supplied_relation_count"] == expected_relations,
            "P8 minimal relation count changed",
        )
        reconstructed_tail = sum(
            int(slot["active"]) << slot["slot_index"]
            for slot in case["tail_coordinates"]
        )
        require(
            reconstructed_tail == case["canonical_tail_bits"],
            "P8 active tail slots do not reconstruct the representative",
        )

    require(
        pilot["scope"]["selected_orbit_tail_pairs"] == [[22, 7]]
        and pilot["status_counts"] == {"bounded_unresolved": 1},
        "P8 pilot scope or status changed",
    )
    pilot_case = pilot["cases"][0]
    require(
        pilot_case["all_structural_checks"] is True,
        "P8 pilot presentation is structurally invalid",
    )
    screen = pilot_case["simple_resolution_screen"]
    require(
        screen["status"] == "bounded" and screen["recurrence"] is None,
        "P8 pilot no longer has a bounded no-recurrence result",
    )
    require(len(screen["traces"]) == 2, "P8 pilot omits a simple trace")
    expected_dimensions = (
        [[3, 7], [6, 8]],
        [[3, 4], [5, 10]],
    )
    for simple_index, trace in enumerate(screen["traces"]):
        require(
            trace["simple_index"] == simple_index
            and trace["status"] == "depth_bound",
            "P8 pilot simple did not reach depth two",
        )
        require(
            [row["dimension_vector"] for row in trace["rows"]]
            == expected_dimensions[simple_index],
            "P8 pilot dimension trace changed",
        )
        require(
            all(
                not row["is_zero"]
                and not row["is_projective"]
                and not row["earlier_syzygy_summands"]
                for row in trace["rows"]
            ),
            "P8 pilot unexpectedly terminated or found a recurrence",
        )

    require(
        depth4["scope"]["selected_orbit_tail_pairs"]
        == [list(pair) for pair in PAIRS]
        and depth4["status_counts"]
        == {"infinite_gldim_recurrence_certified": 11},
        "P8 depth-four closure scope or statuses changed",
    )
    require(len(depth4["cases"]) == 11, "P8 closure case count changed")
    for class_index, case in enumerate(depth4["cases"], start=1):
        require(
            (case["graded_orbit_index"], case["canonical_tail_bits"])
            == PAIRS[class_index - 1]
            and case["all_structural_checks"] is True
            and case["status"] == "infinite_gldim_recurrence_certified",
            "a P8 closure case changed scope, structure, or status",
        )
        recurrence = case["simple_resolution_screen"]["recurrence"]
        expected_source_depth = 0 if class_index <= 4 else 1
        expected_source_dimension = [1, 0] if class_index <= 4 else [3, 7]
        require(
            recurrence
            == {
                "simple_index": 0,
                "source_depth": expected_source_depth,
                "target_depth": 3,
                "source_dimension_vector": expected_source_dimension,
                "target_dimension_vector": [14, 27],
                "qpa_direct_summand_test": True,
            },
            "P8 recurrence-type split changed",
        )
        trace = case["simple_resolution_screen"]["traces"][0]
        require(
            trace["simple_index"] == 0
            and trace["status"] == "recurrence_certified"
            and [row["dimension_vector"] for row in trace["rows"]]
            == [[3, 7], [6, 8], [14, 27]]
            and trace["rows"][2]["earlier_syzygy_summands"]
            == [expected_source_depth],
            "P8 recurrence trace changed",
        )

    require(
        repeated["scope"]["selected_orbit_tail_pairs"] == [[22, 7], [25, 19]]
        and repeated["status_counts"]
        == {"infinite_gldim_recurrence_certified": 2},
        "P8 recurrence repeat scope or statuses changed",
    )
    repeat_recurrences = [
        case["simple_resolution_screen"]["recurrence"]
        for case in repeated["cases"]
    ]
    require(
        repeat_recurrences
        == [
            depth4["cases"][0]["simple_resolution_screen"]["recurrence"],
            depth4["cases"][4]["simple_resolution_screen"]["recurrence"],
        ],
        "P8 repeat witnesses do not reproduce both recurrence types",
    )

    live_rows = reduction["live_filtered_isomorphism_representatives"]
    require(
        [
            (row["graded_orbit_index"], row["canonical_tail_bits"])
            for row in live_rows
        ]
        == list(PAIRS),
        "P8 reduction and QPA class lists disagree",
    )
    require(
        sum(
            row["graded_stabilizer_orbit_size_on_gauge_cosets"]
            for row in live_rows
        )
        == 26
        and sum(row["semidirect_raw_tail_orbit_size"] for row in live_rows)
        == 208,
        "P8 live class weights changed",
    )

    print("verified 11 structurally valid P8 presentations")
    print("verified depth-2 gate pilot (22,7): bounded")
    print("verified classes 1--4: S0 splits from Omega^3(S0)")
    print("verified classes 5--11: Omega(S0) splits from Omega^3(S0)")
    print("verified both recurrence types in separate repeat runs")
    print("verified closed P8 weight: 26 gauge cosets = 208 raw tails")


if __name__ == "__main__":
    main()
