#!/usr/bin/env python3
"""Exhaust and close the D32 terminal Betti and Ext-transpose frontier."""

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
    complete_ext_transpose_assemblies,
    exhaustive_gldim_three_side,
    freeze_nested,
    gldim_three_terminal_relay_profile_screen,
    matrix_transpose,
    opposite_profile,
    quadratic_relation_lower_bounds,
    validate_rank_three_profile,
)


DIMENSION = 32


def terminal_degree(betti_two, betti_three) -> int:
    if any(betti_three):
        return 3
    if any(betti_two):
        return 2
    return 1


def direct_quadratic_lower(arrows, layers, simple: int) -> int:
    return (
        sum(
            arrows[simple][middle] * arrows[middle][simple]
            for middle in range(3)
        )
        - layers[1][simple][simple]
    )


def side_summary(side: dict[str, object]) -> dict[str, object]:
    return {
        "feasible": side["feasible"],
        "box_total": side["box_total"],
        "candidates_tested": side["candidates_tested"],
        "feasible_candidate_total": side["feasible_candidate_total"],
        "feasible_candidates_by_simple": [
            row["feasible_candidate_count"]
            for row in side["simple_rows"]
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profiles", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--require-closed", action="store_true")
    args = parser.parse_args()
    started = time.perf_counter()

    profile_record = json.loads(args.profiles.read_text())
    profiles = tuple(
        freeze_nested(profile)
        for profile in profile_record["terminal_relay_survivors"]
    )
    expected = int(profile_record["terminal_relay_survivor_count"])
    if expected != profile_record["profile_relay_status_counts"].get(
        "not_excluded",
        0,
    ):
        raise AssertionError("terminal count and status partition differ")
    if (
        len(profiles) != expected
        or len(set(profiles)) != expected
        or tuple(sorted(profiles)) != profiles
    ):
        raise AssertionError("terminal profile handoff is incomplete")

    totals = collections.Counter()
    compatible_profiles = []
    quadratic_statuses: collections.Counter[str] = collections.Counter()
    failure_distribution: collections.Counter[int] = collections.Counter()
    unique_fixed_rows = set()
    residual_profiles = set()
    residual_assemblies = []

    for index, profile in enumerate(profiles, start=1):
        validate_rank_three_profile(profile, dimension=DIMENSION)
        maintained = gldim_three_terminal_relay_profile_screen(*profile)
        if maintained.status != "not_excluded" or not maintained.not_excluded:
            raise AssertionError("a terminal profile no longer survives")

        left = exhaustive_gldim_three_side(*profile)
        right_profile = opposite_profile(profile)
        right = exhaustive_gldim_three_side(*right_profile)
        compatibility = complete_ext_transpose_assemblies(left, right)

        totals["full_betti_box"] += (
            left["box_total"] + right["box_total"]
        )
        totals["candidates_tested"] += (
            left["candidates_tested"] + right["candidates_tested"]
        )
        totals["feasible_candidates"] += (
            left["feasible_candidate_total"]
            + right["feasible_candidate_total"]
        )
        totals["two_sided_relay_survivors"] += int(
            left["feasible"] and right["feasible"]
        )
        totals["left_betti_matrix_assemblies_tested"] += compatibility[
            "left_assemblies_tested"
        ]
        totals["right_betti_matrix_assemblies_available"] += compatibility[
            "right_assemblies_available"
        ]
        totals["ext_transpose_compatible_profiles"] += int(
            compatibility["passes"]
        )
        totals["ext_transpose_compatible_assemblies"] += compatibility[
            "compatible_assembly_count"
        ]
        if not compatibility["passes"]:
            continue

        assembly_rows = []
        for assembly_index, assembly in enumerate(
            compatibility["compatible_assemblies"],
            start=1,
        ):
            left_two = tuple(assembly["left_betti_two"])
            left_three = tuple(assembly["left_betti_three"])
            right_two = tuple(assembly["right_betti_two"])
            right_three = tuple(assembly["right_betti_three"])
            if right_two != matrix_transpose(left_two):
                raise AssertionError("degree-two Ext transpose changed")
            if right_three != matrix_transpose(left_three):
                raise AssertionError("degree-three Ext transpose changed")

            failures = []
            for side, side_profile, rows_two, rows_three in (
                ("left", profile, left_two, left_three),
                ("right", right_profile, right_two, right_three),
            ):
                _cartan, arrows, layers = side_profile
                lowers = quadratic_relation_lower_bounds(arrows, layers)
                for simple in range(3):
                    lower = int(lowers[simple])
                    if lower != direct_quadratic_lower(
                        arrows,
                        layers,
                        simple,
                    ):
                        raise AssertionError(
                            "maintained and direct quadratic bounds differ"
                        )
                    betti_two = rows_two[simple]
                    betti_three = rows_three[simple]
                    degree = terminal_degree(betti_two, betti_three)
                    passes = degree < 2 or betti_two[simple] >= lower
                    quadratic_statuses[
                        "passes" if passes else "fails"
                    ] += 1
                    unique_fixed_rows.add(
                        (
                            index,
                            side,
                            simple,
                            betti_two,
                            betti_three,
                        )
                    )
                    if not passes:
                        failures.append(
                            {
                                "side": side,
                                "simple": simple,
                                "terminal_degree": degree,
                                "betti_two_diagonal": betti_two[simple],
                                "quadratic_relation_lower_bound": lower,
                            }
                        )

            failure_distribution[len(failures)] += 1
            assembly_row = {
                "assembly_index": assembly_index,
                "left_betti_two": left_two,
                "left_betti_three": left_three,
                "right_betti_two": right_two,
                "right_betti_three": right_three,
                "quadratic_relation_failure_count": len(failures),
                "quadratic_relation_failures": failures,
                "passes_all_six_quadratic_relation_lowers": not failures,
            }
            assembly_rows.append(assembly_row)
            if not failures:
                residual_profiles.add(profile)
                residual_assemblies.append(
                    {
                        "profile_index": index,
                        "key": profile,
                        **assembly_row,
                    }
                )

        compatible_profiles.append(
            {
                "source_index": index,
                "key": profile,
                "left": side_summary(left),
                "right": side_summary(right),
                "left_assemblies_tested": compatibility[
                    "left_assemblies_tested"
                ],
                "right_assemblies_available": compatibility[
                    "right_assemblies_available"
                ],
                "compatible_assembly_count": compatibility[
                    "compatible_assembly_count"
                ],
                "compatible_assemblies": assembly_rows,
            }
        )

    totals = dict(sorted(totals.items()))
    if (
        len(compatible_profiles)
        != totals["ext_transpose_compatible_profiles"]
    ):
        raise AssertionError("compatible-profile total changed")
    if sum(
        row["compatible_assembly_count"] for row in compatible_profiles
    ) != totals["ext_transpose_compatible_assemblies"]:
        raise AssertionError("compatible-assembly total changed")
    if args.require_closed and residual_assemblies:
        raise AssertionError("dimension-32 frontier is not closed")

    output = {
        "schema": "rank-three-dimension32-gldim3-terminal-closure-v1",
        "status": "verified-computationally",
        "scope": {
            "rank": 3,
            "dimension": DIMENSION,
            "determinant": -1,
            "split_basic": True,
            "field": "arbitrary",
            "global_dimension_box": "gldim <= 3",
            "terminal_scope": (
                "every exact terminal radical-layer profile on both "
                "module sides and every integer second-Betti vector in "
                "the maintained box"
            ),
        },
        "source": str(args.profiles),
        "software": {
            "python": platform.python_version(),
            "implementation": platform.python_implementation(),
            "engine": "repository maintained lib.cartan_search API",
        },
        "coverage": {
            "terminal_profile_keys": len(profiles),
            "unique_terminal_profile_keys": len(set(profiles)),
            "audited_profile_keys": len(profiles),
            "module_sides": 2 * len(profiles),
            "all_profile_invariants_pass": True,
            "all_maintained_terminal_statuses_not_excluded": True,
            "compatible_profile_records_retained": len(
                compatible_profiles
            ),
            "incompatible_profile_details_omitted": (
                len(profiles) - len(compatible_profiles)
            ),
            "all_compatible_assembly_lists_complete": True,
            "unique_fixed_betti_rows": len(unique_fixed_rows),
            "assembly_row_occurrences": sum(quadratic_statuses.values()),
        },
        "totals": totals,
        "compatible_profiles": compatible_profiles,
        "quadratic_lower_status_counts": dict(
            sorted(quadratic_statuses.items())
        ),
        "assembly_quadratic_failure_count_distribution": {
            str(count): occurrences
            for count, occurrences in sorted(failure_distribution.items())
        },
        "assemblies_passing_all_quadratic_lowers": len(
            residual_assemblies
        ),
        "residual_profile_count": len(residual_profiles),
        "residual_profiles": tuple(sorted(residual_profiles)),
        "residual_assemblies": residual_assemblies,
        "ext_transpose_justification": (
            "With Cartan rows indexing terminal simples and columns "
            "indexing P_j=Ae_j, vector-space duality requires "
            "B_n^right=(B_n^left)^T in degrees two and three."
        ),
        "quadratic_mathematical_basis": (
            "For simple i, the multiplicity of P_i in Q_2 is at least "
            "sum_j a_ij a_ji minus the (i,i) multiplicity in J^2/J^3. "
            "Every actual algebra must satisfy this on all six left/right "
            "simple rows of one Ext-transpose-compatible assembly."
        ),
        "compactness": (
            "Per-profile Betti candidates are omitted for incompatible "
            "profiles; this program exactly recomputes the complete "
            "terminal enumeration from the profile artifact."
        ),
        "conclusion": (
            "every dimension-32 Ext-compatible assembly violates a forced "
            "diagonal quadratic-relation lower bound"
            if not residual_assemblies
            else "the exact residual after the quadratic bound is recorded"
        ),
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "coverage": output["coverage"],
                "totals": output["totals"],
                "quadratic_lower_status_counts": output[
                    "quadratic_lower_status_counts"
                ],
                "assembly_quadratic_failure_count_distribution": output[
                    "assembly_quadratic_failure_count_distribution"
                ],
                "residual_profile_count": len(residual_profiles),
                "seconds": output["seconds"],
            },
            indent=2,
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
