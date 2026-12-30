#!/usr/bin/env python3
"""Close the exactly-three-simple dimension-20 gldim<=3 frontier."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import sys
import time
from datetime import datetime
from pathlib import Path

import sympy


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_search.path_gradings import (  # noqa: E402
    support_forced_path_grading,
)
from lib.cartan_search.profiles import (  # noqa: E402
    gldim_three_terminal_tail_profile_screen,
)
from lib.cartan_search.rank_three_frontier import (  # noqa: E402
    rank_three_gldim_three_pair_frontier,
    rank_three_gldim_three_profile_frontier,
)


DIMENSION = 20
EXPECTED_CARTAN = (
    (1, 2, 2),
    (2, 3, 2),
    (2, 3, 3),
)
EDGE_ORDER = ((0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1))
EXPECTED_GRADING_PAIRS = {
    (2, 0, 0, 1, 2, 2): (1, (1, 1, 1, 1)),
    (2, 0, 1, 1, 2, 2): (1, (1, 1, 1, 1, 1)),
    (2, 0, 2, 1, 2, 2): (1, (1, 1, 1, 1, 1)),
    (2, 1, 1, 1, 2, 2): (2, (1, 2, 2, 1, 1, 2)),
    (2, 1, 2, 1, 2, 2): (2, (1, 2, 2, 1, 1, 2)),
    (2, 2, 2, 1, 2, 2): (2, (1, 2, 2, 1, 1, 2)),
    (2, 2, 2, 2, 2, 2): (1, (1, 2, 2, 1, 1, 2)),
}


def rows(matrix):
    return [list(row) for row in matrix]


def layer_rows(layers):
    return [rows(layer) for layer in layers]


def arrow_signature(arrows) -> tuple[int, ...]:
    return tuple(arrows[source][target] for source, target in EDGE_ORDER)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    started = time.perf_counter()

    pair_started = time.perf_counter()
    pairs = rank_three_gldim_three_pair_frontier(DIMENSION)
    pair_seconds = time.perf_counter() - pair_started
    expected_pair_census = {
        "dimension": 20,
        "cartan_compositions": 1_081_575,
        "det_minus_one_labeled_cartans": 9_456,
        "strongly_connected_labeled_pairs": 1_324_692,
        "nonnegative_syzygy_labeled_pairs": 370_926,
        "j3_capacity_labeled_pairs": 294_540,
        "pair_frontier_cartan_orbits": 390,
        "pair_orbits": 24_657,
        "pair_orbit_size_distribution": {"6": 224, "12": 24_433},
    }
    if pairs.census_dict() != expected_pair_census:
        raise RuntimeError("dimension-20 pair census changed")

    profile_started = time.perf_counter()
    profiles = rank_three_gldim_three_profile_frontier(pairs.representatives)
    profile_seconds = time.perf_counter() - profile_started
    expected_profile_census = {
        "pair_representatives": 24_657,
        "fixed_pair_profile_occurrences": 119_365,
        "fixed_pair_status_counts": {
            "left_betti_capacity": 117_627,
            "left_maximal_loewy": 1_430,
            "not_excluded": 184,
            "right_maximal_loewy": 124,
        },
        "labeled_profile_checksum": 1_404_816,
        "profile_orbits": 117_855,
        "profile_orbit_size_distribution": {
            "6": 1_574,
            "12": 116_281,
        },
        "survivor_profile_orbits": 173,
        "survivor_pair_orbits": 69,
    }
    if profiles.census_dict() != expected_profile_census:
        raise RuntimeError("dimension-20 profile census changed")
    arrow_distribution = collections.Counter(
        sum(value for row in arrows for value in row)
        for _cartan, arrows, _layers in profiles.surviving_profiles
    )
    if dict(arrow_distribution) != {
        7: 22,
        8: 51,
        9: 58,
        10: 33,
        11: 8,
        12: 1,
    }:
        raise RuntimeError("old-survivor arrow distribution changed")

    terminal_started = time.perf_counter()
    terminal_statuses: collections.Counter[str] = collections.Counter()
    failed_simples: collections.Counter[int] = collections.Counter()
    terminal_rows = []
    terminal_survivors = []
    for profile_index, (cartan, arrows, layers) in enumerate(
        profiles.surviving_profiles
    ):
        screen = gldim_three_terminal_tail_profile_screen(
            cartan,
            arrows,
            layers,
        )
        terminal_statuses[screen.status] += 1
        if not screen.not_excluded:
            if len(screen.left.failed_simple_indices) != 1:
                raise RuntimeError("a terminal-tail failure lost its unique simple")
            failed_simples.update(screen.left.failed_simple_indices)
        else:
            terminal_survivors.append((cartan, arrows, layers))
        terminal_rows.append(
            {
                "profile_orbit_index": profile_index,
                "cartan": rows(cartan),
                "arrows": rows(arrows),
                "layers": layer_rows(layers),
                "total_arrow_count": sum(value for row in arrows for value in row),
                "terminal_tail_screen": screen.to_dict(),
            }
        )
    terminal_seconds = time.perf_counter() - terminal_started
    if dict(terminal_statuses) != {
        "left_terminal_tail": 163,
        "not_excluded": 10,
    }:
        raise RuntimeError("dimension-20 terminal-tail partition changed")
    if dict(failed_simples) != {0: 129, 1: 34}:
        raise RuntimeError("terminal-tail failed-simple census changed")

    grading_started = time.perf_counter()
    survivors_by_pair = collections.Counter(
        (cartan, arrows) for cartan, arrows, _layers in terminal_survivors
    )
    if len(survivors_by_pair) != 7:
        raise RuntimeError("terminal survivors no longer lie on seven pairs")
    grading_rows = []
    for (cartan, arrows), profile_count in sorted(survivors_by_pair.items()):
        if cartan != EXPECTED_CARTAN:
            raise RuntimeError("terminal survivor Cartan changed")
        signature = arrow_signature(arrows)
        expected = EXPECTED_GRADING_PAIRS.get(signature)
        if expected is None or expected[0] != profile_count:
            raise RuntimeError("terminal survivor pair multiplicity changed")
        certificate = support_forced_path_grading(
            cartan,
            arrows,
            DIMENSION - 3,
        )
        if certificate is None:
            raise RuntimeError("a terminal survivor lost its forced grading")
        if certificate.positive_integral_weight != expected[1]:
            raise RuntimeError("a positive path weight changed")
        if any(
            count
            for length, count in certificate.compatible_path_counts_by_length
            if length >= 4
        ):
            raise RuntimeError(
                "unexpected support-compatible path of length at least four"
            )
        grading_rows.append(
            {
                "cartan": rows(cartan),
                "arrows": rows(arrows),
                "off_diagonal_arrow_signature": list(signature),
                "terminal_survivor_profile_orbits": profile_count,
                "support_forced_grading": certificate.to_dict(),
            }
        )
    if set(survivors_by_pair.values()) != {1, 2}:
        raise RuntimeError("grading-pair profile multiplicities changed")
    grading_seconds = time.perf_counter() - grading_started

    output = {
        "schema": "rank-three-dimension20-gldim3-frontier-v1",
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
                "path_gradings": grading_seconds,
                "total": time.perf_counter() - started,
            },
        },
        "hypotheses": {
            "algebra": (
                "finite-dimensional split basic algebra with exactly three "
                "simple modules"
            ),
            "dimension": 20,
            "cartan_determinant": -1,
            "field_scope": "arbitrary field",
            "global_dimension_box": "gldim <= 3",
            "quiver_scope": (
                "Claim 2 makes a finite-global-dimension candidate "
                "loopless; the computation treats the strongly connected "
                "dimension-20 case, while Claims 94 and 104 cover "
                "reducible quivers and lower dimensions"
            ),
        },
        "conventions": {
            "cartan": ("rows are terminal simples and columns are projective sources"),
            "arrows": "arrows[source][target]",
            "layers": ("layers[d-1][target][source] is the degree-d radical layer"),
            "symmetry": ("simultaneous vertex permutations and opposite algebra"),
            "off_diagonal_edge_order": [list(edge) for edge in EDGE_ORDER],
            "grading_path_counts": (
                "support vertex paths, without expanding parallel-arrow "
                "labels"
            ),
        },
        "theory": {
            "arithmetic_screen": (
                "two-sided second-syzygy, J3-capacity, relation-capacity, "
                "Euler, and maximal-projective Loewy constraints"
            ),
            "terminal_tail": (
                "the terminal injection Q3 -> JQ2 restricts to "
                "JQ3 -> J^2Q2; the coordinatewise least second Betti row "
                "maximizes every composition slack"
            ),
            "support_completeness": (
                "a path that can survive has every contiguous subpath of "
                "length at least two in a positive J^2 corner and is "
                "therefore included; unsupported paths and all paths of "
                "length at least 18 are individually zero"
            ),
            "positive_grading": (
                "the recorded strictly positive edge-type weights equalize "
                "all included paths in each endpoint corner, so every "
                "relation ideal is weight-homogeneous, its radical is the "
                "positive part, and Claim 10 forces Cartan determinant one "
                "at finite global dimension"
            ),
            "field_scope": (
                "all stages use integer dimensions and support only; no "
                "coefficient-field enumeration occurs"
            ),
        },
        "pair_census": pairs.census_dict(),
        "profile_census": profiles.census_dict(),
        "old_survivor_arrow_count_distribution": {
            str(count): multiplicity
            for count, multiplicity in sorted(arrow_distribution.items())
        },
        "terminal_tail_census": {
            "status_counts": dict(terminal_statuses),
            "failed_simple_counts": {
                str(simple): count for simple, count in sorted(failed_simples.items())
            },
            "profiles_entering": len(profiles.surviving_profiles),
            "profiles_surviving": len(terminal_survivors),
            "surviving_pair_orbits": len(survivors_by_pair),
        },
        "old_screen_survivor_profiles": terminal_rows,
        "terminal_survivor_forced_gradings": grading_rows,
        "final_survivor_profile_orbits": 0,
        "conclusion": (
            "Every split-basic exactly-three-simple determinant-minus-one "
            "algebra of dimension at most 20 has global dimension greater "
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
                "grading_pair_signatures": [
                    {
                        "arrows": row["off_diagonal_arrow_signature"],
                        "profiles": row["terminal_survivor_profile_orbits"],
                        "weight": row["support_forced_grading"][
                            "positive_integral_weight"
                        ],
                    }
                    for row in grading_rows
                ],
                "final_survivor_profile_orbits": 0,
                "runtime_seconds": output["run"]["runtime_seconds"],
            },
            indent=2,
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
