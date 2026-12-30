#!/usr/bin/env python3
"""Exact two-sided D20 rank-two gldim<=5 filtration-packing frontier."""

from __future__ import annotations

import argparse
import json
import resource
import sys
import time
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_search import (  # noqa: E402
    Matrix,
    build_finite_pd_filtration_system,
    matrix_transpose,
    quadratic_relation_lower_bounds,
    relation_capacity_matrix,
    solve_filtration_system_cbc,
    solve_filtration_system_glpk,
)
from lib.cartan_rank_two import (  # noqa: E402
    necessary_bipartite_layer_profiles,
    repository_cartan_from_bipartite_layers,
)


CARTAN: Matrix = ((4, 5), (5, 6))
ARROW_PAIRS = ((2, 2), (3, 2), (4, 2), (3, 3), (4, 3), (4, 4))
EXPECTED_PROFILE_COUNTS = {
    "2,2": 51,
    "3,2": 31,
    "4,2": 9,
    "3,3": 23,
    "4,3": 10,
    "4,4": 7,
}
EXPECTED_TWO_SIDED_SURVIVORS = (
    "D20-direct-(2,2)-P1",
    "D20-direct-(2,2)-P3",
    "D20-direct-(2,2)-P4",
    "D20-direct-(2,2)-P5",
    "D20-direct-(2,2)-P6",
    "D20-direct-(2,2)-P11",
    "D20-direct-(2,2)-P12",
    "D20-direct-(2,2)-P15",
    "D20-direct-(2,2)-P17",
    "D20-direct-(2,2)-P19",
    "D20-direct-(2,2)-P21",
    "D20-direct-(2,2)-P22",
    "D20-direct-(2,2)-P34",
    "D20-direct-(2,2)-P49",
    "D20-direct-(3,2)-P11",
    "D20-direct-(3,2)-P16",
    "D20-direct-(3,2)-P19",
    "D20-direct-(3,2)-P20",
)


def pair_layers_to_matrices(
    source_layers: tuple[tuple[int, int], ...],
) -> tuple[Matrix, ...]:
    answer = []
    for degree, pair in enumerate(source_layers, start=1):
        matrix = [[0, 0], [0, 0]]
        for source, dimension in enumerate(pair):
            target = (source + degree) % 2
            matrix[target][source] = dimension
        answer.append(tuple(tuple(row) for row in matrix))
    return tuple(answer)


def recover_cartan(layers: tuple[Matrix, ...]) -> Matrix:
    return tuple(
        tuple(
            int(target == source)
            + sum(layer[target][source] for layer in layers)
            for source in range(2)
        )
        for target in range(2)
    )


def profiles():
    counts = Counter()
    for arrow_pair in ARROW_PAIRS:
        arrows: Matrix = ((0, arrow_pair[0]), (arrow_pair[1], 0))
        pair_profiles = necessary_bipartite_layer_profiles(
            diagonal_radical_dimensions=(3, 5),
            off_diagonal_dimensions=(5, 5),
            arrow_counts=arrow_pair,
            radical_cap=9,
            required_nonzero_degrees=(4,),
        )
        counts[",".join(map(str, arrow_pair))] = len(pair_profiles)
        for profile_index, profile in enumerate(pair_profiles, start=1):
            if repository_cartan_from_bipartite_layers(profile.layers) != CARTAN:
                raise AssertionError("source-indexed profile has wrong Cartan matrix")
            layers = pair_layers_to_matrices(profile.layers)
            if recover_cartan(layers) != CARTAN:
                raise AssertionError("matrix profile has wrong Cartan matrix")
            if layers[0] != matrix_transpose(arrows):
                raise AssertionError("degree-one layer disagrees with arrows")
            yield {
                "label": (
                    f"D20-direct-({arrow_pair[0]},{arrow_pair[1]})"
                    f"-P{profile_index}"
                ),
                "arrow_pair": arrow_pair,
                "profile_index": profile_index,
                "source_layers": profile.layers,
                "cartan": CARTAN,
                "arrows": arrows,
                "layers": layers,
            }
    if dict(counts) != EXPECTED_PROFILE_COUNTS:
        raise AssertionError(f"profile counts changed: {counts}")


