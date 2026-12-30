#!/usr/bin/env python3
"""Exclude rank-two global dimension at most four in dimension 27."""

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

CARTAN_A = ((2, 3), (9, 13))
CARTAN_B = ((5, 3), (12, 7))
EXPECTED_PROFILE_COUNTS = {
    (CARTAN_A, (5, 2)): 4,
    (CARTAN_A, (6, 2)): 6,
    (CARTAN_A, (7, 2)): 4,
    (CARTAN_A, (8, 2)): 2,
    (CARTAN_B, (3, 1)): 71,
    (CARTAN_B, (3, 2)): 25,
    (CARTAN_B, (4, 1)): 176,
    (CARTAN_B, (4, 2)): 49,
    (CARTAN_B, (5, 1)): 185,
    (CARTAN_B, (5, 2)): 49,
    (CARTAN_B, (6, 1)): 157,
    (CARTAN_B, (6, 2)): 46,
    (CARTAN_B, (7, 1)): 112,
    (CARTAN_B, (7, 2)): 38,
    (CARTAN_B, (8, 1)): 74,
    (CARTAN_B, (8, 2)): 32,
    (CARTAN_B, (9, 1)): 39,
    (CARTAN_B, (9, 2)): 26,
    (CARTAN_B, (10, 1)): 17,
    (CARTAN_B, (10, 2)): 18,
    (CARTAN_B, (11, 1)): 4,
    (CARTAN_B, (11, 2)): 8,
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
    composite_layers = tuple((layer[1], layer[0]) for layer in opposite_layers)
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
        profile_layers = profile.layers
        screen = gldim_four_profile_screen(cartan, profile_layers)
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
            terminal = gldim_four_terminal_tail_screen(
                cartan,
                profile_layers,
            )
            terminal_statuses[terminal.status] += 1
            if terminal.not_excluded:
                raise RuntimeError("a dimension-27 profile survived terminal tails")
            assert terminal.left_terminal_tail_side is not None
            assert terminal.right_terminal_tail_side is not None
            zero_constraints = {
                "left": zero_tail_constraints(terminal.left_terminal_tail_side),
                "right": zero_tail_constraints(terminal.right_terminal_tail_side),
            }
        rows.append(
            {
                "profile_index": profile_index,
                "layers": [list(layer) for layer in profile_layers],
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
        "state_orbit_size": len(state_orbit(cartan, arrows)),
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

    cartans = tuple(rank_two_cartans(total_dimension=27))
    if len(cartans) != 16:
        raise RuntimeError("dimension-27 labeled Cartan count changed")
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
    if (len(cartan_orbits), dict(cartan_orbit_sizes)) != (4, {4: 4}):
        raise RuntimeError("dimension-27 Cartan orbits changed")

    labeled_states = {
        (cartan, arrows) for cartan in cartans for arrows in claim14_arrow_pairs(cartan)
    }
    viable_cartans = {cartan for cartan, _arrows in labeled_states}
    normalized_states = {
        min(state_orbit(cartan, arrows)) for cartan, arrows in labeled_states
    }
    viable_cartan_orbits = {
        min(
            cartan,
            transpose_cartan(cartan),
            swap_cartan_vertices(cartan),
            transpose_cartan(swap_cartan_vertices(cartan)),
        )
        for cartan in viable_cartans
    }
    if (
        len(viable_cartans),
        len(viable_cartan_orbits),
        len(labeled_states),
        len(normalized_states),
    ) != (8, 2, 88, 22):
        raise RuntimeError("dimension-27 state frontier changed")
    if normalized_states != set(EXPECTED_PROFILE_COUNTS):
        raise RuntimeError("dimension-27 normalized states changed")
    if {len(state_orbit(*state)) for state in normalized_states} != {4}:
        raise RuntimeError("dimension-27 state orbit sizes changed")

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
            profile_layers = decoded_layers(profile_row)
            obj = (*state, profile_layers)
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
        "equal_left_loewy_lengths": 319,
        "same_left_and_right_long_projective": 338,
        "quadratic_shift_bound_failed": 482,
        "not_excluded": 3,
    }:
        raise RuntimeError("dimension-27 profile partition changed")
    if dict(tie_patterns) != {"left+right": 319}:
        raise RuntimeError("dimension-27 Loewy tie pattern changed")
    if dict(quadratic_patterns) != {
        "left": 10,
        "left+right": 471,
        "right": 1,
    }:
        raise RuntimeError("dimension-27 quadratic patterns changed")
    if dict(terminal_totals) != {"both_terminal_tails_failed": 3}:
        raise RuntimeError("dimension-27 terminal-tail partition changed")
    if (len(normalized_objects), len(normalized_residuals)) != (1_142, 3):
        raise RuntimeError("dimension-27 normalized profile count changed")
    if [
        (row["cartan"], row["arrow_pair"], row["profile_index"])
        for row in residual_rows
    ] != [
        ([[5, 3], [12, 7]], [3, 2], 18),
        ([[5, 3], [12, 7]], [3, 2], 19),
        ([[5, 3], [12, 7]], [3, 2], 20),
    ]:
        raise RuntimeError("dimension-27 residual identities changed")
    for row in residual_rows:
        constraints = row["zero_coefficient_constraints"]
        terminal = row["terminal_tail_screen"]
        assert isinstance(constraints, dict)
        assert isinstance(terminal, dict)
        for side, expected_constant in (("left", -1), ("right", -3)):
            side_constraints = constraints[side]
            terminal_side = terminal[f"{side}_terminal_tail_side"]
            assert isinstance(side_constraints, list)
            assert isinstance(terminal_side, dict)
            if not any(
                constraint["radical_power"] == 2
                and constraint["simple_vertex"] == terminal_side["long_projective"]
                and constraint["constant_upper_bound"] == expected_constant
                for constraint in side_constraints
            ):
                raise RuntimeError("dimension-27 residual lost its t=2 witness")

    labeled_objects = {
        transformed
        for cartan, arrows, profile_layers in normalized_objects
        for transformed in profile_orbit(cartan, arrows, profile_layers)
    }
    full_profile_orbits = {
        min(profile_orbit(cartan, arrows, profile_layers))
        for cartan, arrows, profile_layers in labeled_objects
    }
    residual_orbits = {
        min(profile_orbit(cartan, arrows, profile_layers))
        for cartan, arrows, profile_layers in normalized_residuals
    }
    if (
        len(labeled_objects),
        len(full_profile_orbits),
        len(residual_orbits),
    ) != (4_568, 1_142, 3):
        raise RuntimeError("dimension-27 symmetry census changed")
    if {
        len(profile_orbit(cartan, arrows, profile_layers))
        for cartan, arrows, profile_layers in full_profile_orbits
    } != {4}:
        raise RuntimeError("dimension-27 profile orbit sizes changed")

    labeled_statuses = collections.Counter(
        gldim_four_profile_screen(cartan, profile_layers).status
        for cartan, _arrows, profile_layers in labeled_objects
    )
    if dict(labeled_statuses) != {
        "equal_left_loewy_lengths": 1_276,
        "same_left_and_right_long_projective": 1_352,
        "quadratic_shift_bound_failed": 1_928,
        "not_excluded": 12,
    }:
        raise RuntimeError("labeled dimension-27 partition changed")
    labeled_terminal_statuses = collections.Counter(
        gldim_four_terminal_tail_screen(cartan, profile_layers).status
        for cartan, _arrows, profile_layers in labeled_objects
        if gldim_four_profile_screen(cartan, profile_layers).not_excluded
    )
    if dict(labeled_terminal_statuses) != {"both_terminal_tails_failed": 12}:
        raise RuntimeError("labeled terminal-tail partition changed")

    output = {
        "schema": "rank-two-dimension27-gldim4-terminal-tail-v1",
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
            "dimension": 27,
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
                "Claims 94-95 reduce to global dimension exactly four and "
                "fix strict opposite projective Loewy orders"
            ),
            "terminal_tail": (
                "Q3 -> JQ2 restricts to J^tQ3 -> J^(t+1)Q2; every simple "
                "composition multiplicity must fit"
            ),
            "decisive_constraints": (
                "all three residuals have coefficient-zero depth-two "
                "long-simple bounds -1 on the left and -3 on the right"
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
            "state_orbit_size_distribution": {"4": 22},
        },
        "profile_census": {
            "profiles_over_normalized_states": len(normalized_objects),
            "normalized_profile_status_counts": dict(status_totals),
            "normalized_loewy_tie_patterns": dict(tie_patterns),
            "normalized_quadratic_failure_patterns": dict(quadratic_patterns),
            "profiles_entering_terminal_tail_screen": len(normalized_residuals),
            "normalized_terminal_tail_status_counts": dict(terminal_totals),
            "not_excluded_after_terminal_tails": 0,
            "fully_labeled_profiles": len(labeled_objects),
            "fully_labeled_profile_status_counts": dict(labeled_statuses),
            "fully_labeled_terminal_tail_status_counts": dict(
                labeled_terminal_statuses
            ),
            "full_profile_orbits": len(full_profile_orbits),
            "profile_orbit_size_distribution": {"4": 1_142},
            "normalized_storage_redundancy": (
                len(normalized_objects) - len(full_profile_orbits)
            ),
            "old_residual_profile_orbits": len(residual_orbits),
        },
        "old_screen_residuals": residual_rows,
        "states": state_rows,
        "conclusion": (
            "Every split-basic two-simple determinant-minus-one algebra of "
            "dimension 27 has global dimension greater than four."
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
