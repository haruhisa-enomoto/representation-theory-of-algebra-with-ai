#!/usr/bin/env python3
"""Cross-check the exact D30 pair/profile/audit/fixed-system chain."""

from __future__ import annotations

import argparse
import collections
import itertools
import json
import math
import platform
import shlex
import sys
from pathlib import Path


DIMENSION = 30


def require(condition, message):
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


def determinant_three(matrix):
    (a, b, c), (d, e, f), (g, h, i) = matrix
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (
        d * h - e * g
    )


def validate_profile(profile):
    cartan, arrows, layers = profile
    require(sum(map(sum, cartan)) == DIMENSION, "wrong profile dimension")
    require(determinant_three(cartan) == -1, "wrong profile determinant")
    require(
        all(arrows[vertex][vertex] == 0 for vertex in range(3)),
        "profile arrow matrix has a loop",
    )
    require(layers and layers[0] == transpose(arrows), "degree-one mismatch")
    reconstructed = tuple(
        tuple(
            int(target == source)
            + sum(layer[target][source] for layer in layers)
            for source in range(3)
        )
        for target in range(3)
    )
    require(reconstructed == cartan, "layers do not reconstruct Cartan")


def relay_injection_passes(domain, target, tails):
    return all(
        sum(
            target[vertex] * tails[power + 1][row][vertex]
            - domain[vertex] * tails[power][row][vertex]
            for vertex in range(3)
        )
        >= 0
        for power in range(len(tails) - 1)
        for row in range(3)
    )


def candidate_pair(candidate):
    return (
        tuple(candidate["betti_two"]),
        tuple(candidate["betti_three"]),
    )


def compatible_assemblies(left, right):
    left_options = tuple(
        tuple(candidate_pair(candidate) for candidate in row["feasible_candidates"])
        for row in left["simple_rows"]
    )
    right_options = tuple(
        {
            candidate_pair(candidate)
            for candidate in row["feasible_candidates"]
        }
        for row in right["simple_rows"]
    )
    answer = set()
    for assembly in itertools.product(*left_options):
        left_two = tuple(entry[0] for entry in assembly)
        left_three = tuple(entry[1] for entry in assembly)
        right_two = transpose(left_two)
        right_three = transpose(left_three)
        if all(
            (right_two[simple], right_three[simple])
            in right_options[simple]
            for simple in range(3)
        ):
            answer.add((left_two, left_three, right_two, right_three))
    return answer


