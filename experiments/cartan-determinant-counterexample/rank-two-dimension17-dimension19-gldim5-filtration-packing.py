#!/usr/bin/env python3
"""Close the live rank-two D17/D19 gldim-five profiles by filtration packing."""

from __future__ import annotations

import argparse
import json
import platform
import resource
import subprocess
import sys
import time
from collections import Counter
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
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
)


D19_AUDIT = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "rank-two-dimension19-profile-audit.json"
)
EXPECTED_FILTRATION_SURVIVORS = [
    "D19-direct-(3,1)-P1",
    "D19-direct-(3,1)-P3",
    "D19-direct-(3,1)-P6",
    "D19-direct-(3,1)-P7",
    "D19-direct-(3,1)-P8",
    "D19-direct-(3,1)-P10",
    "D19-direct-(3,1)-P12",
    "D19-direct-(4,1)-P1",
]


@dataclass(frozen=True)
class Profile:
    label: str
    dimension: int
    field_scope: str
    cartan: Matrix
    arrows: Matrix
    layers: tuple[Matrix, ...]


def source_pairs_to_layers(source_pairs: list[list[int]]) -> tuple[Matrix, ...]:
    layers = []
    for degree, pair in enumerate(source_pairs, start=1):
        matrix = [[0, 0], [0, 0]]
        for source, dimension in enumerate(pair):
            target = (source + degree) % 2
            matrix[target][source] = dimension
        layers.append(tuple(tuple(row) for row in matrix))
    return tuple(layers)


def recover_cartan(layers: tuple[Matrix, ...]) -> Matrix:
    size = len(layers[0])
    return tuple(
        tuple(
            int(target == source)
            + sum(layer[target][source] for layer in layers)
            for source in range(size)
        )
        for target in range(size)
    )


def profiles() -> tuple[Profile, ...]:
    d17_cartan = ((2, 3), (5, 7))
    d17_arrows = ((0, 3), (2, 0))
    answer = []
    d17_profiles = necessary_bipartite_layer_profiles(
        diagonal_radical_dimensions=(1, 6),
        off_diagonal_dimensions=(3, 5),
        arrow_counts=(2, 3),
        radical_cap=9,
        required_nonzero_degrees=(4,),
    )
    for profile in sorted(d17_profiles, key=lambda row: row.layers[3][1]):
        source_layers = [
            list(pair[::-1] if degree % 2 else pair)
            for degree, pair in enumerate(profile.layers, start=1)
        ]
        while source_layers[-1] == [0, 0]:
            source_layers.pop()
        layers = source_pairs_to_layers(source_layers)
        quartic_dimension = source_layers[3][1]
        if quartic_dimension not in (1, 2, 3):
            raise AssertionError("unexpected D17 quartic dimension")
        if recover_cartan(layers) != d17_cartan:
            raise AssertionError("bad D17 profile reconstruction")
        answer.append(
            Profile(
                label=f"D17-direct-(3,2)-quadratic-(5,{quartic_dimension})",
                dimension=17,
                field_scope="arbitrary field numerical profile",
                cartan=d17_cartan,
                arrows=d17_arrows,
                layers=layers,
            )
        )

    audit = json.loads(D19_AUDIT.read_text())
    for pair_key, pair_profiles in audit["profiles"].items():
        first, second = (int(value) for value in pair_key.split(","))
        arrows = ((0, first), (second, 0))
        for row in pair_profiles:
            profile_index = row["profile_index"]
            layers = source_pairs_to_layers(row["layers"])
            cartan = tuple(
                tuple(value for value in cartan_row)
                for cartan_row in audit["repository_cartan"]
            )
            if recover_cartan(layers) != cartan:
                raise AssertionError("bad D19 profile reconstruction")
            answer.append(
                Profile(
                    label=f"D19-direct-({pair_key})-P{profile_index}",
                    dimension=19,
                    field_scope="arbitrary field necessary numerical profile",
                    cartan=cartan,
                    arrows=arrows,
                    layers=layers,
                )
            )
    if Counter(profile.dimension for profile in answer) != Counter(
        {17: 3, 19: 100}
    ):
        raise AssertionError("unexpected live-scope size")
    return tuple(answer)


def side_data(
    profile: Profile,
    side: str,
) -> tuple[Matrix, Matrix, tuple[Matrix, ...]]:
    if side == "left":
        return profile.cartan, profile.arrows, profile.layers
    if side == "right":
        return (
            matrix_transpose(profile.cartan),
            matrix_transpose(profile.arrows),
            tuple(matrix_transpose(layer) for layer in profile.layers),
        )
    raise ValueError(side)


