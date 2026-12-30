#!/usr/bin/env python3
"""Exhaustive relay and Ext-transpose audit of D30 terminal profiles."""

from __future__ import annotations

import argparse
import importlib.util
import itertools
import json
import math
import platform
import shlex
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
D29_PATH = (
    ROOT
    / "experiments/cartan-determinant-counterexample"
    / "rank-three-dimension29-gldim3"
    / "terminal_audit.py"
)


def load_d29_audit_module():
    spec = importlib.util.spec_from_file_location(
        "canonical_d29_terminal_audit",
        D29_PATH,
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load the canonical D29 terminal audit")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.DIMENSION = 30
    return module


def freeze(value):
    if isinstance(value, list):
        return tuple(freeze(entry) for entry in value)
    return value


def transpose_rows(rows):
    return tuple(tuple(row) for row in zip(*rows, strict=True))


def duality_compatibility_complete(left, right):
    """Intersect exhaustive left/right candidates under Ext duality."""

    left_options = tuple(
        tuple(
            (
                tuple(candidate["betti_two"]),
                tuple(candidate["betti_three"]),
            )
            for candidate in row["feasible_candidates"]
        )
        for row in left["simple_rows"]
    )
    right_options = tuple(
        {
            (
                tuple(candidate["betti_two"]),
                tuple(candidate["betti_three"]),
            )
            for candidate in row["feasible_candidates"]
        }
        for row in right["simple_rows"]
    )
    compatible = []
    tested = 0
    for left_assembly in itertools.product(*left_options):
        tested += 1
        left_two = tuple(entry[0] for entry in left_assembly)
        left_three = tuple(entry[1] for entry in left_assembly)
        required_right_two = transpose_rows(left_two)
        required_right_three = transpose_rows(left_three)
        if all(
            (required_right_two[simple], required_right_three[simple])
            in right_options[simple]
            for simple in range(len(right_options))
        ):
            compatible.append(
                {
                    "left_betti_two": left_two,
                    "left_betti_three": left_three,
                    "right_betti_two": required_right_two,
                    "right_betti_three": required_right_three,
                }
            )
    return {
        "left_assemblies_tested": tested,
        "right_assemblies_available": math.prod(
            len(options) for options in right_options
        ),
        "compatible_assembly_count": len(compatible),
        "compatible_examples": compatible,
        "compatible_examples_complete": True,
        "passes": bool(compatible),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profiles", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    started = time.perf_counter()
    canonical = load_d29_audit_module()

    profile_record = json.loads(args.profiles.read_text())
    profiles = tuple(
        freeze(profile)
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

    audits = []
    for index, profile in enumerate(profiles, start=1):
        canonical.validate_profile(profile)
        maintained = canonical.gldim_three_terminal_relay_profile_screen(
            *profile
        )
        if maintained.status != "not_excluded" or not maintained.not_excluded:
            raise AssertionError("a terminal profile no longer survives")
        left = canonical.exhaustive_side(*profile)
        right = canonical.exhaustive_side(*canonical.opposite(profile))
        audits.append(
            {
                "index": index,
                "key": profile,
                "maintained_status": maintained.status,
                "left": left,
                "right": right,
                "two_sided_relay_feasible": (
                    left["feasible"] and right["feasible"]
                ),
                "duality_compatibility": duality_compatibility_complete(
                    left,
                    right,
                ),
            }
        )

    relay_survivors = tuple(
        row["key"] for row in audits if row["two_sided_relay_feasible"]
    )
    duality_survivors = tuple(
        row["key"]
        for row in audits
        if row["duality_compatibility"]["passes"]
    )
    output = {
        "schema": "rank-three-dimension30-gldim3-terminal-audit-v1",
        "status": "verified-computationally",
        "scope": (
            "Every terminal profile in the exact dimension-30 profile "
            "census, on both module sides; exhaustive over every integer "
            "second-Betti vector in the maintained arbitrary-field box."
        ),
        "source": str(args.profiles),
        "versions": {
            "python": platform.python_version(),
            "implementation": platform.python_implementation(),
            "cartan_search": "repository maintained lib.cartan_search API",
            "reused_terminal_implementation": str(D29_PATH),
        },
        "coverage": {
            "profile_keys": len(profiles),
            "unique_profile_keys": len(set(profiles)),
            "audited_keys": len(audits),
            "module_sides": 2 * len(profiles),
            "exact_key_coverage": (
                {row["key"] for row in audits} == set(profiles)
            ),
            "all_profile_invariants_pass": True,
            "all_maintained_terminal_statuses_not_excluded": True,
        },
        "totals": {
            "full_betti_box": sum(
                row[side]["box_total"]
                for row in audits
                for side in ("left", "right")
            ),
            "candidates_tested": sum(
                row[side]["candidates_tested"]
                for row in audits
                for side in ("left", "right")
            ),
            "feasible_candidates": sum(
                row[side]["feasible_candidate_total"]
                for row in audits
                for side in ("left", "right")
            ),
            "two_sided_relay_survivors": len(relay_survivors),
            "left_betti_matrix_assemblies_tested": sum(
                row["duality_compatibility"]["left_assemblies_tested"]
                for row in audits
            ),
            "right_betti_matrix_assemblies_available": sum(
                row["duality_compatibility"][
                    "right_assemblies_available"
                ]
                for row in audits
            ),
            "duality_compatible_profiles": len(duality_survivors),
            "duality_compatible_assemblies": sum(
                row["duality_compatibility"]["compatible_assembly_count"]
                for row in audits
            ),
        },
        "audits": audits,
        "relay_survivors": relay_survivors,
        "duality_survivors": duality_survivors,
        "duality_justification": (
            "With Cartan rows indexing terminal simples and columns "
            "indexing P_j=Ae_j, B_n^left[i,j]=Ext_A^n(S_i,S_j). "
            "Vector-space duality therefore requires "
            "B_n^right=(B_n^left)^T in degrees two and three."
        ),
        "conclusion": (
            "the exact dimension-30 terminal residual is closed by relay "
            "and Ext-transpose constraints"
            if not duality_survivors
            else (
                "the exact dimension-30 residual is reduced to the "
                "recorded Ext-transpose-compatible profiles"
            )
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
                "seconds": output["seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
