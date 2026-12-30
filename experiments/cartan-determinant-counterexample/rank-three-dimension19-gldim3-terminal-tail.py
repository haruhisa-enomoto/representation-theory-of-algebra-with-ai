#!/usr/bin/env python3
"""Close the Claim-96 rank-three D19 frontier by terminal radical tails."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import sys
import time
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_search import (  # noqa: E402
    gldim_three_terminal_tail_profile_screen,
    gldim_three_terminal_tail_side_screen,
    matrix_transpose,
)


SOURCE = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "rank-three-gldim3-frontier-d14-d19.json"
)
EXPECTED_ARROW_COUNTS = {7: 8, 8: 38, 9: 54, 10: 33, 11: 8}
EXPECTED_LEFT_SURVIVOR_INDICES = [
    24,
    25,
    44,
    45,
    105,
    106,
    107,
    108,
    136,
    137,
    138,
]


def matrix(rows: list[list[int]]) -> tuple[tuple[int, ...], ...]:
    return tuple(tuple(row) for row in rows)


def layers(
    entries: list[list[list[int]]],
) -> tuple[tuple[tuple[int, ...], ...], ...]:
    return tuple(matrix(layer) for layer in entries)


def support_key(indices: tuple[int, ...]) -> str:
    return ",".join(map(str, indices)) if indices else "none"


def screen_certificate(screen) -> dict[str, object]:
    return {
        "status": screen.status,
        "not_excluded": screen.not_excluded,
        "failed_simple_indices": list(screen.failed_simple_indices),
        "simple_screens": [
            simple.to_dict() for simple in screen.simple_screens
        ],
    }


def side_totals(screens) -> dict[str, object]:
    simple_rows = [
        simple
        for screen in screens
        for simple in screen.simple_screens
    ]
    return {
        "profiles_excluded": sum(
            not screen.not_excluded for screen in screens
        ),
        "profiles_not_excluded": sum(
            screen.not_excluded for screen in screens
        ),
        "failed_simple_rows": sum(
            not simple.not_excluded for simple in simple_rows
        ),
        "feasible_simple_rows": sum(
            simple.not_excluded for simple in simple_rows
        ),
        "betti_two_candidates_before_tail": sum(
            simple.candidate_count for simple in simple_rows
        ),
        "betti_two_candidates_by_simple": {
            str(simple): sum(
                screen.simple_screens[simple].candidate_count
                for screen in screens
            )
            for simple in range(3)
        },
        "candidate_count_range_per_simple": [
            min(simple.candidate_count for simple in simple_rows),
            max(simple.candidate_count for simple in simple_rows),
        ],
        "failed_simple_supports": dict(
            sorted(
                collections.Counter(
                    support_key(screen.failed_simple_indices)
                    for screen in screens
                ).items()
            )
        ),
        "failed_composition_supports_by_simple": {
            str(simple): dict(
                sorted(
                    collections.Counter(
                        support_key(
                            screen.simple_screens[
                                simple
                            ].failed_composition_indices
                        )
                        for screen in screens
                    ).items()
                )
            )
            for simple in range(3)
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    started = time.perf_counter()

    source = json.loads(SOURCE.read_text())
    if source["schema"] != "rank-three-gldim3-frontier-d14-d19-v1":
        raise RuntimeError("unexpected Claim-96 source schema")
    frontier = source["dimension_nineteen_structural_frontier"]
    source_profiles = frontier["surviving_profiles"]
    if len(source_profiles) != 141:
        raise RuntimeError("Claim-96 dimension-19 frontier changed")
    pair_keys = {
        (
            tuple(tuple(row) for row in profile["cartan"]),
            tuple(tuple(row) for row in profile["arrows"]),
        )
        for profile in source_profiles
    }
    cartan_keys = {cartan for cartan, _arrows in pair_keys}
    if (len(pair_keys), len(cartan_keys)) != (44, 3):
        raise RuntimeError("Claim-96 pair or Cartan frontier changed")

    profile_rows = []
    left_screens = []
    right_screens = []
    sequential_statuses: collections.Counter[str] = collections.Counter()
    arrow_counts: collections.Counter[int] = collections.Counter()
    for profile_index, profile in enumerate(source_profiles):
        cartan = matrix(profile["cartan"])
        arrows = matrix(profile["arrows"])
        profile_layers = layers(profile["layers"])
        arrow_count = sum(value for row in arrows for value in row)
        arrow_counts[arrow_count] += 1

        left = gldim_three_terminal_tail_side_screen(
            cartan,
            arrows,
            profile_layers,
        )
        right = gldim_three_terminal_tail_side_screen(
            matrix_transpose(cartan),
            matrix_transpose(arrows),
            tuple(
                matrix_transpose(layer) for layer in profile_layers
            ),
        )
        sequential = gldim_three_terminal_tail_profile_screen(
            cartan,
            arrows,
            profile_layers,
        )
        if left.base_screen.status != "not_excluded":
            raise RuntimeError("source profile fails its recorded left screen")
        if right.base_screen.status != "not_excluded":
            raise RuntimeError(
                "source profile fails its recorded opposite screen"
            )
        if sequential.not_excluded:
            raise RuntimeError(
                "a Claim-96 profile survived terminal radical tails"
            )

        left_screens.append(left)
        right_screens.append(right)
        sequential_statuses[sequential.status] += 1
        profile_rows.append(
            {
                "source_profile_index": profile_index,
                "total_arrow_count": arrow_count,
                "left_terminal_tail_screen": screen_certificate(left),
                "opposite_terminal_tail_screen": screen_certificate(right),
                "sequential_two_sided_status": sequential.status,
            }
        )

    if dict(arrow_counts) != EXPECTED_ARROW_COUNTS:
        raise RuntimeError("Claim-96 arrow-count distribution changed")
    left_totals = side_totals(left_screens)
    right_totals = side_totals(right_screens)
    if left_totals != {
        "profiles_excluded": 130,
        "profiles_not_excluded": 11,
        "failed_simple_rows": 130,
        "feasible_simple_rows": 293,
        "betti_two_candidates_before_tail": 6_523,
        "betti_two_candidates_by_simple": {
            "0": 901,
            "1": 1_770,
            "2": 3_852,
        },
        "candidate_count_range_per_simple": [3, 96],
        "failed_simple_supports": {"0": 130, "none": 11},
        "failed_composition_supports_by_simple": {
            "0": {"1": 18, "1,2": 106, "2": 6, "none": 11},
            "1": {"none": 141},
            "2": {"none": 141},
        },
    }:
        raise RuntimeError("left terminal-tail census changed")
    if right_totals != {
        "profiles_excluded": 141,
        "profiles_not_excluded": 0,
        "failed_simple_rows": 141,
        "feasible_simple_rows": 282,
        "betti_two_candidates_before_tail": 6_594,
        "betti_two_candidates_by_simple": {
            "0": 846,
            "1": 3_694,
            "2": 2_054,
        },
        "candidate_count_range_per_simple": [3, 144],
        "failed_simple_supports": {"0": 141},
        "failed_composition_supports_by_simple": {
            "0": {"1": 114, "1,2": 27},
            "1": {"none": 141},
            "2": {"none": 141},
        },
    }:
        raise RuntimeError("opposite terminal-tail census changed")
    if dict(sequential_statuses) != {
        "left_terminal_tail": 130,
        "right_terminal_tail": 11,
    }:
        raise RuntimeError("two-sided terminal-tail partition changed")
    left_survivor_indices = [
        profile_index
        for profile_index, screen in enumerate(left_screens)
        if screen.not_excluded
    ]
    if left_survivor_indices != EXPECTED_LEFT_SURVIVOR_INDICES:
        raise RuntimeError("left terminal-tail survivor indices changed")
    opposite_decisive_slacks = collections.Counter(
        screen.simple_screens[0].composition_slacks[1]
        for screen in right_screens
    )
    if dict(opposite_decisive_slacks) != {-2: 76, -1: 65}:
        raise RuntimeError("opposite decisive slack distribution changed")
    pair_slacks: dict[
        tuple[
            tuple[tuple[int, ...], ...],
            tuple[tuple[int, ...], ...],
        ],
        set[int],
    ] = collections.defaultdict(set)
    for profile, screen in zip(
        source_profiles,
        right_screens,
        strict=True,
    ):
        pair = (matrix(profile["cartan"]), matrix(profile["arrows"]))
        pair_slacks[pair].add(
            screen.simple_screens[0].composition_slacks[1]
        )
    if any(len(slacks) != 1 for slacks in pair_slacks.values()):
        raise RuntimeError("decisive slack varies within a pair orbit")
    opposite_pair_slacks = collections.Counter(
        next(iter(slacks)) for slacks in pair_slacks.values()
    )
    if dict(opposite_pair_slacks) != {-2: 22, -1: 22}:
        raise RuntimeError("opposite pair-slack distribution changed")

    output = {
        "schema": "rank-three-dimension19-gldim3-terminal-tail-v1",
        "run": {
            "timestamp": datetime.now().astimezone().isoformat(
                timespec="seconds"
            ),
            "python": platform.python_version(),
            "program": str(Path(__file__).relative_to(ROOT)),
            "command": (
                "uv run python "
                "experiments/cartan-determinant-counterexample/"
                "rank-three-dimension19-gldim3-terminal-tail.py "
                "--output data/cartan-determinant-counterexample/"
                "rank-three-dimension19-gldim3-terminal-tail.json"
            ),
            "nondeterminism": "none",
            "wall_seconds": time.perf_counter() - started,
        },
        "input": {
            "artifact": str(SOURCE.relative_to(ROOT)),
            "claim": 96,
            "profile_count": len(source_profiles),
            "profile_scope": (
                "the 141 strongly-connected dimension-19 profiles left "
                "after the Claim-96 structural screens"
            ),
        },
        "hypotheses": {
            "algebra": (
                "finite-dimensional split basic algebra with exactly "
                "three simple modules"
            ),
            "dimension": 19,
            "cartan_determinant": -1,
            "field_scope": "arbitrary field",
            "global_dimension_box": "gldim <= 3",
        },
        "conventions": {
            "cartan": (
                "cartan[target][source] is the composition multiplicity "
                "of S_target in P_source"
            ),
            "arrows": "arrows[source][target]",
            "layers": (
                "layers[d-1][target][source] is the multiplicity of "
                "S_target in J^d P_source / J^(d+1) P_source"
            ),
            "opposite": "transpose Cartan, arrows, and every layer matrix",
        },
        "theory": {
            "euler": "beta_3 = beta_2 + I - R - C^(-T)",
            "prior_betti_box": (
                "Claim 96 bounds beta_2 below by beta_3 nonnegativity and "
                "above by second-syzygy dimensions and graded minimal-"
                "relation capacities"
            ),
            "terminal_tail": (
                "minimality and exactness give Q_3 -> J Q_2; restriction "
                "gives J Q_3 -> J^2 Q_2, so every simple composition "
                "multiplicity on the source is at most the corresponding "
                "multiplicity on the target"
            ),
            "monotonicity": (
                "increasing a beta_2 coordinate decreases each terminal-"
                "tail slack by the corresponding nonnegative degree-one "
                "layer multiplicity; the coordinatewise beta_2 lower "
                "bound therefore simultaneously maximizes every slack"
            ),
            "field_dependence": (
                "only integer Betti bounds and radical-layer composition "
                "multiplicities are used"
            ),
        },
        "census": {
            "arrow_count_distribution": {
                str(key): value for key, value in sorted(arrow_counts.items())
            },
            "pair_orbits": len(pair_keys),
            "cartan_orbits": len(cartan_keys),
            "left": left_totals,
            "left_not_excluded_profile_indices": left_survivor_indices,
            "opposite": right_totals,
            "opposite_simple_zero_simple_one_slack_distribution": {
                str(slack): count
                for slack, count in sorted(
                    opposite_decisive_slacks.items()
                )
            },
            "opposite_pair_orbit_slack_distribution": {
                str(slack): count
                for slack, count in sorted(opposite_pair_slacks.items())
            },
            "sequential_two_sided_status_counts": dict(
                sequential_statuses
            ),
            "profiles_not_excluded": 0,
        },
        "profiles": profile_rows,
        "conclusion": (
            "Every split-basic exactly-three-simple determinant-minus-one "
            "algebra of dimension at most 19 has global dimension greater "
            "than three."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "census": output["census"],
                "conclusion": output["conclusion"],
                "wall_seconds": output["run"]["wall_seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