def side_data(profile, side: str):
    if side == "left":
        return profile["cartan"], profile["arrows"], profile["layers"]
    if side == "right":
        return (
            matrix_transpose(profile["cartan"]),
            matrix_transpose(profile["arrows"]),
            tuple(matrix_transpose(layer) for layer in profile["layers"]),
        )
    raise ValueError(side)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument(
        "--skip-cbc",
        action="store_true",
        help="omit the independent CBC status cross-check",
    )
    args = parser.parse_args()

    started = time.monotonic()
    preinfeasible = 0
    statuses = Counter()
    mismatches = 0
    glpk_seconds = 0.0
    cbc_seconds = 0.0
    rows = []

    for profile in profiles():
        simple_rows = []
        for side in ("left", "right"):
            cartan, arrows, layers = side_data(profile, side)
            relation_upper = relation_capacity_matrix(arrows, layers)
            quadratic_lower = quadratic_relation_lower_bounds(arrows, layers)
            for simple in range(2):
                degrees = []
                feasible_degrees = []
                for terminal_degree in range(1, 6):
                    system = build_finite_pd_filtration_system(
                        cartan=cartan,
                        arrows=arrows,
                        layers=layers,
                        simple=simple,
                        terminal_degree=terminal_degree,
                    )
                    if system is None:
                        preinfeasible += 1
                        degrees.append(
                            {
                                "terminal_degree": terminal_degree,
                                "status": "preinfeasible",
                            }
                        )
                        continue
                    glpk = solve_filtration_system_glpk(system)
                    glpk_seconds += glpk.seconds
                    statuses[glpk.status] += 1
                    if not args.skip_cbc:
                        cbc = solve_filtration_system_cbc(system)
                        cbc_seconds += cbc.seconds
                        if cbc.status != glpk.status:
                            mismatches += 1
                    degree_row = {
                        "terminal_degree": terminal_degree,
                        "status": glpk.status,
                        "variable_count": len(system.variables),
                        "constraint_count": len(system.constraints),
                    }
                    if glpk.status == "feasible":
                        feasible_degrees.append(terminal_degree)
                        degree_row["betti_witness"] = [
                            list(row)
                            for row in system.betti_witness(glpk.values)
                        ]
                    degrees.append(degree_row)
                simple_rows.append(
                    {
                        "side": side,
                        "simple": simple,
                        "relation_upper": list(relation_upper[simple]),
                        "quadratic_lower": quadratic_lower[simple],
                        "feasible_terminal_degrees": feasible_degrees,
                        "degrees": degrees,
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
        failure_reasons = [
            f"{side}_simple_{simple}_has_no_pd_at_most_five"
            for side in ("left", "right")
            for simple in range(2)
            if not feasible[side, simple]
        ]
        rows.append(
            {
                "label": profile["label"],
                "cartan": [list(row) for row in profile["cartan"]],
                "arrow_pair": list(profile["arrow_pair"]),
                "arrows": [list(row) for row in profile["arrows"]],
                "profile_index": profile["profile_index"],
                "source_layers": [
                    list(layer) for layer in profile["source_layers"]
                ],
                "matrix_layers": [
                    [list(row) for row in layer] for layer in profile["layers"]
                ],
                "simple_screens": simple_rows,
                "left_survivor": left_survivor,
                "right_survivor": right_survivor,
                "two_sided_survivor": left_survivor and right_survivor,
                "two_sided_exclusion_reasons": failure_reasons,
            }
        )

    left_survivors = tuple(row["label"] for row in rows if row["left_survivor"])
    right_survivors = tuple(
        row["label"] for row in rows if row["right_survivor"]
    )
    two_sided_survivors = tuple(
        row["label"] for row in rows if row["two_sided_survivor"]
    )
    if len(rows) != 131:
        raise AssertionError("profile count changed")
    if preinfeasible != 524:
        raise AssertionError(f"preinfeasibility count changed: {preinfeasible}")
    if statuses != Counter({"infeasible": 1905, "feasible": 191}):
        raise AssertionError(f"solver partition changed: {statuses}")
    if len(left_survivors) != 29 or len(right_survivors) != 23:
        raise AssertionError(
            f"one-sided survivor counts changed: "
            f"{len(left_survivors)}, {len(right_survivors)}"
        )
    if two_sided_survivors != EXPECTED_TWO_SIDED_SURVIVORS:
        raise AssertionError(
            f"two-sided survivors changed: {two_sided_survivors}"
        )
    if mismatches:
        raise AssertionError(f"GLPK/CBC status mismatches: {mismatches}")

    output = {
        "schema": "rank-two-d20-gldim5-filtration-frontier-v1",
        "status": "verified-computationally",
        "scope": {
            "field": "arbitrary-field numerical necessity",
            "cartan": [list(row) for row in CARTAN],
            "normalized_arrow_pairs": [list(pair) for pair in ARROW_PAIRS],
            "profile_counts": EXPECTED_PROFILE_COUNTS,
            "module_sides": ["A (left)", "A^op (left)"],
            "simples": [0, 1],
            "terminal_degrees": [1, 2, 3, 4, 5],
        },
        "method": (
            "maintained exact integral Betti, relation-capacity, terminal-tail, "
            "and all-stage radical-filtration packing system"
        ),
        "counts": {
            "profiles": len(rows),
            "systems": len(rows) * 4 * 5,
            "preinfeasible": preinfeasible,
            "solver_calls": sum(statuses.values()),
            "solver_statuses": dict(statuses),
            "cbc_mismatches": mismatches if not args.skip_cbc else None,
            "left_survivors": len(left_survivors),
            "right_survivors": len(right_survivors),
            "two_sided_survivors": len(two_sided_survivors),
        },
        "timing": {
            "total_seconds": time.monotonic() - started,
            "glpk_seconds": glpk_seconds,
            "cbc_seconds": cbc_seconds if not args.skip_cbc else None,
            "max_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        },
        "left_survivor_labels": left_survivors,
        "right_survivor_labels": right_survivors,
        "two_sided_survivor_labels": two_sided_survivors,
        "profiles": rows,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "counts": output["counts"],
                "timing": output["timing"],
                "two_sided_survivor_labels": two_sided_survivors,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
