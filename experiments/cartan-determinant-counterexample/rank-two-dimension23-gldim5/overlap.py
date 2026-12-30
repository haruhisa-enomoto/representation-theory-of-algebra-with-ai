#!/usr/bin/env python3
"""Sharpen the D23 gldim<=5 frontier by maintained overlap bounds."""

from __future__ import annotations

import argparse
import collections
import json
import shlex
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_search import (  # noqa: E402
    FinitePdFiltrationSystem,
    IntegralConstraint,
    IntegralLinear,
    build_finite_pd_filtration_system,
    matrix_transpose,
    solve_filtration_system_cbc,
    solve_filtration_system_glpk,
)
from lib.cartan_rank_two import (  # noqa: E402
    all_relation_overlap_product_capacity_terms,
    bipartite_window_overlap_violations,
    odd_relation_overlap_product_capacity_terms,
    opposite_bipartite_layers,
)


def tuple_matrix(matrix):
    return tuple(tuple(row) for row in matrix)


def tuple_layers(layers):
    return tuple(tuple_matrix(layer) for layer in layers)


def side_data(profile, side: str):
    cartan = tuple_matrix(profile["cartan"])
    arrows = tuple_matrix(profile["arrows"])
    layers = tuple_layers(profile["matrix_layers"])
    if side == "left":
        return cartan, arrows, layers
    if side == "right":
        return (
            matrix_transpose(cartan),
            matrix_transpose(arrows),
            tuple(matrix_transpose(layer) for layer in layers),
        )
    raise ValueError(side)


def with_odd_capacity(
    system: FinitePdFiltrationSystem,
    *,
    simple: int,
    off_diagonal_upper: tuple[int, int],
) -> FinitePdFiltrationSystem:
    other = 1 - simple
    constraint = IntegralConstraint(
        name=f"b2_{other}_odd_overlap_capacity",
        expression=(
            IntegralLinear.fixed(off_diagonal_upper[simple])
            - system.betti[2][other]
        ),
        sense=">=",
    )
    return FinitePdFiltrationSystem(
        simple=system.simple,
        terminal_degree=system.terminal_degree,
        variables=system.variables,
        constraints=(*system.constraints, constraint),
        betti=system.betti,
    )


def all_degree_capacity(source_layers):
    capacity = [[0, 0], [0, 0]]
    terms = all_relation_overlap_product_capacity_terms(source_layers)
    for term in terms:
        for source in range(2):
            target = (source + term.relation_degree) % 2
            value = term.upper_bounds[source]
            if value >= 0:
                capacity[source][target] += value
    return (
        tuple(tuple(row) for row in capacity),
        [term.to_dict() for term in terms],
        all(term.profile_feasible for term in terms),
    )


