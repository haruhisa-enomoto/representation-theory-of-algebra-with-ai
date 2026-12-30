#!/usr/bin/env python3
"""Exhaustive relay and Ext-duality audit of dimension-28 terminal profiles."""

from __future__ import annotations

import argparse
import itertools
import json
import math
import platform
import shlex
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_search import (  # noqa: E402
    determinant,
    gldim_three_side_screen,
    gldim_three_terminal_relay_profile_screen,
    matrix_transpose,
)


DIMENSION = 28
Matrix = tuple[tuple[int, ...], ...]
Layers = tuple[Matrix, ...]
Profile = tuple[Matrix, Matrix, Layers]


def freeze(value):
    if isinstance(value, list):
        return tuple(freeze(entry) for entry in value)
    return value


def radical_tails(cartan: Matrix, layers: Layers) -> tuple[Matrix, ...]:
    size = len(cartan)
    zero = tuple((0,) * size for _ in range(size))
    return (
        cartan,
        *(
            tuple(
                tuple(
                    sum(
                        layer[target][source]
                        for layer in layers[power - 1 :]
                    )
                    for source in range(size)
                )
                for target in range(size)
            )
            for power in range(1, len(layers) + 1)
        ),
        zero,
    )


def relay_injection_passes(
    domain_betti: tuple[int, ...],
    target_betti: tuple[int, ...],
    tails: tuple[Matrix, ...],
) -> bool:
    size = len(domain_betti)
    return all(
        sum(
            target_betti[vertex] * tails[power + 1][target][vertex]
            - domain_betti[vertex] * tails[power][target][vertex]
            for vertex in range(size)
        )
        >= 0
        for power in range(len(tails) - 1)
        for target in range(size)
    )


def exhaustive_side(
    cartan: Matrix,
    arrows: Matrix,
    layers: Layers,
) -> dict[str, object]:
    base = gldim_three_side_screen(cartan, arrows, layers)
    if not base.not_excluded:
        raise AssertionError("terminal survivor fails the maintained base screen")
    tails = radical_tails(cartan, layers)
    simple_rows = []
    side_feasible = True
    for simple, (lower, upper, shifts) in enumerate(
        zip(
            base.betti_two_lower_bounds,
            base.betti_two_upper_bounds,
            base.betti_three_shifts,
            strict=True,
        )
    ):
        box_size = math.prod(
            high - low + 1
            for low, high in zip(lower, upper, strict=True)
        )
        feasible_candidates = []
        for betti_two in itertools.product(
            *(
                range(low, high + 1)
                for low, high in zip(lower, upper, strict=True)
            )
        ):
            betti_three = tuple(
                value + shift
                for value, shift in zip(betti_two, shifts, strict=True)
            )
            if any(value < 0 for value in betti_three):
                continue
            if any(betti_three):
                feasible = relay_injection_passes(
                    betti_three,
                    betti_two,
                    tails,
                )
                relay = "q3_into_q2"
            else:
                feasible = relay_injection_passes(
                    betti_two,
                    arrows[simple],
                    tails,
                )
                relay = "q2_into_q1"
            if feasible:
                feasible_candidates.append(
                    {
                        "betti_two": betti_two,
                        "betti_three": betti_three,
                        "relay": relay,
                    }
                )
        simple_feasible = bool(feasible_candidates)
        side_feasible &= simple_feasible
        simple_rows.append(
            {
                "simple": simple,
                "lower": lower,
                "upper": upper,
                "shifts": shifts,
                "box_size": box_size,
                "candidates_tested": box_size,
                "feasible_candidate_count": len(feasible_candidates),
                "feasible_candidates": feasible_candidates,
                "feasible": simple_feasible,
            }
        )
    return {
        "feasible": side_feasible,
        "loewy_lengths": base.loewy_lengths,
        "radical_tails": tails,
        "simple_rows": simple_rows,
        "box_total": sum(row["box_size"] for row in simple_rows),
        "candidates_tested": sum(
            row["candidates_tested"] for row in simple_rows
        ),
        "feasible_candidate_total": sum(
            row["feasible_candidate_count"] for row in simple_rows
        ),
    }


def opposite(profile: Profile) -> Profile:
    cartan, arrows, layers = profile
    return (
        matrix_transpose(cartan),
        matrix_transpose(arrows),
        tuple(matrix_transpose(layer) for layer in layers),
    )


def validate_profile(profile: Profile) -> None:
    cartan, arrows, layers = profile
    size = len(cartan)
    if size != 3 or any(len(row) != size for row in cartan):
        raise AssertionError("profile is not rank three")
    if sum(map(sum, cartan)) != DIMENSION or determinant(cartan) != -1:
        raise AssertionError("profile has wrong dimension or determinant")
    if any(cartan[vertex][vertex] < 1 for vertex in range(size)):
        raise AssertionError("profile has an invalid Cartan diagonal")
    if any(arrows[vertex][vertex] for vertex in range(size)):
        raise AssertionError("profile arrow matrix has a loop")
    if any(
        arrows[source][target] > cartan[target][source]
        for source in range(size)
        for target in range(size)
    ):
        raise AssertionError("arrow multiplicity exceeds its Cartan corner")
    if not layers or layers[0] != matrix_transpose(arrows):
        raise AssertionError("degree-one layer does not match the arrow convention")
    reconstructed = tuple(
        tuple(
            int(target == source)
            + sum(layer[target][source] for layer in layers)
            for source in range(size)
        )
        for target in range(size)
    )
    if reconstructed != cartan:
        raise AssertionError("radical layers do not reconstruct the Cartan matrix")


