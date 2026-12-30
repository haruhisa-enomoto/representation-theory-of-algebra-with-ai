#!/usr/bin/env python3
"""Exclude rank-two global dimension at most four in dimension 25."""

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
    claim14_arrow_pairs,
    gldim_four_profile_screen,
    gldim_four_terminal_tail_screen,
    necessary_bipartite_layer_profiles,
    opposite_bipartite_layers,
    rank_two_cartans,
    swap_cartan_vertices,
    transpose_cartan,
)


Pair = tuple[int, int]
Matrix = tuple[Pair, Pair]
Layers = tuple[Pair, ...]
State = tuple[Matrix, Pair]
ProfileObject = tuple[Matrix, Pair, Layers]

C1 = ((5, 2), (13, 5))
C2 = ((5, 4), (9, 7))

STATUS_COLUMNS = (
    "equal_left_loewy_lengths",
    "same_left_and_right_long_projective",
    "quadratic_shift_bound_failed",
    "not_excluded",
)

# profile count, Loewy tie, same long vertex, quadratic failure, survivor
EXPECTED_ROWS = {
    (C1, (3, 1)): (6, 0, 0, 3, 3),
    (C1, (4, 1)): (21, 1, 2, 18, 0),
    (C1, (5, 1)): (28, 4, 4, 20, 0),
    (C1, (6, 1)): (25, 4, 4, 17, 0),
    (C1, (7, 1)): (24, 4, 4, 16, 0),
    (C1, (8, 1)): (20, 4, 4, 12, 0),
    (C1, (9, 1)): (17, 4, 4, 9, 0),
    (C1, (10, 1)): (13, 4, 4, 5, 0),
    (C1, (11, 1)): (9, 4, 4, 1, 0),
    (C1, (12, 1)): (3, 1, 2, 0, 0),
    (C2, (2, 1)): (21, 3, 11, 7, 0),
    (C2, (2, 2)): (37, 4, 11, 15, 7),
    (C2, (2, 3)): (8, 0, 2, 4, 2),
    (C2, (3, 1)): (138, 44, 57, 37, 0),
    (C2, (3, 2)): (149, 43, 48, 58, 0),
    (C2, (3, 3)): (31, 6, 5, 20, 0),
    (C2, (4, 1)): (136, 46, 53, 37, 0),
    (C2, (4, 2)): (142, 47, 48, 47, 0),
    (C2, (4, 3)): (38, 8, 6, 24, 0),
    (C2, (5, 1)): (91, 29, 33, 28, 1),
    (C2, (5, 2)): (105, 36, 36, 33, 0),
    (C2, (5, 3)): (33, 8, 6, 19, 0),
    (C2, (6, 1)): (46, 15, 16, 14, 1),
    (C2, (6, 2)): (75, 27, 26, 22, 0),
    (C2, (6, 3)): (28, 8, 6, 14, 0),
    (C2, (7, 1)): (16, 4, 5, 7, 0),
    (C2, (7, 2)): (38, 14, 12, 12, 0),
    (C2, (7, 3)): (20, 8, 6, 6, 0),
    (C2, (8, 1)): (4, 1, 2, 1, 0),
    (C2, (8, 2)): (12, 4, 4, 4, 0),
    (C2, (8, 3)): (11, 6, 5, 0, 0),
}


def state_orbit(cartan: Matrix, arrows: Pair) -> set[State]:
    swapped = swap_cartan_vertices(cartan)
    return {
        (cartan, arrows),
        (transpose_cartan(cartan), (arrows[1], arrows[0])),
        (swapped, (arrows[1], arrows[0])),
        (transpose_cartan(swapped), arrows),
    }


def profile_orbit(
    cartan: Matrix,
    arrows: Pair,
    layers: Layers,
) -> set[ProfileObject]:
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


def profiles(cartan: Matrix, arrows: Pair):
    (a, _b), (_c, d) = cartan
    return necessary_bipartite_layer_profiles(
        diagonal_radical_dimensions=(a - 1, d - 1),
        off_diagonal_dimensions=(cartan[1][0], cartan[0][1]),
        arrow_counts=arrows,
        radical_cap=2 * min(a, d) + int(a != d),
        required_nonzero_degrees=(4,),
    )


