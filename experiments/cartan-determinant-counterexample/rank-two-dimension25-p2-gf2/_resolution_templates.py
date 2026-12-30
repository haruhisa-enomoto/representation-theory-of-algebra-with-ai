#!/usr/bin/env python3
"""Enumerate projected coupled Betti tables for the P2 Route 1 pilot."""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
SCRATCH = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(SCRATCH))

from lib.cartan_search.finite_pd import (  # noqa: E402
    FinitePdFiltrationSystem,
    IntegralLinear,
    couple_ext_transpose_filtration_systems,
    enumerate_filtration_system_projection_z3,
)
from _resolution_profile import P2_ARROWS, build_system  # noqa: E402


TERMINAL_DEGREES = {
    ("left", 0): 5,
    ("left", 1): 4,
    ("right", 0): 5,
    ("right", 1): 4,
}


def renamed(
    expression: IntegralLinear,
    prefix: str,
) -> IntegralLinear:
    return IntegralLinear(
        constant=expression.constant,
        coefficients={
            f"{prefix}{name}": coefficient
            for name, coefficient in expression.coefficients.items()
        },
    )


def build_coupled(
    *,
    fix_betti_two: bool,
    claim171_overlap: bool = False,
) -> tuple[
    FinitePdFiltrationSystem,
    dict[tuple[str, int], FinitePdFiltrationSystem],
]:
    systems = {
        key: build_system(
            key[0],
            key[1],
            degree,
            fix_betti_two=fix_betti_two,
            claim171_overlap=claim171_overlap,
        )
        for key, degree in TERMINAL_DEGREES.items()
    }
    if any(system is None for system in systems.values()):
        raise RuntimeError("the selected terminal combination failed to build")
    concrete = {
        key: system
        for key, system in systems.items()
        if system is not None
    }
    return couple_ext_transpose_filtration_systems(concrete), concrete


def left_betti_projection(
    systems: dict[tuple[str, int], FinitePdFiltrationSystem],
) -> tuple[tuple[int, int, int, IntegralLinear], ...]:
    rows = []
    for degree in range(2, 6):
        for simple in range(2):
            system = systems["left", simple]
            prefix = f"left_s{simple}_d{system.terminal_degree}__"
            for vertex in range(2):
                expression = (
                    renamed(system.betti[degree][vertex], prefix)
                    if degree <= system.terminal_degree
                    else IntegralLinear.fixed(0)
                )
                rows.append((degree, simple, vertex, expression))
    return tuple(rows)


def enumerate_tables(
    *,
    fix_betti_two: bool,
    claim171_overlap: bool,
    maximum: int | None,
) -> dict[str, object]:
    started = time.perf_counter()
    coupled, systems = build_coupled(
        fix_betti_two=fix_betti_two,
        claim171_overlap=claim171_overlap,
    )
    projection = left_betti_projection(systems)
    enumeration = enumerate_filtration_system_projection_z3(
        coupled,
        (
            expression
            for _degree, _simple, _vertex, expression in projection
        ),
        maximum_points=maximum,
    )
    tables = []
    for values in enumeration.points:
        matrices = {}
        offset = 0
        for degree in range(2, 6):
            matrices[str(degree)] = [
                [values[offset], values[offset + 1]],
                [values[offset + 2], values[offset + 3]],
            ]
            offset += 4
        tables.append(matrices)

    return {
        "schema": "p2-resolution-first-projected-betti-tables-v1",
        "scope": {
            "profile": "D25-S12-(2,2)-P2",
            "field": "GF(2)",
            "terminal_degrees": {
                f"{side}_simple_{simple}": degree
                for (side, simple), degree in TERMINAL_DEGREES.items()
            },
            "betti_two_mode": (
                "exact_homogeneous_cover"
                if fix_betti_two
                else "relation_capacity_only"
            ),
            "overlap_capacity_mode": (
                "claim171" if claim171_overlap else "base_finite_pd"
            ),
        },
        "fixed_betti": {
            "0": [[1, 0], [0, 1]],
            "1": [list(row) for row in P2_ARROWS],
        },
        "projected_table_count": len(tables),
        "coupled_variable_count": len(coupled.variables),
        "coupled_constraint_count": len(coupled.constraints),
        "projection": (
            "left Betti matrices in degrees 2 through 5, ordered by degree, "
            "simple, then projective vertex; the coupled right matrices are "
            "their Ext transposes, with entries beyond a terminal degree "
            "fixed to zero"
        ),
        "enumeration_certificate": (
            "after every model, a disjunction blocks exactly its 16 Betti "
            "projection coordinates and no auxiliary variable; complete=true "
            "means the exact integer solver returned UNSAT after the final "
            "blocking clause"
        ),
        "projection_solver": enumeration.solver,
        "complete": enumeration.complete,
        "maximum": maximum,
        "seconds": time.perf_counter() - started,
        "solver_seconds": enumeration.seconds,
        "tables": tables,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument(
        "--betti-two",
        choices=("exact", "capacity"),
        default="capacity",
    )
    parser.add_argument(
        "--overlap-capacities",
        choices=("claim171", "base"),
        default="claim171",
    )
    parser.add_argument("--maximum", type=int)
    args = parser.parse_args()
    payload = enumerate_tables(
        fix_betti_two=args.betti_two == "exact",
        claim171_overlap=args.overlap_capacities == "claim171",
        maximum=args.maximum,
    )
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print(
        json.dumps(
            {
                "count": payload["projected_table_count"],
                "complete": payload["complete"],
                "seconds": payload["seconds"],
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
