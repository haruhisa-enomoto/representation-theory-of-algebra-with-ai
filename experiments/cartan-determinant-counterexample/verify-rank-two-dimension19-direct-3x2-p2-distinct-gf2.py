#!/usr/bin/env python3
"""Recompute and verify the compact P2 `ka != ku` GF(2) closure summary."""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DEFAULT_SUMMARY = (
    ROOT
    / "data"
    / "cartan-determinant-counterexample"
    / "rank-two-dimension19-direct-3x2-p2-distinct-gf2-summary.json"
)


def load_screen_module():
    spec = importlib.util.spec_from_file_location(
        "p1p2_screen",
        HERE
        / "rank-two-dimension19-direct-3x2-p1-p2-tail-screen-gf2.py",
    )
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def normalized_row(row: dict) -> dict:
    counts = row["coset_counts"]
    return {
        "tail_gauge_coset_count": row["coset_count"],
        "self_summand_exposed_cosets": counts["some_gauge_fires"],
        "positive_graded_cosets": counts[
            "no_gauge_fires_some_partial_positive_weight"
        ],
        "residual_cosets": counts[
            "no_gauge_fires_no_partial_positive_weight"
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--summary", type=Path, default=DEFAULT_SUMMARY)
    args = parser.parse_args()
    summary = json.loads(args.summary.read_text(encoding="utf-8"))

    require(
        summary["schema"]
        == "cartan-determinant-dim19-direct32-p2-distinct-gf2-closure-v1",
        "unexpected summary schema",
    )
    require(summary["field"] == "GF(2)", "the field must be GF(2)")
    model = summary["projected_tail_model"]
    require(model["tail_coordinate_count"] == 13, "wrong tail dimension")
    require(model["cubic_arrow_gauge_rank"] == 5, "wrong gauge rank")
    require(
        model["tail_gauge_cosets_per_incidence"] == 256,
        "wrong per-incidence coset count",
    )

    screen = load_screen_module()
    recomputed = [
        screen.orbit_screen(name, signature)
        for name, signature in screen.selected_flags()
        if "a!=u" in name
    ]
    require(len(recomputed) == 6, "expected six incidence representatives")
    expected_rows = summary["incidence_rows"]
    require(len(expected_rows) == 6, "summary must have six incidence rows")

    for index, (actual, expected) in enumerate(
        zip(recomputed, expected_rows, strict=True),
        start=1,
    ):
        require(actual["tail_dimension"] == 13, f"row {index}: tail dimension")
        require(actual["gauge_rank"] == 5, f"row {index}: gauge rank")
        observed = normalized_row(actual)
        recorded = {
            key: expected[key]
            for key in (
                "tail_gauge_coset_count",
                "self_summand_exposed_cosets",
                "positive_graded_cosets",
                "residual_cosets",
            )
        }
        require(observed == recorded, f"row {index}: category mismatch")
        require(
            sum(
                recorded[key]
                for key in (
                    "self_summand_exposed_cosets",
                    "positive_graded_cosets",
                    "residual_cosets",
                )
            )
            == recorded["tail_gauge_coset_count"]
            == 2 ** (13 - 5),
            f"row {index}: categories do not exhaust the gauge quotient",
        )

    totals = {
        key: sum(row[key] for row in expected_rows)
        for key in (
            "tail_gauge_coset_count",
            "self_summand_exposed_cosets",
            "positive_graded_cosets",
            "residual_cosets",
        )
    }
    require(totals == {
        key: summary["totals"][key] for key in totals
    }, "recorded totals do not equal the six-row sums")
    require(
        totals
        == {
            "tail_gauge_coset_count": 1536,
            "self_summand_exposed_cosets": 888,
            "positive_graded_cosets": 648,
            "residual_cosets": 0,
        },
        "unexpected closure totals",
    )
    print(
        json.dumps(
            {
                "verified": True,
                "incidence_count": 6,
                **totals,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