def transpose_rows(rows: tuple[tuple[int, ...], ...]) -> Matrix:
    return tuple(tuple(row) for row in zip(*rows, strict=True))


def duality_compatibility(
    left: dict[str, object],
    right: dict[str, object],
) -> dict[str, object]:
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
    compatible_count = 0
    compatible_examples = []
    tested = 0
    for left_assembly in itertools.product(*left_options):
        tested += 1
        left_betti_two = tuple(entry[0] for entry in left_assembly)
        left_betti_three = tuple(entry[1] for entry in left_assembly)
        required_right_two = transpose_rows(left_betti_two)
        required_right_three = transpose_rows(left_betti_three)
        if all(
            (required_right_two[simple], required_right_three[simple])
            in right_options[simple]
            for simple in range(len(right_options))
        ):
            compatible_count += 1
            if len(compatible_examples) < 100:
                compatible_examples.append(
                    {
                        "left_betti_two": left_betti_two,
                        "left_betti_three": left_betti_three,
                        "right_betti_two": required_right_two,
                        "right_betti_three": required_right_three,
                    }
                )
    return {
        "left_assemblies_tested": tested,
        "right_assemblies_available": math.prod(
            len(options) for options in right_options
        ),
        "compatible_assembly_count": compatible_count,
        "compatible_examples": compatible_examples,
        "compatible_examples_complete": compatible_count <= 100,
        "passes": compatible_count > 0,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pilot", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    started = time.perf_counter()

    pilot = json.loads(args.pilot.read_text())
    profiles = tuple(
        freeze(profile) for profile in pilot["terminal_relay_survivors"]
    )
    expected = pilot["terminal_relay_survivor_count"]
    if expected != pilot["profile_relay_status_counts"].get(
        "not_excluded",
        0,
    ):
        raise AssertionError("pilot terminal count and status partition differ")
    if len(profiles) != expected or len(set(profiles)) != expected:
        raise AssertionError("pilot terminal keys are missing or duplicated")
    if tuple(sorted(profiles)) != profiles:
        raise AssertionError("pilot terminal keys are not sorted")

    audits = []
    audited_keys = set()
    for index, profile in enumerate(profiles, start=1):
        validate_profile(profile)
        maintained = gldim_three_terminal_relay_profile_screen(*profile)
        if maintained.status != "not_excluded" or not maintained.not_excluded:
            raise AssertionError(
                f"profile {index} no longer survives maintained relay"
            )
        left = exhaustive_side(*profile)
        right = exhaustive_side(*opposite(profile))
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
                "duality_compatibility": duality_compatibility(left, right),
            }
        )
        audited_keys.add(profile)

    if audited_keys != set(profiles):
        raise AssertionError("audit did not cover every pilot terminal key")
    relay_survivors = tuple(
        audit["key"]
        for audit in audits
        if audit["two_sided_relay_feasible"]
    )
    duality_survivors = tuple(
        audit["key"]
        for audit in audits
        if audit["duality_compatibility"]["passes"]
    )
    output = {
        "schema": "rank-three-dimension28-gldim3-terminal-audit-v1",
        "status": "verified-computationally",
        "scope": (
            "Every terminal profile key in the exact dimension-28 pilot, "
            "on both module sides; exhaustive over every integer second-Betti "
            "vector in the maintained field-independent box."
        ),
        "source": str(args.pilot),
        "versions": {
            "python": platform.python_version(),
            "implementation": platform.python_implementation(),
            "cartan_search": "repository maintained lib.cartan_search API",
        },
        "coverage": {
            "pilot_keys": len(profiles),
            "unique_pilot_keys": len(set(profiles)),
            "audited_keys": len(audited_keys),
            "module_sides": 2 * len(profiles),
            "exact_key_coverage": audited_keys == set(profiles),
            "all_profile_invariants_pass": True,
            "all_maintained_terminal_statuses_not_excluded": True,
        },
        "totals": {
            "full_betti_box": sum(
                audit[side]["box_total"]
                for audit in audits
                for side in ("left", "right")
            ),
            "candidates_tested": sum(
                audit[side]["candidates_tested"]
                for audit in audits
                for side in ("left", "right")
            ),
            "feasible_candidates": sum(
                audit[side]["feasible_candidate_total"]
                for audit in audits
                for side in ("left", "right")
            ),
            "two_sided_relay_survivors": len(relay_survivors),
            "left_betti_matrix_assemblies_tested": sum(
                audit["duality_compatibility"][
                    "left_assemblies_tested"
                ]
                for audit in audits
            ),
            "right_betti_matrix_assemblies_available": sum(
                audit["duality_compatibility"][
                    "right_assemblies_available"
                ]
                for audit in audits
            ),
            "duality_compatible_survivors": len(duality_survivors),
        },
        "audits": audits,
        "relay_survivors": relay_survivors,
        "duality_survivors": duality_survivors,
        "duality_justification": (
            "With Cartan rows indexing terminal simples and columns "
            "indexing P_j=Ae_j, B_n^left[i,j] equals "
            "dim Ext_A^n(S_i,S_j). The transposed opposite run has "
            "B_n^right[i,j] equal to "
            "dim Ext_{A^op}^n(D(S_i),D(S_j)). Exact vector-space duality "
            "identifies the latter with Ext_A^n(S_j,S_i), so "
            "B_n^right is the transpose of B_n^left in degrees two and "
            "three."
        ),
        "conclusion": (
            "the exact terminal residual is closed by the exhaustive "
            "relay and Ext-duality transpose constraints"
            if not duality_survivors
            else (
                "the exact terminal residual is reduced to the recorded "
                "Ext-duality-compatible profiles"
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
