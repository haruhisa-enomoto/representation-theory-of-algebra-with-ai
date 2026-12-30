#!/usr/bin/env python3
"""Verify compact P3/P8 summaries, optionally against detailed run artifacts."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "cartan-determinant-counterexample"
DEFAULT_P3 = (
    DATA / "rank-two-dimension19-direct-3x2-p3-gf2-summary.json"
)
DEFAULT_P8 = (
    DATA / "rank-two-dimension19-direct-3x2-p8-gf2-closure-summary.json"
)


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def verify_compact(p3: dict, p8: dict) -> None:
    require(
        p3["scope"]["field"] == "GF(2)"
        and p3["scope"]["profile_index"] == 3,
        "unexpected compact P3 scope",
    )
    p3_orbits = p3["homogeneous_flags"]["orbit_records"]
    require(
        len(p3_orbits) == 4
        and sum(row["orbit_size"] for row in p3_orbits) == 567,
        "compact P3 homogeneous orbit weights changed",
    )
    require(
        sum(p3["projected_tails"]["raw_support_category_counts"].values())
        == p3["projected_tails"]["raw_tail_assignment_count"]
        == 16384,
        "compact P3 raw-tail categories do not exhaust the box",
    )
    require(
        sum(
            p3["cubic_arrow_gauge"][
                "support_gauge_coset_category_counts"
            ].values()
        )
        == p3["cubic_arrow_gauge"]["gauge_coset_count"]
        == 1280,
        "compact P3 gauge-coset categories do not exhaust the quotient",
    )
    require(
        sum(
            p3["all_four_orbits_after_stabilizer"][
                "category_gauge_coset_weights"
            ].values()
        )
        == 1280
        and sum(
            p3["all_four_orbits_after_stabilizer"][
                "category_raw_tail_weights"
            ].values()
        )
        == 16384,
        "compact P3 stabilizer weights do not exhaust all tails",
    )
    p3_rows = p3["six_residual_representatives"]
    require(
        [row["canonical_tail_bits"] for row in p3_rows]
        == [43, 47, 119, 123, 127, 158],
        "compact P3 representative list changed",
    )
    require(
        [row["qpa_status"] for row in p3_rows]
        == ["bounded_unresolved"] * 5
        + ["infinite_gldim_recurrence_certified"],
        "compact P3 QPA status split changed",
    )
    require(
        sum(row["gauge_coset_weight"] for row in p3_rows) == 44
        and sum(row["raw_tail_weight"] for row in p3_rows) == 352
        and p3["qpa"]["live_filtered_class_count_after_simple_screen"] == 5
        and p3["qpa"]["live_gauge_coset_weight_after_simple_screen"] == 40
        and p3["qpa"]["live_raw_tail_weight_after_simple_screen"] == 320,
        "compact P3 residual weights changed",
    )
    require(
        all(
            simple_trace["status"] == "depth_bound"
            and not any(simple_trace["earlier_syzygy_direct_summands"])
            and not any(simple_trace["simple_direct_summands"])
            for trace in p3["five_pre_module_cycle_dimension_traces"]
            for simple_trace in trace["simple_resolution_traces"]
        ),
        "a compact P3 pre-module trace unexpectedly records a recurrence",
    )
    require(
        p3["post_simple_screen_module_cycle"][
            "excluded_filtered_class_count"
        ]
        == 5
        and p3["post_simple_screen_module_cycle"][
            "excluded_gauge_coset_weight"
        ]
        == 40
        and p3["post_simple_screen_module_cycle"][
            "excluded_raw_tail_weight"
        ]
        == 320
        and p3["post_simple_screen_module_cycle"][
            "final_live_filtered_class_count"
        ]
        == 0,
        "compact P3 module-cycle closure changed",
    )

    require(
        p8["scope"]["field"] == "GF(2)"
        and p8["scope"]["profile_index"] == 8,
        "unexpected compact P8 scope",
    )
    require(
        sum(
            int(size) * count
            for size, count in p8["homogeneous_flags"][
                "orbit_size_distribution"
            ].items()
        )
        == p8["homogeneous_flags"]["raw_flag_count"]
        == 4851,
        "compact P8 homogeneous orbit weights changed",
    )
    require(
        sum(p8["projected_tails"]["raw_support_category_counts"].values())
        == p8["projected_tails"]["raw_tail_assignment_count"]
        == 6400,
        "compact P8 raw-tail categories do not exhaust the box",
    )
    require(
        sum(
            p8["cubic_arrow_gauge"][
                "initial_gauge_coset_category_counts"
            ].values()
        )
        == p8["cubic_arrow_gauge"]["gauge_coset_count"]
        == 800,
        "compact P8 gauge categories do not exhaust the quotient",
    )
    require(
        sum(
            p8["full_graded_stabilizers"][
                "filtered_class_category_counts"
            ].values()
        )
        == p8["full_graded_stabilizers"][
            "filtered_isomorphism_orbit_count"
        ]
        == 386
        and sum(
            p8["full_graded_stabilizers"][
                "category_gauge_coset_weights"
            ].values()
        )
        == 800
        and sum(
            p8["full_graded_stabilizers"][
                "category_raw_tail_weights"
            ].values()
        )
        == 6400,
        "compact P8 stabilizer weights changed",
    )
    require(
        {
            (row["graded_orbit_index"], row["canonical_tail_bits"])
            for row in p8["p8_theory"]["theory_excluded_representatives"]
        }
        == {(22, 12), (22, 28)},
        "compact P8 theory exclusions changed",
    )
    p8_rows = p8["eleven_qpa_recurrence_representatives"]
    require(
        len(p8_rows) == 11
        and all(
            row["qpa_status"]
            == "infinite_gldim_recurrence_certified"
            and row["recurrence"]["qpa_direct_summand_test"] is True
            for row in p8_rows
        ),
        "compact P8 recurrence class list changed",
    )
    require(
        sum(
            row["recurrence"]["source_depth"] == 0 for row in p8_rows
        )
        == 4
        and sum(
            row["recurrence"]["source_depth"] == 1 for row in p8_rows
        )
        == 7
        and sum(row["gauge_coset_weight"] for row in p8_rows) == 26
        and sum(row["raw_tail_weight"] for row in p8_rows) == 208
        and p8["qpa"]["live_filtered_class_count_after_qpa"] == 0,
        "compact P8 recurrence types or weights changed",
    )
    for category, total in p8["complete_weighted_coverage"].items():
        require(
            sum(value for key, value in total.items() if key != "total")
            == total["total"],
            f"compact P8 {category} coverage does not close",
        )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--session", type=Path)
    parser.add_argument("--p3-summary", type=Path, default=DEFAULT_P3)
    parser.add_argument("--p8-summary", type=Path, default=DEFAULT_P8)
    args = parser.parse_args()
    p3 = load(args.p3_summary)
    p8 = load(args.p8_summary)
    verify_compact(p3, p8)
    print("verified compact P3 summary: complete GF(2) closure")
    print("verified compact P8 summary: complete GF(2) closure")
    if args.session is None:
        return

    session = args.session
    counts = load(session / "dim19_direct3x2_flag_counts.json")
    p3_orbits = load(session / "profile-3-orbit-pilot.json")
    p3_gradings = load(session / "dim19_direct3x2_p3_tail_gradings.json")
    p3_gauge = load(session / "dim19_direct3x2_p3_arrow_gauge.json")
    p3_stabilizer = load(session / "dim19_direct3x2_p3_stabilizer_orbits.json")
    p3_qpa = load(session / "dim19_direct3x2_p3_qpa_all6_depth4.json")
    p3_profile = next(
        row for row in counts["profiles"] if row["profile_index"] == 3
    )
    require(
        p3["homogeneous_flags"]["raw_flag_count"]
        == p3_profile["raw_homogeneous_flag_count"]
        == 567,
        "compact P3 homogeneous flag count disagrees",
    )
    require(
        p3["homogeneous_flags"]["graded_orbit_count"]
        == p3_orbits["profiles"][0]["terminal_flag_orbit_count"]
        == 4,
        "compact P3 homogeneous orbit count disagrees",
    )
    require(
        p3["projected_tails"]["raw_tail_assignment_count"]
        == p3_gradings["tail_assignment_count"]
        == 16384
        and p3["projected_tails"]["raw_support_category_counts"]
        == p3_gradings["category_counts"],
        "compact P3 raw-tail counts disagree",
    )
    require(
        p3["cubic_arrow_gauge"]["gauge_coset_count"]
        == p3_gauge["tail_coset_count"]
        == 1280
        and p3["cubic_arrow_gauge"]["rank_by_graded_orbit"]
        == [row["gauge_rank"] for row in p3_gauge["rows"]]
        == [3, 4, 4, 4],
        "compact P3 gauge data disagree",
    )
    require(
        p3["orbit1_full_stabilizer"]["filtered_isomorphism_orbit_count"]
        == p3_stabilizer["filtered_isomorphism_orbit_count"]
        == 88
        and p3["orbit1_full_stabilizer"]["uncovered_filtered_class_count"]
        == p3_stabilizer["uncovered_filtered_isomorphism_class_count"]
        == 6,
        "compact P3 stabilizer quotient disagrees",
    )
    require(
        p3["all_four_orbits_after_stabilizer"]["category_gauge_coset_weights"]
        == {
            "positive_weight": 1228,
            "saorin_guard_only": 8,
            "uncovered": 44,
        }
        and sum(
            p3["all_four_orbits_after_stabilizer"][
                "category_gauge_coset_weights"
            ].values()
        )
        == 1280,
        "compact P3 all-orbit coset weights disagree",
    )

    compact_p3_rows = p3["six_residual_representatives"]
    require(
        len(compact_p3_rows) == len(p3_qpa["cases"]) == 6,
        "compact P3 residual representative count disagrees",
    )
    for compact, stabilizer_row, qpa_case in zip(
        compact_p3_rows,
        p3_stabilizer["uncovered_filtered_isomorphism_representatives"],
        p3_qpa["cases"],
        strict=True,
    ):
        require(
            compact["canonical_tail_bits"]
            == stabilizer_row["canonical_tail_bits"]
            == qpa_case["canonical_tail_bits"],
            "compact P3 representative tail disagrees",
        )
        require(
            compact["gauge_coset_weight"]
            == stabilizer_row[
                "graded_stabilizer_orbit_size_on_gauge_cosets"
            ]
            and compact["raw_tail_weight"]
            == stabilizer_row["semidirect_raw_tail_orbit_size"],
            "compact P3 representative weight disagrees",
        )
        require(
            compact["qpa_status"] == qpa_case["status"]
            and compact["structurally_valid"]
            == qpa_case["all_structural_checks"],
            "compact P3 QPA status disagrees",
        )
        detailed_traces = qpa_case["simple_resolution_screen"]["traces"]
        require(
            [
                trace["dimension_vectors"]
                for trace in compact["simple_resolution_traces"]
            ]
            == [
                [row["dimension_vector"] for row in trace["rows"]]
                for trace in detailed_traces
            ],
            "compact P3 dimension trace disagrees",
        )
    require(
        p3["qpa"]["status_counts"]
        == {
            "bounded_unresolved": 5,
            "infinite_gldim_recurrence_certified": 1,
        }
        and p3["qpa"]["live_filtered_class_count_after_simple_screen"] == 5
        and p3["qpa"]["live_gauge_coset_weight_after_simple_screen"] == 40
        and p3["qpa"]["live_raw_tail_weight_after_simple_screen"] == 320
        and len(p3["five_pre_module_cycle_dimension_traces"]) == 5
        and p3["post_simple_screen_module_cycle"][
            "final_live_filtered_class_count"
        ]
        == 0,
        "compact P3 post-simple and post-module stages disagree",
    )

    p8_orbits = load(session / "profile-8-orbit-pilot.json")
    p8_reduction = load(session / "dim19_direct3x2_p8_reduction.json")
    p8_structural = load(
        session / "dim19_direct3x2_p8_qpa_all11_structural.json"
    )
    p8_qpa = load(session / "dim19_direct3x2_p8_qpa_all11_depth4.json")
    require(
        p8["homogeneous_flags"]["raw_flag_count"]
        == sum(
            row["orbit_size"]
            for row in p8_orbits["profiles"][0][
                "terminal_orbit_representatives"
            ]
        )
        == 4851
        and p8["homogeneous_flags"]["graded_orbit_count"] == 25,
        "compact P8 homogeneous counts disagree",
    )
    require(
        p8["projected_tails"]["raw_tail_assignment_count"]
        == p8_reduction["raw_tail_assignment_count"]
        == 6400
        and p8["projected_tails"]["raw_support_category_counts"]
        == p8_reduction["raw_support_category_counts"],
        "compact P8 raw-tail counts disagree",
    )
    require(
        p8["cubic_arrow_gauge"]["gauge_coset_count"]
        == p8_reduction["gauge_coset_count"]
        == 800
        and p8["cubic_arrow_gauge"]["initial_gauge_coset_category_counts"]
        == p8_reduction["initial_gauge_coset_category_counts"]
        == {
            "positive_weight": 718,
            "saorin_guard_only": 15,
            "uncovered": 67,
        },
        "compact P8 gauge counts disagree",
    )
    require(
        p8["full_graded_stabilizers"]["filtered_isomorphism_orbit_count"]
        == p8_reduction["filtered_isomorphism_orbit_count"]
        == 386
        and p8["full_graded_stabilizers"]["uncovered_filtered_class_count"]
        == 13,
        "compact P8 stabilizer reduction disagrees",
    )
    require(
        {
            (
                row["graded_orbit_index"],
                row["canonical_tail_bits"],
            )
            for row in p8["p8_theory"]["theory_excluded_representatives"]
        }
        == {(22, 12), (22, 28)},
        "compact P8 theory exclusions disagree",
    )
    require(
        p8["qpa"]["structurally_valid_presentation_count"]
        == sum(case["all_structural_checks"] for case in p8_structural["cases"])
        == 11
        and p8["qpa"]["status_counts"]
        == p8_qpa["status_counts"]
        == {"infinite_gldim_recurrence_certified": 11}
        and p8["qpa"]["live_filtered_class_count_after_qpa"] == 0,
        "compact P8 QPA closure disagrees",
    )

    compact_p8_rows = p8["eleven_qpa_recurrence_representatives"]
    require(
        len(compact_p8_rows)
        == len(p8_reduction["live_filtered_isomorphism_representatives"])
        == len(p8_qpa["cases"])
        == 11,
        "compact P8 recurrence representative count disagrees",
    )
    for compact, reduced, qpa_case in zip(
        compact_p8_rows,
        p8_reduction["live_filtered_isomorphism_representatives"],
        p8_qpa["cases"],
        strict=True,
    ):
        require(
            (
                compact["graded_orbit_index"],
                compact["canonical_tail_bits"],
            )
            == (
                reduced["graded_orbit_index"],
                reduced["canonical_tail_bits"],
            )
            == (
                qpa_case["graded_orbit_index"],
                qpa_case["canonical_tail_bits"],
            ),
            "compact P8 representative pair disagrees",
        )
        require(
            compact["gauge_coset_weight"]
            == reduced["graded_stabilizer_orbit_size_on_gauge_cosets"]
            and compact["raw_tail_weight"]
            == reduced["semidirect_raw_tail_orbit_size"],
            "compact P8 representative weight disagrees",
        )
        detailed_recurrence = qpa_case["simple_resolution_screen"]["recurrence"]
        require(
            compact["recurrence"] == detailed_recurrence,
            "compact P8 recurrence disagrees",
        )
    require(
        p8["qpa"]["recurrence_type_counts_by_source_depth"]
        == {"0": 4, "1": 7}
        and p8["qpa"]["qpa_excluded_gauge_coset_weight"] == 26
        and p8["qpa"]["qpa_excluded_raw_tail_weight"] == 208,
        "compact P8 recurrence types or weights disagree",
    )
    coverage = p8["complete_weighted_coverage"]
    require(
        coverage["filtered_isomorphism_classes"]["total"] == 386
        and sum(
            value
            for key, value in coverage["filtered_isomorphism_classes"].items()
            if key != "total"
        )
        == 386
        and coverage["gauge_cosets"]["total"] == 800
        and sum(
            value
            for key, value in coverage["gauge_cosets"].items()
            if key != "total"
        )
        == 800
        and coverage["raw_tails"]["total"] == 6400
        and sum(
            value
            for key, value in coverage["raw_tails"].items()
            if key != "total"
        )
        == 6400,
        "compact P8 complete weighted coverage does not close",
    )

    print("verified compact P3 summary against detailed scratch artifacts")
    print("verified P3 module-cycle closure of the five former residual classes")
    print("verified compact P8 summary against detailed scratch artifacts")
    print("verified P8 complete GF(2) closure: 386 classes, 800 cosets, 6400 tails")


if __name__ == "__main__":
    main()
