#!/usr/bin/env python3
"""Exact rank-two dimension-31 global-dimension-four frontier."""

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
Profile = tuple[Matrix, Pair, Layers]

EXPECTED_COUNTS = {
    "labeled_cartans": 28,
    "cartan_orbits": 7,
    "viable_labeled_cartans": 12,
    "viable_cartan_orbits": 3,
    "labeled_states": 288,
    "state_orbits": 72,
    "profiles_over_normalized_states": 20_829,
    "labeled_profiles": 83_316,
    "full_profile_orbits": 20_829,
    "old_screen_residual_orbits": 200,
    "terminal_survivor_orbits": 4,
}
EXPECTED_OLD_SCREEN_STATUSES = {
    "equal_left_loewy_lengths": 6_420,
    "not_excluded": 200,
    "quadratic_shift_bound_failed": 6_714,
    "same_left_and_right_long_projective": 7_495,
}
EXPECTED_TERMINAL_CLASSES = {
    "both_sides_failed": 98,
    "not_excluded": 4,
    "one_side_failed_up_to_opposition": 98,
}
EXPECTED_TERMINAL_CORES = {
    (
        ((6, 5), (11, 9)),
        (2, 3),
        ((2, 3), (3, 5), (5, 1), (1, 1), (2, 1), (1, 2), (2, 0)),
    ),
    (
        ((6, 5), (11, 9)),
        (2, 3),
        ((2, 3), (3, 5), (6, 1), (1, 1), (1, 1), (1, 2), (2, 0)),
    ),
    (
        ((6, 5), (11, 9)),
        (2, 4),
        ((2, 4), (3, 6), (5, 1), (2, 2), (4, 0)),
    ),
    (
        ((6, 5), (11, 9)),
        (2, 4),
        ((2, 4), (4, 6), (7, 1), (1, 2), (2, 0)),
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


def json_profile(profile: Profile) -> dict[str, object]:
    cartan, arrows, layers = profile
    return {
        "cartan": [list(row) for row in cartan],
        "arrow_pair": list(arrows),
        "layers": [list(layer) for layer in layers],
    }


def profile_core(profile: Profile) -> Profile:
    cartan, arrows, layers = profile
    core = list(layers)
    while core and core[-1] == (0, 0):
        core.pop()
    return cartan, arrows, tuple(core)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    started = time.perf_counter()

    cartans = tuple(rank_two_cartans(total_dimension=31))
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
    if symmetry_expansion != labeled_objects:
        raise RuntimeError(
            "direct labeled enumeration and symmetry expansion disagree"
        )
    full_orbits = {
        canonical_rank_two_profile(*obj) for obj in labeled_objects
    }
    normalized_multiplicity = collections.Counter(
        canonical_rank_two_profile(*obj) for obj in normalized_objects
    )
    if set(normalized_multiplicity) != full_orbits:
        raise RuntimeError("canonical-state storage misses a profile orbit")

    orbit_statuses: collections.Counter[str] = collections.Counter()
    residual_orbits = set()
    for obj in full_orbits:
        statuses = {
            gldim_four_profile_screen(cartan, layers).status
            for cartan, _arrows, layers in rank_two_profile_orbit(*obj)
        }
        if len(statuses) != 1:
            raise RuntimeError("old-screen status is not orbit-invariant")
        status = statuses.pop()
        orbit_statuses[status] += 1
        if status == "not_excluded":
            residual_orbits.add(obj)

    direct_residual_orbits = {
        canonical_rank_two_profile(*obj)
        for obj in labeled_objects
        if gldim_four_profile_screen(obj[0], obj[2]).not_excluded
    }
    if residual_orbits != direct_residual_orbits:
        raise RuntimeError("direct and orbit-level residual sets disagree")

    terminal_survivors = set()
    terminal_orbit_classes: collections.Counter[str] = collections.Counter()
    labeled_terminal_statuses: collections.Counter[str] = collections.Counter()
    for obj in sorted(residual_orbits):
        members = rank_two_profile_orbit(*obj)
        flags = []
        statuses = []
        for cartan, _arrows, layers in members:
            terminal = gldim_four_terminal_tail_screen(cartan, layers)
            statuses.append(terminal.status)
            flags.append(terminal.not_excluded)
            labeled_terminal_statuses[terminal.status] += 1
        if any(flags):
            if not all(flags):
                raise RuntimeError(
                    "terminal survival is not profile-orbit invariant"
                )
            orbit_class = "not_excluded"
            terminal_survivors.add(obj)
        elif all(status == "both_terminal_tails_failed" for status in statuses):
            orbit_class = "both_sides_failed"
        else:
            orbit_class = "one_side_failed_up_to_opposition"
        terminal_orbit_classes[orbit_class] += 1
    symmetry_seconds = time.perf_counter() - symmetry_started

    labeled_statuses = collections.Counter(
        gldim_four_profile_screen(cartan, layers).status
        for cartan, _arrows, layers in labeled_objects
    )
    normalized_statuses = collections.Counter(
        gldim_four_profile_screen(cartan, layers).status
        for cartan, _arrows, layers in normalized_objects
    )
    output = {
        "schema": "rank2-d31-g4-frontier-v1",
        "scope": {
            "dimension": 31,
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
            "total_internal_seconds": time.perf_counter() - started,
            "nondeterminism": "none in mathematical output or ordering",
        },
        "cartan_census": {
            "labeled_cartans": len(cartans),
            "cartan_orbits": len(cartan_orbits),
            "cartan_orbit_size_distribution": dict(
                sorted(
                    collections.Counter(
                        len(cartan_orbit(cartan))
                        for cartan in cartan_orbits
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
            "state_orbits": len(normalized_states),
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
            "normalized_status_counts": dict(
                sorted(normalized_statuses.items())
            ),
            "normalized_representatives_per_full_orbit": dict(
                sorted(
                    collections.Counter(
                        normalized_multiplicity.values()
                    ).items()
                )
            ),
            "normalized_storage_redundancy": (
                len(normalized_objects) - len(full_orbits)
            ),
            "labeled_profiles": len(labeled_objects),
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
            "full_orbit_old_status_counts": dict(
                sorted(orbit_statuses.items())
            ),
            "labeled_old_status_counts": dict(
                sorted(labeled_statuses.items())
            ),
            "old_screen_residual_orbits": len(residual_orbits),
            "terminal_orbit_classes": dict(
                sorted(terminal_orbit_classes.items())
            ),
            "labeled_terminal_status_counts": dict(
                sorted(labeled_terminal_statuses.items())
            ),
            "terminal_survivor_orbits": len(terminal_survivors),
        },
        "terminal_survivor_orbits": [
            json_profile(obj) for obj in sorted(terminal_survivors)
        ],
    }
    observed_counts = {
        "labeled_cartans": output["cartan_census"]["labeled_cartans"],
        "cartan_orbits": output["cartan_census"]["cartan_orbits"],
        "viable_labeled_cartans": output["cartan_census"][
            "viable_labeled_cartans"
        ],
        "viable_cartan_orbits": output["cartan_census"][
            "viable_cartan_orbits"
        ],
        "labeled_states": output["state_census"]["labeled_states"],
        "state_orbits": output["state_census"]["state_orbits"],
        "profiles_over_normalized_states": output["profile_census"][
            "profiles_over_normalized_states"
        ],
        "labeled_profiles": output["profile_census"]["labeled_profiles"],
        "full_profile_orbits": output["profile_census"][
            "full_profile_orbits"
        ],
        "old_screen_residual_orbits": output["profile_census"][
            "old_screen_residual_orbits"
        ],
        "terminal_survivor_orbits": output["profile_census"][
            "terminal_survivor_orbits"
        ],
    }
    if observed_counts != EXPECTED_COUNTS:
        raise RuntimeError("the exact dimension-31 frontier census changed")
    if (
        output["profile_census"]["full_orbit_old_status_counts"]
        != EXPECTED_OLD_SCREEN_STATUSES
    ):
        raise RuntimeError("the dimension-31 old-screen partition changed")
    if (
        output["profile_census"]["terminal_orbit_classes"]
        != EXPECTED_TERMINAL_CLASSES
    ):
        raise RuntimeError("the dimension-31 terminal partition changed")
    if {profile_core(profile) for profile in terminal_survivors} != (
        EXPECTED_TERMINAL_CORES
    ):
        raise RuntimeError("the dimension-31 terminal profiles changed")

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
