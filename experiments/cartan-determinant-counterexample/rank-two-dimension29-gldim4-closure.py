#!/usr/bin/env python3
"""Exclude rank-two global dimension at most four in dimension 29."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import sys
import time
from concurrent.futures import ProcessPoolExecutor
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

RESIDUAL_CARTAN = ((7, 5), (10, 7))
EXPECTED_TERMINAL_SURVIVORS = {
    (
        RESIDUAL_CARTAN,
        (5, 1),
        (
            (5, 1),
            (3, 3),
            (2, 1),
            (1, 1),
            (2, 1),
            (1, 1),
            (1, 1),
            (1, 1),
            (0, 1),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 0),
        ),
    ),
    (
        RESIDUAL_CARTAN,
        (7, 1),
        (
            (7, 1),
            (4, 4),
            (2, 2),
            (1, 1),
            (1, 1),
            (1, 1),
            (0, 1),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 0),
        ),
    ),
    (
        RESIDUAL_CARTAN,
        (7, 1),
        (
            (7, 1),
            (4, 4),
            (3, 2),
            (2, 2),
            (0, 2),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 0),
        ),
    ),
}


def profiles(cartan: Matrix, arrows: Pair):
    """Use the maintained exact necessary-layer enumerator."""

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


def state_row(state: State) -> dict[str, object]:
    started = time.perf_counter()
    cartan, arrows = state
    current = profiles(cartan, arrows)
    statuses: collections.Counter[str] = collections.Counter()
    terminal_statuses: collections.Counter[str] = collections.Counter()
    tie_patterns: collections.Counter[str] = collections.Counter()
    quadratic_patterns: collections.Counter[str] = collections.Counter()
    residual_layers = []
    for profile in current:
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
        if screen.not_excluded:
            terminal = gldim_four_terminal_tail_screen(cartan, layers)
            terminal_statuses[terminal.status] += 1
            residual_layers.append(layers)

    return {
        "state": state,
        "state_orbit_size": len(rank_two_state_orbit(*state)),
        "profile_count": len(current),
        "profile_status_counts": dict(statuses),
        "loewy_tie_patterns": dict(tie_patterns),
        "quadratic_failure_patterns": dict(quadratic_patterns),
        "terminal_tail_status_counts": dict(terminal_statuses),
        "old_residual_layers": tuple(residual_layers),
        "wall_seconds": time.perf_counter() - started,
    }


def json_profile_object(obj: ProfileObject) -> dict[str, object]:
    cartan, arrows, layers = obj
    return {
        "cartan": [list(row) for row in cartan],
        "arrow_pair": list(arrows),
        "layers": [list(layer) for layer in layers],
    }


def side_summary(side) -> dict[str, object]:
    negative_zero_constraints = [
        constraint.to_dict()
        for constraint in side.constraints
        if (
            constraint.relation_multiplicity_coefficient == 0
            and constraint.constant_upper_bound < 0
        )
    ]
    upper_bound_constraints = []
    if side.feasible_relation_multiplicity_upper_bound is not None:
        upper_bound_constraints = [
            constraint.to_dict()
            for constraint in side.constraints
            if (
                constraint.relation_multiplicity_coefficient > 0
                and (
                    constraint.constant_upper_bound
                    // constraint.relation_multiplicity_coefficient
                    == side.feasible_relation_multiplicity_upper_bound
                )
            )
        ]
    lower_bound_constraints = [
        constraint.to_dict()
        for constraint in side.constraints
        if (
            constraint.relation_multiplicity_coefficient < 0
            and -(
                (-constraint.constant_upper_bound)
                // constraint.relation_multiplicity_coefficient
            )
            == side.feasible_relation_multiplicity_lower_bound
        )
    ]
    return {
        "module_side": side.module_side,
        "long_projective": side.long_projective,
        "short_projective": side.short_projective,
        "terminal_q2_long_multiplicity": (
            side.terminal_q2_long_multiplicity
        ),
        "terminal_q3_constant_multiplicity": (
            side.terminal_q3_constant_multiplicity
        ),
        "relation_multiplicity_floor": side.relation_multiplicity_floor,
        "feasible_relation_multiplicity_lower_bound": (
            side.feasible_relation_multiplicity_lower_bound
        ),
        "feasible_relation_multiplicity_upper_bound": (
            side.feasible_relation_multiplicity_upper_bound
        ),
        "zero_coefficient_obstruction": side.zero_coefficient_obstruction,
        "negative_zero_constraints": negative_zero_constraints,
        "active_upper_bound_constraints": upper_bound_constraints,
        "active_lower_bound_constraints": lower_bound_constraints,
        "feasible": side.feasible,
    }


def residual_orbit_row(
    canonical_obj: ProfileObject,
    normalized_multiplicity: int,
) -> dict[str, object]:
    members = rank_two_profile_orbit(*canonical_obj)
    member_rows = []
    for member in members:
        cartan, _arrows, layers = member
        terminal = gldim_four_terminal_tail_screen(cartan, layers)
        if terminal.left_terminal_tail_side is None:
            raise RuntimeError("old-screen residual lacks a left tail record")
        if terminal.right_terminal_tail_side is None:
            raise RuntimeError("old-screen residual lacks a right tail record")
        member_rows.append(
            {
                **json_profile_object(member),
                "profile_screen": terminal.profile_screen.to_dict(),
                "terminal_status": terminal.status,
                "not_excluded_after_terminal_tails": terminal.not_excluded,
                "left_terminal_tail": side_summary(
                    terminal.left_terminal_tail_side
                ),
                "right_terminal_tail": side_summary(
                    terminal.right_terminal_tail_side
                ),
            }
        )
    return {
        "canonical_profile": json_profile_object(canonical_obj),
        "orbit_size": len(members),
        "normalized_state_representatives": normalized_multiplicity,
        "terminal_status_distribution": dict(
            collections.Counter(row["terminal_status"] for row in member_rows)
        ),
        "members": member_rows,
    }


def counter_dict(counter: collections.Counter[str]) -> dict[str, int]:
    return dict(sorted(counter.items()))


def unique_arrow_kernel_grades(layers: Layers) -> tuple[int, ...]:
    """Return the strict-cover graded dimensions of ``Omega^2(S_1)``."""

    return tuple(
        layers[degree - 1][0] - layers[degree][1]
        for degree in range(1, len(layers))
    )


def structural_closure_rows(
    survivors: set[ProfileObject],
) -> list[dict[str, object]]:
    """Check and record the numerical premises of the three closures."""

    if survivors != EXPECTED_TERMINAL_SURVIVORS:
        raise RuntimeError("the dimension-29 terminal survivor set changed")
    rows = []
    for cartan, arrows, layers in sorted(survivors):
        orbit = rank_two_profile_orbit(cartan, arrows, layers)
        if len(orbit) != 2:
            raise RuntimeError("a terminal survivor lost its size-two orbit")
        for member_cartan, _member_arrows, member_layers in orbit:
            terminal = gldim_four_terminal_tail_screen(
                member_cartan,
                member_layers,
            )
            if not terminal.not_excluded:
                raise RuntimeError(
                    "a direct/opposite survivor no longer passes the screen"
                )

        terminal = gldim_four_terminal_tail_screen(cartan, layers)
        left = terminal.left_terminal_tail_side
        right = terminal.right_terminal_tail_side
        assert left is not None and right is not None
        intervals = (
            left.feasible_relation_multiplicity_lower_bound,
            left.feasible_relation_multiplicity_upper_bound,
            right.feasible_relation_multiplicity_lower_bound,
            right.feasible_relation_multiplicity_upper_bound,
        )
        if arrows == (5, 1):
            if intervals != (2, 2, 2, 2):
                raise RuntimeError("the line-overlap intervals changed")
            if (layers[3], layers[4][0]) != ((1, 1), 2):
                raise RuntimeError("the line-overlap dimensions changed")
            closure = {
                "route": "quintic_line_overlap_impossible",
                "quartic_dual_dimensions": list(layers[3]),
                "quintic_source_zero_dimension": layers[4][0],
                "intersection_upper_bound": 1,
            }
        else:
            if intervals != (3, 3, 3, 3):
                raise RuntimeError("a unique-arrow interval changed")
            grades = unique_arrow_kernel_grades(layers)
            source_top = grades[0]
            other_vertex_dimension = sum(
                grades[index] for index in range(1, len(grades), 2)
            )
            if (source_top, other_vertex_dimension) != (3, 2):
                raise RuntimeError("the unique-arrow split data changed")
            closure = {
                "route": "right_unique_arrow_second_syzygy_split",
                "kernel_graded_dimensions": list(grades),
                "filtration_one_source_top": source_top,
                "other_vertex_total_dimension": other_vertex_dimension,
            }
        rows.append(
            {
                **json_profile_object((cartan, arrows, layers)),
                "orbit_size": len(orbit),
                "left_relation_multiplicity_interval": list(intervals[:2]),
                "right_relation_multiplicity_interval": list(intervals[2:]),
                "closure": closure,
            }
        )
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=3)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    if args.jobs <= 0:
        raise ValueError("--jobs must be positive")

    total_started = time.perf_counter()
    cartans = tuple(rank_two_cartans(total_dimension=29))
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
    if args.jobs == 1:
        state_rows = [state_row(state) for state in sorted(normalized_states)]
    else:
        with ProcessPoolExecutor(max_workers=args.jobs) as executor:
            state_rows = list(executor.map(state_row, sorted(normalized_states)))
    normalized_seconds = time.perf_counter() - normalized_started
    state_rows.sort(key=lambda row: row["state"])

    normalized_objects = {
        (*row["state"], layers)
        for row in state_rows
        for layers in row["old_residual_layers"]
    }
    old_residual_normalized_objects = normalized_objects

    normalized_all_started = time.perf_counter()
    all_normalized_objects = {
        (*state, profile.layers)
        for state in normalized_states
        for profile in profiles(*state)
    }
    normalized_all_seconds = time.perf_counter() - normalized_all_started

    direct_started = time.perf_counter()
    directly_enumerated_objects = {
        (*state, profile.layers)
        for state in labeled_states
        for profile in profiles(*state)
    }
    direct_seconds = time.perf_counter() - direct_started

    symmetry_started = time.perf_counter()
    symmetry_expanded_objects = {
        transformed
        for obj in all_normalized_objects
        for transformed in rank_two_profile_orbit(*obj)
    }
    if directly_enumerated_objects != symmetry_expanded_objects:
        missing = directly_enumerated_objects - symmetry_expanded_objects
        extra = symmetry_expanded_objects - directly_enumerated_objects
        raise RuntimeError(
            "direct labeled enumeration disagrees with symmetry expansion: "
            f"{len(missing)} missing, {len(extra)} extra"
        )

    full_profile_orbits = {
        canonical_rank_two_profile(*obj)
        for obj in directly_enumerated_objects
    }
    normalized_multiplicities = collections.Counter(
        canonical_rank_two_profile(*obj) for obj in all_normalized_objects
    )
    if set(normalized_multiplicities) != full_profile_orbits:
        raise RuntimeError("normalized states miss a full profile orbit")

    old_residual_orbits = {
        canonical_rank_two_profile(*obj)
        for obj in old_residual_normalized_objects
    }
    directly_found_old_residual_orbits = {
        canonical_rank_two_profile(*obj)
        for obj in directly_enumerated_objects
        if gldim_four_profile_screen(obj[0], obj[2]).not_excluded
    }
    if old_residual_orbits != directly_found_old_residual_orbits:
        raise RuntimeError("normalized and direct old-screen residuals disagree")

    orbit_status_counts: collections.Counter[str] = collections.Counter()
    for obj in full_profile_orbits:
        statuses = {
            gldim_four_profile_screen(member[0], member[2]).status
            for member in rank_two_profile_orbit(*obj)
        }
        if len(statuses) != 1:
            raise RuntimeError("old profile-screen status is not orbit-invariant")
        orbit_status_counts.update(statuses)

    labeled_status_counts = collections.Counter(
        gldim_four_profile_screen(obj[0], obj[2]).status
        for obj in directly_enumerated_objects
    )
    labeled_terminal_status_counts = collections.Counter(
        gldim_four_terminal_tail_screen(obj[0], obj[2]).status
        for obj in directly_enumerated_objects
        if gldim_four_profile_screen(obj[0], obj[2]).not_excluded
    )
    terminal_survivor_orbits = {
        obj
        for obj in old_residual_orbits
        if gldim_four_terminal_tail_screen(obj[0], obj[2]).not_excluded
    }
    closure_rows = structural_closure_rows(terminal_survivor_orbits)
    residual_rows = [
        residual_orbit_row(obj, normalized_multiplicities[obj])
        for obj in sorted(old_residual_orbits)
    ]
    symmetry_seconds = time.perf_counter() - symmetry_started

    normalized_status_counts: collections.Counter[str] = collections.Counter()
    normalized_terminal_status_counts: collections.Counter[str] = (
        collections.Counter()
    )
    tie_patterns: collections.Counter[str] = collections.Counter()
    quadratic_patterns: collections.Counter[str] = collections.Counter()
    for row in state_rows:
        normalized_status_counts.update(row["profile_status_counts"])
        normalized_terminal_status_counts.update(
            row["terminal_tail_status_counts"]
        )
        tie_patterns.update(row["loewy_tie_patterns"])
        quadratic_patterns.update(row["quadratic_failure_patterns"])

    output = {
        "schema": "rank-two-dimension29-gldim4-v1",
        "scope": {
            "dimension": 29,
            "cartan_determinant": -1,
            "exactly_two_simples": True,
            "split_basic": True,
            "field": "arbitrary",
            "global_dimension_box": "gldim <= 4",
            "profile_conditions": (
                "Claim-14 arrow bounds, generation-in-degree-one layer "
                "inequalities, J^4 nonzero, and maintained gldim-four screens"
            ),
        },
        "runtime": {
            "python": platform.python_version(),
            "jobs": args.jobs,
            "normalized_state_screen_seconds": normalized_seconds,
            "normalized_state_full_profile_materialization_seconds": (
                normalized_all_seconds
            ),
            "direct_labeled_enumeration_seconds": direct_seconds,
            "symmetry_and_residual_analysis_seconds": symmetry_seconds,
            "total_internal_seconds": time.perf_counter() - total_started,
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
            "profiles_over_normalized_states": len(all_normalized_objects),
            "normalized_profile_status_counts": counter_dict(
                normalized_status_counts
            ),
            "normalized_loewy_tie_patterns": counter_dict(tie_patterns),
            "normalized_quadratic_failure_patterns": counter_dict(
                quadratic_patterns
            ),
            "normalized_representatives_per_full_orbit": dict(
                sorted(
                    collections.Counter(
                        normalized_multiplicities.values()
                    ).items()
                )
            ),
            "normalized_storage_redundancy": (
                len(all_normalized_objects) - len(full_profile_orbits)
            ),
            "fully_labeled_profiles": len(directly_enumerated_objects),
            "full_profile_orbits": len(full_profile_orbits),
            "profile_orbit_size_distribution": dict(
                sorted(
                    collections.Counter(
                        len(rank_two_profile_orbit(*obj))
                        for obj in full_profile_orbits
                    ).items()
                )
            ),
            "symmetry_expansion_matches_direct_labeled_enumeration": True,
            "full_profile_orbit_status_counts": counter_dict(
                orbit_status_counts
            ),
            "fully_labeled_profile_status_counts": counter_dict(
                labeled_status_counts
            ),
            "old_screen_residual_orbits": len(old_residual_orbits),
            "normalized_terminal_tail_status_counts": counter_dict(
                normalized_terminal_status_counts
            ),
            "fully_labeled_terminal_tail_status_counts": counter_dict(
                labeled_terminal_status_counts
            ),
            "not_excluded_after_terminal_tails": len(
                terminal_survivor_orbits
            ),
        },
        "states": [
            {
                "cartan": [list(line) for line in row["state"][0]],
                "arrow_pair": list(row["state"][1]),
                "state_orbit_size": row["state_orbit_size"],
                "profile_count": row["profile_count"],
                "profile_status_counts": row["profile_status_counts"],
                "loewy_tie_patterns": row["loewy_tie_patterns"],
                "quadratic_failure_patterns": (
                    row["quadratic_failure_patterns"]
                ),
                "terminal_tail_status_counts": (
                    row["terminal_tail_status_counts"]
                ),
                "wall_seconds": row["wall_seconds"],
            }
            for row in state_rows
        ],
        "old_screen_residual_orbits": residual_rows,
        "terminal_survivor_orbits": [
            json_profile_object(obj) for obj in sorted(terminal_survivor_orbits)
        ],
        "structural_closures": closure_rows,
        "conclusion": (
            "every split-basic two-simple determinant-minus-one algebra "
            "of dimension 29 over any field has global dimension greater "
            "than four"
        ),
    }
    expected_summary = {
        "cartan_census": {
            "labeled_cartans": 26,
            "cartan_orbits": 7,
            "cartan_orbit_size_distribution": {2: 1, 4: 6},
            "viable_labeled_cartans": 10,
            "viable_cartan_orbits": 3,
        },
        "state_census": {
            "labeled_states": 196,
            "normalized_state_orbits": 65,
            "state_orbit_size_distribution": {2: 32, 4: 33},
        },
        "profile_counts": (
            12_530,
            28_294,
            8_266,
            179,
            3,
        ),
        "orbit_statuses": {
            "equal_left_loewy_lengths": 2_896,
            "same_left_and_right_long_projective": 2_294,
            "quadratic_shift_bound_failed": 2_897,
            "not_excluded": 179,
        },
    }
    observed_summary = {
        "cartan_census": output["cartan_census"],
        "state_census": output["state_census"],
        "profile_counts": (
            output["profile_census"]["profiles_over_normalized_states"],
            output["profile_census"]["fully_labeled_profiles"],
            output["profile_census"]["full_profile_orbits"],
            output["profile_census"]["old_screen_residual_orbits"],
            output["profile_census"]["not_excluded_after_terminal_tails"],
        ),
        "orbit_statuses": output["profile_census"][
            "full_profile_orbit_status_counts"
        ],
    }
    if observed_summary != expected_summary:
        raise RuntimeError("the exact dimension-29 census changed")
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
