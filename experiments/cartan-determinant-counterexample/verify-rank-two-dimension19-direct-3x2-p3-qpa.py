#!/usr/bin/env python3
"""Verify the structural and bounded QPA records for the six P3 classes."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


TAILS = (43, 47, 119, 123, 127, 158)
TARGET_CARTAN = [[4, 3], [7, 5]]
MINIMAL_DIMENSIONS = [[0, 0], [4, 4], [0, 1], [1, 0], [2, 1]]
COMMON_S0 = [[3, 7], [6, 8], [14, 27], [25, 39]]
COMMON_S1 = [[3, 4], [5, 10], [11, 17], [24, 44]]
CLASS6_RECURRENCES = [
    {
        "qpa_direct_summand_test": True,
        "simple_index": 0,
        "source_depth": 1,
        "source_dimension_vector": [3, 7],
        "target_depth": 3,
        "target_dimension_vector": [14, 27],
    },
    {
        "qpa_direct_summand_test": True,
        "simple_index": 1,
        "source_depth": 0,
        "source_dimension_vector": [0, 1],
        "target_depth": 2,
        "target_dimension_vector": [5, 10],
    },
]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def trace_dimensions(trace: dict) -> list[list[int]]:
    return [row["dimension_vector"] for row in trace["rows"]]


def no_summands(trace: dict) -> bool:
    return all(
        not row["simple_direct_summands"]
        and not row["earlier_syzygy_direct_summands"]
        for row in trace["rows"]
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--stabilizer-result", required=True, type=Path)
    parser.add_argument("--structural-result", required=True, type=Path)
    parser.add_argument("--depth4-result", required=True, type=Path)
    parser.add_argument("--repeat-result", required=True, type=Path)
    args = parser.parse_args()

    stabilizer = json.loads(
        args.stabilizer_result.read_text(encoding="utf-8")
    )
    structural = json.loads(
        args.structural_result.read_text(encoding="utf-8")
    )
    depth4 = json.loads(args.depth4_result.read_text(encoding="utf-8"))
    repeated = json.loads(args.repeat_result.read_text(encoding="utf-8"))

    require(
        structural["scope"]["selected_canonical_tail_bits"] == list(TAILS),
        "structural run does not cover the six canonical tails",
    )
    require(
        structural["status_counts"] == {"structurally_valid_not_screened": 6},
        "structural status counts changed",
    )
    require(
        depth4["scope"]["selected_canonical_tail_bits"] == list(TAILS),
        "depth-four run does not cover the six canonical tails",
    )
    require(
        depth4["status_counts"]
        == {
            "bounded_unresolved": 5,
            "infinite_gldim_recurrence_certified": 1,
        },
        "depth-four status counts changed",
    )

    for source in (structural, depth4):
        require(len(source["cases"]) == 6, "QPA record does not contain six cases")
        for class_index, case in enumerate(source["cases"], start=1):
            require(
                case["filtered_isomorphism_class_index"] == class_index,
                "filtered-isomorphism class indices are out of order",
            )
            require(
                case["canonical_tail_bits"] == TAILS[class_index - 1],
                "canonical tail bits changed",
            )
            require(case["dimension"] == 19, "QPA dimension is not 19")
            require(case["is_admissible"] is True, "presentation is not admissible")
            require(
                case["repository_cartan"] == TARGET_CARTAN,
                "repository Cartan matrix changed",
            )
            require(case["loewy_length"] == 5, "Loewy length changed")
            require(
                case["all_structural_checks"] is True,
                "a structural QPA check failed",
            )
            require(
                case["minimal_relation_dimension_by_degree"]
                == MINIMAL_DIMENSIONS,
                "minimal relation dimensions changed",
            )
            require(
                case["supplied_relation_count"] == 13,
                "presentation no longer has thirteen minimal relations",
            )
            reconstructed_tail = sum(
                int(slot["active"]) << slot["slot_index"]
                for slot in case["tail_coordinates"]
            )
            require(
                reconstructed_tail == case["canonical_tail_bits"],
                "serialized active tail slots do not reconstruct the tail",
            )

    for case in depth4["cases"][:5]:
        require(
            case["status"] == "bounded_unresolved",
            "one of classes 1--5 was not recorded as bounded unresolved",
        )
        screen = case["simple_resolution_screen"]
        require(screen["status"] == "bounded", "bounded screen status changed")
        require(
            screen["bounds"]
            == {
                "max_depth": 4,
                "source_dimension_cap": 64,
                "target_dimension_cap": 256,
            },
            "resolution bounds changed",
        )
        require(len(screen["traces"]) == 2, "both simple traces are not present")
        s0, s1 = screen["traces"]
        require(
            s0["status"] == s1["status"] == "depth_bound",
            "an unresolved simple trace did not reach the depth bound",
        )
        require(
            trace_dimensions(s0) == COMMON_S0
            and trace_dimensions(s1) == COMMON_S1,
            "an unresolved simple dimension trace changed",
        )
        require(
            no_summands(s0) and no_summands(s1),
            "an unresolved trace unexpectedly records a direct summand",
        )

    class6 = depth4["cases"][5]
    require(
        class6["status"] == "infinite_gldim_recurrence_certified",
        "class 6 is not recurrence-certified",
    )
    require(
        class6["simple_resolution_screen"]["recurrences"]
        == CLASS6_RECURRENCES,
        "class-6 recurrence certificates changed",
    )
    require(
        repeated["scope"]["selected_canonical_tail_bits"] == [158]
        and repeated["cases"][0]["simple_resolution_screen"]["recurrences"]
        == CLASS6_RECURRENCES,
        "independent class-6 rerun did not reproduce both recurrences",
    )

    stabilizer_rows = stabilizer[
        "uncovered_filtered_isomorphism_representatives"
    ]
    require(
        [row["canonical_tail_bits"] for row in stabilizer_rows] == list(TAILS),
        "stabilizer and QPA representatives disagree",
    )
    excluded_cosets = stabilizer_rows[5][
        "graded_stabilizer_orbit_size_on_gauge_cosets"
    ]
    live_cosets = sum(
        row["graded_stabilizer_orbit_size_on_gauge_cosets"]
        for row in stabilizer_rows[:5]
    )
    require(
        excluded_cosets == 4 and live_cosets == 40,
        "post-QPA gauge-coset weights changed",
    )
    require(
        excluded_cosets + live_cosets
        == stabilizer["uncovered_gauge_coset_count"]
        == 44,
        "post-QPA weights do not cover the stabilizer residual",
    )

    print("verified six structurally valid P3 presentations")
    print("verified class 6 recurrence: 4 gauge cosets = 32 raw tails excluded")
    print("verified five depth-4 bounded classes: 40 gauge cosets = 320 raw tails live")


if __name__ == "__main__":
    main()