def quadratic_lower(profile, simple):
    _cartan, arrows, layers = profile
    return (
        sum(
            arrows[simple][middle] * arrows[middle][simple]
            for middle in range(3)
        )
        - layers[1][simple][simple]
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", required=True, type=Path)
    parser.add_argument("--profiles", required=True, type=Path)
    parser.add_argument("--audit", required=True, type=Path)
    parser.add_argument("--closure", required=True, type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--require-closed", action="store_true")
    args = parser.parse_args()

    pairs = json.loads(args.pairs.read_text())
    profiles = json.loads(args.profiles.read_text())
    audit = json.loads(args.audit.read_text())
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
    for cartan, _arrows in pair_survivors:
        require(sum(map(sum, cartan)) == DIMENSION, "pair has wrong dimension")
        require(determinant_three(cartan) == -1, "pair has wrong determinant")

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

    require(
        audit["coverage"]["profile_keys"] == len(terminal)
        and audit["coverage"]["audited_keys"] == len(terminal)
        and audit["coverage"]["exact_key_coverage"],
        "terminal audit key coverage failed",
    )
    audit_rows = audit["audits"]
    require(
        {freeze(row["key"]) for row in audit_rows} == set(terminal),
        "audit key set differs from terminal set",
    )
    full_box = 0
    feasible_candidates = 0
    compatible_count = 0
    duality_profiles = []
    for row in audit_rows:
        profile_key = freeze(row["key"])
        for side, side_profile in (
            ("left", profile_key),
            ("right", opposite(profile_key)),
        ):
            side_record = row[side]
            side_feasible = True
            for simple_row in side_record["simple_rows"]:
                simple = int(simple_row["simple"])
                lower = tuple(simple_row["lower"])
                upper = tuple(simple_row["upper"])
                shifts = tuple(simple_row["shifts"])
                box_size = math.prod(
                    high - low + 1
                    for low, high in zip(lower, upper, strict=True)
                )
                require(
                    box_size
                    == simple_row["box_size"]
                    == simple_row["candidates_tested"],
                    "simple-side Betti box count failed",
                )
                candidates = simple_row["feasible_candidates"]
                require(
                    len(candidates)
                    == simple_row["feasible_candidate_count"],
                    "feasible candidate count failed",
                )
                side_feasible &= bool(candidates)
                for candidate in candidates:
                    betti_two = tuple(candidate["betti_two"])
                    betti_three = tuple(candidate["betti_three"])
                    require(
                        betti_three
                        == tuple(
                            value + shift
                            for value, shift in zip(
                                betti_two,
                                shifts,
                                strict=True,
                            )
                        ),
                        "Betti shift recurrence failed",
                    )
                    if any(betti_three):
                        domain, target = betti_three, betti_two
                        expected_relay = "q3_into_q2"
                    else:
                        domain = betti_two
                        target = side_profile[1][simple]
                        expected_relay = "q2_into_q1"
                    require(
                        candidate["relay"] == expected_relay
                        and relay_injection_passes(
                            domain,
                            target,
                            freeze(side_record["radical_tails"]),
                        ),
                        "stored terminal relay candidate failed",
                    )
                full_box += box_size
                feasible_candidates += len(candidates)
            require(
                bool(side_record["feasible"]) == side_feasible,
                "side feasibility flag failed",
            )

        recomputed = compatible_assemblies(row["left"], row["right"])
        stored = {
            (
                freeze(assembly["left_betti_two"]),
                freeze(assembly["left_betti_three"]),
                freeze(assembly["right_betti_two"]),
                freeze(assembly["right_betti_three"]),
            )
            for assembly in row["duality_compatibility"][
                "compatible_examples"
            ]
        }
        require(recomputed == stored, "Ext-transpose assembly set failed")
        require(
            len(recomputed)
            == row["duality_compatibility"]["compatible_assembly_count"],
            "Ext-transpose assembly count failed",
        )
        compatible_count += len(recomputed)
        if recomputed:
            duality_profiles.append(profile_key)

    require(
        full_box == audit["totals"]["full_betti_box"]
        == audit["totals"]["candidates_tested"],
        "terminal audit Betti total failed",
    )
    require(
        feasible_candidates == audit["totals"]["feasible_candidates"],
        "terminal audit feasible-candidate total failed",
    )
    require(
        compatible_count
        == audit["totals"]["duality_compatible_assemblies"],
        "terminal audit compatible-assembly total failed",
    )
    require(
        len(duality_profiles)
        == audit["totals"]["duality_compatible_profiles"],
        "terminal audit compatible-profile total failed",
    )

    coverage = closure["coverage"]
    require(
        coverage["input_profiles"] == len(duality_profiles)
        and coverage["input_betti_assemblies"] == compatible_count,
        "fixed-system source coverage failed",
    )
    system_records = closure["system_records"]
    system_map = {}
    statuses: collections.Counter[str] = collections.Counter()
    quadratic_statuses: collections.Counter[str] = collections.Counter()
    audit_by_index = {
        int(row["index"]): freeze(row["key"]) for row in audit_rows
    }
    for system in system_records:
        key = (
            int(system["profile_index"]),
            system["side"],
            int(system["simple"]),
            tuple(system["betti_two"]),
            tuple(system["betti_three"]),
        )
        require(key not in system_map, "duplicate fixed system")
        system_map[key] = system
        statuses[system["status"]] += 1
        profile_key = audit_by_index[key[0]]
        if key[1] == "right":
            profile_key = opposite(profile_key)
        expected_lower = quadratic_lower(profile_key, key[2])
        require(
            system["quadratic_relation_lower_bound"] == expected_lower,
            "quadratic relation lower bound failed",
        )
        degree = int(system["terminal_degree"])
        expected_passes = degree < 2 or key[3][key[2]] >= expected_lower
        require(
            bool(system["quadratic_relation_lower_passes"])
            == expected_passes,
            "quadratic lower status failed",
        )
        quadratic_statuses[
            "passes" if expected_passes else "fails"
        ] += 1
    require(
        len(system_map) == coverage["unique_fixed_systems"],
        "unique fixed-system count failed",
    )
    require(
        dict(sorted(statuses.items())) == closure["solver_status_counts"],
        "solver status distribution failed",
    )
    require(
        dict(sorted(quadratic_statuses.items()))
        == closure["quadratic_lower_status_counts"],
        "quadratic status distribution failed",
    )
    require(closure["solver_mismatches"] == 0, "GLPK/CBC mismatch recorded")

    surviving_profiles = []
    passing_assemblies = 0
    quadratic_failure_counts: collections.Counter[int] = (
        collections.Counter()
    )
    assemblies_passing_all_quadratic_lowers = 0
    for profile_row in closure["profile_records"]:
        profile_passes = 0
        profile_index = int(profile_row["source_index"])
        for assembly in profile_row["assemblies"]:
            checks = [
                system_map[
                    (
                        profile_index,
                        system_id["side"],
                        int(system_id["simple"]),
                        tuple(system_id["betti_two"]),
                        tuple(system_id["betti_three"]),
                    )
                ]
                for system_id in assembly["system_ids"]
            ]
            require(len(checks) == 6, "assembly does not have six systems")
            quadratic_failure_count = sum(
                not check["quadratic_relation_lower_passes"]
                for check in checks
            )
            passes_all_quadratic_lowers = quadratic_failure_count == 0
            require(
                assembly["quadratic_relation_failure_count"]
                == quadratic_failure_count
                and bool(
                    assembly[
                        "passes_all_six_quadratic_relation_lowers"
                    ]
                )
                == passes_all_quadratic_lowers,
                "assembly quadratic-closure record failed",
            )
            quadratic_failure_counts[quadratic_failure_count] += 1
            assemblies_passing_all_quadratic_lowers += int(
                passes_all_quadratic_lowers
            )
            passes = all(check["status"] == "feasible" for check in checks)
            require(
                bool(assembly["passes_all_six_fixed_systems"]) == passes,
                "assembly pass flag failed",
            )
            profile_passes += int(passes)
            passing_assemblies += int(passes)
        require(
            profile_passes == profile_row["passing_assemblies"],
            "profile passing-assembly count failed",
        )
        if profile_passes:
            surviving_profiles.append(freeze(profile_row["key"]))
    require(
        passing_assemblies == closure["passing_assembly_count"],
        "global passing-assembly count failed",
    )
    require(
        {
            str(count): occurrences
            for count, occurrences in sorted(
                quadratic_failure_counts.items()
            )
        }
        == closure["assembly_quadratic_failure_count_distribution"],
        "assembly quadratic-failure distribution failed",
    )
    require(
        assemblies_passing_all_quadratic_lowers
        == closure["assemblies_passing_all_quadratic_lowers"],
        "quadratic-passing assembly count failed",
    )
    require(
        tuple(surviving_profiles)
        == tuple(freeze(row) for row in closure["final_survivors"])
        and len(surviving_profiles) == closure["final_survivor_count"],
        "final survivor list failed",
    )
    if args.require_closed:
        require(not surviving_profiles, "D30 frontier is not closed")
        require(
            not assemblies_passing_all_quadratic_lowers,
            "D30 closure still depends on the solver systems",
        )

    report = {
        "schema": "rank-three-dimension30-gldim3-verification-v1",
        "status": "verified-computationally",
        "scope": (
            "complete cross-artifact replay of the arbitrary-field "
            "dimension-30 exactly-three-simple gldim<=3 frontier"
        ),
        "software": {
            "python": platform.python_version(),
            "implementation": platform.python_implementation(),
        },
        "sources": {
            "pairs": str(args.pairs),
            "profiles": str(args.profiles),
            "audit": str(args.audit),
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
            "duality_profiles": len(duality_profiles),
            "compatible_betti_assemblies": compatible_count,
            "fixed_systems": len(system_records),
            "assembly_quadratic_failure_count_distribution": {
                str(count): occurrences
                for count, occurrences in sorted(
                    quadratic_failure_counts.items()
                )
            },
            "assemblies_passing_all_quadratic_lowers": (
                assemblies_passing_all_quadratic_lowers
            ),
            "final_survivors": len(surviving_profiles),
        },
        "conclusion": (
            "the exact dimension-30 strongly-connected frontier has no "
            "algebra of global dimension at most three"
            if not surviving_profiles
            else "the exact residual is recorded in the closure artifact"
        ),
        "command": "uv run python " + shlex.join(sys.argv),
    }
    if args.output is not None:
        args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
