#!/usr/bin/env python3
"""Verify the dimension-29 census, audit, and filtration-closure chain."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path


def freeze(value):
    if isinstance(value, list):
        return tuple(freeze(entry) for entry in value)
    return value


def transpose(matrix):
    return tuple(tuple(row) for row in zip(*matrix, strict=True))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pilot", required=True, type=Path)
    parser.add_argument("--audit", required=True, type=Path)
    parser.add_argument("--closure", required=True, type=Path)
    args = parser.parse_args()

    pilot = json.loads(args.pilot.read_text())
    audit = json.loads(args.audit.read_text())
    closure = json.loads(args.closure.read_text())

    pair = pilot["pair_census"]
    if pair["dimension"] != 29:
        raise AssertionError("pair census has wrong dimension")
    if pair["cartan_compositions"] != math.comb(34, 8):
        raise AssertionError("weak-composition checksum fails")
    pair_orbits = {
        int(size): count
        for size, count in pair["pair_orbit_size_distribution"].items()
    }
    if sum(pair_orbits.values()) != pair["pair_orbits"]:
        raise AssertionError("pair orbit count checksum fails")
    if (
        sum(size * count for size, count in pair_orbits.items())
        != pair["j3_capacity_labeled_pairs"]
    ):
        raise AssertionError("labeled pair orbit checksum fails")
    if (
        sum(pilot["pair_relay_status_counts"].values())
        != pair["pair_orbits"]
    ):
        raise AssertionError("pair relay partition is incomplete")
    if not (
        pilot["pair_relay_survivor_count"]
        == pilot["pair_relay_status_counts"]["not_excluded"]
        == pilot["profile_census"]["pair_representatives"]
    ):
        raise AssertionError("pair survivor handoff fails")

    profile = pilot["profile_census"]
    if (
        sum(profile["fixed_pair_status_counts"].values())
        != profile["fixed_pair_profile_occurrences"]
    ):
        raise AssertionError("fixed-pair profile partition is incomplete")
    profile_orbits = {
        int(size): count
        for size, count in profile[
            "profile_orbit_size_distribution"
        ].items()
    }
    if sum(profile_orbits.values()) != profile["profile_orbits"]:
        raise AssertionError("profile orbit count checksum fails")
    if (
        sum(size * count for size, count in profile_orbits.items())
        != profile["labeled_profile_checksum"]
    ):
        raise AssertionError("labeled profile orbit checksum fails")
    if (
        sum(pilot["profile_relay_status_counts"].values())
        != profile["survivor_profile_orbits"]
    ):
        raise AssertionError("terminal relay partition is incomplete")

    terminal = tuple(
        freeze(key) for key in pilot["terminal_relay_survivors"]
    )
    if len(terminal) != pilot["terminal_relay_survivor_count"]:
        raise AssertionError("terminal key count fails")
    if len(set(terminal)) != len(terminal) or tuple(sorted(terminal)) != terminal:
        raise AssertionError("terminal keys are duplicated or unsorted")

    if audit["coverage"]["pilot_keys"] != len(terminal):
        raise AssertionError("audit pilot-key coverage fails")
    if not audit["coverage"]["exact_key_coverage"]:
        raise AssertionError("audit does not claim exact key coverage")
    audited_keys = {freeze(row["key"]) for row in audit["audits"]}
    if audited_keys != set(terminal):
        raise AssertionError("audit key set differs from pilot key set")
    preclosure = tuple(
        row
        for row in audit["audits"]
        if row["duality_compatibility"]["passes"]
    )
    if len(preclosure) != audit["totals"]["duality_compatible_survivors"]:
        raise AssertionError("duality survivor count fails")
    assembly_count = 0
    for row in preclosure:
        duality = row["duality_compatibility"]
        if not duality["compatible_examples_complete"]:
            raise AssertionError("a compatible assembly list is truncated")
        if (
            len(duality["compatible_examples"])
            != duality["compatible_assembly_count"]
        ):
            raise AssertionError("compatible assembly count fails")
        assembly_count += duality["compatible_assembly_count"]
        for assembly in duality["compatible_examples"]:
            if freeze(assembly["right_betti_two"]) != transpose(
                freeze(assembly["left_betti_two"])
            ):
                raise AssertionError("degree-two transpose orientation fails")
            if freeze(assembly["right_betti_three"]) != transpose(
                freeze(assembly["left_betti_three"])
            ):
                raise AssertionError("degree-three transpose orientation fails")

    coverage = closure["coverage"]
    if coverage["input_profiles"] != len(preclosure):
        raise AssertionError("closure profile coverage fails")
    if coverage["input_betti_assemblies"] != assembly_count:
        raise AssertionError("closure assembly coverage fails")
    if closure["solver_mismatches"]:
        raise AssertionError("GLPK and CBC disagree")
    if closure["final_survivor_count"] or closure["final_survivors"]:
        raise AssertionError("closure unexpectedly has a survivor")
    if any(row["passing_assemblies"] for row in closure["profile_records"]):
        raise AssertionError("a profile record has a passing assembly")
    if len(closure["profile_records"]) != len(preclosure):
        raise AssertionError("closure profile record count fails")

    systems = closure["system_records"]
    if len(systems) != coverage["unique_fixed_systems"]:
        raise AssertionError("fixed-system count fails")
    if closure["solver_status_counts"] != {"infeasible": len(systems)}:
        raise AssertionError("not every fixed system is solver-infeasible")
    if closure["quadratic_lower_status_counts"] != {
        "fails": len(systems)
    }:
        raise AssertionError("not every fixed system fails the quadratic lower")
    for system in systems:
        if system["quadratic_relation_lower_passes"]:
            raise AssertionError("recorded quadratic lower unexpectedly passes")
        if (
            system["betti_two"][system["simple"]]
            >= system["quadratic_relation_lower_bound"]
        ):
            raise AssertionError("quadratic lower numerical witness fails")
        if system["status"] != "infeasible":
            raise AssertionError("fixed system is not infeasible")

    print(
        json.dumps(
            {
                "verified": True,
                "pair_orbits": pair["pair_orbits"],
                "fixed_pair_profiles": profile[
                    "fixed_pair_profile_occurrences"
                ],
                "terminal_profiles": len(terminal),
                "duality_profiles": len(preclosure),
                "compatible_betti_assemblies": assembly_count,
                "fixed_systems": len(systems),
                "final_survivors": 0,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
