#!/usr/bin/env python3
"""Exact dimension-21 Cartan arithmetic and coarse gldim-three screen."""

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
    inverse_transpose_cartan,
    rank_two_cartans,
)


DIMENSION = 21
SURVIVING_CARTAN = ((3, 5), (5, 8))
NORMALIZED_ARROW_PAIRS = (
    (2, 2),
    (3, 2),
    (4, 2),
    (3, 3),
    (4, 3),
    (4, 4),
)


def main() -> None:
    matrices = rank_two_cartans(total_dimension=DIMENSION)
    assert len(matrices) == 10

    orbits = defaultdict(list)
    for matrix in matrices:
        orbits[canonical_cartan(matrix)].append(matrix)
    assert {representative: len(orbit) for representative, orbit in orbits.items()} == {
        ((1, 1), (10, 9)): 4,
        ((3, 1), (13, 4)): 4,
        SURVIVING_CARTAN: 2,
    }

    claim14_frontier = {
        matrix: claim14_arrow_pairs(matrix)
        for matrix in matrices
        if claim14_arrow_pairs(matrix)
    }
    assert set(claim14_frontier) == {
        SURVIVING_CARTAN,
        ((8, 5), (5, 3)),
    }
    ordered_pairs = claim14_frontier[SURVIVING_CARTAN]
    assert set(ordered_pairs) == {
        (m, n) for m in (2, 3, 4) for n in (2, 3, 4)
    }
    normalized_pairs = tuple(
        sorted(
            {tuple(sorted(pair, reverse=True)) for pair in ordered_pairs},
            key=lambda pair: (pair[1], pair[0]),
        )
    )
    assert normalized_pairs == NORMALIZED_ARROW_PAIRS
    assert inverse_transpose_cartan(SURVIVING_CARTAN) == ((-8, 5), (5, -3))

    screens = []
    for arrow_pair in NORMALIZED_ARROW_PAIRS:
        m, n = arrow_pair
        required = (m + 5, n + 5)
        coarse_upper = (3 * m - 5, 3 * n - 5)
        assert all(
            coarse_upper[source] < required[source] for source in (0, 1)
        )
        screens.append(
            {
                "arrow_pair": list(arrow_pair),
                "required_b2_off_diagonal": list(required),
                "coarse_relation_upper_bounds": list(coarse_upper),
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
                        "rank-two-dimension21-gldim3-frontier.py "
                        "> data/cartan-determinant-counterexample/"
                        "rank-two-dimension21-gldim3-frontier.json"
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
                "inverse_transpose": [[-8, 5], [5, -3]],
                "normalized_arrow_pairs": [
                    list(pair) for pair in NORMALIZED_ARROW_PAIRS
                ],
                "screens": screens,
                "not_excluded_arrow_pair_count": 0,
                "theory": {
                    "j4_room": (
                        "J^4 != 0 forces each arrow count to be strictly "
                        "below its off-diagonal Cartan entry"
                    ),
                    "euler_lower_bounds": (
                        "B2_01 >= m+5 and B2_10 >= n+5"
                    ),
                    "coarse_relation_upper_bounds": (
                        "B2_01 <= 3m-5 and B2_10 <= 3n-5"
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
