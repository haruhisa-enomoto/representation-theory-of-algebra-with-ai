#!/usr/bin/env python3
"""Exclude rank-two global dimension at most four in dimension 30."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import sys
import time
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

EXPECTED_RESIDUALS: set[ProfileObject] = {
    (
        ((4, 7), (7, 12)),
        (2, 5),
        (
            (2, 5),
            (2, 10),
            (3, 2),
            (1, 1),
            (2, 0),
            (0, 0),
            (0, 0),
            (0, 0),
        ),
    ),
    (
        ((4, 7), (7, 12)),
        (2, 5),
        (
            (2, 5),
            (2, 10),
            (4, 2),
            (1, 1),
            (1, 0),
            (0, 0),
            (0, 0),
            (0, 0),
        ),
    ),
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


def json_profile(obj: ProfileObject) -> dict[str, object]:
    cartan, arrows, layers = obj
    return {
        "cartan": [list(row) for row in cartan],
        "arrow_pair": list(arrows),
        "layers": [list(layer) for layer in layers],
    }


def state_record(state: State) -> dict[str, object]:
    started = time.perf_counter()
    cartan, arrows = state
    current = profiles(*state)
    statuses: collections.Counter[str] = collections.Counter()
    terminal_statuses: collections.Counter[str] = collections.Counter()
    ties: collections.Counter[str] = collections.Counter()
    quadratic: collections.Counter[str] = collections.Counter()
    for profile in current:
        screen = gldim_four_profile_screen(cartan, profile.layers)
        statuses[screen.status] += 1
        if screen.status in {
            "equal_left_loewy_lengths",
            "equal_right_loewy_lengths",
        }:
            ties[loewy_tie_pattern(screen)] += 1
        if screen.status == "quadratic_shift_bound_failed":
            quadratic[quadratic_failure_pattern(screen)] += 1
        if screen.not_excluded:
            terminal = gldim_four_terminal_tail_screen(
                cartan,
                profile.layers,
            )
            terminal_statuses[terminal.status] += 1
    return {
        "cartan": [list(row) for row in cartan],
        "arrow_pair": list(arrows),
        "state_orbit_size": len(rank_two_state_orbit(*state)),
        "profile_count": len(current),
        "profile_status_counts": dict(statuses),
        "loewy_tie_patterns": dict(ties),
        "quadratic_failure_patterns": dict(quadratic),
        "terminal_status_counts": dict(terminal_statuses),
        "wall_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    started = time.perf_counter()

    cartans = tuple(rank_two_cartans(total_dimension=30))
    cartan_orbits = {canonical_cartan(cartan) for cartan in cartans}
    labeled_states = {
        (cartan, arrows)
        for cartan in cartans
        for arrows in claim14_arrow_pairs(cartan)
    }
    viable_cartans = {cartan for cartan, _arrows in labeled_states}
    normalized_states = {
        canonical_rank_two_state(*state) for state in labeled_states
    }

    normalized_started = time.perf_counter()
    normalized_objects = {
        (*state, profile.layers)
        for state in normalized_states
        for profile in profiles(*state)
    }
    normalized_seconds = time.perf_counter() - normalized_started

    direct_started = time.perf_counter()
    labeled_objects = {
        (*state, profile.layers)
        for state in labeled_states
        for profile in profiles(*state)
    }
    direct_seconds = time.perf_counter() - direct_started

    symmetry_started = time.perf_counter()
    symmetry_expansion = {
        member
        for obj in normalized_objects
        for member in rank_two_profile_orbit(*obj)
    }
    if labeled_objects != symmetry_expansion:
        raise RuntimeError(
            "direct labeled enumeration and symmetry expansion disagree"
        )
    full_orbits = {
        canonical_rank_two_profile(*obj) for obj in labeled_objects
    }
    normalized_multiplicities = collections.Counter(
        canonical_rank_two_profile(*obj) for obj in normalized_objects
    )
    if set(normalized_multiplicities) != full_orbits:
        raise RuntimeError("canonical-state storage misses a profile orbit")

    orbit_statuses: collections.Counter[str] = collections.Counter()
    for obj in full_orbits:
        statuses = {
            gldim_four_profile_screen(member[0], member[2]).status
            for member in rank_two_profile_orbit(*obj)
        }
        if len(statuses) != 1:
            raise RuntimeError("old profile status is not orbit-invariant")
        orbit_statuses.update(statuses)

    labeled_statuses = collections.Counter(
        gldim_four_profile_screen(obj[0], obj[2]).status
        for obj in labeled_objects
    )
    residual_orbits = {
        obj
        for obj in full_orbits
        if gldim_four_profile_screen(obj[0], obj[2]).not_excluded
    }
    direct_residual_orbits = {
        canonical_rank_two_profile(*obj)
        for obj in labeled_objects
        if gldim_four_profile_screen(obj[0], obj[2]).not_excluded
    }
    if residual_orbits != direct_residual_orbits:
        raise RuntimeError("direct and orbit-level residual sets disagree")

    residual_rows = []
    orbit_terminal_classes: collections.Counter[str] = collections.Counter()
    terminal_survivors = set()
    for obj in sorted(residual_orbits):
        members = rank_two_profile_orbit(*obj)
        member_rows = []
        for cartan, arrows, layers in members:
            terminal = gldim_four_terminal_tail_screen(cartan, layers)
            member_rows.append(
                {
                    **json_profile((cartan, arrows, layers)),
                    "terminal_screen": terminal.to_dict(),
                }
            )
        statuses = [row["terminal_screen"]["status"] for row in member_rows]
        survivor_flags = [
            row["terminal_screen"]["not_excluded"] for row in member_rows
        ]
        if any(survivor_flags):
            if not all(survivor_flags):
                raise RuntimeError(
                    "terminal survival is not profile-orbit invariant"
                )
            orbit_class = "not_excluded"
            terminal_survivors.add(obj)
        elif all(status == "both_terminal_tails_failed" for status in statuses):
            orbit_class = "both_sides_failed"
        else:
            orbit_class = "one_side_failed_up_to_opposition"
        orbit_terminal_classes[orbit_class] += 1
        residual_rows.append(
            {
                "canonical_profile": json_profile(obj),
                "orbit_size": len(members),
                "normalized_state_representatives": (
                    normalized_multiplicities[obj]
                ),
                "orbit_terminal_class": orbit_class,
                "member_terminal_status_counts": dict(
                    collections.Counter(statuses)
                ),
                "members": member_rows,
            }
        )

    labeled_terminal_statuses = collections.Counter(
        gldim_four_terminal_tail_screen(obj[0], obj[2]).status
        for obj in labeled_objects
        if gldim_four_profile_screen(obj[0], obj[2]).not_excluded
    )
    symmetry_seconds = time.perf_counter() - symmetry_started

    state_started = time.perf_counter()
    state_rows = [
        state_record(state) for state in sorted(normalized_states)
    ]
    state_seconds = time.perf_counter() - state_started
    normalized_statuses: collections.Counter[str] = collections.Counter()
    normalized_terminal_statuses: collections.Counter[str] = (
        collections.Counter()
    )
    tie_patterns: collections.Counter[str] = collections.Counter()
    quadratic_patterns: collections.Counter[str] = collections.Counter()
    for row in state_rows:
        normalized_statuses.update(row["profile_status_counts"])
        normalized_terminal_statuses.update(row["terminal_status_counts"])
        tie_patterns.update(row["loewy_tie_patterns"])
        quadratic_patterns.update(row["quadratic_failure_patterns"])

    expected_counts = {
        "labeled_cartans": (len(cartans), 6),
        "cartan_orbits": (len(cartan_orbits), 2),
        "viable_labeled_cartans": (len(viable_cartans), 6),
        "labeled_states": (len(labeled_states), 98),
        "state_orbits": (len(normalized_states), 27),
        "normalized_profile_occurrences": (len(normalized_objects), 1_481),
        "labeled_profiles": (len(labeled_objects), 4_738),
        "profile_orbits": (len(full_orbits), 1_351),
    }
    for label, (actual, expected) in expected_counts.items():
        if actual != expected:
            raise RuntimeError(f"{label} changed: {actual} != {expected}")
    if (
        collections.Counter(
            len(rank_two_state_orbit(*state)) for state in normalized_states
        )
        != {2: 5, 4: 22}
    ):
        raise RuntimeError("state-orbit distribution changed")
    if (
        collections.Counter(
            len(rank_two_profile_orbit(*obj)) for obj in full_orbits
        )
        != {2: 333, 4: 1_018}
    ):
        raise RuntimeError("profile-orbit distribution changed")
    if collections.Counter(normalized_multiplicities.values()) != {
        1: 1_221,
        2: 130,
    }:
        raise RuntimeError("state-stabilizer multiplicities changed")
    if orbit_statuses != {
        "equal_left_loewy_lengths": 404,
        "same_left_and_right_long_projective": 605,
        "quadratic_shift_bound_failed": 340,
        "not_excluded": 2,
    }:
        raise RuntimeError("old-screen orbit partition changed")
    if residual_orbits != EXPECTED_RESIDUALS:
        raise RuntimeError("old-screen residual profiles changed")
    if orbit_terminal_classes != {"one_side_failed_up_to_opposition": 2}:
        raise RuntimeError("terminal orbit partition changed")
    if labeled_terminal_statuses != {
        "left_terminal_tail_failed": 4,
        "right_terminal_tail_failed": 4,
    }:
        raise RuntimeError("labeled terminal-side partition changed")
    if terminal_survivors:
        raise RuntimeError("a dimension-30 terminal survivor remains")

    output = {
        "schema": "rank-two-dimension30-gldim4-terminal-tail-v1",
        "scope": {
            "dimension": 30,
            "cartan_determinant": -1,
            "split_basic": True,
            "exactly_two_simples": True,
            "field": "arbitrary",
            "global_dimension_box": "gldim <= 4",
        },
        "runtime": {
            "python": platform.python_version(),
            "normalized_profile_seconds": normalized_seconds,
            "direct_labeled_profile_seconds": direct_seconds,
            "symmetry_and_residual_seconds": symmetry_seconds,
            "state_summary_seconds": state_seconds,
            "total_internal_seconds": time.perf_counter() - started,
            "nondeterminism": "none in mathematical output or ordering",
        },
        "cartan_census": {
            "labeled_cartans": len(cartans),
            "cartan_orbits": len(cartan_orbits),
            "cartan_orbit_size_distribution": dict(
                sorted(
                    collections.Counter(
                        len(cartan_orbit(cartan)) for cartan in cartan_orbits
                    ).items()
                )
            ),
            "viable_labeled_cartans": len(viable_cartans),
            "viable_cartan_orbits": len(
                {canonical_cartan(cartan) for cartan in viable_cartans}
            ),
        },
        "state_census": {
            "labeled_states": len(labeled_states),
            "normalized_state_orbits": len(normalized_states),
            "state_orbit_size_distribution": dict(
                sorted(
                    collections.Counter(
                        len(rank_two_state_orbit(*state))
                        for state in normalized_states
                    ).items()
                )
            ),
        },
        "profile_census": {
            "profiles_over_normalized_states": len(normalized_objects),
            "normalized_profile_status_counts": dict(
                sorted(normalized_statuses.items())
            ),
            "normalized_loewy_tie_patterns": dict(
                sorted(tie_patterns.items())
            ),
            "normalized_quadratic_failure_patterns": dict(
                sorted(quadratic_patterns.items())
            ),
            "normalized_representatives_per_full_orbit": dict(
                sorted(
                    collections.Counter(
                        normalized_multiplicities.values()
                    ).items()
                )
            ),
            "normalized_storage_redundancy": (
                len(normalized_objects) - len(full_orbits)
            ),
            "fully_labeled_profiles": len(labeled_objects),
            "full_profile_orbits": len(full_orbits),
            "profile_orbit_size_distribution": dict(
                sorted(
                    collections.Counter(
                        len(rank_two_profile_orbit(*obj))
                        for obj in full_orbits
                    ).items()
                )
            ),
            "symmetry_expansion_matches_direct_labeled_enumeration": True,
            "full_profile_orbit_status_counts": dict(
                sorted(orbit_statuses.items())
            ),
            "fully_labeled_profile_status_counts": dict(
                sorted(labeled_statuses.items())
            ),
            "old_screen_residual_orbits": len(residual_orbits),
            "orbit_terminal_classes": dict(
                sorted(orbit_terminal_classes.items())
            ),
            "normalized_terminal_status_counts": dict(
                sorted(normalized_terminal_statuses.items())
            ),
            "fully_labeled_terminal_status_counts": dict(
                sorted(labeled_terminal_statuses.items())
            ),
            "terminal_survivor_orbits": len(terminal_survivors),
        },
        "states": state_rows,
        "old_screen_residual_orbits": residual_rows,
        "terminal_survivor_orbits": [
            json_profile(obj) for obj in sorted(terminal_survivors)
        ],
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "runtime": output["runtime"],
                "cartan_census": output["cartan_census"],
                "state_census": output["state_census"],
                "profile_census": output["profile_census"],
                "terminal_survivor_orbits": output[
                    "terminal_survivor_orbits"
                ],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
