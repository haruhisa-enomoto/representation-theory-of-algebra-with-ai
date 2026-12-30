#!/usr/bin/env python3
"""Close dimension-28 Ext-compatible profiles by fixed-Betti filtration systems."""

from __future__ import annotations

import argparse
import collections
import json
import platform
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
    quadratic_relation_lower_bounds,
    solve_filtration_system_cbc,
    solve_filtration_system_glpk,
)


Matrix = tuple[tuple[int, ...], ...]
Layers = tuple[Matrix, ...]
Profile = tuple[Matrix, Matrix, Layers]


def freeze(value):
    if isinstance(value, list):
        return tuple(freeze(entry) for entry in value)
    return value


def opposite(profile: Profile) -> Profile:
    cartan, arrows, layers = profile
    return (
        matrix_transpose(cartan),
        matrix_transpose(arrows),
        tuple(matrix_transpose(layer) for layer in layers),
    )


def with_fixed_betti(
    system: FinitePdFiltrationSystem,
    betti_two: tuple[int, ...],
    betti_three: tuple[int, ...],
) -> FinitePdFiltrationSystem:
    constraints = list(system.constraints)
    fixed_rows = {2: betti_two, 3: betti_three}
    for degree in range(2, system.terminal_degree + 1):
        for vertex, value in enumerate(fixed_rows[degree]):
            constraints.append(
                IntegralConstraint(
                    name=f"fixed_b{degree}_{vertex}",
                    expression=(
                        system.betti[degree][vertex]
                        - IntegralLinear.fixed(value)
                    ),
                    sense="=",
                )
            )
    return FinitePdFiltrationSystem(
        simple=system.simple,
        terminal_degree=system.terminal_degree,
        variables=system.variables,
        constraints=tuple(constraints),
        betti=system.betti,
    )