def depth_two_long_simple_failure_sides(terminal_screen) -> tuple[str, ...]:
    failures = []
    for side_name, side in (
        ("left", terminal_screen.left_terminal_tail_side),
        ("right", terminal_screen.right_terminal_tail_side),
    ):
        if side is None:
            continue
        if any(
            constraint.radical_power == 2
            and constraint.simple_vertex == side.long_projective
            and constraint.relation_multiplicity_coefficient == 0
            and constraint.constant_upper_bound < 0
            for constraint in side.constraints
        ):
            failures.append(side_name)
    return tuple(failures)


def state_row(state: State) -> dict[str, object]:
    started = time.perf_counter()
    cartan, arrows = state
    current = profiles(cartan, arrows)
    statuses: collections.Counter[str] = collections.Counter()
    terminal_statuses: collections.Counter[str] = collections.Counter()
    depth_two_patterns: collections.Counter[str] = collections.Counter()
    profile_rows = []
    for profile_index, profile in enumerate(current, start=1):
        layers = profile.layers
        screen = gldim_four_profile_screen(cartan, layers)
        statuses[screen.status] += 1
        terminal_screen = None
        if screen.not_excluded:
            terminal_screen = gldim_four_terminal_tail_screen(cartan, layers)
            terminal_statuses[terminal_screen.status] += 1
            if terminal_screen.not_excluded:
                raise RuntimeError(
                    "a dimension-25 profile survived the terminal-tail screen"
                )
            failure_sides = depth_two_long_simple_failure_sides(
                terminal_screen
            )
            if not failure_sides:
                raise RuntimeError(
                    "terminal-tail exclusion lacks a depth-two witness"
                )
            depth_two_patterns["+".join(failure_sides)] += 1
        profile_rows.append(
            {
                "profile_index": profile_index,
                "layers": [list(layer) for layer in layers],
                "profile_screen": screen.to_dict(),
                "terminal_tail_screen": (
                    None
                    if terminal_screen is None
                    else terminal_screen.to_dict()
                ),
                "depth_two_long_simple_failure_sides": (
                    []
                    if terminal_screen is None
                    else list(
                        depth_two_long_simple_failure_sides(terminal_screen)
                    )
                ),
            }
        )

    expected = EXPECTED_ROWS[state]
    actual = (
        len(current),
        *(statuses[column] for column in STATUS_COLUMNS),
    )
    if actual != expected:
        raise RuntimeError(f"state {state} counts changed: {actual}")
    (a, _b), (_c, d) = cartan
    return {
        "cartan": [list(row) for row in cartan],
        "arrow_pair": list(arrows),
        "state_orbit_size": len(state_orbit(cartan, arrows)),
        "radical_cap": 2 * min(a, d) + int(a != d),
        "profile_count": len(current),
        "profile_status_counts": dict(statuses),
        "terminal_tail_status_counts": dict(terminal_statuses),
        "depth_two_long_simple_failure_patterns": dict(depth_two_patterns),
        "profiles": profile_rows,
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
    cartans = tuple(rank_two_cartans(total_dimension=25))
    if len(cartans) != 18:
        raise RuntimeError("dimension-25 labeled Cartan count changed")
    cartan_orbits = {
        min(
            cartan,
            transpose_cartan(cartan),
            swap_cartan_vertices(cartan),
            transpose_cartan(swap_cartan_vertices(cartan)),
        )
        for cartan in cartans
    }
    if len(cartan_orbits) != 5:
        raise RuntimeError("dimension-25 Cartan orbit count changed")

    labeled_states = {
        (cartan, arrows)
        for cartan in cartans
        for arrows in claim14_arrow_pairs(cartan)
    }
    viable_cartans = {cartan for cartan, _arrows in labeled_states}
    if (len(viable_cartans), len(labeled_states)) != (6, 104):
        raise RuntimeError("dimension-25 labeled frontier changed")
    normalized_states = {
        min(state_orbit(cartan, arrows))
        for cartan, arrows in labeled_states
    }
    if normalized_states != set(EXPECTED_ROWS):
        raise RuntimeError("dimension-25 normalized states changed")
    state_orbit_sizes = collections.Counter(
        len(state_orbit(cartan, arrows))
        for cartan, arrows in normalized_states
    )
    if state_orbit_sizes != {2: 10, 4: 21}:
        raise RuntimeError("dimension-25 state orbit sizes changed")

    ordered_states = sorted(normalized_states)
    if args.jobs == 1:
        state_rows = [state_row(state) for state in ordered_states]
    else:
        with ProcessPoolExecutor(max_workers=args.jobs) as executor:
            state_rows = list(executor.map(state_row, ordered_states))
    state_rows.sort(key=decoded_state)

    status_totals: collections.Counter[str] = collections.Counter()
    terminal_status_totals: collections.Counter[str] = collections.Counter()
    depth_two_pattern_totals: collections.Counter[str] = collections.Counter()
    normalized_objects: set[ProfileObject] = set()
    normalized_survivors: set[ProfileObject] = set()
    for row in state_rows:
        state = decoded_state(row)
        status_counts = row["profile_status_counts"]
        terminal_counts = row["terminal_tail_status_counts"]
        depth_two_counts = row["depth_two_long_simple_failure_patterns"]
        assert isinstance(status_counts, dict)
        assert isinstance(terminal_counts, dict)
        assert isinstance(depth_two_counts, dict)
        status_totals.update(status_counts)
        terminal_status_totals.update(terminal_counts)
        depth_two_pattern_totals.update(depth_two_counts)
        profile_rows = row["profiles"]
        assert isinstance(profile_rows, list)
        for profile_row in profile_rows:
            assert isinstance(profile_row, dict)
            layers = decoded_layers(profile_row)
            obj = (*state, layers)
            normalized_objects.add(obj)
            profile_screen = profile_row["profile_screen"]
            assert isinstance(profile_screen, dict)
            if profile_screen["not_excluded"]:
                normalized_survivors.add(obj)

    if dict(status_totals) != {
        "equal_left_loewy_lengths": 391,
        "same_left_and_right_long_projective": 430,
        "quadratic_shift_bound_failed": 510,
        "not_excluded": 14,
    }:
        raise RuntimeError("dimension-25 profile partition changed")
    if dict(terminal_status_totals) != {
        "both_terminal_tails_failed": 7,
        "right_terminal_tail_failed": 7,
    }:
        raise RuntimeError("dimension-25 terminal-tail partition changed")
    if dict(depth_two_pattern_totals) != {"left+right": 7, "right": 7}:
        raise RuntimeError("dimension-25 depth-two witnesses changed")
    if (len(normalized_objects), len(normalized_survivors)) != (1_345, 14):
        raise RuntimeError("dimension-25 normalized profile count changed")

    labeled_objects = {
        transformed
        for cartan, arrows, layers in normalized_objects
        for transformed in profile_orbit(cartan, arrows, layers)
    }
    if len(labeled_objects) != 5_048:
        raise RuntimeError("dimension-25 labeled profile count changed")
    labeled_statuses = collections.Counter(
        gldim_four_profile_screen(cartan, layers).status
        for cartan, _arrows, layers in labeled_objects
    )
    if dict(labeled_statuses) != {
        "equal_left_loewy_lengths": 1_504,
        "same_left_and_right_long_projective": 1_656,
        "quadratic_shift_bound_failed": 1_838,
        "not_excluded": 50,
    }:
        raise RuntimeError("dimension-25 labeled profile partition changed")
    labeled_terminal_statuses = collections.Counter(
        gldim_four_terminal_tail_screen(cartan, layers).status
        for cartan, _arrows, layers in labeled_objects
        if gldim_four_profile_screen(cartan, layers).not_excluded
    )
    if dict(labeled_terminal_statuses) != {
        "both_terminal_tails_failed": 22,
        "left_terminal_tail_failed": 14,
        "right_terminal_tail_failed": 14,
    }:
        raise RuntimeError("labeled terminal-tail partition changed")
    labeled_depth_two_patterns: collections.Counter[str] = (
        collections.Counter()
    )
    for cartan, _arrows, layers in labeled_objects:
        if not gldim_four_profile_screen(cartan, layers).not_excluded:
            continue
        terminal_screen = gldim_four_terminal_tail_screen(cartan, layers)
        failure_sides = depth_two_long_simple_failure_sides(terminal_screen)
        if not failure_sides:
            raise RuntimeError("labeled profile lacks a depth-two witness")
        labeled_depth_two_patterns["+".join(failure_sides)] += 1
    if dict(labeled_depth_two_patterns) != {
        "left": 14,
        "left+right": 22,
        "right": 14,
    }:
        raise RuntimeError("labeled depth-two witnesses changed")

    full_profile_orbits = {
        min(profile_orbit(cartan, arrows, layers))
        for cartan, arrows, layers in labeled_objects
    }
    survivor_orbits = {
        min(profile_orbit(cartan, arrows, layers))
        for cartan, arrows, layers in normalized_survivors
    }
    if (len(full_profile_orbits), len(survivor_orbits)) != (1_299, 14):
        raise RuntimeError("dimension-25 profile orbit count changed")

    output = {
        "schema": "rank-two-dimension25-gldim4-terminal-tail-v1",
        "run": {
            "timestamp": datetime.now().astimezone().isoformat(
                timespec="seconds"
            ),
            "python": platform.python_version(),
            "program": str(Path(__file__).relative_to(ROOT)),
            "command": (
                "uv run python "
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension25-gldim4-terminal-tail.py "
                "--jobs 3 --output "
                "data/cartan-determinant-counterexample/"
                "rank-two-dimension25-gldim4-terminal-tail.json"
            ),
            "jobs": args.jobs,
            "wall_seconds": time.perf_counter() - started,
        },
        "hypotheses": {
            "algebra": (
                "finite-dimensional split basic algebra with exactly two "
                "simple modules"
            ),
            "dimension": 25,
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
            "prior_input": (
                "Claims 94-95 fix strict opposite left/right Loewy orders "
                "and the terminal Q2/Q3 terms at global dimension four"
            ),
            "terminal_tail_inequalities": (
                "Q3 -> JQ2 restricts to J^t Q3 -> J^(t+1) Q2 for every t; "
                "both simple composition multiplicities must fit"
            ),
            "relation_floor": (
                "the diagonal Ext2 variable is at least the initial "
                "quadratic self-relation dimension"
            ),
            "filtered_scope": (
                "only radical layers and initial quadratic relations are "
                "used, so arbitrary higher relation tails remain allowed"
            ),
        },
        "cartan_census": {
            "labeled_cartans": len(cartans),
            "cartan_orbits": len(cartan_orbits),
            "viable_labeled_cartans": len(viable_cartans),
            "viable_cartan_orbits": len(
                {
                    min(
                        cartan,
                        transpose_cartan(cartan),
                        swap_cartan_vertices(cartan),
                        transpose_cartan(swap_cartan_vertices(cartan)),
                    )
                    for cartan in viable_cartans
                }
            ),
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
            "normalized_profile_status_counts": dict(status_totals),
            "profiles_entering_terminal_tail_screen": len(
                normalized_survivors
            ),
            "normalized_terminal_tail_status_counts": dict(
                terminal_status_totals
            ),
            "normalized_depth_two_failure_patterns": dict(
                depth_two_pattern_totals
            ),
            "not_excluded_after_terminal_tails": 0,
            "fully_labeled_profiles": len(labeled_objects),
            "fully_labeled_profile_status_counts": dict(labeled_statuses),
            "fully_labeled_terminal_tail_status_counts": dict(
                labeled_terminal_statuses
            ),
            "fully_labeled_depth_two_failure_patterns": dict(
                labeled_depth_two_patterns
            ),
            "full_profile_orbits": len(full_profile_orbits),
            "normalized_storage_redundancy": (
                len(normalized_objects) - len(full_profile_orbits)
            ),
            "surviving_profile_orbits_before_terminal_tails": len(
                survivor_orbits
            ),
        },
        "states": state_rows,
        "conclusion": (
            "Every split-basic two-simple determinant-minus-one algebra of "
            "dimension 25 has global dimension greater than four."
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
                "wall_seconds": output["run"]["wall_seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
