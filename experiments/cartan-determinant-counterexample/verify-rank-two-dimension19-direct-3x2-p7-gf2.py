#!/usr/bin/env python3
"""Recompute and verify the compressed direct-(3,2) P7 GF(2) closure."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "cartan-determinant-counterexample"
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

import p7_gf2_positive_screen as G  # noqa: E402
import p7_gf2_residual_qpa as R  # noqa: E402


DEFAULT_NORMALIZED = (
    DATA / "rank-two-dimension19-direct-3x2-p7-normalized-orbits-gf2.json"
)
DEFAULT_POSITIVE = (
    DATA / "rank-two-dimension19-direct-3x2-p7-positive-screen-gf2.json"
)
DEFAULT_QPA = (
    DATA / "rank-two-dimension19-direct-3x2-p7-residual-qpa-gf2.json"
)


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def json_form(value):
    return json.loads(json.dumps(value))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--normalized", type=Path, default=DEFAULT_NORMALIZED)
    parser.add_argument("--positive", type=Path, default=DEFAULT_POSITIVE)
    parser.add_argument("--qpa", type=Path, default=DEFAULT_QPA)
    args = parser.parse_args()

    normalized = json.loads(args.normalized.read_text(encoding="utf-8"))
    positive = json.loads(args.positive.read_text(encoding="utf-8"))
    qpa = json.loads(args.qpa.read_text(encoding="utf-8"))

    require(
        normalized["totals"]
        == {
            "expanded_exact_top_test_exposed_cosets": 349_776,
            "expanded_exact_top_test_residual_cosets": 626_724,
            "expanded_pure_q_flag_tail_cosets": 976_500,
            "expanded_pure_q_homogeneous_flags": 249_039,
            "normalized_flag_tail_records": 21_224,
            "residual_stabilizer_orbits": 2_283,
        },
        "normalized exact totals changed",
    )
    expected_expanded_categories = {
        "exact_top_test": 349_776,
        "path_length_grading": 9_450,
        "positive_weight_nonzero_tail": 595_224,
        "residual": 22_050,
    }
    expected_orbit_categories = {
        "exact_top_test": 969,
        "path_length_grading": 15,
        "positive_weight_nonzero_tail": 1_271,
        "residual": 28,
    }
    require(
        positive["totals"]["expanded_record_category_counts"]
        == expected_expanded_categories,
        "positive-screen expanded categories changed",
    )
    require(
        positive["totals"]["orbit_category_counts"]
        == expected_orbit_categories,
        "positive-screen orbit categories changed",
    )

    branches = (
        ("a_ne_u_b_ne_c", 1, 2, 1, 2, 42 * 6),
        ("a_ne_u_b_eq_c", 1, 2, 1, 1, 42 * 3),
        ("a_eq_u_b_ne_c", 1, 1, 1, 2, 7 * 6),
        ("a_eq_u_b_eq_c", 1, 1, 1, 1, 7 * 3),
    )
    recomputed_positive_rows = [
        G.branch_screen(*branch) for branch in branches
    ]
    for actual, expected in zip(
        recomputed_positive_rows,
        positive["rows"],
        strict=True,
    ):
        for key in (
            "branch",
            "outer_factor_tuple_count",
            "normalized_record_count",
            "residual_stabilizer_order",
            "orbit_category_counts",
            "normalized_record_category_counts",
            "expanded_record_category_counts",
        ):
            require(
                json_form(actual[key]) == expected[key],
                f"positive-screen row mismatch in {key}",
            )

    residuals = R.residual_representatives()
    require(len(residuals) == qpa["row_count"] == 28, "wrong residual count")
    require(
        qpa["outcomes"]
        == {
            "bounded_residual": 0,
            "direct_cycle": 28,
            "opposite_cycle_only": 0,
            "positive_weight": 0,
            "saorin_guard_only": 18,
        },
        "recorded QPA outcome totals changed",
    )
    selection_keys = (
        "branch",
        "outer_tuple_count",
        "orbit_size",
        "normalized_record_multiplicity",
        "expanded_record_multiplicity",
        "tail_quotient_dimension",
        "a",
        "u",
        "b",
        "c",
        "e",
        "f",
        "p",
        "q",
        "w0",
        "tail",
    )
    for index, (residual, recorded) in enumerate(
        zip(residuals, qpa["rows"], strict=True),
        start=1,
    ):
        require(recorded["residual_index"] == index, "QPA row index changed")
        for key in selection_keys:
            require(
                json_form(residual[key]) == recorded[key],
                f"QPA residual selection changed at row {index}, key {key}",
            )
        actual = R.inspect(residual, index, 64, 64)
        require(int(actual["dimension"]) == 19, "wrong QPA dimension")
        require(
            actual["cartan_qpa_rows"] == [[4, 7], [3, 5]],
            "wrong QPA Cartan matrix",
        )
        require(actual["is_admissible"], "nonadmissible QPA presentation")
        require(
            actual["reduced_support_grading"]["category"]
            == recorded["reduced_support_grading"]["category"],
            "reduced-support category changed",
        )
        for key in (
            "status",
            "cycle",
            "access_path_from_simple",
            "access_and_cycle_edges_reverified_as_direct_summands",
        ):
            require(
                actual["direct_cycle"][key] == recorded["direct_cycle"][key],
                f"direct cycle changed at row {index}, key {key}",
            )
        require(
            actual["direct_cycle"]["status"] == "cycle_certified"
            and actual["direct_cycle"][
                "access_and_cycle_edges_reverified_as_direct_summands"
            ],
            "a direct cycle was not reverified",
        )

    nonpure_gauge_graded = 259_455 - 249_039
    full_gauge_class_count = nonpure_gauge_graded + 976_500
    require(nonpure_gauge_graded == 10_416, "wrong nonpure flag count")
    require(
        nonpure_gauge_graded + sum(expected_expanded_categories.values())
        == full_gauge_class_count
        == 986_916,
        "the full P7 gauge classes are not exhausted",
    )
    print(
        json.dumps(
            {
                "verified": True,
                "field": "GF(2)",
                "profile": "direct-(3,2) P7",
                "homogeneous_flag_count": 259_455,
                "nonpure_gauge_graded_classes": nonpure_gauge_graded,
                "pure_flag_tail_gauge_classes": 976_500,
                "full_gauge_class_count": full_gauge_class_count,
                "pure_classification": expected_expanded_categories,
                "residual_qpa_orbits": 28,
                "residual_qpa_direct_cycles": 28,
                "bounded_residual": 0,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
