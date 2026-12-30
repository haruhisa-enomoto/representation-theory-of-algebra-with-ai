#!/usr/bin/env python3
"""Exact normalized D22 rank-two gldim<=5 filtration frontier."""

from __future__ import annotations

import argparse
import json
import resource
import sys
import time
from collections import Counter, defaultdict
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
    canonical_cartan,
    canonical_rank_two_profile,
    canonical_rank_two_state,
    claim14_arrow_pairs,
    necessary_bipartite_layer_profiles,
    rank_two_cartans,
    repository_cartan_from_bipartite_layers,
)


TOTAL_DIMENSION = 22
DETERMINANT = -1
MAX_RADICAL_CAP = TOTAL_DIMENSION - 1
TERMINAL_DEGREES = tuple(range(1, 6))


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


def trim_zero_tail(
    layers: tuple[tuple[int, int], ...],
) -> tuple[tuple[int, int], ...]:
    trimmed = list(layers)
    while trimmed and trimmed[-1] == (0, 0):
        trimmed.pop()
    if not trimmed:
        raise AssertionError("a radical profile lost its degree-one layer")
    return tuple(trimmed)


def normalized_cartan_and_state_frontier():
    labeled_cartans = rank_two_cartans(
        total_dimension=TOTAL_DIMENSION,
        determinant=DETERMINANT,
    )
    cartan_orbits: dict[Matrix, list[Matrix]] = defaultdict(list)
    normalized_states = set()
    for cartan in labeled_cartans:
        cartan_orbits[canonical_cartan(cartan)].append(cartan)
        for arrows in claim14_arrow_pairs(cartan):
            normalized_states.add(canonical_rank_two_state(cartan, arrows))
    return (
        labeled_cartans,
        {
            representative: tuple(sorted(members))
            for representative, members in sorted(cartan_orbits.items())
        },
        tuple(sorted(normalized_states)),
    )


