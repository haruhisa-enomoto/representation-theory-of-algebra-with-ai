#!/usr/bin/env python3
"""Sharpen the D20 gldim<=5 frontier by odd tensor-overlap capacity."""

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
    odd_relation_overlap_product_capacity_terms,
    opposite_bipartite_layers,
)


def load_frontier_module():
    spec = importlib.util.spec_from_file_location(
        "d20_frontier",
        HERE / "frontier.py",
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load frontier module")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sharpened_system(
    system: FinitePdFiltrationSystem,
    *,
    simple: int,
    off_diagonal_relation_upper: tuple[int, int],
) -> FinitePdFiltrationSystem:
    other = 1 - simple
    constraint = IntegralConstraint(
        name=f"b2_{other}_overlap_product_capacity",
        expression=(
            IntegralLinear.fixed(off_diagonal_relation_upper[simple])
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


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frontier", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    frontier_data = json.loads(args.frontier.read_text())
    source_by_label = {
        row["label"]: row
        for row in frontier_data["profiles"]
        if row["two_sided_survivor"]
    }
    frontier = load_frontier_module()
    profiles_by_label = {
        row["label"]: row
        for row in frontier.profiles()
        if row["label"] in source_by_label
    }
    if profiles_by_label.keys() != source_by_label.keys():
        raise AssertionError("survivor labels do not reconstruct")

    started = time.monotonic()
    preinfeasible = 0
    statuses = Counter()
    mismatches = 0
    rows = []
    for label, source_row in source_by_label.items():
        profile = profiles_by_label[label]
        side_layers = {
            "left": profile["source_layers"],
            "right": opposite_bipartite_layers(profile["source_layers"]),
        }
        side_upper = {}
        for side in ("left", "right"):
            terms = odd_relation_overlap_product_capacity_terms(
                side_layers[side]
            )
            side_upper[side] = tuple(
                sum(term.upper_bounds[source] for term in terms)
                for source in range(2)
            )

        simple_rows = []
        for old_simple_row in source_row["simple_screens"]:
            side = old_simple_row["side"]
            simple = old_simple_row["simple"]
            degree_rows = []
            feasible_degrees = []
            for terminal_degree in old_simple_row["feasible_terminal_degrees"]:
                cartan, arrows, layers = frontier.side_data(profile, side)
                base = build_finite_pd_filtration_system(
                    cartan=cartan,
                    arrows=arrows,
                    layers=layers,
                    simple=simple,
                    terminal_degree=terminal_degree,
                )
                if base is None:
                    preinfeasible += 1
                    degree_rows.append(
                        {
                            "terminal_degree": terminal_degree,
                            "status": "preinfeasible",
                        }
                    )
                    continue
                system = sharpened_system(
                    base,
                    simple=simple,
                    off_diagonal_relation_upper=side_upper[side],
                )
                glpk = solve_filtration_system_glpk(system)
                cbc = solve_filtration_system_cbc(system)
                statuses[glpk.status] += 1
                if cbc.status != glpk.status:
                    mismatches += 1
                row = {
                    "terminal_degree": terminal_degree,
                    "status": glpk.status,
                    "old_first_last_upper": old_simple_row["relation_upper"][
                        1 - simple
                    ],
                    "overlap_product_upper": side_upper[side][simple],
                }
                if glpk.status == "feasible":
                    feasible_degrees.append(terminal_degree)
                    row["betti_witness"] = [
                        list(betti_row)
                        for betti_row in system.betti_witness(glpk.values)
                    ]
                degree_rows.append(row)
            simple_rows.append(
                {
                    "side": side,
                    "simple": simple,
                    "overlap_product_upper": side_upper[side][simple],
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
        left_survivor = all(feasible["left", simple] for simple in range(2))
        right_survivor = all(feasible["right", simple] for simple in range(2))
        rows.append(
            {
                "label": label,
                "source_layers": source_row["source_layers"],
                "left_overlap_product_upper": list(side_upper["left"]),
                "right_overlap_product_upper": list(side_upper["right"]),
                "simple_screens": simple_rows,
                "left_survivor": left_survivor,
                "right_survivor": right_survivor,
                "two_sided_survivor": left_survivor and right_survivor,
                "exclusion_reasons": [
                    f"{side}_simple_{simple}_fails_overlap_capacity"
                    for side in ("left", "right")
                    for simple in range(2)
                    if not feasible[side, simple]
                ],
            }
        )

    if preinfeasible:
        raise AssertionError("an independently feasible base degree disappeared")
    if mismatches:
        raise AssertionError(f"GLPK/CBC mismatches: {mismatches}")
    survivors = [row["label"] for row in rows if row["two_sided_survivor"]]
    output = {
        "schema": "rank-two-d20-gldim5-odd-overlap-capacity-v1",
        "status": "verified-computationally",
        "scope": (
            "all 18 two-sided survivors and every terminal degree that passed "
            "the maintained all-stage filtration system"
        ),
        "method": (
            "replace first/last-deletion off-diagonal minimal-relation "
            "capacity by the exact tensor-overlap product upper bound, then "
            "resolve the strengthened integer systems on A and A^op"
        ),
        "counts": {
            "input_profiles": len(rows),
            "systems": sum(
                len(simple["degrees"])
                for row in rows
                for simple in row["simple_screens"]
            ),
            "status_counts": dict(statuses),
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
