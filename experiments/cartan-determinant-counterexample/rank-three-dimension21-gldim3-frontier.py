#!/usr/bin/env python3
"""Close the exactly-three-simple dimension-21 gldim<=3 frontier."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import resource
import sys
import time
from datetime import datetime
from pathlib import Path

import sympy


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_search import (  # noqa: E402
    gldim_three_profile_screen,
    gldim_three_terminal_tail_profile_screen,
    matrix_transpose,
)
from lib.cartan_search.path_gradings import (  # noqa: E402
    support_forced_path_grading,
)
from lib.cartan_search.rank_three_frontier import (  # noqa: E402
    rank_three_gldim_three_pair_frontier,
    rank_three_gldim_three_profile_frontier,
)


Matrix = tuple[tuple[int, ...], ...]
Layers = tuple[Matrix, ...]
Profile = tuple[Matrix, Matrix, Layers]

DIMENSION = 21
RESIDUAL_CARTAN = (
    (1, 1, 2),
    (3, 1, 3),
    (3, 2, 5),
)


def rows(matrix: Matrix) -> list[list[int]]:
    return [list(row) for row in matrix]


def layer_rows(layers: Layers) -> list[list[list[int]]]:
    return [rows(layer) for layer in layers]


def matrix_product(left: Matrix, right: Matrix) -> Matrix:
    size = len(left)
    return tuple(
        tuple(
            sum(left[row][middle] * right[middle][column] for middle in range(size))
            for column in range(size)
        )
        for row in range(size)
    )


def residual_profile(x: int, y: int) -> Profile:
    arrows = (
        (0, x, 3),
        (0, 0, 1),
        (1, 3, 0),
    )
    layers = (
        matrix_transpose(arrows),
        (
            (0, 1, 0),
            (3 - x, 0, 0),
            (0, 0, y),
        ),
        (
            (0, 0, 1),
            (0, 0, 0),
            (0, 1, 0),
        ),
    )
    if y < 4:
        layers = (
            *layers,
            (
                (0, 0, 0),
                (0, 0, 0),
                (0, 0, 4 - y),
            ),
        )
    return RESIDUAL_CARTAN, arrows, layers


def y_two_certificate(profile: Profile) -> dict[str, object]:
    _cartan, _arrows, layers = profile
    h2, h3, h4 = layers[1:]
    premises = {
        "dim_G2_1_to_0": h2[0][1],
        "dim_G2_2_to_2": h2[2][2],
        "dim_G2_0_to_0": h2[0][0],
        "dim_G3_2_to_0": h3[0][2],
        "dim_G3_1_to_2": h3[2][1],
        "dim_G4_2_to_2": h4[2][2],
    }
    if premises != {
        "dim_G2_1_to_0": 1,
        "dim_G2_2_to_2": 2,
        "dim_G2_0_to_0": 0,
        "dim_G3_2_to_0": 1,
        "dim_G3_1_to_2": 1,
        "dim_G4_2_to_2": 2,
    }:
        raise RuntimeError("a y=2 associativity premise changed")
    return {
        "route": "associated_graded_associativity",
        "premises": premises,
        "forced_upper_bound_dim_G4_2_to_2": 1,
        "prescribed_dim_G4_2_to_2": 2,
        "status": "profile_impossible",
        "reason": (
            "degree-one generation and associativity factor G4(2,2) "
            "through the one-dimensional G3(1,2) corner"
        ),
    }


def y_four_certificate(profile: Profile) -> dict[str, object]:
    _cartan, arrows, layers = profile
    if len(layers) != 3:
        raise RuntimeError("a y=4 profile no longer has J^4=0")
    h3 = layers[2]
    support = tuple(
        (target, source)
        for target in range(3)
        for source in range(3)
        if h3[target][source]
    )
    squared = matrix_product(arrows, arrows)
    if support != ((0, 2), (2, 1)):
        raise RuntimeError("the y=4 cubic support changed")
    quadratic_path_counts = tuple(
        (source, target, squared[source][target])
        for target, source in support
    )
    if quadratic_path_counts != ((2, 0, 0), (1, 2, 0)):
        raise RuntimeError("a y=4 cubic corner gained a quadratic path")
    return {
        "route": "forced_path_length_grading",
        "j4_zero": True,
        "nonzero_h3_target_source_corners": [
            list(corner) for corner in support
        ],
        "quadratic_path_counts_in_those_corners": [
            {
                "source": source,
                "target": target,
                "count": count,
            }
            for source, target, count in quadratic_path_counts
        ],
        "positive_arrow_weight": "all arrows have weight one",
        "status": "infinite_global_dimension",
        "reason": (
            "the only possible cross-degree relations would mix quadratic "
            "and cubic paths, but no cubic-positive corner has a quadratic path"
        ),
    }


def y_three_certificate(profile: Profile) -> dict[str, object]:
    cartan, arrows, layers = profile
    screen = gldim_three_profile_screen(cartan, arrows, layers)
    left = screen.left
    x = arrows[0][1]
    expected_lengths = (3 if x < 3 else 2, 4, 5)
    if arrows[1] != (0, 0, 1):
        raise RuntimeError("the y=3 first-projective row changed")
    if left.euler_matrix[1] != (1, 1, -1):
        raise RuntimeError("the y=3 Euler row changed")
    if left.betti_three_shifts[1] != (-1, 0, 0):
        raise RuntimeError("the y=3 terminal Betti shift changed")
    if left.loewy_lengths != expected_lengths:
        raise RuntimeError("the y=3 projective Loewy lengths changed")
    higher_corner = sum(layer[1][2] for layer in layers[1:])
    if (
        cartan[1][0],
        cartan[1][2],
        arrows[2][1],
        higher_corner,
    ) != (3, 3, 3, 0):
        raise RuntimeError("the y=3 Peirce obstruction changed")
    return {
        "route": "terminal_projective_relay",
        "simple_index": 1,
        "first_projective_betti_row": list(arrows[1]),
        "euler_row": list(left.euler_matrix[1]),
        "betti_identity": "Q2 is Q3 plus one copy of P0",
        "projective_loewy_lengths": list(left.loewy_lengths),
        "terminal_consequence": "Q3=0 and Q2=P0",
        "dim_e1_A_e0": cartan[1][0],
        "dim_e1_J2_e2": higher_corner,
        "status": "global_dimension_at_most_three_impossible",
        "reason": (
            "exactness would inject P0 into P2, but every radical map "
            "P0 -> P2 kills the nonzero space e1 A e0"
        ),
    }


def residual_certificate(profile: Profile) -> dict[str, object]:
    cartan, arrows, layers = profile
    if cartan != RESIDUAL_CARTAN:
        raise RuntimeError("residual Cartan changed")
    x = arrows[0][1]
    y = layers[1][2][2]
    if profile != residual_profile(x, y):
        raise RuntimeError("residual family shape changed")
    if y == 2:
        certificate = y_two_certificate(profile)
    elif y == 3:
        certificate = y_three_certificate(profile)
    elif y == 4:
        certificate = y_four_certificate(profile)
    else:
        raise RuntimeError("unexpected residual-family parameter")
    return {
        "x": x,
        "y": y,
        "cartan": rows(cartan),
        "arrows": rows(arrows),
        "layers": layer_rows(layers),
        "certificate": certificate,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    started = time.perf_counter()

    pair_started = time.perf_counter()
    pairs = rank_three_gldim_three_pair_frontier(DIMENSION)
    pair_seconds = time.perf_counter() - pair_started
    expected_pair_census = {
        "dimension": 21,
        "cartan_compositions": 1_562_275,
        "det_minus_one_labeled_cartans": 14_946,
        "strongly_connected_labeled_pairs": 2_729_868,
        "nonnegative_syzygy_labeled_pairs": 801_486,
        "j3_capacity_labeled_pairs": 655_578,
        "pair_frontier_cartan_orbits": 667,
        "pair_orbits": 54_927,
        "pair_orbit_size_distribution": {"6": 591, "12": 54_336},
    }
    if pairs.census_dict() != expected_pair_census:
        raise RuntimeError("dimension-21 pair census changed")

    profile_started = time.perf_counter()
    profiles = rank_three_gldim_three_profile_frontier(pairs.representatives)
    profile_seconds = time.perf_counter() - profile_started
    expected_profile_census = {
        "pair_representatives": 54_927,
        "fixed_pair_profile_occurrences": 335_258,
        "fixed_pair_status_counts": {
            "left_betti_capacity": 330_982,
            "left_maximal_loewy": 3_387,
            "not_excluded": 493,
            "right_maximal_loewy": 396,
        },
        "labeled_profile_checksum": 3_976_482,
        "profile_orbits": 333_500,
        "profile_orbit_size_distribution": {
            "6": 4_253,
            "12": 329_247,
        },
        "survivor_profile_orbits": 493,
        "survivor_pair_orbits": 259,
    }
    if profiles.census_dict() != expected_profile_census:
        raise RuntimeError("dimension-21 profile census changed")
    old_arrow_distribution = collections.Counter(
        sum(value for row in arrows for value in row)
        for _cartan, arrows, _layers in profiles.surviving_profiles
    )
    if dict(old_arrow_distribution) != {
        8: 20,
        9: 82,
        10: 138,
        11: 136,
        12: 87,
        13: 26,
        14: 4,
    }:
        raise RuntimeError("dimension-21 old-survivor arrow distribution changed")

    terminal_started = time.perf_counter()
    terminal_statuses: collections.Counter[str] = collections.Counter()
    failed_simples: collections.Counter[tuple[str, int]] = collections.Counter()
    terminal_rows = []
    terminal_survivors: list[Profile] = []
    for profile_index, profile in enumerate(profiles.surviving_profiles):
        cartan, arrows, layers = profile
        screen = gldim_three_terminal_tail_profile_screen(
            cartan,
            arrows,
            layers,
        )
        terminal_statuses[screen.status] += 1
        if screen.not_excluded:
            terminal_survivors.append(profile)
        elif screen.status == "left_terminal_tail":
            failed_simples.update(
                ("left", simple) for simple in screen.left.failed_simple_indices
            )
        elif screen.status == "right_terminal_tail":
            if screen.right is None:
                raise RuntimeError("right terminal failure lost its right screen")
            failed_simples.update(
                ("right", simple) for simple in screen.right.failed_simple_indices
            )
        else:
            raise RuntimeError("unexpected dimension-21 terminal status")
        terminal_rows.append(
            {
                "profile_orbit_index": profile_index,
                "cartan": rows(cartan),
                "arrows": rows(arrows),
                "layers": layer_rows(layers),
                "total_arrow_count": sum(
                    value for row in arrows for value in row
                ),
                "terminal_tail_screen": screen.to_dict(),
            }
        )
    terminal_seconds = time.perf_counter() - terminal_started
    if dict(terminal_statuses) != {
        "left_terminal_tail": 420,
        "not_excluded": 54,
        "right_terminal_tail": 19,
    }:
        raise RuntimeError("dimension-21 terminal-tail partition changed")
    terminal_pairs = collections.Counter(
        (cartan, arrows) for cartan, arrows, _layers in terminal_survivors
    )
    terminal_cartans = {
        cartan for cartan, _arrows, _layers in terminal_survivors
    }
    terminal_arrow_distribution = collections.Counter(
        sum(value for row in arrows for value in row)
        for _cartan, arrows, _layers in terminal_survivors
    )
    if (
        len(terminal_survivors),
        len(terminal_pairs),
        len(terminal_cartans),
        dict(terminal_arrow_distribution),
    ) != (
        54,
        26,
        3,
        {8: 3, 9: 7, 10: 11, 11: 15, 12: 12, 13: 4, 14: 2},
    ):
        raise RuntimeError("dimension-21 terminal survivor frontier changed")

    grading_started = time.perf_counter()
    grading_pair_counts: collections.Counter[str] = collections.Counter()
    grading_profile_counts: collections.Counter[str] = collections.Counter()
    grading_rows = []
    residual_profiles: list[Profile] = []
    for (cartan, arrows), profile_count in sorted(terminal_pairs.items()):
        certificate = support_forced_path_grading(
            cartan,
            arrows,
            DIMENSION - 3,
        )
        status = "positive_weight" if certificate is not None else "residual"
        grading_pair_counts[status] += 1
        grading_profile_counts[status] += profile_count
        if certificate is None:
            residual_profiles.extend(
                profile
                for profile in terminal_survivors
                if profile[:2] == (cartan, arrows)
            )
        grading_rows.append(
            {
                "cartan": rows(cartan),
                "arrows": rows(arrows),
                "terminal_survivor_profile_orbits": profile_count,
                "status": status,
                "support_forced_grading": (
                    None if certificate is None else certificate.to_dict()
                ),
            }
        )
    grading_seconds = time.perf_counter() - grading_started
    if dict(grading_pair_counts) != {
        "positive_weight": 22,
        "residual": 4,
    }:
        raise RuntimeError("dimension-21 grading pair partition changed")
    if dict(grading_profile_counts) != {
        "positive_weight": 42,
        "residual": 12,
    }:
        raise RuntimeError("dimension-21 grading profile partition changed")

    expected_residuals = {
        residual_profile(x, y)
        for x in range(4)
        for y in (2, 3, 4)
    }
    if set(residual_profiles) != expected_residuals:
        raise RuntimeError("dimension-21 twelve-profile family changed")
    structural_rows = [
        residual_certificate(profile) for profile in sorted(residual_profiles)
    ]
    structural_routes = collections.Counter(
        row["certificate"]["route"]  # type: ignore[index]
        for row in structural_rows
    )
    if dict(structural_routes) != {
        "associated_graded_associativity": 4,
        "terminal_projective_relay": 4,
        "forced_path_length_grading": 4,
    }:
        raise RuntimeError("dimension-21 structural partition changed")

    output = {
        "schema": "rank-three-dimension21-gldim3-frontier-v1",
        "run": {
            "timestamp": datetime.now().astimezone().isoformat(timespec="seconds"),
            "python": platform.python_version(),
            "sympy": sympy.__version__,
            "program": str(Path(__file__).relative_to(ROOT)),
            "command": " ".join(
                (
                    "uv",
                    "run",
                    "python",
                    str(Path(__file__).relative_to(ROOT)),
                    "--output",
                    str(args.output),
                )
            ),
            "nondeterminism": "none in mathematical output or ordering",
            "runtime_seconds": {
                "pairs": pair_seconds,
                "profiles": profile_seconds,
                "terminal_tails": terminal_seconds,
                "support_gradings": grading_seconds,
                "total": time.perf_counter() - started,
            },
            "max_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        },
        "hypotheses": {
            "algebra": (
                "finite-dimensional split basic algebra with exactly three "
                "simple modules"
            ),
            "dimension": 21,
            "cartan_determinant": -1,
            "field_scope": "arbitrary field",
            "global_dimension_box": "gldim <= 3",
            "quiver_scope": (
                "Claim 2 makes a finite-global-dimension candidate loopless; "
                "the computation treats the strongly connected dimension-21 "
                "case, while Claims 94 and 107 cover reducible quivers and "
                "lower dimensions"
            ),
        },
        "conventions": {
            "cartan": "rows are terminal simples and columns are projective sources",
            "arrows": "arrows[source][target]",
            "layers": "layers[d-1][target][source] is the degree-d radical layer",
            "symmetry": "simultaneous vertex permutations and opposite algebra",
            "grading_path_counts": (
                "support vertex paths, without expanding parallel-arrow labels"
            ),
        },
        "theory": {
            "arithmetic_screen": (
                "two-sided second-syzygy, J3-capacity, relation-capacity, "
                "Euler, and maximal-projective Loewy constraints"
            ),
            "terminal_tail": (
                "the terminal injection Q3 -> JQ2 restricts to "
                "JQ3 -> J^2Q2"
            ),
            "support_grading": (
                "a strictly positive edge-type weight equalizes every "
                "support-compatible path in each endpoint corner, forcing "
                "the relation ideal to be homogeneous; Claim 10 then "
                "excludes determinant -1 at finite global dimension"
            ),
            "residual_family": (
                "the twelve remaining profiles split into four impossible "
                "associated-graded profiles, four forced path-length gradings, "
                "and four impossible terminal projective relays"
            ),
            "field_scope": (
                "all stages use integer dimensions, path support, radical "
                "ideals, and exact module arguments; no coefficient-field "
                "enumeration occurs"
            ),
        },
        "pair_census": pairs.census_dict(),
        "profile_census": profiles.census_dict(),
        "old_survivor_arrow_count_distribution": {
            str(count): multiplicity
            for count, multiplicity in sorted(old_arrow_distribution.items())
        },
        "terminal_tail_census": {
            "status_counts": dict(terminal_statuses),
            "failed_simple_side_counts": {
                f"{side}:{simple}": count
                for (side, simple), count in sorted(failed_simples.items())
            },
            "profiles_entering": len(profiles.surviving_profiles),
            "profiles_surviving": len(terminal_survivors),
            "surviving_pair_orbits": len(terminal_pairs),
            "surviving_cartan_orbits": len(terminal_cartans),
            "survivor_arrow_count_distribution": {
                str(count): multiplicity
                for count, multiplicity in sorted(
                    terminal_arrow_distribution.items()
                )
            },
        },
        "old_screen_survivor_profiles": terminal_rows,
        "terminal_survivor_pair_gradings": grading_rows,
        "post_grading_census": {
            "pair_status_counts": dict(grading_pair_counts),
            "profile_status_counts": dict(grading_profile_counts),
        },
        "twelve_profile_structural_closure": {
            "cartan": rows(RESIDUAL_CARTAN),
            "route_counts": dict(structural_routes),
            "profiles": structural_rows,
        },
        "final_survivor_profile_orbits": 0,
        "conclusion": (
            "Every split-basic exactly-three-simple determinant-minus-one "
            "algebra of dimension at most 21 has global dimension greater "
            "than three."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "pair_census": output["pair_census"],
                "profile_census": output["profile_census"],
                "terminal_tail_census": output["terminal_tail_census"],
                "post_grading_census": output["post_grading_census"],
                "structural_route_counts": output[
                    "twelve_profile_structural_closure"
                ]["route_counts"],
                "final_survivor_profile_orbits": 0,
                "runtime_seconds": output["run"]["runtime_seconds"],
                "max_rss_kib": output["run"]["max_rss_kib"],
            },
            indent=2,
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
