#!/usr/bin/env python3
"""Exclude rank-two global dimension at most four in dimension 28."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    canonical_cartan,
    canonical_rank_two_profile,
    canonical_rank_two_state,
    cartan_orbit,
    claim14_arrow_pairs,
    gldim_four_profile_screen,
    gldim_four_terminal_tail_screen,
    necessary_bipartite_layer_profiles,
    rank_two_cartans,
    rank_two_profile_orbit,
    rank_two_state_orbit,
)


Pair = tuple[int, int]
Matrix = tuple[Pair, Pair]
Layers = tuple[Pair, ...]
State = tuple[Matrix, Pair]
ProfileObject = tuple[Matrix, Pair, Layers]

RESIDUAL_CARTAN = ((6, 7), (7, 8))
EXPECTED_PROFILE_COUNTS = {
    (((3, 2), (14, 9)), (5, 1)): 6,
    (((3, 2), (14, 9)), (6, 1)): 15,
    (((3, 2), (14, 9)), (7, 1)): 24,
    (((3, 2), (14, 9)), (8, 1)): 23,
    (((3, 2), (14, 9)), (9, 1)): 18,
    (((3, 2), (14, 9)), (10, 1)): 14,
    (((3, 2), (14, 9)), (11, 1)): 9,
    (((3, 2), (14, 9)), (12, 1)): 6,
    (((3, 2), (14, 9)), (13, 1)): 3,
    (RESIDUAL_CARTAN, (2, 2)): 1_193,
    (RESIDUAL_CARTAN, (2, 3)): 1_042,
    (RESIDUAL_CARTAN, (2, 4)): 543,
    (RESIDUAL_CARTAN, (2, 5)): 151,
    (RESIDUAL_CARTAN, (2, 6)): 17,
    (RESIDUAL_CARTAN, (3, 3)): 958,
    (RESIDUAL_CARTAN, (3, 4)): 586,
    (RESIDUAL_CARTAN, (3, 5)): 224,
    (RESIDUAL_CARTAN, (3, 6)): 39,
    (RESIDUAL_CARTAN, (4, 4)): 396,
    (RESIDUAL_CARTAN, (4, 5)): 169,
    (RESIDUAL_CARTAN, (4, 6)): 43,
    (RESIDUAL_CARTAN, (5, 5)): 83,
    (RESIDUAL_CARTAN, (5, 6)): 31,
    (RESIDUAL_CARTAN, (6, 6)): 19,
}


def profiles(cartan: Matrix, arrows: Pair):
    (a, b), (c, d) = cartan
    return necessary_bipartite_layer_profiles(
        diagonal_radical_dimensions=(a - 1, d - 1),
        off_diagonal_dimensions=(c, b),
        arrow_counts=arrows,
        radical_cap=2 * min(a, d) + int(a != d),
        required_nonzero_degrees=(4,),
    )


def loewy_tie_pattern(screen) -> str:
    return "+".join(
        side
        for side, tied in (
            (
                "left",
                screen.left_loewy_lengths[0] == screen.left_loewy_lengths[1],
            ),
            (
                "right",
                screen.right_loewy_lengths[0] == screen.right_loewy_lengths[1],
            ),
        )
        if tied
    )


def quadratic_failure_pattern(screen) -> str:
    return "+".join(
        side
        for side, record in (
            ("left", screen.left_quadratic_side),
            ("right", screen.right_quadratic_side),
        )
        if record is not None and not record.not_excluded
    )


def zero_tail_constraints(side) -> list[dict[str, int]]:
    return [
        constraint.to_dict()
        for constraint in side.constraints
        if (
            constraint.relation_multiplicity_coefficient == 0
            and constraint.constant_upper_bound < 0
        )
    ]


def state_row(state: State) -> dict[str, object]:
    started = time.perf_counter()
    cartan, arrows = state
    current = profiles(cartan, arrows)
    if len(current) != EXPECTED_PROFILE_COUNTS[state]:
        raise RuntimeError(f"state {state} profile count changed")

    statuses: collections.Counter[str] = collections.Counter()
    terminal_statuses: collections.Counter[str] = collections.Counter()
    tie_patterns: collections.Counter[str] = collections.Counter()
    quadratic_patterns: collections.Counter[str] = collections.Counter()
    rows = []
    for profile_index, profile in enumerate(current, start=1):
        layers = profile.layers
        screen = gldim_four_profile_screen(cartan, layers)
        statuses[screen.status] += 1
        if screen.status in {
            "equal_left_loewy_lengths",
            "equal_right_loewy_lengths",
        }:
            tie_patterns[loewy_tie_pattern(screen)] += 1
        if screen.status == "quadratic_shift_bound_failed":
            quadratic_patterns[quadratic_failure_pattern(screen)] += 1

        terminal = None
        zero_constraints = None
        if screen.not_excluded:
            terminal = gldim_four_terminal_tail_screen(cartan, layers)
            terminal_statuses[terminal.status] += 1
            if terminal.not_excluded:
                raise RuntimeError("a dimension-28 profile survived terminal tails")
            assert terminal.left_terminal_tail_side is not None
            assert terminal.right_terminal_tail_side is not None
            zero_constraints = {
                "left": zero_tail_constraints(terminal.left_terminal_tail_side),
                "right": zero_tail_constraints(terminal.right_terminal_tail_side),
            }
        rows.append(
            {
                "profile_index": profile_index,
                "layers": [list(layer) for layer in layers],
                "profile_status": screen.status,
                "terminal_tail_screen": (
                    None if terminal is None else terminal.to_dict()
                ),
                "zero_coefficient_constraints": zero_constraints,
            }
        )

    return {
        "cartan": [list(row) for row in cartan],
        "arrow_pair": list(arrows),
        "state_orbit_size": len(rank_two_state_orbit(cartan, arrows)),
        "profile_count": len(current),
        "profile_status_counts": dict(statuses),
        "loewy_tie_patterns": dict(tie_patterns),
        "quadratic_failure_patterns": dict(quadratic_patterns),
        "terminal_tail_status_counts": dict(terminal_statuses),
        "profiles": rows,
        "wall_seconds": time.perf_counter() - started,
    }


def decoded_state(row: dict[str, object]) -> State:
    cartan_rows = row["cartan"]
    arrow_entries = row["arrow_pair"]
    assert isinstance(cartan_rows, list)
    assert isinstance(arrow_entries, list)
    cartan = tuple(tuple(entry for entry in line) for line in cartan_rows)
    arrows = tuple(arrow_entries)
    return cartan, arrows  # type: ignore[return-value]


def decoded_layers(row: dict[str, object]) -> Layers:
    entries = row["layers"]
    assert isinstance(entries, list)
    return tuple(tuple(pair) for pair in entries)  # type: ignore[return-value]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--jobs", type=int, default=3)
    args = parser.parse_args()
    if args.jobs <= 0:
        raise ValueError("--jobs must be positive")
    started = time.perf_counter()

    cartans = tuple(rank_two_cartans(total_dimension=28))
    cartan_orbits = {canonical_cartan(cartan) for cartan in cartans}
    cartan_orbit_sizes = collections.Counter(
        len(cartan_orbit(cartan)) for cartan in cartan_orbits
    )
    if (len(cartans), len(cartan_orbits), dict(cartan_orbit_sizes)) != (
        10,
        3,
        {2: 1, 4: 2},
    ):
        raise RuntimeError("dimension-28 Cartan census changed")

    labeled_states = {
        (cartan, arrows) for cartan in cartans for arrows in claim14_arrow_pairs(cartan)
    }
    viable_cartans = {cartan for cartan, _arrows in labeled_states}
    viable_cartan_orbits = {canonical_cartan(cartan) for cartan in viable_cartans}
    normalized_states = {
        canonical_rank_two_state(cartan, arrows) for cartan, arrows in labeled_states
    }
    state_orbit_sizes = collections.Counter(
        len(rank_two_state_orbit(*state)) for state in normalized_states
    )
    if (
        len(viable_cartans),
        len(viable_cartan_orbits),
        len(labeled_states),
        len(normalized_states),
        dict(state_orbit_sizes),
    ) != (6, 2, 86, 24, {2: 5, 4: 19}):
        raise RuntimeError("dimension-28 state frontier changed")
    if normalized_states != set(EXPECTED_PROFILE_COUNTS):
        raise RuntimeError("dimension-28 normalized states changed")

    ordered_states = sorted(normalized_states)
    if args.jobs == 1:
        state_rows = [state_row(state) for state in ordered_states]
    else:
        with ProcessPoolExecutor(max_workers=args.jobs) as executor:
            state_rows = list(executor.map(state_row, ordered_states))
    state_rows.sort(key=decoded_state)

    status_totals: collections.Counter[str] = collections.Counter()
    terminal_totals: collections.Counter[str] = collections.Counter()
    tie_patterns: collections.Counter[str] = collections.Counter()
    quadratic_patterns: collections.Counter[str] = collections.Counter()
    normalized_objects: set[ProfileObject] = set()
    normalized_residuals: set[ProfileObject] = set()
    residual_rows = []
    for row in state_rows:
        state = decoded_state(row)
        status_totals.update(row["profile_status_counts"])  # type: ignore[arg-type]
        terminal_totals.update(
            row["terminal_tail_status_counts"]  # type: ignore[arg-type]
        )
        tie_patterns.update(row["loewy_tie_patterns"])  # type: ignore[arg-type]
        quadratic_patterns.update(
            row["quadratic_failure_patterns"]  # type: ignore[arg-type]
        )
        profile_rows = row["profiles"]
        assert isinstance(profile_rows, list)
        for profile_row in profile_rows:
            assert isinstance(profile_row, dict)
            layers = decoded_layers(profile_row)
            obj = (*state, layers)
            normalized_objects.add(obj)
            if profile_row["profile_status"] == "not_excluded":
                normalized_residuals.add(obj)
                residual_rows.append(
                    {
                        "cartan": row["cartan"],
                        "arrow_pair": row["arrow_pair"],
                        **profile_row,
                    }
                )

    if dict(status_totals) != {
        "equal_left_loewy_lengths": 1_924,
        "same_left_and_right_long_projective": 1_884,
        "quadratic_shift_bound_failed": 1_802,
        "not_excluded": 2,
    }:
        raise RuntimeError("dimension-28 normalized profile partition changed")
    if dict(tie_patterns) != {"left+right": 1_924}:
        raise RuntimeError("dimension-28 Loewy tie pattern changed")
    if dict(quadratic_patterns) != {
        "left": 13,
        "left+right": 1_781,
        "right": 8,
    }:
        raise RuntimeError("dimension-28 quadratic patterns changed")
    if dict(terminal_totals) != {"both_terminal_tails_failed": 2}:
        raise RuntimeError("dimension-28 terminal-tail partition changed")
    if (len(normalized_objects), len(normalized_residuals)) != (5_612, 2):
        raise RuntimeError("dimension-28 normalized profile count changed")
    if [
        (row["cartan"], row["arrow_pair"], row["profile_index"])
        for row in residual_rows
    ] != [
        ([[6, 7], [7, 8]], [2, 3], 1_030),
        ([[6, 7], [7, 8]], [2, 3], 1_034),
    ]:
        raise RuntimeError("dimension-28 residual identities changed")
    for row in residual_rows:
        terminal = row["terminal_tail_screen"]
        constraints = row["zero_coefficient_constraints"]
        assert isinstance(terminal, dict)
        assert isinstance(constraints, dict)
        for side, expected_constant in (("left", -18), ("right", -26)):
            terminal_side = terminal[f"{side}_terminal_tail_side"]
            side_constraints = constraints[side]
            assert isinstance(terminal_side, dict)
            assert isinstance(side_constraints, list)
            if not any(
                constraint["radical_power"] == 2
                and constraint["simple_vertex"] == terminal_side["long_projective"]
                and constraint["relation_multiplicity_coefficient"] == 0
                and constraint["constant_upper_bound"] == expected_constant
                for constraint in side_constraints
            ):
                raise RuntimeError("dimension-28 residual lost its long-simple witness")

    symmetry_expanded_objects = {
        transformed
        for obj in normalized_objects
        for transformed in rank_two_profile_orbit(*obj)
    }
    directly_enumerated_objects = {
        (cartan, arrows, profile.layers)
        for cartan, arrows in labeled_states
        for profile in profiles(cartan, arrows)
    }
    if directly_enumerated_objects != symmetry_expanded_objects:
        raise RuntimeError(
            "direct labeled census disagrees with normalized-state orbit expansion"
        )
    labeled_objects = directly_enumerated_objects
    full_profile_orbits = {canonical_rank_two_profile(*obj) for obj in labeled_objects}
    residual_orbits = {canonical_rank_two_profile(*obj) for obj in normalized_residuals}
    profile_orbit_sizes = collections.Counter(
        len(rank_two_profile_orbit(*obj)) for obj in full_profile_orbits
    )
    normalized_multiplicities = collections.Counter(
        canonical_rank_two_profile(*obj) for obj in normalized_objects
    )
    normalized_redundancy = collections.Counter(normalized_multiplicities.values())
    if (
        len(labeled_objects),
        len(full_profile_orbits),
        dict(profile_orbit_sizes),
        dict(normalized_redundancy),
        len(residual_orbits),
    ) != (17_150, 4_708, {2: 841, 4: 3_867}, {1: 3_804, 2: 904}, 2):
        raise RuntimeError("dimension-28 profile symmetry census changed")
    if set(normalized_multiplicities) != full_profile_orbits:
        raise RuntimeError("normalized profiles missed a full profile orbit")

    orbit_statuses: collections.Counter[str] = collections.Counter()
    for obj in sorted(full_profile_orbits):
        statuses = {
            gldim_four_profile_screen(cartan, layers).status
            for cartan, _arrows, layers in rank_two_profile_orbit(*obj)
        }
        if len(statuses) != 1:
            raise RuntimeError("profile status is not symmetry invariant")
        orbit_statuses.update(statuses)
    if dict(orbit_statuses) != {
        "equal_left_loewy_lengths": 1_675,
        "same_left_and_right_long_projective": 1_626,
        "quadratic_shift_bound_failed": 1_405,
        "not_excluded": 2,
    }:
        raise RuntimeError("dimension-28 profile-orbit partition changed")
    labeled_statuses = collections.Counter(
        gldim_four_profile_screen(cartan, layers).status
        for cartan, _arrows, layers in sorted(labeled_objects)
    )
    if dict(labeled_statuses) != {
        "equal_left_loewy_lengths": 5_828,
        "same_left_and_right_long_projective": 5_694,
        "quadratic_shift_bound_failed": 5_620,
        "not_excluded": 8,
    }:
        raise RuntimeError("labeled dimension-28 partition changed")
    labeled_terminal_statuses = collections.Counter(
        gldim_four_terminal_tail_screen(cartan, layers).status
        for cartan, _arrows, layers in sorted(labeled_objects)
        if gldim_four_profile_screen(cartan, layers).not_excluded
    )
    if dict(labeled_terminal_statuses) != {"both_terminal_tails_failed": 8}:
        raise RuntimeError("labeled terminal-tail partition changed")

    output = {
        "schema": "rank-two-dimension28-gldim4-terminal-tail-v1",
        "run": {
            "timestamp": datetime.now().astimezone().isoformat(timespec="seconds"),
            "python": platform.python_version(),
            "program": str(Path(__file__).relative_to(ROOT)),
            "command": " ".join(
                (
                    "uv",
                    "run",
                    "python",
                    str(Path(__file__).relative_to(ROOT)),
                    "--jobs",
                    str(args.jobs),
                    "--output",
                    str(args.output),
                )
            ),
            "jobs": args.jobs,
            "wall_seconds": time.perf_counter() - started,
            "nondeterminism": "none in mathematical output or ordering",
        },
        "hypotheses": {
            "algebra": (
                "finite-dimensional split basic algebra with exactly two simple modules"
            ),
            "dimension": 28,
            "cartan_determinant": -1,
            "field_scope": "arbitrary field",
            "global_dimension_box": "gldim <= 4",
        },
        "conventions": {
            "cartan": ("rows are terminal simples and columns are projective sources"),
            "layers": ("layers[d-1][s] is the source-s dimension in J^d/J^(d+1)"),
            "opposite": ("odd layer entries swap and even layer entries stay fixed"),
        },
        "theory": {
            "prior_input": (
                "Claims 94-95 and 102 reduce to global dimension exactly four, "
                "fix strict opposite projective Loewy orders, and impose the "
                "terminal radical-tail conditions"
            ),
            "terminal_tail": (
                "Q3 -> JQ2 restricts to J^tQ3 -> J^(t+1)Q2; every simple "
                "composition multiplicity must fit"
            ),
            "decisive_constraints": (
                "both residuals have coefficient-zero depth-two "
                "long-simple bounds -18 on the left and -26 on the right"
            ),
            "filtered_scope": (
                "only radical layers and initial quadratic relations are "
                "used, so arbitrary higher relation tails remain allowed"
            ),
        },
        "cartan_census": {
            "labeled_cartans": len(cartans),
            "cartan_orbits": len(cartan_orbits),
            "cartan_orbit_size_distribution": {
                str(size): count for size, count in sorted(cartan_orbit_sizes.items())
            },
            "viable_labeled_cartans": len(viable_cartans),
            "viable_cartan_orbits": len(viable_cartan_orbits),
        },
        "state_census": {
            "labeled_states": len(labeled_states),
            "normalized_state_orbits": len(normalized_states),
            "state_orbit_size_distribution": {
                str(size): count for size, count in sorted(state_orbit_sizes.items())
            },
        },
        "profile_census": {
            "profiles_over_normalized_states": len(normalized_objects),
            "normalized_profile_status_counts": dict(status_totals),
            "normalized_loewy_tie_patterns": dict(tie_patterns),
            "normalized_quadratic_failure_patterns": dict(quadratic_patterns),
            "normalized_representatives_per_full_orbit": {
                str(count): orbits
                for count, orbits in sorted(normalized_redundancy.items())
            },
            "normalized_storage_redundancy": (
                len(normalized_objects) - len(full_profile_orbits)
            ),
            "full_profile_orbits": len(full_profile_orbits),
            "full_profile_orbit_status_counts": dict(orbit_statuses),
            "profile_orbit_size_distribution": {
                str(size): count for size, count in sorted(profile_orbit_sizes.items())
            },
            "fully_labeled_profiles": len(labeled_objects),
            "labeled_census_method": (
                "direct enumeration over all labeled Cartan/arrow states"
            ),
            "symmetry_expansion_matches_direct_census": True,
            "fully_labeled_profile_status_counts": dict(labeled_statuses),
            "profiles_entering_terminal_tail_screen": len(residual_orbits),
            "old_residual_profile_orbits": len(residual_orbits),
            "normalized_terminal_tail_status_counts": dict(terminal_totals),
            "fully_labeled_terminal_tail_status_counts": dict(
                labeled_terminal_statuses
            ),
            "not_excluded_after_terminal_tails": 0,
        },
        "old_screen_residuals": residual_rows,
        "states": state_rows,
        "conclusion": (
            "Every split-basic two-simple determinant-minus-one algebra of "
            "dimension 28 has global dimension greater than four."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "cartan_census": output["cartan_census"],
                "state_census": output["state_census"],
                "profile_census": output["profile_census"],
                "old_screen_residuals": [
                    {
                        "profile_index": row["profile_index"],
                        "layers": row["layers"],
                        "zero_coefficient_constraints": row[
                            "zero_coefficient_constraints"
                        ],
                    }
                    for row in residual_rows
                ],
                "conclusion": output["conclusion"],
                "wall_seconds": output["run"]["wall_seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