def terminal_degree(
    betti_two: tuple[int, ...],
    betti_three: tuple[int, ...],
) -> int:
    if any(betti_three):
        return 3
    if any(betti_two):
        return 2
    return 1


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    started = time.perf_counter()

    audit = json.loads(args.audit.read_text())
    source_rows = tuple(
        row
        for row in audit["audits"]
        if row["duality_compatibility"]["passes"]
    )
    if len(source_rows) != audit["totals"]["duality_compatible_survivors"]:
        raise AssertionError("source duality survivor count changed")
    if any(
        not row["duality_compatibility"]["compatible_examples_complete"]
        for row in source_rows
    ):
        raise AssertionError("source omitted compatible Betti assemblies")

    system_cache: dict[
        tuple[int, str, int, tuple[int, ...], tuple[int, ...]],
        dict[str, object],
    ] = {}
    solver_statuses: collections.Counter[str] = collections.Counter()
    quadratic_statuses: collections.Counter[str] = collections.Counter()
    glpk_seconds = 0.0
    cbc_seconds = 0.0
    mismatch_count = 0
    system_records = []

    def check_system(
        *,
        profile_index: int,
        side: str,
        profile: Profile,
        simple: int,
        betti_two: tuple[int, ...],
        betti_three: tuple[int, ...],
    ) -> dict[str, object]:
        nonlocal glpk_seconds, cbc_seconds, mismatch_count
        key = (profile_index, side, simple, betti_two, betti_three)
        if key in system_cache:
            return system_cache[key]

        cartan, arrows, layers = profile
        degree = terminal_degree(betti_two, betti_three)
        quadratic_lower = quadratic_relation_lower_bounds(arrows, layers)
        quadratic_passes = (
            degree < 2 or betti_two[simple] >= quadratic_lower[simple]
        )
        quadratic_statuses[
            "passes" if quadratic_passes else "fails"
        ] += 1
        base = build_finite_pd_filtration_system(
            cartan=cartan,
            arrows=arrows,
            layers=layers,
            simple=simple,
            terminal_degree=degree,
        )
        if base is None:
            record = {
                "profile_index": profile_index,
                "side": side,
                "simple": simple,
                "betti_two": betti_two,
                "betti_three": betti_three,
                "terminal_degree": degree,
                "quadratic_relation_lower_bound": quadratic_lower[simple],
                "quadratic_relation_lower_passes": quadratic_passes,
                "status": "preinfeasible",
                "variable_count": 0,
                "constraint_count": 0,
                "glpk_seconds": 0.0,
                "cbc_seconds": 0.0,
            }
            solver_statuses["preinfeasible"] += 1
        else:
            fixed = with_fixed_betti(base, betti_two, betti_three)
            glpk = solve_filtration_system_glpk(fixed)
            cbc = solve_filtration_system_cbc(fixed)
            glpk_seconds += glpk.seconds
            cbc_seconds += cbc.seconds
            if glpk.status != cbc.status:
                mismatch_count += 1
                raise RuntimeError("GLPK and CBC disagree on a fixed system")
            solver_statuses[glpk.status] += 1
            record = {
                "profile_index": profile_index,
                "side": side,
                "simple": simple,
                "betti_two": betti_two,
                "betti_three": betti_three,
                "terminal_degree": degree,
                "quadratic_relation_lower_bound": quadratic_lower[simple],
                "quadratic_relation_lower_passes": quadratic_passes,
                "status": glpk.status,
                "variable_count": len(fixed.variables),
                "constraint_count": len(fixed.constraints),
                "glpk_seconds": glpk.seconds,
                "cbc_seconds": cbc.seconds,
            }
            if glpk.status == "feasible":
                witness = fixed.betti_witness(glpk.values)
                if witness[2] != betti_two:
                    raise AssertionError("GLPK witness changed fixed Betti two")
                if degree == 3 and witness[3] != betti_three:
                    raise AssertionError("GLPK witness changed fixed Betti three")
                record["betti_witness"] = witness
        system_cache[key] = record
        system_records.append(record)
        return record

    profile_records = []
    final_survivors = []
    total_assemblies = 0
    for source_row in source_rows:
        profile_index = source_row["index"]
        profile = freeze(source_row["key"])
        left_profile = profile
        right_profile = opposite(profile)
        assembly_records = []
        passing_assemblies = 0
        for assembly_index, assembly in enumerate(
            source_row["duality_compatibility"]["compatible_examples"],
            start=1,
        ):
            total_assemblies += 1
            left_two = freeze(assembly["left_betti_two"])
            left_three = freeze(assembly["left_betti_three"])
            right_two = freeze(assembly["right_betti_two"])
            right_three = freeze(assembly["right_betti_three"])
            if right_two != matrix_transpose(left_two):
                raise AssertionError("degree-two Ext transpose orientation changed")
            if right_three != matrix_transpose(left_three):
                raise AssertionError("degree-three Ext transpose orientation changed")

            checks = []
            for side, side_profile, rows_two, rows_three in (
                ("left", left_profile, left_two, left_three),
                ("right", right_profile, right_two, right_three),
            ):
                for simple in range(3):
                    checks.append(
                        check_system(
                            profile_index=profile_index,
                            side=side,
                            profile=side_profile,
                            simple=simple,
                            betti_two=rows_two[simple],
                            betti_three=rows_three[simple],
                        )
                    )
            passes = all(check["status"] == "feasible" for check in checks)
            passing_assemblies += int(passes)
            assembly_records.append(
                {
                    "assembly_index": assembly_index,
                    "left_betti_two": left_two,
                    "left_betti_three": left_three,
                    "right_betti_two": right_two,
                    "right_betti_three": right_three,
                    "system_ids": [
                        {
                            "side": check["side"],
                            "simple": check["simple"],
                            "betti_two": check["betti_two"],
                            "betti_three": check["betti_three"],
                        }
                        for check in checks
                    ],
                    "passes_all_six_fixed_systems": passes,
                }
            )
        if passing_assemblies:
            final_survivors.append(profile)
        profile_records.append(
            {
                "source_index": profile_index,
                "key": profile,
                "input_assemblies": len(assembly_records),
                "passing_assemblies": passing_assemblies,
                "assemblies": assembly_records,
            }
        )

    if total_assemblies != sum(
        row["duality_compatibility"]["compatible_assembly_count"]
        for row in source_rows
    ):
        raise AssertionError("assembly coverage is incomplete")

    output = {
        "schema": "rank-three-dimension28-gldim3-filtration-closure-v1",
        "status": "verified-computationally",
        "scope": (
            "Every Ext-duality-compatible Betti assembly in the exact "
            "dimension-28 terminal audit, on both module sides, with each "
            "Betti row fixed in the maintained finite-pd filtration system."
        ),
        "source": str(args.audit),
        "versions": {
            "python": platform.python_version(),
            "implementation": platform.python_implementation(),
            "cartan_search": "repository maintained lib.cartan_search API",
            "glpk": "5.0",
            "cbc": "2.10.7",
        },
        "coverage": {
            "input_profiles": len(source_rows),
            "input_betti_assemblies": total_assemblies,
            "module_sides_per_assembly": 2,
            "simple_rows_per_side": 3,
            "unique_fixed_systems": len(system_records),
            "all_source_assembly_lists_complete": True,
            "all_degree_two_and_three_transposes_checked": True,
        },
        "quadratic_lower_status_counts": dict(
            sorted(quadratic_statuses.items())
        ),
        "solver_status_counts": dict(sorted(solver_statuses.items())),
        "solver_mismatches": mismatch_count,
        "glpk_seconds": glpk_seconds,
        "cbc_seconds": cbc_seconds,
        "profile_records": profile_records,
        "system_records": system_records,
        "final_survivor_count": len(final_survivors),
        "final_survivors": final_survivors,
        "mathematical_basis": {
            "fixed_betti": (
                "The source audit exhausts the terminal relay Betti boxes "
                "and imposes B_n^right=(B_n^left)^T. Every actual algebra "
                "must therefore realize one recorded assembly."
            ),
            "filtration_system": (
                "For the last nonzero Betti degree of each simple, the "
                "maintained system imposes the exact Grothendieck recurrence, "
                "projective-cover and relation capacities, the forced "
                "diagonal quadratic-relation lower bound, every-depth "
                "terminal injection, and all radical-layer and "
                "kernel/intersection packing inequalities."
            ),
        },
        "conclusion": (
            "all dimension-28 Ext-compatible assemblies are infeasible, so "
            "the arbitrary-field rank-three determinant-minus-one frontier "
            "has global dimension greater than three"
            if not final_survivors
            else "the exact residual is the recorded final survivor list"
        ),
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "coverage": output["coverage"],
                "quadratic_lower_status_counts": output[
                    "quadratic_lower_status_counts"
                ],
                "solver_status_counts": output["solver_status_counts"],
                "solver_mismatches": output["solver_mismatches"],
                "final_survivor_count": output["final_survivor_count"],
                "seconds": output["seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
