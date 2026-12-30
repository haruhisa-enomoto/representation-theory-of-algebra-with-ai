#!/usr/bin/env python3
"""Exact dimension-23 Cartan arithmetic and coarse gldim-three screen."""

from __future__ import annotations

import json
import platform
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    canonical_cartan,
    claim14_arrow_pairs,
    gldim_three_coarse_betti_screen,
    rank_two_cartans,
)


DIMENSION = 23
SURVIVING_FRONTIER = {
    ((3, 2), (11, 7)): tuple((m, 1) for m in range(4, 11)),
    ((3, 4), (7, 9)): tuple(
        (m, n) for m in range(3, 7) for n in range(2, 4)
    ),
}


def main() -> None:
    matrices = rank_two_cartans(total_dimension=DIMENSION)
    assert len(matrices) == 20

    orbits = defaultdict(list)
    for matrix in matrices:
        orbits[canonical_cartan(matrix)].append(matrix)
    assert {representative: len(orbit) for representative, orbit in orbits.items()} == {
        ((1, 1), (11, 10)): 4,
        ((1, 2), (7, 13)): 4,
        ((1, 3), (5, 14)): 4,
        ((3, 2), (11, 7)): 4,
        ((3, 4), (7, 9)): 4,
    }

    claim14_frontier = {
        matrix: claim14_arrow_pairs(matrix)
        for matrix in matrices
        if claim14_arrow_pairs(matrix)
    }
    assert {
        canonical_cartan(matrix) for matrix in claim14_frontier
    } == set(SURVIVING_FRONTIER)
    for cartan, arrow_pairs in SURVIVING_FRONTIER.items():
        assert claim14_frontier[cartan] == arrow_pairs

    screens = []
    for cartan, arrow_pairs in SURVIVING_FRONTIER.items():
        for arrow_pair in arrow_pairs:
            screen = gldim_three_coarse_betti_screen(cartan, arrow_pair)
            assert not screen.not_excluded
            screens.append(
                {
                    "cartan": [list(row) for row in cartan],
                    "arrow_pair": list(arrow_pair),
                    "required_b2_off_diagonal": list(
                        screen.required_b2_off_diagonal
                    ),
                    "coarse_relation_upper_bounds": list(
                        screen.coarse_relation_upper_bounds
                    ),
                    "off_diagonal_slack": list(screen.off_diagonal_slack),
                    "status": "excluded_by_coarse_betti_capacity",
                }
            )
    assert len(screens) == 15

    print(
        json.dumps(
            {
                "run": {
                    "date": datetime.now().astimezone().isoformat(),
                    "command": (
                        "uv run python experiments/"
                        "cartan-determinant-counterexample/"
                        "rank-two-dimension23-gldim3-frontier.py "
                        "> data/cartan-determinant-counterexample/"
                        "rank-two-dimension23-gldim3-frontier.json"
                    ),
                    "python": platform.python_version(),
                },
                "hypotheses": {
                    "algebra": (
                        "finite-dimensional split basic algebra with two "
                        "simples"
                    ),
                    "dimension": DIMENSION,
                    "cartan_determinant": -1,
                    "global_dimension_box": "gldim <= 3",
                    "field_scope": "arbitrary field",
                    "betti_convention": (
                        "left-simple resolution rows and projective-type "
                        "columns"
                    ),
                },
                "positive_cartan_matrices": [
                    [list(row) for row in matrix] for matrix in matrices
                ],
                "cartan_orbits": {
                    str(representative): [
                        [list(row) for row in matrix]
                        for matrix in orbit
                    ]
                    for representative, orbit in sorted(orbits.items())
                },
                "claim14_frontier": [
                    {
                        "cartan": [list(row) for row in cartan],
                        "arrow_pairs": [
                            list(pair)
                            for pair in SURVIVING_FRONTIER[cartan]
                        ],
                    }
                    for cartan in sorted(SURVIVING_FRONTIER)
                ],
                "screens": screens,
                "screened_arrow_pair_count": len(screens),
                "not_excluded_arrow_pair_count": 0,
                "theory": {
                    "common_even_layer_budget": 2,
                    "generic_euler_lower_bound": "B2_off >= u+s",
                    "generic_coarse_upper_bound": "B2_off <= 3u-s",
                    "j4_room": "u<s",
                    "decision": (
                        "compatibility would require u>=s, so every "
                        "claim-14 arrow pair forces gldim > 3"
                    ),
                },
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
