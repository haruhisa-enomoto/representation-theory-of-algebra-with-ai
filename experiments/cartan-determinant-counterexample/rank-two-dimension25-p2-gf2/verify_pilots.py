#!/usr/bin/env python3
"""Verify the Route 1/2 pilot artifacts against the maintained P2 closure."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "data/cartan-determinant-counterexample"
ROUTE1 = DATA / "rank-two-dimension25-p2-gf2-resolution-first.json"
CONTROL = DATA / "rank-two-dimension25-p2-gf2-direct-control.json"
ROUTE2 = DATA / "rank-two-dimension25-p2-gf2-direct-existential.json"
CLOSURE = DATA / "rank-two-dimension25-p2-gf2-closure.json"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def freeze(value):
    if isinstance(value, list):
        return tuple(freeze(item) for item in value)
    if isinstance(value, dict):
        return tuple(sorted((key, freeze(item)) for key, item in value.items()))
    return value


def main() -> None:
    route1 = json.loads(ROUTE1.read_text())
    control = json.loads(CONTROL.read_text())
    route2 = json.loads(ROUTE2.read_text())
    closure = json.loads(CLOSURE.read_text())

    require(
        route1["schema"] == "p2-resolution-first-complete-comparison-v1",
        "Route 1 schema changed",
    )
    templates = route1["template_models"]["claim171_enriched"]
    tables = templates["tables"]
    require(templates["complete"] is True, "Route 1 enumeration is incomplete")
    require(len(tables) == 261, "Route 1 template count changed")
    require(
        len({freeze(table) for table in tables}) == 261,
        "Route 1 templates are not distinct",
    )
    require(
        route1["comparison"]["right_template_betti_2_intersection_count"] == 0,
        "Route 1 right second-Betti intersection is nonempty",
    )
    require(
        route1["comparison"]["opposite_template_betti_2_intersection_count"] == 0,
        "Route 1 opposite second-Betti intersection is nonempty",
    )
    require(
        route1["comparison"]["minimum_template_beta_2_S1_P0"] == 2,
        "Route 1 template lower bound changed",
    )
    require(
        route1["comparison"]["maximum_actual_right_beta_2_S1_P0"] == 1,
        "Route 1 actual upper bound changed",
    )
    require(
        route1["sharp_bound_solver"]["glpk"]["status"] == "infeasible"
        and route1["sharp_bound_solver"]["cbc"]["status"] == "infeasible",
        "Route 1 sharp-bound solver check changed",
    )
    require(
        route1["actual_qpa"]["tail_count"]
        == closure["counts"]["terminal_flat_raw_tails"]
        == 256,
        "Route 1 and the P2 closure disagree on the exact tail count",
    )

    require(control["solve"]["result"] == "sat", "positive control is not SAT")
    require(
        control["negative_control"]["solve"]["result"] == "unsat",
        "shortened negative control is not UNSAT",
    )
    require(
        control["qpa_validation"]["right"]["global_dimension"] == 2
        and control["qpa_validation"]["left_via_opposite"]["global_dimension"] == 2,
        "QPA control global dimension changed",
    )

    first = templates["tables"][0]
    selected = route2["fixed_qpa_right_betti_template"]
    expected_selected = {
        "S0": [[1, 0], [0, 2], *[first[str(degree)][0] for degree in range(2, 6)]],
        "S1": [[0, 1], [2, 0], *[first[str(degree)][1] for degree in range(2, 5)]],
    }
    require(
        selected == expected_selected,
        "Route 2 did not use the lexicographically first Route 1 template",
    )
    family = route2["family"]
    require(
        family["tail_equations"]["point_count"] == 256
        and family["qpa_anchored_multiplication_tail_count"] == 256
        and family["anchors_form_basis_for_all_256_tails"] is True,
        "Route 2 family audit is incomplete",
    )
    encoding = route2["actual_one_side_encoding"]
    require(
        encoding["boolean_equivalent_variables"] == 51_048
        and encoding["packed_z3_symbols"] == 872
        and encoding["solver_assertions"] == 1_323,
        "Route 2 encoding size changed",
    )
    require(route2["solve"]["result"] == "unsat", "Route 2 pilot is not UNSAT")
    require(
        route2["candidate_qpa_validation"] is None,
        "an unexpected Route 2 candidate is present",
    )

    print(
        json.dumps(
            {
                "status": "passed",
                "route1_complete_templates": 261,
                "route1_actual_qpa_tails": 256,
                "route1_second_betti_intersection": 0,
                "route2_controls": {"positive": "sat", "negative": "unsat"},
                "route2_scope": "one template over all 256 P2 tails",
                "route2_result": "unsat",
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
