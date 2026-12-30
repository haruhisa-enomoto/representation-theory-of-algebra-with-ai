#!/usr/bin/env python3
"""Exact dimension-22 Cartan arithmetic and coarse gldim-three screen."""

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


DIMENSION = 22
SURVIVING_CARTAN = ((2, 3), (7, 10))
NORMALIZED_ARROW_PAIRS = ((4, 2), (5, 2), (6, 2))


def main() -> None:
    matrices = rank_two_cartans(total_dimension=DIMENSION)
    assert len(matrices) == 8

    orbits = defaultdict(list)
    for matrix in matrices:
        orbits[canonical_cartan(matrix)].append(matrix)
    assert {representative: len(orbit) for representative, orbit in orbits.items()} == {
        ((2, 1), (13, 6)): 4,
        SURVIVING_CARTAN: 4,
    }

    claim14_frontier = {
        matrix: claim14_arrow_pairs(matrix)
        for matrix in matrices
        if claim14_arrow_pairs(matrix)
    }
    assert set(claim14_frontier) == {
        ((2, 3), (7, 10)),
        ((2, 7), (3, 10)),
        ((10, 3), (7, 2)),
        ((10, 7), (3, 2)),
    }
    assert claim14_frontier[SURVIVING_CARTAN] == NORMALIZED_ARROW_PAIRS

    screens = []
    for arrow_pair in NORMALIZED_ARROW_PAIRS:
        screen = gldim_three_coarse_betti_screen(
            SURVIVING_CARTAN,
            arrow_pair,
        )
        assert screen.required_b2_off_diagonal == (
            arrow_pair[0] + 7,
            5,
        )
        assert screen.coarse_relation_upper_bounds == (
            2 * arrow_pair[0] - 7,
            1,
        )
        assert not screen.not_excluded
        screens.append(
            {
                **screen.to_dict(),
                "status": "excluded_by_coarse_betti_capacity",
            }
        )

    print(
        json.dumps(
            {
                "run": {
                    "date": datetime.now().astimezone().isoformat(),
                    "command": (
                        "uv run python experiments/"
                        "cartan-determinant-counterexample/"
                        "rank-two-dimension22-gldim3-frontier.py "
                        "> data/cartan-determinant-counterexample/"
                        "rank-two-dimension22-gldim3-frontier.json"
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
                "claim14_surviving_cartan": [
                    list(row) for row in SURVIVING_CARTAN
                ],
                "normalized_arrow_pairs": [
                    list(pair) for pair in NORMALIZED_ARROW_PAIRS
                ],
                "screens": screens,
                "not_excluded_arrow_pair_count": 0,
                "theory": {
                    "inverse_transpose": [[-10, 7], [3, -2]],
                    "euler_lower_bounds": (
                        "B2_01 >= m+7 and B2_10 >= n+3"
                    ),
                    "coarse_relation_upper_bounds": (
                        "B2_01 <= 2m-7 and B2_10 <= 2n-3"
                    ),
                    "decision": (
                        "every claim-14 arrow pair forces gldim > 3"
                    ),
                },
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
