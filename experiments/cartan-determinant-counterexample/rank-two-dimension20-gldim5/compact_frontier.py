#!/usr/bin/env python3
"""Assemble the compact exact D20 gldim<=5 survivor profile list."""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_projective_loewy_lengths,
    gldim_four_profile_screen,
    opposite_bipartite_layers,
)


CARTAN = ((4, 5), (5, 6))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frontier", type=Path, required=True)
    parser.add_argument("--odd-overlap", type=Path, required=True)
    parser.add_argument("--all-degree-overlap", type=Path, required=True)
    parser.add_argument("--window-overlap", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    base = json.loads(args.frontier.read_text())
    odd = json.loads(args.odd_overlap.read_text())
    all_degree = json.loads(args.all_degree_overlap.read_text())
    window = json.loads(args.window_overlap.read_text())
    odd_by_label = {row["label"]: row for row in odd["profiles"]}
    all_by_label = {row["label"]: row for row in all_degree["profiles"]}
    window_by_label = {row["label"]: row for row in window["profiles"]}

    rows = []
    for source in base["profiles"]:
        if not source["two_sided_survivor"]:
            continue
        label = source["label"]
        layers = tuple(tuple(layer) for layer in source["source_layers"])
        opposite_layers = opposite_bipartite_layers(layers)
        left_loewy = bipartite_projective_loewy_lengths(layers)
        right_loewy = bipartite_projective_loewy_lengths(opposite_layers)
        odd_row = odd_by_label[label]
        all_row = all_by_label.get(label)
        feasible_degrees = {
            f"{simple['side']}_S{simple['simple']}": simple[
                "feasible_terminal_degrees"
            ]
            for simple in source["simple_screens"]
        }
        if not odd_row["two_sided_survivor"]:
            new_status = "excluded_by_odd_relation_overlap_capacity"
            reasons = odd_row["exclusion_reasons"]
        elif all_row is not None and not all_row["two_sided_survivor"]:
            new_status = "profile_impossible_by_all_degree_tensor_overlap"
            reasons = all_row["exclusion_reasons"]
        elif (
            label in window_by_label
            and not window_by_label[label][
                "survives_all_window_overlap_bounds"
            ]
        ):
            new_status = (
                "profile_impossible_by_general_window_tensor_overlap"
            )
            reasons = ["radical_profile_violates_general_window_overlap"]
        else:
            new_status = "survives_all_current_gldim5_profile_screens"
            reasons = []
        rows.append(
            {
                "label": label,
                "arrow_pair": source["arrow_pair"],
                "profile_index": source["profile_index"],
                "source_layers": source["source_layers"],
                "feasible_terminal_degrees_before_overlap": feasible_degrees,
                "left_projective_loewy_lengths": list(left_loewy),
                "right_projective_loewy_lengths": list(right_loewy),
                "prior_claim_95_gldim4_profile_status": (
                    gldim_four_profile_screen(CARTAN, layers).status
                ),
                "prior_claim_114_uniform_loewy_applies": (
                    len(set(left_loewy)) == 1 or len(set(right_loewy)) == 1
                ),
                "new_status": new_status,
                "new_screen_reasons": reasons,
            }
        )

    if len(rows) != 18:
        raise AssertionError("the compact input frontier is not 18 profiles")
    statuses = Counter(row["new_status"] for row in rows)
    expected = Counter(
        {
            "excluded_by_odd_relation_overlap_capacity": 5,
            "profile_impossible_by_all_degree_tensor_overlap": 6,
            "profile_impossible_by_general_window_tensor_overlap": 1,
            "survives_all_current_gldim5_profile_screens": 6,
        }
    )
    if statuses != expected:
        raise AssertionError(f"compact status partition changed: {statuses}")
    if any(row["prior_claim_114_uniform_loewy_applies"] for row in rows):
        raise AssertionError("a D20 survivor unexpectedly entered Claim 114")
    expected_base_counts = {
        "profiles": 131,
        "systems": 2_620,
        "preinfeasible": 524,
        "solver_calls": 2_096,
        "solver_statuses": {"infeasible": 1_905, "feasible": 191},
        "cbc_mismatches": None,
        "left_survivors": 29,
        "right_survivors": 23,
        "two_sided_survivors": 18,
    }
    if base["counts"] != expected_base_counts:
        raise AssertionError("the exact D20 filtration census changed")
    expected_survivors = {
        "D20-direct-(2,2)-P1",
        "D20-direct-(2,2)-P4",
        "D20-direct-(2,2)-P6",
        "D20-direct-(2,2)-P22",
        "D20-direct-(2,2)-P49",
        "D20-direct-(3,2)-P20",
    }
    if {
        row["label"]
        for row in rows
        if row["new_status"]
        == "survives_all_current_gldim5_profile_screens"
    } != expected_survivors:
        raise AssertionError("the exact six-profile D20 frontier changed")

    output = {
        "schema": "rank-two-d20-gldim5-frontier-v1",
        "status": "verified-computationally",
        "scope": (
            "the exact 18 two-sided profile survivors of the all-stage "
            "filtration-packing screen for C=[[4,5],[5,6]], before and after "
            "the tensor-overlap refinements"
        ),
        "prior_coverage": {
            "claim_94": (
                "all are already known to have gldim>3; this is superseded "
                "here by Claim 95"
            ),
            "claim_95": (
                "all are already known to have gldim>4; therefore a live "
                "gldim<=5 algebra in this list would have gldim exactly 5"
            ),
            "claim_114": (
                "none has uniform left or right projective Loewy length, so "
                "the finitistic-dimension-zero theorem removes none"
            ),
            "structural_profile_impossibility_before_this_screen": (
                "none recorded for these 18 merely from Claims 94, 95, or 114"
            ),
        },
        "counts": {
            "filtration_frontier": base["counts"],
            "input_profiles": len(rows),
            "new_statuses": dict(statuses),
            "prior_gldim4_statuses": dict(
                Counter(
                    row["prior_claim_95_gldim4_profile_status"] for row in rows
                )
            ),
        },
        "profiles": rows,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))


if __name__ == "__main__":
    main()