def with_all_degree_capacity(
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


def solve_checked(system, statistics):
    started = time.monotonic()
    try:
        glpk = solve_filtration_system_glpk(system)
        status = glpk.status
        values = glpk.values
    except RuntimeError as error:
        if "PROBLEM HAS NO FEASIBLE SOLUTION" not in str(error):
            raise
        statistics["glpk_alternate_infeasible_markers"] += 1
        status = "infeasible"
        values = {}
    statistics["glpk_seconds"] += time.monotonic() - started
    cbc = solve_filtration_system_cbc(system)
    statistics["cbc_seconds"] += cbc.seconds
    statistics["statuses"][status] += 1
    statistics["systems"] += 1
    if cbc.status != status:
        statistics["cbc_mismatches"] += 1
    return status, values


def simple_stage(
    *,
    profile,
    old_simple_row,
    transform,
    statistics,
):
    side = old_simple_row["side"]
    simple = old_simple_row["simple"]
    feasible_degrees = []
    degree_rows = []
    for terminal_degree in old_simple_row["feasible_terminal_degrees"]:
        cartan, arrows, layers = side_data(profile, side)
        base = build_finite_pd_filtration_system(
            cartan=cartan,
            arrows=arrows,
            layers=layers,
            simple=simple,
            terminal_degree=terminal_degree,
        )
        if base is None:
            raise AssertionError("a prior feasible system became preinfeasible")
        system = transform(base, side, simple)
        status, values = solve_checked(system, statistics)
        row = {
            "terminal_degree": terminal_degree,
            "status": status,
        }
        if status == "feasible":
            feasible_degrees.append(terminal_degree)
            row["betti_witness"] = [
                list(betti_row)
                for betti_row in system.betti_witness(values)
            ]
        degree_rows.append(row)
    return {
        "side": side,
        "simple": simple,
        "feasible_terminal_degrees": feasible_degrees,
        "degrees": degree_rows,
    }


def stage_survival(simple_rows):
    feasible = {
        (row["side"], row["simple"]): bool(
            row["feasible_terminal_degrees"]
        )
        for row in simple_rows
    }
    left = all(feasible["left", simple] for simple in range(2))
    right = all(feasible["right", simple] for simple in range(2))
    return left, right


def fresh_statistics():
    return {
        "systems": 0,
        "statuses": collections.Counter(),
        "glpk_alternate_infeasible_markers": 0,
        "cbc_mismatches": 0,
        "glpk_seconds": 0.0,
        "cbc_seconds": 0.0,
    }


def encoded_statistics(statistics):
    return {
        **statistics,
        "statuses": dict(sorted(statistics["statuses"].items())),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frontier", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    started = time.monotonic()
    source = json.loads(args.frontier.read_text())
    base_profiles = [
        profile
        for profile in source["profiles"]
        if profile["two_sided_survivor"]
    ]
    odd_statistics = fresh_statistics()
    all_statistics = fresh_statistics()
    rows = []

    for profile in base_profiles:
        left_layers = tuple(
            tuple(layer) for layer in profile["source_layers"]
        )
        source_layers = {
            "left": left_layers,
            "right": opposite_bipartite_layers(left_layers),
        }
        odd_terms = {
            side: odd_relation_overlap_product_capacity_terms(layers)
            for side, layers in source_layers.items()
        }
        odd_upper = {
            side: tuple(
                sum(term.upper_bounds[source] for term in terms)
                for source in range(2)
            )
            for side, terms in odd_terms.items()
        }

        def odd_transform(system, side, simple):
            return with_odd_capacity(
                system,
                simple=simple,
                off_diagonal_upper=odd_upper[side],
            )

        odd_simple_rows = [
            simple_stage(
                profile=profile,
                old_simple_row=simple,
                transform=odd_transform,
                statistics=odd_statistics,
            )
            for simple in profile["simple_screens"]
        ]
        odd_left, odd_right = stage_survival(odd_simple_rows)
        odd_survivor = odd_left and odd_right
        odd_row = {
            "left_upper": list(odd_upper["left"]),
            "right_upper": list(odd_upper["right"]),
            "simple_screens": odd_simple_rows,
            "left_survivor": odd_left,
            "right_survivor": odd_right,
            "two_sided_survivor": odd_survivor,
        }

        all_row = None
        window_row = None
        final_survivor = False
        if odd_survivor:
            overlap = {
                side: all_degree_capacity(layers)
                for side, layers in source_layers.items()
            }
            structural = all(
                result[2] for result in overlap.values()
            )
            all_simple_rows = []
            all_left = False
            all_right = False
            if structural:

                def all_transform(system, side, simple):
                    return with_all_degree_capacity(
                        system,
                        simple=simple,
                        capacity=overlap[side][0],
                    )

                all_simple_rows = [
                    simple_stage(
                        profile=profile,
                        old_simple_row=simple,
                        transform=all_transform,
                        statistics=all_statistics,
                    )
                    for simple in odd_simple_rows
                ]
                all_left, all_right = stage_survival(all_simple_rows)
            all_survivor = structural and all_left and all_right
            all_row = {
                "structurally_feasible": structural,
                "left_capacity": [
                    list(row) for row in overlap["left"][0]
                ],
                "right_capacity": [
                    list(row) for row in overlap["right"][0]
                ],
                "left_terms": overlap["left"][1],
                "right_terms": overlap["right"][1],
                "simple_screens": all_simple_rows,
                "left_survivor": all_left,
                "right_survivor": all_right,
                "two_sided_survivor": all_survivor,
            }
            if all_survivor:
                violations = {
                    side: [
                        violation.to_dict()
                        for violation in bipartite_window_overlap_violations(
                            layers
                        )
                    ]
                    for side, layers in source_layers.items()
                }
                final_survivor = not any(violations.values())
                window_row = {
                    "left_violations": violations["left"],
                    "right_violations": violations["right"],
                    "two_sided_survivor": final_survivor,
                }

        rows.append(
            {
                "label": profile["label"],
                "cartan": profile["cartan"],
                "arrow_pair": profile["arrow_pair"],
                "profile_index": profile["profile_index"],
                "source_layers": profile["source_layers"],
                "odd_overlap": odd_row,
                "all_degree_overlap": all_row,
                "window_overlap": window_row,
                "final_survivor": final_survivor,
            }
        )

    if odd_statistics["cbc_mismatches"] or all_statistics["cbc_mismatches"]:
        raise AssertionError("GLPK/CBC status mismatch")
    odd_survivors = [
        row["label"]
        for row in rows
        if row["odd_overlap"]["two_sided_survivor"]
    ]
    all_survivors = [
        row["label"]
        for row in rows
        if row["all_degree_overlap"] is not None
        and row["all_degree_overlap"]["two_sided_survivor"]
    ]
    final_survivors = [
        row["label"] for row in rows if row["final_survivor"]
    ]
    output = {
        "schema": "rank-two-dimension23-gldim5-overlap-frontier-v1",
        "status": "verified-computationally",
        "scope": (
            "all exact two-sided survivors of the D23 filtration frontier, "
            "on A and A^op"
        ),
        "method": (
            "maintained odd and all-degree tensor-overlap capacities inside "
            "the exact filtration systems, followed by all three-factor "
            "window-overlap bounds"
        ),
        "counts": {
            "base_filtration_survivors": len(base_profiles),
            "odd_overlap": encoded_statistics(odd_statistics),
            "odd_overlap_survivors": len(odd_survivors),
            "all_degree_structurally_impossible": sum(
                row["all_degree_overlap"] is not None
                and not row["all_degree_overlap"]["structurally_feasible"]
                for row in rows
            ),
            "all_degree_overlap": encoded_statistics(all_statistics),
            "all_degree_overlap_survivors": len(all_survivors),
            "window_overlap_survivors": len(final_survivors),
        },
        "odd_overlap_survivor_labels": odd_survivors,
        "all_degree_overlap_survivor_labels": all_survivors,
        "final_survivor_labels": final_survivors,
        "seconds": time.monotonic() - started,
        "command": "uv run python " + shlex.join(sys.argv),
        "profiles": rows,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "counts": output["counts"],
                "odd_survivor_labels": odd_survivors,
                "all_degree_survivor_labels": all_survivors,
                "final_survivor_labels": final_survivors,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
