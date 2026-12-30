#!/usr/bin/env python3
"""Cross-validate the compact D32 pair/profile/terminal closure chain."""

from __future__ import annotations

import argparse
import collections
import json
import math
import platform
import shlex
import sys
from pathlib import Path


DIMENSION = 32


def require(condition, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def freeze(value):
    if isinstance(value, list):
        return tuple(freeze(entry) for entry in value)
    return value


def transpose(matrix):
    return tuple(tuple(row) for row in zip(*matrix, strict=True))


def opposite(profile):
    cartan, arrows, layers = profile
    return (
        transpose(cartan),
        transpose(arrows),
        tuple(transpose(layer) for layer in layers),
    )


def determinant_three(matrix) -> int:
    (a, b, c), (d, e, f), (g, h, i) = matrix
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (
        d * h - e * g
    )


def validate_matrix(matrix, name: str) -> None:
    require(
        len(matrix) == 3 and all(len(row) == 3 for row in matrix),
        f"{name} is not 3-by-3",
    )
    require(
        all(
            isinstance(entry, int)
            and not isinstance(entry, bool)
            and entry >= 0
            for row in matrix
            for entry in row
        ),
        f"{name} has an invalid entry",
    )


def validate_profile(profile) -> None:
    require(len(profile) == 3, "profile has the wrong arity")
    cartan, arrows, layers = profile
    validate_matrix(cartan, "Cartan matrix")
    validate_matrix(arrows, "arrow matrix")
    require(layers, "profile has no radical layers")
    for index, layer in enumerate(layers):
        validate_matrix(layer, f"layer {index}")
        require(any(map(any, layer)), "profile has a zero radical-layer gap")
    require(sum(map(sum, cartan)) == DIMENSION, "wrong profile dimension")
    require(determinant_three(cartan) == -1, "wrong profile determinant")
    require(
        all(cartan[vertex][vertex] >= 1 for vertex in range(3)),
        "Cartan diagonal is invalid",
    )
    require(
        all(arrows[vertex][vertex] == 0 for vertex in range(3)),
        "profile arrow matrix has a loop",
    )
    require(layers[0] == transpose(arrows), "degree-one mismatch")
    reconstructed = tuple(
        tuple(
            int(target == source)
            + sum(layer[target][source] for layer in layers)
            for source in range(3)
        )
        for target in range(3)
    )
    require(reconstructed == cartan, "layers do not reconstruct Cartan")


def terminal_degree(betti_two, betti_three) -> int:
    if any(betti_three):
        return 3
    if any(betti_two):
        return 2
    return 1


def quadratic_lower(profile, simple: int) -> int:
    _cartan, arrows, layers = profile
    quotient = layers[1][simple][simple] if len(layers) >= 2 else 0
    return (
        sum(
            arrows[simple][middle] * arrows[middle][simple]
            for middle in range(3)
        )
        - quotient
    )


def validate_betti_matrix(matrix, name: str) -> None:
    validate_matrix(matrix, name)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", required=True, type=Path)
    parser.add_argument("--profiles", required=True, type=Path)
    parser.add_argument("--closure", required=True, type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--require-closed", action="store_true")
    args = parser.parse_args()

    pairs = json.loads(args.pairs.read_text())
    profiles = json.loads(args.profiles.read_text())
    closure = json.loads(args.closure.read_text())

    pair = pairs["pair_census"]
    require(pair["dimension"] == DIMENSION, "pair dimension changed")
    require(
        pair["cartan_compositions"] == math.comb(DIMENSION + 5, 8),
        "weak-composition checksum failed",
    )
    pair_orbits = {
        int(size): int(count)
        for size, count in pair["pair_orbit_size_distribution"].items()
    }
    require(
        sum(pair_orbits.values()) == pair["pair_orbits"],
        "pair orbit count checksum failed",
    )
    require(
        sum(size * count for size, count in pair_orbits.items())
        == pair["j3_capacity_labeled_pairs"],
        "pair labeled-weight checksum failed",
    )
    require(
        sum(pairs["pair_relay_status_counts"].values())
        == pair["pair_orbits"],
        "pair relay partition failed",
    )
    pair_survivors = tuple(
        freeze(row) for row in pairs["pair_relay_survivors"]
    )
    require(
        len(pair_survivors)
        == len(set(pair_survivors))
        == pairs["pair_relay_survivor_count"]
        == pairs["pair_relay_status_counts"].get("not_excluded", 0),
        "pair survivor handoff failed",
    )
    require(tuple(sorted(pair_survivors)) == pair_survivors, "pairs unsorted")
    for cartan, arrows in pair_survivors:
        validate_matrix(cartan, "pair Cartan matrix")
        validate_matrix(arrows, "pair arrow matrix")
        require(sum(map(sum, cartan)) == DIMENSION, "wrong pair dimension")
        require(determinant_three(cartan) == -1, "wrong pair determinant")
        require(
            all(arrows[vertex][vertex] == 0 for vertex in range(3)),
            "pair arrow matrix has a loop",
        )

    profile = profiles["profile_census"]
    require(
        profile["pair_representatives"] == len(pair_survivors),
        "profile pair coverage failed",
    )
    require(
        sum(profile["fixed_pair_status_counts"].values())
        == profile["fixed_pair_profile_occurrences"],
        "fixed-pair profile partition failed",
    )
    profile_orbits = {
        int(size): int(count)
        for size, count in profile[
            "profile_orbit_size_distribution"
        ].items()
    }
    require(
        sum(profile_orbits.values()) == profile["profile_orbits"],
        "profile orbit count checksum failed",
    )
    require(
        sum(size * count for size, count in profile_orbits.items())
        == profile["labeled_profile_checksum"],
        "profile labeled-weight checksum failed",
    )
    require(
        sum(profiles["profile_relay_status_counts"].values())
        == profile["survivor_profile_orbits"],
        "terminal relay partition failed",
    )
    terminal = tuple(
        freeze(row) for row in profiles["terminal_relay_survivors"]
    )
    require(
        len(terminal)
        == len(set(terminal))
        == profiles["terminal_relay_survivor_count"]
        == profiles["profile_relay_status_counts"].get("not_excluded", 0),
        "terminal profile handoff failed",
    )
    require(tuple(sorted(terminal)) == terminal, "terminal profiles unsorted")
    for row in terminal:
        validate_profile(row)

    coverage = closure["coverage"]
    require(
        coverage["terminal_profile_keys"]
        == coverage["unique_terminal_profile_keys"]
        == coverage["audited_profile_keys"]
        == len(terminal),
        "terminal closure key coverage failed",
    )
    compatible_rows = closure["compatible_profiles"]
    require(
        coverage["compatible_profile_records_retained"]
        == len(compatible_rows)
        and coverage["incompatible_profile_details_omitted"]
        == len(terminal) - len(compatible_rows),
        "compact compatible-profile partition failed",
    )

    quadratic_statuses: collections.Counter[str] = collections.Counter()
    failure_distribution: collections.Counter[int] = collections.Counter()
    unique_fixed_rows = set()
    compatible_indices = set()
    compatible_assemblies = 0
    residual_profiles = set()
    residual_identifiers = []
    left_assemblies_tested = 0
    right_assemblies_available = 0

    for row in compatible_rows:
        source_index = int(row["source_index"])
        require(
            1 <= source_index <= len(terminal),
            "compatible profile index is out of range",
        )
        require(
            source_index not in compatible_indices,
            "duplicate compatible profile index",
        )
        compatible_indices.add(source_index)
        profile_key = freeze(row["key"])
        require(
            profile_key == terminal[source_index - 1],
            "compatible profile key differs from terminal handoff",
        )
        require(
            row["left"]["feasible"] and row["right"]["feasible"],
            "compatible profile has an infeasible module side",
        )
        expected_left = math.prod(
            row["left"]["feasible_candidates_by_simple"]
        )
        expected_right = math.prod(
            row["right"]["feasible_candidates_by_simple"]
        )
        require(
            row["left_assemblies_tested"] == expected_left
            and row["right_assemblies_available"] == expected_right,
            "compatible profile assembly box changed",
        )
        left_assemblies_tested += expected_left
        right_assemblies_available += expected_right

        assemblies = row["compatible_assemblies"]
        require(
            len(assemblies) == row["compatible_assembly_count"],
            "compatible assembly list is incomplete",
        )
        compatible_assemblies += len(assemblies)
        for expected_index, assembly in enumerate(assemblies, start=1):
            require(
                int(assembly["assembly_index"]) == expected_index,
                "compatible assembly indices are not consecutive",
            )
            left_two = freeze(assembly["left_betti_two"])
            left_three = freeze(assembly["left_betti_three"])
            right_two = freeze(assembly["right_betti_two"])
            right_three = freeze(assembly["right_betti_three"])
            for matrix, name in (
                (left_two, "left degree-two Betti matrix"),
                (left_three, "left degree-three Betti matrix"),
                (right_two, "right degree-two Betti matrix"),
                (right_three, "right degree-three Betti matrix"),
            ):
                validate_betti_matrix(matrix, name)
            require(
                right_two == transpose(left_two),
                "degree-two Ext transpose failed",
            )
            require(
                right_three == transpose(left_three),
                "degree-three Ext transpose failed",
            )

            expected_failures = []
            for side, side_profile, rows_two, rows_three in (
                ("left", profile_key, left_two, left_three),
                (
                    "right",
                    opposite(profile_key),
                    right_two,
                    right_three,
                ),
            ):
                for simple in range(3):
                    lower = quadratic_lower(side_profile, simple)
                    require(lower >= 0, "quadratic lower bound is negative")
                    degree = terminal_degree(
                        rows_two[simple],
                        rows_three[simple],
                    )
                    passes = (
                        degree < 2
                        or rows_two[simple][simple] >= lower
                    )
                    quadratic_statuses[
                        "passes" if passes else "fails"
                    ] += 1
                    unique_fixed_rows.add(
                        (
                            source_index,
                            side,
                            simple,
                            rows_two[simple],
                            rows_three[simple],
                        )
                    )
                    if not passes:
                        expected_failures.append(
                            {
                                "side": side,
                                "simple": simple,
                                "terminal_degree": degree,
                                "betti_two_diagonal": rows_two[simple][
                                    simple
                                ],
                                "quadratic_relation_lower_bound": lower,
                            }
                        )

            require(
                assembly["quadratic_relation_failures"]
                == expected_failures,
                "stored quadratic failure list changed",
            )
            failure_count = len(expected_failures)
            require(
                assembly["quadratic_relation_failure_count"]
                == failure_count
                and assembly[
                    "passes_all_six_quadratic_relation_lowers"
                ]
                == (failure_count == 0),
                "stored assembly quadratic status changed",
            )
            failure_distribution[failure_count] += 1
            if failure_count == 0:
                residual_profiles.add(profile_key)
                residual_identifiers.append(
                    (
                        source_index,
                        expected_index,
                        profile_key,
                        left_two,
                        left_three,
                        right_two,
                        right_three,
                    )
                )

    totals = closure["totals"]
    require(
        totals["full_betti_box"] == totals["candidates_tested"],
        "terminal Betti-box totals differ",
    )
    require(
        totals["two_sided_relay_survivors"] <= len(terminal),
        "two-sided relay survivor total is impossible",
    )
    require(
        totals["ext_transpose_compatible_profiles"]
        == len(compatible_rows),
        "Ext-compatible profile total failed",
    )
    require(
        totals["ext_transpose_compatible_assemblies"]
        == compatible_assemblies,
        "Ext-compatible assembly total failed",
    )
    require(
        totals["left_betti_matrix_assemblies_tested"]
        >= left_assemblies_tested
        and totals["right_betti_matrix_assemblies_available"]
        >= right_assemblies_available,
        "global assembly totals omit a compatible profile",
    )
    require(
        coverage["unique_fixed_betti_rows"] == len(unique_fixed_rows)
        and coverage["assembly_row_occurrences"]
        == sum(quadratic_statuses.values()),
        "fixed-Betti-row coverage failed",
    )
    require(
        dict(sorted(quadratic_statuses.items()))
        == closure["quadratic_lower_status_counts"],
        "quadratic status distribution failed",
    )
    require(
        {
            str(count): occurrences
            for count, occurrences in sorted(failure_distribution.items())
        }
        == closure["assembly_quadratic_failure_count_distribution"],
        "assembly failure distribution failed",
    )
    require(
        closure["assemblies_passing_all_quadratic_lowers"]
        == len(residual_identifiers),
        "quadratic residual assembly total failed",
    )
    require(
        tuple(sorted(residual_profiles))
        == tuple(freeze(row) for row in closure["residual_profiles"])
        and len(residual_profiles) == closure["residual_profile_count"],
        "quadratic residual profile list failed",
    )
    stored_residuals = tuple(
        (
            int(row["profile_index"]),
            int(row["assembly_index"]),
            freeze(row["key"]),
            freeze(row["left_betti_two"]),
            freeze(row["left_betti_three"]),
            freeze(row["right_betti_two"]),
            freeze(row["right_betti_three"]),
        )
        for row in closure["residual_assemblies"]
    )
    require(
        tuple(residual_identifiers) == stored_residuals,
        "quadratic residual assembly list failed",
    )
    if args.require_closed:
        require(not residual_identifiers, "dimension-32 frontier is not closed")

    report = {
        "schema": "rank-three-dimension32-gldim3-verification-v1",
        "status": "verified-computationally",
        "scope": (
            "cross-artifact validation of the arbitrary-field "
            "dimension-32 exactly-three-simple gldim<=3 frontier; the "
            "omitted exhaustive terminal enumeration is reproduced by "
            "terminal_closure.py rather than repeated here"
        ),
        "software": {
            "python": platform.python_version(),
            "implementation": platform.python_implementation(),
        },
        "sources": {
            "pairs": str(args.pairs),
            "profiles": str(args.profiles),
            "closure": str(args.closure),
        },
        "verified": True,
        "counts": {
            "pair_orbits": pair["pair_orbits"],
            "pair_relay_survivors": len(pair_survivors),
            "fixed_pair_profiles": profile[
                "fixed_pair_profile_occurrences"
            ],
            "profile_orbits": profile["profile_orbits"],
            "base_profile_survivors": profile[
                "survivor_profile_orbits"
            ],
            "terminal_profiles": len(terminal),
            "integer_betti_vectors_tested": totals["candidates_tested"],
            "feasible_simple_side_candidates": totals[
                "feasible_candidates"
            ],
            "ext_transpose_profiles": len(compatible_rows),
            "compatible_betti_assemblies": compatible_assemblies,
            "unique_fixed_betti_rows": len(unique_fixed_rows),
            "assembly_row_occurrences": sum(quadratic_statuses.values()),
            "assembly_quadratic_failure_count_distribution": {
                str(count): occurrences
                for count, occurrences in sorted(
                    failure_distribution.items()
                )
            },
            "assemblies_passing_all_quadratic_lowers": len(
                residual_identifiers
            ),
            "final_profiles": len(residual_profiles),
        },
        "conclusion": (
            "the exact dimension-32 strongly-connected frontier has no "
            "algebra of global dimension at most three"
            if not residual_identifiers
            else "the exact residual is recorded in the closure artifact"
        ),
        "command": "uv run python " + shlex.join(sys.argv),
    }
    if args.output is not None:
        args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2), flush=True)


if __name__ == "__main__":
    main()
