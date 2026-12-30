#!/usr/bin/env python3
"""Exact gldim-three screen for the five dimension-16 direct-(3,3) profiles."""

from __future__ import annotations

import json
import platform
import sys
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gldim_three_betti_screen,
    inverse_transpose_cartan,
)


CARTAN = ((3, 4), (4, 5))
PROFILES = {
    "G=(8,7)": ((3, 3), (1, 2), (1, 1), (1, 2)),
    "G=(8,6)": ((3, 3), (1, 3), (1, 1), (1, 1)),
    "G=(8,5)": ((3, 3), (1, 4), (1, 1), (1, 0)),
    "G=(7,7)": ((3, 3), (2, 2), (1, 1), (0, 2)),
    "G=(7,6)": ((3, 3), (2, 3), (1, 1), (0, 1)),
}
EXPECTED_CAPACITIES = {
    "G=(8,7)": (5, 5),
    "G=(8,6)": (5, 5),
    "G=(8,5)": (2, 2),
    "G=(7,7)": (5, 5),
    "G=(7,6)": (5, 5),
}


def main() -> None:
    assert inverse_transpose_cartan(CARTAN) == ((-5, 4), (4, -3))

    rows = []
    for name, layers in PROFILES.items():
        screen = gldim_three_betti_screen(CARTAN, layers)
        assert screen.required_b2_off_diagonal == (7, 7)
        assert (
            screen.graded_odd_relation_upper_bounds
            == EXPECTED_CAPACITIES[name]
        )
        assert not screen.not_excluded
        rows.append(
            {
                "profile": name,
                "layers": [list(layer) for layer in layers],
                "required_b2_off_diagonal": list(
                    screen.required_b2_off_diagonal
                ),
                "graded_odd_relation_upper_bounds": list(
                    screen.graded_odd_relation_upper_bounds
                ),
                "off_diagonal_slack": list(screen.off_diagonal_slack),
                "capacity_terms": [
                    term.to_dict() for term in screen.capacity_terms
                ],
                "status": "excluded_by_profile_deletion_capacity",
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
                        "rank-two-dimension16-gldim3-profile-filter.py "
                        "> data/cartan-determinant-counterexample/"
                        "rank-two-dimension16-gldim3-profile-filter.json"
                    ),
                    "python": platform.python_version(),
                },
                "hypotheses": {
                    "algebra": (
                        "finite-dimensional split basic algebra with two "
                        "simples"
                    ),
                    "repository_cartan": [list(row) for row in CARTAN],
                    "direct_arrow_pair": [3, 3],
                    "global_dimension_box": "gldim <= 3",
                    "field_scope": "arbitrary field",
                    "profile_source": (
                        "cartan-determinant-counterexample claim 49"
                    ),
                    "betti_convention": (
                        "left-simple resolution rows and projective-type "
                        "columns"
                    ),
                },
                "inverse_transpose": [[-5, 4], [4, -3]],
                "required_b2_off_diagonal": [7, 7],
                "profiles": rows,
                "profile_count": len(rows),
                "not_excluded_profile_count": 0,
                "theory": {
                    "decision": (
                        "all five direct-(3,3) profiles force gldim > 3"
                    ),
                    "other_arrow_pairs": (
                        "direct (2,2) and (2,3) already have infinite "
                        "global dimension by claims 41 and 53"
                    ),
                },
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