def solver_version(command: list[str], prefix: str) -> str:
    completed = subprocess.run(
        command,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=True,
    )
    for line in completed.stdout.splitlines():
        if line.startswith(prefix):
            return line.strip()
    raise RuntimeError(f"could not find {prefix!r} in solver version output")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    started = time.monotonic()
    glpk_seconds = 0.0
    cbc_seconds = 0.0
    preinfeasible = 0
    solver_statuses = Counter()
    records = []

    for profile in profiles():
        simple_records = []
        for side in ("left", "right"):
            cartan, arrows, layers = side_data(profile, side)
            relation_upper = relation_capacity_matrix(arrows, layers)
            quadratic_lower = quadratic_relation_lower_bounds(arrows, layers)
            for simple in range(2):
                degree_records = []
                passing_degrees = []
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
                        degree_records.append(
                            {
                                "terminal_degree": terminal_degree,
                                "status": "preinfeasible",
                            }
                        )
                        continue
                    glpk = solve_filtration_system_glpk(system)
                    cbc = solve_filtration_system_cbc(system)
                    glpk_seconds += glpk.seconds
                    cbc_seconds += cbc.seconds
                    solver_statuses[glpk.status] += 1
                    if glpk.status != cbc.status:
                        raise RuntimeError(
                            f"GLPK/CBC mismatch for {profile.label}, "
                            f"{side} S{simple}, degree {terminal_degree}"
                        )
                    row = {
                        "terminal_degree": terminal_degree,
                        "status": glpk.status,
                        "variable_count": len(system.variables),
                        "constraint_count": len(system.constraints),
                    }
                    if glpk.status == "feasible":
                        passing_degrees.append(terminal_degree)
                        row["betti_witness"] = [
                            list(betti_row)
                            for betti_row in system.betti_witness(glpk.values)
                        ]
                    degree_records.append(row)
                simple_records.append(
                    {
                        "side": side,
                        "simple": simple,
                        "relation_upper": list(relation_upper[simple]),
                        "quadratic_lower": quadratic_lower[simple],
                        "feasible_terminal_degrees": passing_degrees,
                        "degrees": degree_records,
                    }
                )

        left_not_excluded = all(
            row["feasible_terminal_degrees"]
            for row in simple_records
            if row["side"] == "left"
        )
        records.append(
            {
                "label": profile.label,
                "dimension": profile.dimension,
                "field_scope": profile.field_scope,
                "cartan": [list(row) for row in profile.cartan],
                "arrows": [list(row) for row in profile.arrows],
                "layers": [
                    [list(row) for row in layer] for layer in profile.layers
                ],
                "simple_screens": simple_records,
                "left_not_excluded_at_gldim_at_most_five": left_not_excluded,
            }
        )

    if preinfeasible != 412:
        raise RuntimeError("the constant-infeasibility count changed")
    if solver_statuses != Counter({"infeasible": 1_528, "feasible": 120}):
        raise RuntimeError("the exact solver-status partition changed")
    filtration_survivors = [
        row["label"]
        for row in records
        if row["left_not_excluded_at_gldim_at_most_five"]
    ]
    if filtration_survivors != EXPECTED_FILTRATION_SURVIVORS:
        raise RuntimeError("the exact filtration-survivor set changed")

    output = {
        "schema": "rank-two-d17-d19-gldim5-filtration-packing-v1",
        "scope": {
            "D17": (
                "all three arbitrary-field direct-(3,2) numerical profiles; "
                "the other direct-(4,2) stratum is already impossible"
            ),
            "D19": (
                "all 100 arbitrary-field necessary radical-layer profiles "
                "over all ten normalized arrow pairs"
            ),
            "terminal_degree_bound": 5,
            "module_sides_checked": ["left", "right"],
        },
        "method": (
            "necessary integral Betti recurrence, relation capacities, "
            "terminal radical tails, and all-stage radical-filtration "
            "kernel/intersection packing"
        ),
        "run": {
            "python": platform.python_version(),
            "glpk_version": solver_version(
                ["glpsol", "--version"],
                "GLPSOL",
            ),
            "cbc_version": solver_version(["cbc", "-stop"], "Version:"),
            "systems": len(records) * 4 * 5,
            "preinfeasible_systems": preinfeasible,
            "solver_calls_each": sum(solver_statuses.values()),
            "glpk_status_counts": dict(sorted(solver_statuses.items())),
            "cbc_status_mismatches": 0,
            "glpk_solver_seconds": glpk_seconds,
            "cbc_solver_seconds": cbc_seconds,
            "total_seconds": time.monotonic() - started,
            "max_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            "nondeterminism": "none in mathematical output",
        },
        "counts": {
            "profiles": len(records),
            "profiles_by_dimension": {"17": 3, "19": 100},
            "filtration_survivors_by_dimension": {"19": 8},
            "survivors_after_prior_structural_closures": {},
        },
        "filtration_survivor_labels": filtration_survivors,
        "survivor_labels": [],
        "profiles": records,
        "conclusion": [
            (
                "every split-basic two-simple dimension-17 algebra over an "
                "arbitrary field with Cartan determinant -1 has global "
                "dimension greater than five"
            ),
            (
                "every split-basic two-simple dimension-19 algebra over "
                "an arbitrary field with Cartan determinant -1 has global "
                "dimension greater than five"
            ),
        ],
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "run": output["run"],
                "counts": output["counts"],
                "filtration_survivor_labels": filtration_survivors,
                "survivor_labels_after_prior_structural_closures": [],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
