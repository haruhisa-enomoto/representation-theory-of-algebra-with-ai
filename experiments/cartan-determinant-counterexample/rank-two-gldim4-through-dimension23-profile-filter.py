#!/usr/bin/env python3
"""Exclude rank-two global dimension at most four through dimension 23."""

from __future__ import annotations

import argparse
import json
import platform
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    claim14_arrow_pairs,
    gldim_four_profile_screen,
    necessary_bipartite_layer_profiles,
    rank_two_cartans,
    swap_cartan_vertices,
    transpose_cartan,
)


CASES = {
    19: {
        "cartans": {
            ((4, 3), (7, 5)): (
                (2, 1),
                (3, 1),
                (4, 1),
                (5, 1),
                (6, 1),
                (2, 2),
                (3, 2),
                (4, 2),
                (5, 2),
                (6, 2),
            ),
        },
        "profile_counts": {
            "2,1": 7,
            "3,1": 23,
            "4,1": 19,
            "5,1": 12,
            "6,1": 4,
            "2,2": 5,
            "3,2": 9,
            "4,2": 9,
            "5,2": 7,
            "6,2": 5,
        },
        "status_counts": {
            "equal_left_loewy_lengths": 29,
            "same_left_and_right_long_projective": 37,
            "quadratic_shift_bound_failed": 34,
        },
    },
    20: {
        "cartans": {
            ((4, 5), (5, 6)): (
                (2, 2),
                (3, 2),
                (4, 2),
                (3, 3),
                (4, 3),
                (4, 4),
            ),
        },
        "profile_counts": {
            "2,2": 51,
            "3,2": 31,
            "4,2": 9,
            "3,3": 23,
            "4,3": 10,
            "4,4": 7,
        },
        "status_counts": {
            "equal_left_loewy_lengths": 43,
            "same_left_and_right_long_projective": 49,
            "quadratic_shift_bound_failed": 39,
        },
    },
    21: {
        "cartans": {
            ((3, 5), (5, 8)): (
                (2, 2),
                (3, 2),
                (4, 2),
                (3, 3),
                (4, 3),
                (4, 4),
            ),
        },
        "profile_counts": {
            "2,2": 10,
            "3,2": 14,
            "4,2": 4,
            "3,3": 21,
            "4,3": 10,
            "4,4": 9,
        },
        "status_counts": {
            "equal_left_loewy_lengths": 18,
            "same_left_and_right_long_projective": 35,
            "quadratic_shift_bound_failed": 15,
        },
    },
    22: {
        "cartans": {
            ((2, 3), (7, 10)): (
                (4, 2),
                (5, 2),
                (6, 2),
            ),
        },
        "profile_counts": {
            "4,2": 4,
            "5,2": 4,
            "6,2": 2,
        },
        "status_counts": {
            "same_left_and_right_long_projective": 10,
        },
    },
    23: {
        "cartans": {
            ((3, 2), (11, 7)): (
                (4, 1),
                (5, 1),
                (6, 1),
                (7, 1),
                (8, 1),
                (9, 1),
                (10, 1),
            ),
            ((3, 4), (7, 9)): (
                (3, 2),
                (3, 3),
                (4, 2),
                (4, 3),
                (5, 2),
                (5, 3),
                (6, 2),
                (6, 3),
            ),
        },
        "profile_counts": {
            "3,2": 27,
            "3,3": 9,
            "4,1": 6,
            "4,2": 31,
            "4,3": 13,
            "5,1": 15,
            "5,2": 19,
            "5,3": 14,
            "6,1": 16,
            "6,2": 7,
            "6,3": 7,
            "7,1": 14,
            "8,1": 9,
            "9,1": 6,
            "10,1": 3,
        },
        "status_counts": {
            "equal_left_loewy_lengths": 47,
            "same_left_and_right_long_projective": 84,
            "quadratic_shift_bound_failed": 65,
        },
    },
}


def pair_key(pair: tuple[int, int]) -> str:
    return ",".join(map(str, pair))


def state_orbit(cartan, arrows):
    swapped = swap_cartan_vertices(cartan)
    return {
        (cartan, arrows),
        (transpose_cartan(cartan), (arrows[1], arrows[0])),
        (swapped, (arrows[1], arrows[0])),
        (transpose_cartan(swapped), arrows),
    }


def state_orbit_representatives(dimension: int):
    return {
        min(state_orbit(cartan, arrows))
        for cartan in rank_two_cartans(total_dimension=dimension)
        for arrows in claim14_arrow_pairs(cartan)
    }


def profiles(cartan, arrows):
    (a, b), (c, d) = cartan
    radical_cap = 2 * min(a, d) + int(a != d)
    return necessary_bipartite_layer_profiles(
        diagonal_radical_dimensions=(a - 1, d - 1),
        off_diagonal_dimensions=(c, b),
        arrow_counts=arrows,
        radical_cap=radical_cap,
        required_nonzero_degrees=(4,),
    )


