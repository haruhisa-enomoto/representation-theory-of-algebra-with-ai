#!/usr/bin/env python3
"""Apply maintained tensor-overlap profile screens to all D22 profiles."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    all_relation_overlap_product_capacity_terms,
    bipartite_window_overlap_violations,
    odd_relation_overlap_product_capacity_terms,
    opposite_bipartite_layers,
)


def side_overlap(source_layers):
    all_degree_terms = all_relation_overlap_product_capacity_terms(
        source_layers
    )
    odd_terms = odd_relation_overlap_product_capacity_terms(source_layers)
    all_degree_by_degree = {
        term.relation_degree: term.upper_bounds for term in all_degree_terms
    }
    if any(
        all_degree_by_degree[term.relation_degree] != term.upper_bounds
        for term in odd_terms
    ):
        raise AssertionError(
            "all-degree and odd-degree overlap implementations disagree"
        )
    violations = bipartite_window_overlap_violations(source_layers)
    return {
        "all_degree_profile_feasible": all(
            term.profile_feasible for term in all_degree_terms
        ),
        "all_degree_terms": [term.to_dict() for term in all_degree_terms],
        "odd_degree_terms": [term.to_dict() for term in odd_terms],
        "window_profile_feasible": not violations,
        "window_violations": [
            violation.to_dict() for violation in violations
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frontier", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    source = json.loads(args.frontier.read_text())
    rows = []
    for profile in source["profiles"]:
        layers = tuple(tuple(layer) for layer in profile["source_layers"])
        sides = {
            "left": side_overlap(layers),
            "right": side_overlap(opposite_bipartite_layers(layers)),
        }
        all_degree_survivor = all(
            row["all_degree_profile_feasible"] for row in sides.values()
        )
        window_survivor = all(
            row["window_profile_feasible"] for row in sides.values()
        )
        rows.append(
            {
                "label": profile["label"],
                "source_layers": profile["source_layers"],
                "sides": sides,
                "two_sided_all_degree_survivor": all_degree_survivor,
                "two_sided_window_survivor": window_survivor,
                "two_sided_combined_overlap_survivor": (
                    all_degree_survivor and window_survivor
                ),
                "two_sided_filtration_survivor": profile[
                    "two_sided_survivor"
                ],
            }
        )

    overlap_survivors = [
        row["label"]
        for row in rows
        if row["two_sided_combined_overlap_survivor"]
    ]
    filtration_survivors = [
        row["label"]
        for row in rows
        if row["two_sided_filtration_survivor"]
    ]
    if filtration_survivors:
        raise AssertionError(
            "the input filtration frontier was expected to be empty"
        )

    output = {
        "schema": "rank-two-dimension22-gldim5-overlap-frontier-v1",
        "status": "verified-computationally",
        "scope": (
            "all ten exact normalized D22 radical profiles, on A and A^op"
        ),
        "method": (
            "maintained adjacent all-degree tensor-overlap capacities and "
            "all three-factor window-overlap bounds"
        ),
        "source": str(args.frontier),
        "counts": {
            "input_profiles": len(rows),
            "all_degree_two_sided_survivors": sum(
                row["two_sided_all_degree_survivor"] for row in rows
            ),
            "window_two_sided_survivors": sum(
                row["two_sided_window_survivor"] for row in rows
            ),
            "combined_overlap_two_sided_survivors": len(
                overlap_survivors
            ),
            "filtration_two_sided_survivors": len(
                filtration_survivors
            ),
            "combined_final_survivors": sum(
                row["two_sided_combined_overlap_survivor"]
                and row["two_sided_filtration_survivor"]
                for row in rows
            ),
        },
        "overlap_survivor_labels": overlap_survivors,
        "filtration_survivor_labels": filtration_survivors,
        "gf2_presentation_boxes": [],
        "gf2_note": (
            "There is no normalized radical profile satisfying the "
            "arbitrary-field two-sided gldim<=5 filtration necessities, so "
            "no GF(2) presentation box exists in this D22 search scope."
        ),
        "profiles": rows,
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "rank-two-dimension22-gldim5/overlap.py "
            f"--frontier {args.frontier} --output {args.output}"
        ),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "counts": output["counts"],
                "overlap_survivor_labels": overlap_survivors,
                "gf2_presentation_boxes": [],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
