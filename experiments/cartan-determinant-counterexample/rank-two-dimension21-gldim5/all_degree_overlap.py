#!/usr/bin/env python3
"""Use the tensor-overlap product bound at every relation degree."""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import time
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_search.finite_pd import (  # noqa: E402
    FinitePdFiltrationSystem,
    IntegralConstraint,
    IntegralLinear,
    build_finite_pd_filtration_system,
    solve_filtration_system_cbc,
    solve_filtration_system_glpk,
)
from lib.cartan_rank_two import (  # noqa: E402
    all_relation_overlap_product_capacity_terms,
    odd_relation_overlap_product_capacity_terms,
    opposite_bipartite_layers,
)


def load_frontier_module():
    spec = importlib.util.spec_from_file_location(
        "d21_frontier",
        HERE / "frontier.py",
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load frontier module")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def all_degree_overlap_capacity(source_layers):
    """Return maintained degreewise and total minimal-relation capacities."""

    capacity = [[0, 0], [0, 0]]
    maintained = all_relation_overlap_product_capacity_terms(source_layers)
    for term in maintained:
        for source in range(2):
            target = (source + term.relation_degree) % 2
            value = term.upper_bounds[source]
            if value >= 0:
                capacity[source][target] += value
    return (
        tuple(tuple(row) for row in capacity),
        [term.to_dict() for term in maintained],
        all(term.profile_feasible for term in maintained),
    )


def with_relation_capacity(
    system: FinitePdFiltrationSystem,
    *,
    simple: int,
    capacity,
) -> FinitePdFiltrationSystem:
    constraints = list(system.constraints)
    for target in range(2):
        constraints.append(
            IntegralConstraint(
                name=f"b2_{target}_all_degree_overlap_capacity",
                expression=(
                    IntegralLinear.fixed(capacity[simple][target])
                    - system.betti[2][target]
                ),
                sense=">=",
            )
        )
    return FinitePdFiltrationSystem(
        simple=system.simple,
        terminal_degree=system.terminal_degree,
        variables=system.variables,
        constraints=tuple(constraints),
        betti=system.betti,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--overlap-frontier", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    input_data = json.loads(args.overlap_frontier.read_text())
    input_by_label = {
        row["label"]: row
        for row in input_data["profiles"]
        if row["two_sided_survivor"]
    }
    frontier = load_frontier_module()
    profiles_by_label = {
        row["label"]: row
        for row in frontier.profiles()
        if row["label"] in input_by_label
    }
    if profiles_by_label.keys() != input_by_label.keys():
        raise AssertionError("survivor labels do not reconstruct")

    started = time.monotonic()
    statuses = Counter()
    mismatches = 0
    rows = []
    for label, input_row in input_by_label.items():
        profile = profiles_by_label[label]
        source_layers_by_side = {
            "left": profile["source_layers"],
            "right": opposite_bipartite_layers(profile["source_layers"]),
        }
        overlap = {
            side: all_degree_overlap_capacity(source_layers)
            for side, source_layers in source_layers_by_side.items()
        }
        for side, source_layers in source_layers_by_side.items():
            generic_terms = {
                term["relation_degree"]: tuple(term["upper_bounds"])
                for term in overlap[side][1]
            }
            maintained_terms = odd_relation_overlap_product_capacity_terms(
                source_layers
            )
            if any(
                generic_terms[term.relation_degree] != term.upper_bounds
                for term in maintained_terms
            ):
                raise AssertionError(
                    "all-degree overlap formula disagrees with the maintained "
                    f"odd-degree implementation on {label}, {side}"
                )
        structurally_feasible = all(value[2] for value in overlap.values())
        simple_rows = []
        if structurally_feasible:
            for old_simple_row in input_row["simple_screens"]:
                side = old_simple_row["side"]
                simple = old_simple_row["simple"]
                degree_rows = []
                feasible_degrees = []
                for terminal_degree in old_simple_row[
                    "feasible_terminal_degrees"
                ]:
                    cartan, arrows, layers = frontier.side_data(profile, side)
                    base = build_finite_pd_filtration_system(
                        cartan=cartan,
                        arrows=arrows,
                        layers=layers,
                        simple=simple,
                        terminal_degree=terminal_degree,
                    )
                    if base is None:
                        raise AssertionError(
                            "input marked a preinfeasible degree feasible"
                        )
                    system = with_relation_capacity(
                        base,
                        simple=simple,
                        capacity=overlap[side][0],
                    )
                    glpk = solve_filtration_system_glpk(system)
                    cbc = solve_filtration_system_cbc(system)
                    statuses[glpk.status] += 1
                    if cbc.status != glpk.status:
                        mismatches += 1
                    degree_row = {
                        "terminal_degree": terminal_degree,
                        "status": glpk.status,
                    }
                    if glpk.status == "feasible":
                        feasible_degrees.append(terminal_degree)
                        degree_row["betti_witness"] = [
                            list(row)
                            for row in system.betti_witness(glpk.values)
                        ]
                    degree_rows.append(degree_row)
                simple_rows.append(
                    {
                        "side": side,
                        "simple": simple,
                        "relation_capacity": [
                            list(row) for row in overlap[side][0]
                        ],
                        "feasible_terminal_degrees": feasible_degrees,
                        "degrees": degree_rows,
                    }
                )

        feasible = {
            (row["side"], row["simple"]): bool(
                row["feasible_terminal_degrees"]
            )
            for row in simple_rows
        }
        left_survivor = structurally_feasible and all(
            feasible["left", simple] for simple in range(2)
        )
        right_survivor = structurally_feasible and all(
            feasible["right", simple] for simple in range(2)
        )
        rows.append(
            {
                "label": label,
                "source_layers": input_row["source_layers"],
                "structurally_feasible": structurally_feasible,
                "left_capacity": [list(row) for row in overlap["left"][0]],
                "right_capacity": [list(row) for row in overlap["right"][0]],
                "left_degree_terms": overlap["left"][1],
                "right_degree_terms": overlap["right"][1],
                "simple_screens": simple_rows,
                "left_survivor": left_survivor,
                "right_survivor": right_survivor,
                "two_sided_survivor": left_survivor and right_survivor,
                "exclusion_reasons": (
                    ["radical_profile_violates_tensor_overlap"]
                    if not structurally_feasible
                    else [
                        f"{side}_simple_{simple}_fails_all_degree_capacity"
                        for side in ("left", "right")
                        for simple in range(2)
                        if not feasible[side, simple]
                    ]
                ),
            }
        )

    if mismatches:
        raise AssertionError(f"GLPK/CBC mismatches: {mismatches}")
    survivors = [row["label"] for row in rows if row["two_sided_survivor"]]
    output = {
        "schema": "rank-two-d21-gldim5-all-degree-overlap-v1",
        "status": "verified-computationally",
        "scope": (
            "every survivor of the D21 odd-degree tensor-overlap filtration "
            "screen, on A and A^op"
        ),
        "method": (
            "apply the tensor-overlap product lemma at every adjacent radical "
            "degree; reject impossible profiles and use the resulting full "
            "minimal-relation capacity matrix in each exact filtration system"
        ),
        "counts": {
            "input_profiles": len(rows),
            "structurally_impossible_profiles": sum(
                not row["structurally_feasible"] for row in rows
            ),
            "solver_systems": sum(
                len(simple["degrees"])
                for row in rows
                for simple in row["simple_screens"]
            ),
            "solver_statuses": dict(statuses),
            "cbc_mismatches": mismatches,
            "left_survivors": sum(row["left_survivor"] for row in rows),
            "right_survivors": sum(row["right_survivor"] for row in rows),
            "two_sided_survivors": len(survivors),
            "excluded_profiles": len(rows) - len(survivors),
        },
        "seconds": time.monotonic() - started,
        "survivor_labels": survivors,
        "profiles": rows,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "counts": output["counts"],
                "seconds": output["seconds"],
                "survivor_labels": survivors,
                "excluded": [
                    {
                        "label": row["label"],
                        "reasons": row["exclusion_reasons"],
                    }
                    for row in rows
                    if not row["two_sided_survivor"]
                ],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
