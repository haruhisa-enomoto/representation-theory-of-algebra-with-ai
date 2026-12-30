#!/usr/bin/env python3
"""P2-specific filtration systems for the resolution-first pilot."""

from __future__ import annotations

import argparse
import itertools
import json
import sys
import time
from dataclasses import replace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    all_relation_overlap_product_capacity_terms,
    odd_relation_overlap_product_capacity_terms,
    opposite_bipartite_layers,
)
from lib.cartan_search.finite_pd import (  # noqa: E402
    BettiUpperBound,
    FinitePdFiltrationSystem,
    IntegralConstraint,
    IntegralLinear,
    build_finite_pd_filtration_system,
    couple_ext_transpose_filtration_systems,
    solve_filtration_system_glpk,
    with_betti_upper_bounds,
)


Matrix = tuple[tuple[int, ...], ...]
Layers = tuple[Matrix, ...]

P2_CARTAN: Matrix = ((5, 4), (9, 7))
P2_ARROWS: Matrix = ((0, 2), (2, 0))
P2_LAYERS: Layers = (
    ((0, 2), (2, 0)),
    ((2, 0), (0, 2)),
    ((0, 1), (3, 0)),
    ((2, 0), (0, 2)),
    ((0, 1), (4, 0)),
    ((0, 0), (0, 2)),
)
P2_SOURCE_LAYERS = (
    (2, 2),
    (2, 2),
    (3, 1),
    (2, 2),
    (4, 1),
    (0, 2),
)
P2_BETTI_TWO: Matrix = ((4, 1), (1, 2))
def transpose(matrix: Matrix) -> Matrix:
    return tuple(tuple(row) for row in zip(*matrix, strict=True))


def exact_betti_two(
    system: FinitePdFiltrationSystem,
    row: tuple[int, ...],
) -> FinitePdFiltrationSystem:
    constraints = list(system.constraints)
    for vertex, value in enumerate(row):
        constraints.append(
            IntegralConstraint(
                name=f"exact_b2_{vertex}",
                expression=(
                    system.betti[2][vertex]
                    - IntegralLinear.fixed(value)
                ),
                sense="=",
            )
        )
    return replace(system, constraints=tuple(constraints))


def overlap_capacities(side: str) -> tuple[Matrix, tuple[int, int]]:
    """Reproduce the three Claim-171 overlap bounds for one module side."""

    source_layers = (
        P2_SOURCE_LAYERS
        if side == "left"
        else opposite_bipartite_layers(P2_SOURCE_LAYERS)
    )
    capacity = [[0, 0], [0, 0]]
    all_terms = all_relation_overlap_product_capacity_terms(source_layers)
    if not all(term.profile_feasible for term in all_terms):
        raise RuntimeError("P2 failed its all-degree structural capacity")
    for term in all_terms:
        for source in range(2):
            target = (source + term.relation_degree) % 2
            value = term.upper_bounds[source]
            if value >= 0:
                capacity[source][target] += value
    odd_terms = odd_relation_overlap_product_capacity_terms(source_layers)
    if not all(term.profile_feasible for term in odd_terms):
        raise RuntimeError("P2 failed its odd-degree structural capacity")
    odd = tuple(
        sum(term.upper_bounds[source] for term in odd_terms)
        for source in range(2)
    )
    return (
        tuple(tuple(row) for row in capacity),
        odd,
    )


def with_claim171_overlap_capacities(
    system: FinitePdFiltrationSystem,
    *,
    side: str,
    simple: int,
) -> FinitePdFiltrationSystem:
    """Add the exact three Betti bounds used in the Claim-171 verifier."""

    all_degree, odd = overlap_capacities(side)
    other = 1 - simple
    bounds = [
        BettiUpperBound(
            name=f"b2_{other}_odd_overlap_capacity",
            degree=2,
            vertex=other,
            upper=odd[simple],
        )
    ]
    bounds.extend(
        BettiUpperBound(
            name=f"b2_{target}_all_degree_overlap_capacity",
            degree=2,
            vertex=target,
            upper=all_degree[simple][target],
        )
        for target in range(2)
    )
    return with_betti_upper_bounds(system, bounds)


def side_profile(side: str) -> tuple[Matrix, Matrix, Layers, Matrix]:
    if side == "left":
        return P2_CARTAN, P2_ARROWS, P2_LAYERS, P2_BETTI_TWO
    if side == "right":
        return (
            transpose(P2_CARTAN),
            transpose(P2_ARROWS),
            tuple(transpose(layer) for layer in P2_LAYERS),
            transpose(P2_BETTI_TWO),
        )
    raise ValueError(side)