def dimension_row(dimension: int, case) -> dict[str, object]:
    chosen_states = {
        min(state_orbit(cartan, arrows))
        for cartan, arrow_pairs in case["cartans"].items()
        for arrows in arrow_pairs
    }
    exact_states = state_orbit_representatives(dimension)
    assert chosen_states == exact_states

    rows = []
    actual_profile_counts = Counter()
    actual_status_counts = Counter()
    for cartan, arrow_pairs in case["cartans"].items():
        (a, _b), (_c, d) = cartan
        radical_cap = 2 * min(a, d) + int(a != d)
        for arrows in arrow_pairs:
            key = pair_key(arrows)
            current = profiles(cartan, arrows)
            actual_profile_counts[key] += len(current)
            profile_rows = []
            for index, profile in enumerate(current, start=1):
                screen = gldim_four_profile_screen(cartan, profile.layers)
                actual_status_counts[screen.status] += 1
                assert not screen.not_excluded
                profile_rows.append(
                    {
                        "profile_index": index,
                        "layers": [list(layer) for layer in profile.layers],
                        "screen": screen.to_dict(),
                    }
                )
            rows.append(
                {
                    "cartan": [list(row) for row in cartan],
                    "arrow_pair": list(arrows),
                    "radical_cap": radical_cap,
                    "profile_count": len(current),
                    "profiles": profile_rows,
                }
            )

    assert dict(actual_profile_counts) == case["profile_counts"]
    assert dict(actual_status_counts) == case["status_counts"]
    return {
        "dimension": dimension,
        "cartan_arrow_state_orbits": len(exact_states),
        "profile_count": sum(actual_profile_counts.values()),
        "profile_counts": dict(actual_profile_counts),
        "status_counts": dict(actual_status_counts),
        "not_excluded_profile_count": 0,
        "states": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    low_cartans = [
        cartan
        for dimension in range(4, 19)
        for cartan in rank_two_cartans(total_dimension=dimension)
        if min(cartan[0][0], cartan[1][1]) >= 4
    ]
    assert not low_cartans

    result = {
        "schema": "rank-two-gldim4-through-dimension23-profile-filter-v1",
        "run": {
            "date": datetime.now().astimezone().isoformat(),
            "command": (
                "uv run python experiments/"
                "cartan-determinant-counterexample/"
                "rank-two-gldim4-through-dimension23-profile-filter.py "
                "--output data/cartan-determinant-counterexample/"
                "rank-two-gldim4-through-dimension23-profile-filter.json"
            ),
            "python": platform.python_version(),
        },
        "hypotheses": {
            "algebra": (
                "finite-dimensional split basic algebra with exactly two "
                "simple modules"
            ),
            "cartan_determinant": -1,
            "field_scope": "arbitrary field",
            "global_dimension_box": "gldim <= 4",
            "repository_cartan_convention": (
                "rows are terminal simples and columns are projective sources"
            ),
            "layer_convention": (
                "layers[d-1][s] is the dimension of paths starting at s "
                "in J^d/J^(d+1)"
            ),
        },
        "theory": {
            "rank_two_gldim_three_input": (
                "Claim 94 excludes global dimension at most three"
            ),
            "terminal_maximal_loewy": (
                "At global dimension four, left and right projective Loewy "
                "lengths are unequal and their long vertices are opposite"
            ),
            "quadratic_relation_floor": (
                "kappa_i=p*q-h_(2,i) is the initial quadratic self-relation "
                "dimension and is a lower bound for B2_(i,i)"
            ),
            "quadratic_shift_bound": (
                "If u is left-long, v is short, B=C_(u,v), and r is the "
                "number of arrows v->u, then "
                "kappa_v<=C_(u,u)-1-ceil(2B/r), with the analogous opposite "
                "inequality"
            ),
            "diagonal_and_dimension_floor": (
                "The bound with kappa>=0 and the strict arrow/corner "
                "inequality force both diagonal Cartan entries at least four; "
                "integer determinant arithmetic then forces dimension at "
                "least nineteen"
            ),
        },
        "dimension_floor_check": {
            "dimensions_checked": list(range(4, 19)),
            "determinant_minus_one_cartans_with_both_diagonals_at_least_four": 0,
        },
        "dimensions": [
            dimension_row(dimension, CASES[dimension])
            for dimension in sorted(CASES)
        ],
        "conclusion": (
            "Every split-basic two-simple determinant-minus-one algebra of "
            "dimension at most 23 has global dimension greater than four."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                "dimensions": [
                    {
                        "dimension": row["dimension"],
                        "state_orbits": row["cartan_arrow_state_orbits"],
                        "profiles": row["profile_count"],
                        "status_counts": row["status_counts"],
                    }
                    for row in result["dimensions"]
                ],
                "conclusion": result["conclusion"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
