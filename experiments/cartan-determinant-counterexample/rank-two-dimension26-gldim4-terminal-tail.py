#!/usr/bin/env python3
"""Exclude rank-two global dimension at most four in dimension 26."""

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

CARTAN = ((4, 3), (11, 8))
STATUS_COLUMNS = (
    "equal_left_loewy_lengths",
    "same_left_and_right_long_projective",
    "quadratic_shift_bound_failed",
    "not_excluded",
)

# profile count, Loewy tie, same long vertex, quadratic failure, survivor
EXPECTED_ROWS = {
    (CARTAN, (3, 1)): (16, 0, 9, 7, 0),
    (CARTAN, (3, 2)): (9, 0, 3, 4, 2),
    (CARTAN, (4, 1)): (72, 17, 28, 27, 0),
    (CARTAN, (4, 2)): (25, 4, 5, 16, 0),
    (CARTAN, (5, 1)): (91, 31, 34, 26, 0),
    (CARTAN, (5, 2)): (25, 4, 5, 16, 0),
    (CARTAN, (6, 1)): (68, 23, 25, 20, 0),
    (CARTAN, (6, 2)): (21, 4, 5, 12, 0),
    (CARTAN, (7, 1)): (44, 16, 17, 11, 0),
    (CARTAN, (7, 2)): (17, 4, 5, 8, 0),
    (CARTAN, (8, 1)): (24, 8, 9, 7, 0),
    (CARTAN, (8, 2)): (15, 4, 5, 6, 0),
    (CARTAN, (9, 1)): (12, 4, 5, 3, 0),
    (CARTAN, (9, 2)): (11, 4, 5, 2, 0),
    (CARTAN, (10, 1)): (4, 1, 2, 1, 0),
    (CARTAN, (10, 2)): (5, 2, 3, 0, 0),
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


def depth_two_failure_sides(terminal_screen) -> tuple[str, ...]:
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
    tail_statuses: collections.Counter[str] = collections.Counter()
    rows = []
    for profile_index, profile in enumerate(current, start=1):
        profile_layers = profile.layers
        screen = gldim_four_profile_screen(cartan, profile_layers)
        statuses[screen.status] += 1
        terminal = None
        failure_sides: tuple[str, ...] = ()
        if screen.not_excluded:
            terminal = gldim_four_terminal_tail_screen(
                cartan,
                profile_layers,
            )
            tail_statuses[terminal.status] += 1
            if terminal.not_excluded:
                raise RuntimeError(
                    "a dimension-26 profile survived terminal tails"
                )
            failure_sides = depth_two_failure_sides(terminal)
            if failure_sides != ("right",):
                raise RuntimeError(
                    "dimension-26 residual lacks its right t=2 witness"
                )
        rows.append(
            {
                "profile_index": profile_index,
                "layers": [list(layer) for layer in profile_layers],
                "profile_status": screen.status,
                "terminal_tail_screen": (
                    None if terminal is None else terminal.to_dict()
                ),
                "depth_two_failure_sides": list(failure_sides),
            }
        )

    expected = EXPECTED_ROWS[state]
    actual = (
        len(current),
        *(statuses[column] for column in STATUS_COLUMNS),
    )
    if actual != expected:
        raise RuntimeError(f"state {state} counts changed: {actual}")
    return {
        "cartan": [list(row) for row in cartan],
        "arrow_pair": list(arrows),
        "state_orbit_size": len(state_orbit(cartan, arrows)),
        "profile_count": len(current),
        "profile_status_counts": dict(statuses),
        "terminal_tail_status_counts": dict(tail_statuses),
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


def old_failure_pattern(cartan: Matrix, profile_layers: Layers) -> str:
    screen = gldim_four_profile_screen(cartan, profile_layers)
    failures = []
    for side_name, side in (
        ("left", screen.left_quadratic_side),
        ("right", screen.right_quadratic_side),
    ):
        if side is not None and not side.not_excluded:
            failures.append(side_name)
    return "+".join(failures)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--jobs", type=int, default=3)
    args = parser.parse_args()
    if args.jobs <= 0:
        raise ValueError("--jobs must be positive")
    started = time.perf_counter()

    cartans = tuple(rank_two_cartans(total_dimension=26))
    if len(cartans) != 10:
        raise RuntimeError("dimension-26 labeled Cartan count changed")
    cartan_orbits = {
        min(
            cartan,
            transpose_cartan(cartan),
            swap_cartan_vertices(cartan),
            transpose_cartan(swap_cartan_vertices(cartan)),
        )
        for cartan in cartans
    }
    cartan_orbit_sizes = collections.Counter(
        len(
            {
                cartan,
                transpose_cartan(cartan),
                swap_cartan_vertices(cartan),
                transpose_cartan(swap_cartan_vertices(cartan)),
            }
        )
        for cartan in cartan_orbits
    )
    if (len(cartan_orbits), dict(cartan_orbit_sizes)) != (
        3,
        {2: 1, 4: 2},
    ):
        raise RuntimeError("dimension-26 Cartan orbits changed")

    labeled_states = {
        (cartan, arrows)
        for cartan in cartans
        for arrows in claim14_arrow_pairs(cartan)
    }
    viable_cartans = {cartan for cartan, _arrows in labeled_states}
    normalized_states = {
        min(state_orbit(cartan, arrows))
        for cartan, arrows in labeled_states
    }
    if (len(viable_cartans), len(labeled_states)) != (4, 64):
        raise RuntimeError("dimension-26 labeled frontier changed")
    if normalized_states != set(EXPECTED_ROWS):
        raise RuntimeError("dimension-26 normalized states changed")
    if {len(state_orbit(*state)) for state in normalized_states} != {4}:
        raise RuntimeError("dimension-26 state orbit sizes changed")

    ordered_states = sorted(normalized_states)
    if args.jobs == 1:
        state_rows = [state_row(state) for state in ordered_states]
    else:
        with ProcessPoolExecutor(max_workers=args.jobs) as executor:
            state_rows = list(executor.map(state_row, ordered_states))
    state_rows.sort(key=decoded_state)

    status_totals: collections.Counter[str] = collections.Counter()
    terminal_totals: collections.Counter[str] = collections.Counter()
    normalized_objects: set[ProfileObject] = set()
    normalized_residuals: set[ProfileObject] = set()
    old_residual_rows = []
    for row in state_rows:
        state = decoded_state(row)
        status_counts = row["profile_status_counts"]
        terminal_counts = row["terminal_tail_status_counts"]
        profile_rows = row["profiles"]
        assert isinstance(status_counts, dict)
        assert isinstance(terminal_counts, dict)
        assert isinstance(profile_rows, list)
        status_totals.update(status_counts)
        terminal_totals.update(terminal_counts)
        for profile_row in profile_rows:
            assert isinstance(profile_row, dict)
            profile_layers = decoded_layers(profile_row)
            obj = (*state, profile_layers)
            normalized_objects.add(obj)
            if profile_row["profile_status"] == "not_excluded":
                normalized_residuals.add(obj)
                old_residual_rows.append(
                    {
                        "cartan": row["cartan"],
                        "arrow_pair": row["arrow_pair"],
                        **profile_row,
                    }
                )

    if dict(status_totals) != {
        "equal_left_loewy_lengths": 126,
        "same_left_and_right_long_projective": 165,
        "quadratic_shift_bound_failed": 166,
        "not_excluded": 2,
    }:
        raise RuntimeError("dimension-26 profile partition changed")
    if dict(terminal_totals) != {"right_terminal_tail_failed": 2}:
        raise RuntimeError("dimension-26 terminal-tail partition changed")
    if (len(normalized_objects), len(normalized_residuals)) != (459, 2):
        raise RuntimeError("dimension-26 normalized profile count changed")
    if [
        (row["arrow_pair"], row["profile_index"])
        for row in old_residual_rows
    ] != [([3, 2], 5), ([3, 2], 6)]:
        raise RuntimeError("dimension-26 residual identities changed")

    tie_patterns: collections.Counter[str] = collections.Counter()
    quadratic_patterns: collections.Counter[str] = collections.Counter()
    for cartan, _arrows, profile_layers in normalized_objects:
        screen = gldim_four_profile_screen(cartan, profile_layers)
        if screen.status == "equal_left_loewy_lengths":
            pattern = (
                "both"
                if screen.right_loewy_lengths[0]
                == screen.right_loewy_lengths[1]
                else "left_only"
            )
            tie_patterns[pattern] += 1
        if screen.status == "quadratic_shift_bound_failed":
            quadratic_patterns[
                old_failure_pattern(cartan, profile_layers)
            ] += 1
    if dict(tie_patterns) != {"both": 126}:
        raise RuntimeError("dimension-26 Loewy tie pattern changed")
    if dict(quadratic_patterns) != {"left": 6, "left+right": 160}:
        raise RuntimeError("dimension-26 quadratic pattern changed")

    labeled_objects = {
        transformed
        for cartan, arrows, profile_layers in normalized_objects
        for transformed in profile_orbit(cartan, arrows, profile_layers)
    }
    if len(labeled_objects) != 1_836:
        raise RuntimeError("dimension-26 labeled profile count changed")
    labeled_statuses = collections.Counter(
        gldim_four_profile_screen(cartan, profile_layers).status
        for cartan, _arrows, profile_layers in labeled_objects
    )
    if dict(labeled_statuses) != {
        "equal_left_loewy_lengths": 504,
        "same_left_and_right_long_projective": 660,
        "quadratic_shift_bound_failed": 664,
        "not_excluded": 8,
    }:
        raise RuntimeError("labeled dimension-26 partition changed")
    labeled_terminal_statuses = collections.Counter(
        gldim_four_terminal_tail_screen(cartan, profile_layers).status
        for cartan, _arrows, profile_layers in labeled_objects
        if gldim_four_profile_screen(cartan, profile_layers).not_excluded
    )
    if dict(labeled_terminal_statuses) != {
        "left_terminal_tail_failed": 4,
        "right_terminal_tail_failed": 4,
    }:
        raise RuntimeError("labeled terminal-tail partition changed")

    full_profile_orbits = {
        min(profile_orbit(cartan, arrows, profile_layers))
        for cartan, arrows, profile_layers in labeled_objects
    }
    residual_orbits = {
        min(profile_orbit(cartan, arrows, profile_layers))
        for cartan, arrows, profile_layers in normalized_residuals
    }
    if (len(full_profile_orbits), len(residual_orbits)) != (459, 2):
        raise RuntimeError("dimension-26 profile orbit count changed")

    output = {
        "schema": "rank-two-dimension26-gldim4-terminal-tail-v1",
        "run": {
            "timestamp": datetime.now().astimezone().isoformat(
                timespec="seconds"
            ),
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
                "finite-dimensional split basic algebra with exactly two "
                "simple modules"
            ),
            "dimension": 26,
            "cartan_determinant": -1,
            "field_scope": "arbitrary field",
            "global_dimension_box": "gldim <= 4",
        },
        "conventions": {
            "cartan": (
                "rows are terminal simples and columns are projective "
                "sources"
            ),
            "layers": (
                "layers[d-1][s] is the source-s dimension in "
                "J^d/J^(d+1)"
            ),
            "opposite": (
                "odd layer entries swap and even layer entries stay fixed"
            ),
        },
        "theory": {
            "prior_input": (
                "Claims 94-95 fix global dimension exactly four, strict "
                "opposite Loewy orders, and the terminal Q2/Q3 terms"
            ),
            "terminal_tail": (
                "Q3 -> JQ2 restricts to J^tQ3 -> J^(t+1)Q2; every simple "
                "composition multiplicity must fit"
            ),
            "decisive_constraint": (
                "on both normalized residuals, the opposite-side t=2 "
                "long-simple inequality has coefficient zero and constant "
                "upper bound -4"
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
                str(size): count
                for size, count in sorted(cartan_orbit_sizes.items())
            },
            "viable_labeled_cartans": len(viable_cartans),
            "viable_cartan_orbits": 1,
        },
        "state_census": {
            "labeled_states": len(labeled_states),
            "normalized_state_orbits": len(normalized_states),
            "state_orbit_size_distribution": {"4": 16},
        },
        "profile_census": {
            "profiles_over_normalized_states": len(normalized_objects),
            "normalized_profile_status_counts": dict(status_totals),
            "normalized_loewy_tie_patterns": dict(tie_patterns),
            "normalized_quadratic_failure_patterns": dict(
                quadratic_patterns
            ),
            "profiles_entering_terminal_tail_screen": len(
                normalized_residuals
            ),
            "normalized_terminal_tail_status_counts": dict(
                terminal_totals
            ),
            "not_excluded_after_terminal_tails": 0,
            "fully_labeled_profiles": len(labeled_objects),
            "fully_labeled_profile_status_counts": dict(labeled_statuses),
            "fully_labeled_terminal_tail_status_counts": dict(
                labeled_terminal_statuses
            ),
            "full_profile_orbits": len(full_profile_orbits),
            "normalized_storage_redundancy": (
                len(normalized_objects) - len(full_profile_orbits)
            ),
            "old_residual_profile_orbits": len(residual_orbits),
        },
        "old_screen_residuals": old_residual_rows,
        "states": state_rows,
        "conclusion": (
            "Every split-basic two-simple determinant-minus-one algebra of "
            "dimension 26 has global dimension greater than four."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "state_census": output["state_census"],
                "profile_census": output["profile_census"],
                "old_screen_residuals": [
                    {
                        "arrow_pair": row["arrow_pair"],
                        "profile_index": row["profile_index"],
                        "layers": row["layers"],
                        "depth_two_failure_sides": row[
                            "depth_two_failure_sides"
                        ],
                    }
                    for row in old_residual_rows
                ],
                "conclusion": output["conclusion"],
                "wall_seconds": output["run"]["wall_seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