def build_system(
    side: str,
    simple: int,
    terminal_degree: int,
    *,
    fix_betti_two: bool,
    claim171_overlap: bool = False,
) -> FinitePdFiltrationSystem | None:
    cartan, arrows, layers, betti_two = side_profile(side)
    system = build_finite_pd_filtration_system(
        cartan=cartan,
        arrows=arrows,
        layers=layers,
        simple=simple,
        terminal_degree=terminal_degree,
    )
    if system is None:
        return None
    if claim171_overlap:
        system = with_claim171_overlap_capacities(
            system,
            side=side,
            simple=simple,
        )
    if fix_betti_two:
        return exact_betti_two(system, betti_two[simple])
    return system


def recover_betti_witnesses(
    systems: dict[tuple[str, int], FinitePdFiltrationSystem],
    values: dict[str, int],
) -> dict[str, list[list[int]]]:
    answer: dict[str, list[list[int]]] = {}
    for side in ("left", "right"):
        for simple in range(2):
            system = systems[side, simple]
            prefix = f"{side}_s{simple}_d{system.terminal_degree}__"
            local_values = {
                name: values[f"{prefix}{name}"] for name in system.variables
            }
            answer[f"{side}_simple_{simple}"] = [
                list(row) for row in system.betti_witness(local_values)
            ]
    return answer


def run(
    output: Path,
    *,
    fix_betti_two: bool,
    claim171_overlap: bool,
) -> None:
    started = time.perf_counter()
    built = {
        (side, simple, degree): build_system(
            side,
            simple,
            degree,
            fix_betti_two=fix_betti_two,
            claim171_overlap=claim171_overlap,
        )
        for side in ("left", "right")
        for simple in range(2)
        for degree in range(2, 6)
    }
    rows = []
    for degrees in itertools.product(range(2, 6), repeat=4):
        keys = (
            ("left", 0, degrees[0]),
            ("left", 1, degrees[1]),
            ("right", 0, degrees[2]),
            ("right", 1, degrees[3]),
        )
        systems = {
            (side, simple): built[side, simple, degree]
            for side, simple, degree in keys
        }
        if any(system is None for system in systems.values()):
            rows.append(
                {
                    "terminal_degrees": list(degrees),
                    "status": "fixed_contradiction",
                    "seconds": 0.0,
                }
            )
            continue
        concrete = {
            key: value
            for key, value in systems.items()
            if value is not None
        }
        try:
            coupled = couple_ext_transpose_filtration_systems(concrete)
        except ValueError as error:
            rows.append(
                {
                    "terminal_degrees": list(degrees),
                    "status": "ext_fixed_contradiction",
                    "detail": str(error),
                    "seconds": 0.0,
                }
            )
            continue
        solved = solve_filtration_system_glpk(coupled)
        row = {
            "terminal_degrees": list(degrees),
            "status": solved.status,
            "seconds": solved.seconds,
            "variable_count": len(coupled.variables),
            "constraint_count": len(coupled.constraints),
        }
        if solved.status == "feasible":
            row["betti_witnesses"] = recover_betti_witnesses(
                concrete,
                dict(solved.values),
            )
        rows.append(row)

    payload = {
        "schema": "p2-resolution-first-terminal-combination-pilot-v1",
        "scope": {
            "field": "GF(2)",
            "profile": "D25-S12-(2,2)-P2",
            "global_dimension_bound": 5,
            "terminal_degrees_considered": [2, 3, 4, 5],
            "betti_two_mode": "exact" if fix_betti_two else "capacity_only",
            "overlap_capacity_mode": (
                "claim171" if claim171_overlap else "base_finite_pd"
            ),
            "betti_two_fixed": (
                [list(row) for row in P2_BETTI_TWO]
                if fix_betti_two
                else None
            ),
        },
        "counts": {
            "terminal_combinations": len(rows),
            "feasible": sum(row["status"] == "feasible" for row in rows),
            "infeasible": sum(row["status"] == "infeasible" for row in rows),
            "fixed_contradiction": sum(
                row["status"] == "fixed_contradiction" for row in rows
            ),
            "ext_fixed_contradiction": sum(
                row["status"] == "ext_fixed_contradiction" for row in rows
            ),
        },
        "seconds": time.perf_counter() - started,
        "rows": rows,
    }
    output.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps(payload["counts"], sort_keys=True))
    print(f"seconds={payload['seconds']:.6f}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument(
        "--betti-two",
        choices=("exact", "capacity"),
        default="exact",
    )
    parser.add_argument(
        "--overlap-capacities",
        choices=("claim171", "base"),
        default="base",
    )
    args = parser.parse_args()
    run(
        args.output,
        fix_betti_two=args.betti_two == "exact",
        claim171_overlap=args.overlap_capacities == "claim171",
    )


if __name__ == "__main__":
    main()
