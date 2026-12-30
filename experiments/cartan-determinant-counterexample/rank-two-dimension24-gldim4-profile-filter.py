#!/usr/bin/env python3
"""Exclude rank-two global dimension at most four in dimension 24."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import sys
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    claim14_arrow_pairs,
    gldim_four_profile_screen,
    necessary_bipartite_layer_profiles,
    opposite_bipartite_layers,
    rank_two_cartans,
    swap_cartan_vertices,
    transpose_cartan,
)


C0 = ((1, 4), (4, 15))
C1 = ((2, 5), (5, 12))
C2 = ((5, 6), (6, 7))

EXPECTED_ROWS = {
    (C1, (3, 3)): (5, 0, 5, 0),
    (C1, (3, 4)): (3, 0, 3, 0),
    (C1, (4, 4)): (4, 0, 4, 0),
    (C2, (2, 2)): (208, 70, 72, 66),
    (C2, (2, 3)): (176, 59, 63, 54),
    (C2, (2, 4)): (76, 24, 26, 26),
    (C2, (2, 5)): (16, 4, 4, 8),
    (C2, (3, 3)): (161, 57, 60, 44),
    (C2, (3, 4)): (81, 28, 28, 25),
    (C2, (3, 5)): (23, 6, 5, 12),
    (C2, (4, 4)): (51, 19, 16, 16),
    (C2, (4, 5)): (22, 8, 6, 8),
    (C2, (5, 5)): (14, 8, 6, 0),
}

STATUS_COLUMNS = (
    "equal_left_loewy_lengths",
    "same_left_and_right_long_projective",
    "quadratic_shift_bound_failed",
)


def state_orbit(cartan, arrows):
    swapped = swap_cartan_vertices(cartan)
    return {
        (cartan, arrows),
        (transpose_cartan(cartan), (arrows[1], arrows[0])),
        (swapped, (arrows[1], arrows[0])),
        (transpose_cartan(swapped), arrows),
    }


def profile_orbit(cartan, arrows, layers):
    swapped_cartan = swap_cartan_vertices(cartan)
    opposite_layers = opposite_bipartite_layers(layers)
    swapped_layers = tuple((layer[1], layer[0]) for layer in layers)
    composite_layers = tuple(
        (layer[1], layer[0]) for layer in opposite_layers
    )
    return {
        (cartan, arrows, layers),
        (
            transpose_cartan(cartan),
            (arrows[1], arrows[0]),
            opposite_layers,
        ),
        (
            swapped_cartan,
            (arrows[1], arrows[0]),
            swapped_layers,
        ),
        (
            transpose_cartan(swapped_cartan),
            arrows,
            composite_layers,
        ),
    }


def profiles(cartan, arrows):
    (a, _b), (_c, d) = cartan
    return necessary_bipartite_layer_profiles(
        diagonal_radical_dimensions=(a - 1, d - 1),
        off_diagonal_dimensions=(cartan[1][0], cartan[0][1]),
        arrow_counts=arrows,
        radical_cap=2 * min(a, d) + int(a != d),
        required_nonzero_degrees=(4,),
    )


def encoded_state(cartan, arrows):
    return {
        "cartan": [list(row) for row in cartan],
        "arrow_pair": list(arrows),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    cartans = tuple(rank_two_cartans(total_dimension=24))
    if len(cartans) != 6:
        raise RuntimeError("dimension-24 labeled Cartan count changed")
    cartan_orbit_representatives = {
        min(
            cartan,
            transpose_cartan(cartan),
            swap_cartan_vertices(cartan),
            transpose_cartan(swap_cartan_vertices(cartan)),
        )
        for cartan in cartans
    }
    if cartan_orbit_representatives != {C0, C1, C2}:
        raise RuntimeError("dimension-24 Cartan orbit representatives changed")

    labeled_states = {
        (cartan, arrows)
        for cartan in cartans
        for arrows in claim14_arrow_pairs(cartan)
    }
    if len(labeled_states) != 40:
        raise RuntimeError("dimension-24 labeled state count changed")
    normalized_states = {
        min(state_orbit(cartan, arrows))
        for cartan, arrows in labeled_states
    }
    if normalized_states != set(EXPECTED_ROWS):
        raise RuntimeError("dimension-24 normalized states changed")
    state_orbit_sizes = collections.Counter(
        len(state_orbit(cartan, arrows))
        for cartan, arrows in normalized_states
    )
    if state_orbit_sizes != {2: 6, 4: 7}:
        raise RuntimeError("dimension-24 state orbit sizes changed")

    status_totals = collections.Counter()
    state_rows = []
    left_slacks = []
    right_slacks = []
    normalized_objects = set()
    for cartan, arrows in sorted(normalized_states):
        current = profiles(cartan, arrows)
        statuses = collections.Counter()
        profile_rows = []
        for profile_index, profile in enumerate(current, start=1):
            layers = profile.layers
            screen = gldim_four_profile_screen(cartan, layers)
            statuses[screen.status] += 1
            status_totals[screen.status] += 1
            if screen.not_excluded:
                raise RuntimeError("a dimension-24 profile survived")
            if screen.status == "equal_left_loewy_lengths":
                if screen.right_loewy_lengths[0] != screen.right_loewy_lengths[1]:
                    raise RuntimeError("one-sided Loewy tie found")
            if screen.status == "quadratic_shift_bound_failed":
                if (
                    screen.left_quadratic_side is None
                    or screen.right_quadratic_side is None
                ):
                    raise RuntimeError("quadratic failure lacks side data")
                if (
                    screen.left_quadratic_side.not_excluded
                    or screen.right_quadratic_side.not_excluded
                ):
                    raise RuntimeError("one-sided quadratic failure found")
                left_slacks.append(screen.left_quadratic_side.slack)
                right_slacks.append(screen.right_quadratic_side.slack)
            normalized_objects.add((cartan, arrows, layers))
            profile_rows.append(
                {
                    "profile_index": profile_index,
                    "layers": [list(layer) for layer in layers],
                    "screen": screen.to_dict(),
                }
            )

        expected = EXPECTED_ROWS[(cartan, arrows)]
        actual = (
            len(current),
            *(statuses[column] for column in STATUS_COLUMNS),
        )
        if actual != expected:
            raise RuntimeError(
                f"state {(cartan, arrows)} counts changed: {actual}"
            )
        (a, _b), (_c, d) = cartan
        state_rows.append(
            {
                **encoded_state(cartan, arrows),
                "state_orbit_size": len(state_orbit(cartan, arrows)),
                "radical_cap": 2 * min(a, d) + int(a != d),
                "profile_count": len(current),
                "status_counts": dict(statuses),
                "profiles": profile_rows,
            }
        )

    expected_status_totals = {
        "equal_left_loewy_lengths": 283,
        "same_left_and_right_long_projective": 298,
        "quadratic_shift_bound_failed": 259,
    }
    if dict(status_totals) != expected_status_totals:
        raise RuntimeError("dimension-24 status totals changed")
    if len(normalized_objects) != 840:
        raise RuntimeError("dimension-24 normalized profile count changed")
    if (min(left_slacks), max(left_slacks)) != (-17, -1):
        raise RuntimeError("left quadratic slack range changed")
    if (min(right_slacks), max(right_slacks)) != (-15, -1):
        raise RuntimeError("right quadratic slack range changed")

    labeled_objects = {
        (cartan, arrows, profile.layers)
        for cartan, arrows in labeled_states
        for profile in profiles(cartan, arrows)
    }
    if len(labeled_objects) != 2_474:
        raise RuntimeError("dimension-24 labeled profile count changed")
    labeled_statuses = collections.Counter(
        gldim_four_profile_screen(cartan, layers).status
        for cartan, _arrows, layers in labeled_objects
    )
    if dict(labeled_statuses) != {
        "equal_left_loewy_lengths": 824,
        "same_left_and_right_long_projective": 866,
        "quadratic_shift_bound_failed": 784,
    }:
        raise RuntimeError("dimension-24 labeled status partition changed")
    full_profile_orbits = {
        min(profile_orbit(cartan, arrows, layers))
        for cartan, arrows, layers in labeled_objects
    }
    if len(full_profile_orbits) != 722:
        raise RuntimeError("dimension-24 full profile orbit count changed")

    output = {
        "schema": "rank-two-dimension24-gldim4-profile-filter-v1",
        "run": {
            "timestamp": datetime.now().astimezone().isoformat(timespec="seconds"),
            "python": platform.python_version(),
            "program": str(Path(__file__).relative_to(ROOT)),
            "command": (
                "uv run python "
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension24-gldim4-profile-filter.py "
                "--output data/cartan-determinant-counterexample/"
                "rank-two-dimension24-gldim4-profile-filter.json"
            ),
        },
        "hypotheses": {
            "algebra": (
                "finite-dimensional split basic algebra with exactly two "
                "simple modules"
            ),
            "dimension": 24,
            "cartan_determinant": -1,
            "field_scope": "arbitrary field",
            "global_dimension_box": "gldim <= 4",
            "repository_cartan_convention": (
                "rows are terminal simples and columns are projective sources"
            ),
            "layer_convention": (
                "layers[d-1][s] is the source-s dimension in J^d/J^(d+1)"
            ),
        },
        "theory": {
            "claim_94": "global dimension at most three is already impossible",
            "claim_95_terminal_input": (
                "at global dimension four the left and right Loewy orders "
                "are strict and opposite, and both quadratic-shift bounds "
                "are necessary"
            ),
            "filtered_scope": (
                "the quadratic relation floor uses the associated graded "
                "algebra and allows arbitrary higher relation tails"
            ),
        },
        "cartan_census": {
            "labeled_cartans": len(cartans),
            "cartan_orbits": len(cartan_orbit_representatives),
            "representatives": [
                [list(row) for row in cartan]
                for cartan in sorted(cartan_orbit_representatives)
            ],
        },
        "state_census": {
            "labeled_states": len(labeled_states),
            "normalized_state_orbits": len(normalized_states),
            "state_orbit_size_distribution": {
                str(size): count
                for size, count in sorted(state_orbit_sizes.items())
            },
        },
        "profile_census": {
            "profiles_over_normalized_states": len(normalized_objects),
            "normalized_status_counts": dict(status_totals),
            "not_excluded": 0,
            "fully_labeled_profiles": len(labeled_objects),
            "fully_labeled_status_counts": dict(labeled_statuses),
            "full_profile_orbits": len(full_profile_orbits),
            "normalization_redundancy": (
                len(normalized_objects) - len(full_profile_orbits)
            ),
            "left_quadratic_slack_range": [
                min(left_slacks),
                max(left_slacks),
            ],
            "right_quadratic_slack_range": [
                min(right_slacks),
                max(right_slacks),
            ],
        },
        "states": state_rows,
        "conclusion": (
            "Every split-basic two-simple determinant-minus-one algebra of "
            "dimension 24 has global dimension greater than four."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "state_census": output["state_census"],
                "profile_census": output["profile_census"],
                "conclusion": output["conclusion"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