def enumerate_profiles():
    labeled_cartans, cartan_orbits, normalized_states = (
        normalized_cartan_and_state_frontier()
    )
    cap_audit = []
    profile_sets_by_cap = {}
    for cap in range(5, MAX_RADICAL_CAP + 1):
        state_counts = {}
        trimmed_profiles = set()
        for cartan, arrows in normalized_states:
            diagonal = (cartan[0][0] - 1, cartan[1][1] - 1)
            off_diagonal = (cartan[1][0], cartan[0][1])
            raw = necessary_bipartite_layer_profiles(
                diagonal_radical_dimensions=diagonal,
                off_diagonal_dimensions=off_diagonal,
                arrow_counts=arrows,
                radical_cap=cap,
                required_nonzero_degrees=(4,),
            )
            state_counts[f"{arrows[0]},{arrows[1]}"] = len(raw)
            for profile in raw:
                trimmed = trim_zero_tail(profile.layers)
                normalized = canonical_rank_two_profile(
                    cartan,
                    arrows,
                    trimmed,
                )
                if normalized != (cartan, arrows, trimmed):
                    raise AssertionError(
                        "a purported normalized profile is not canonical"
                    )
                trimmed_profiles.add(normalized)
        profile_sets_by_cap[cap] = trimmed_profiles
        cap_audit.append(
            {
                "radical_cap": cap,
                "state_counts": state_counts,
                "normalized_trimmed_profiles": len(trimmed_profiles),
                "largest_nonzero_degree": max(
                    len(profile[2]) for profile in trimmed_profiles
                ),
            }
        )

    reference = profile_sets_by_cap[MAX_RADICAL_CAP]
    if any(profiles != reference for profiles in profile_sets_by_cap.values()):
        raise AssertionError("the normalized profile set depends on radical cap")

    rows = []
    counters = Counter()
    for cartan, arrows in normalized_states:
        matching = sorted(
            profile
            for profile in reference
            if profile[0] == cartan and profile[1] == arrows
        )
        key = f"{arrows[0]},{arrows[1]}"
        counters[key] = len(matching)
        for index, (_, _, source_layers) in enumerate(matching, start=1):
            layers = pair_layers_to_matrices(source_layers)
            arrow_matrix: Matrix = ((0, arrows[0]), (arrows[1], 0))
            if repository_cartan_from_bipartite_layers(source_layers) != cartan:
                raise AssertionError("source-indexed profile has wrong Cartan")
            if recover_cartan(layers) != cartan:
                raise AssertionError("matrix-layer profile has wrong Cartan")
            if layers[0] != matrix_transpose(arrow_matrix):
                raise AssertionError("degree-one layer disagrees with arrows")
            rows.append(
                {
                    "label": (
                        f"D22-direct-({arrows[0]},{arrows[1]})-P{index}"
                    ),
                    "cartan": cartan,
                    "arrow_pair": arrows,
                    "profile_index": index,
                    "source_layers": source_layers,
                    "arrows": arrow_matrix,
                    "layers": layers,
                }
            )
    return {
        "labeled_cartans": labeled_cartans,
        "cartan_orbits": cartan_orbits,
        "normalized_states": normalized_states,
        "profile_counts": dict(counters),
        "cap_audit": cap_audit,
        "profiles": rows,
    }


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
    frontier = enumerate_profiles()
    preinfeasible = 0
    statuses = Counter()
    mismatches = 0
    glpk_seconds = 0.0
    cbc_seconds = 0.0
    rows = []

    for profile in frontier["profiles"]:
        simple_rows = []
        for side in ("left", "right"):
            cartan, arrows, layers = side_data(profile, side)
            relation_upper = relation_capacity_matrix(arrows, layers)
            quadratic_lower = quadratic_relation_lower_bounds(arrows, layers)
            for simple in range(2):
                degrees = []
                feasible_degrees = []
                for terminal_degree in TERMINAL_DEGREES:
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
                "two_sided_exclusion_reasons": [
                    f"{side}_simple_{simple}_has_no_pd_at_most_five"
                    for side in ("left", "right")
                    for simple in range(2)
                    if not feasible[side, simple]
                ],
            }
        )

    if mismatches:
        raise AssertionError(f"GLPK/CBC status mismatches: {mismatches}")
    left_survivors = [
        row["label"] for row in rows if row["left_survivor"]
    ]
    right_survivors = [
        row["label"] for row in rows if row["right_survivor"]
    ]
    two_sided_survivors = [
        row["label"] for row in rows if row["two_sided_survivor"]
    ]

    output = {
        "schema": "rank-two-dimension22-gldim5-filtration-frontier-v1",
        "status": "verified-computationally",
        "scope": {
            "field": "arbitrary-field numerical necessity",
            "total_dimension": TOTAL_DIMENSION,
            "determinant": DETERMINANT,
            "module_sides": ["A (left)", "A^op (left)"],
            "simples": [0, 1],
            "terminal_degrees": list(TERMINAL_DEGREES),
            "maximum_radical_cap_audited": MAX_RADICAL_CAP,
        },
        "cartan_arrow_frontier": {
            "labeled_cartans": [
                [list(row) for row in cartan]
                for cartan in frontier["labeled_cartans"]
            ],
            "cartan_orbits": [
                {
                    "representative": [list(row) for row in representative],
                    "members": [
                        [list(row) for row in member] for member in members
                    ],
                    "claim14_arrow_pairs": [
                        list(pair)
                        for pair in claim14_arrow_pairs(representative)
                    ],
                }
                for representative, members in frontier[
                    "cartan_orbits"
                ].items()
            ],
            "normalized_states": [
                {
                    "cartan": [list(row) for row in cartan],
                    "arrow_pair": list(arrows),
                }
                for cartan, arrows in frontier["normalized_states"]
            ],
        },
        "profile_frontier": {
            "profile_counts": frontier["profile_counts"],
            "cap_audit": frontier["cap_audit"],
            "exhaustiveness_note": (
                "J has dimension 20, so J^21=0. Enumerating every cap from "
                "5 through 21 gives the same ten profiles after trimming "
                "zero tails; every one has last nonzero layer in degree 4."
            ),
        },
        "method": (
            "maintained exact Cartan/Claim-14/profile enumerators followed by "
            "the exact integral Betti, relation-capacity, terminal-tail, and "
            "all-stage radical-filtration packing system"
        ),
        "counts": {
            "labeled_cartans": len(frontier["labeled_cartans"]),
            "cartan_orbits": len(frontier["cartan_orbits"]),
            "normalized_states": len(frontier["normalized_states"]),
            "profiles": len(rows),
            "systems": len(rows) * 4 * len(TERMINAL_DEGREES),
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
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "rank-two-dimension22-gldim5/frontier.py "
            + ("--skip-cbc " if args.skip_cbc else "")
            + f"--output {args.output}"
        ),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "profile_counts": frontier["profile_counts"],
                "counts": output["counts"],
                "timing": output["timing"],
                "two_sided_survivor_labels": two_sided_survivors,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
