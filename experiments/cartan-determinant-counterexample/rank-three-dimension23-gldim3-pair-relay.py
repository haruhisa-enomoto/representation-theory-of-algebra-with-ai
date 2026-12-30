#!/usr/bin/env python3
"""Close the rank-three dimension-23 gldim-three frontier by pair relay."""

from __future__ import annotations

import argparse
import collections
import gc
import json
import platform
import resource
import sys
import time
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_search import (  # noqa: E402
    gldim_three_pair_relay_profile_screen,
    gldim_three_terminal_relay_profile_screen,
)
from lib.cartan_search.rank_three_frontier import (  # noqa: E402
    rank_three_gldim_three_pair_frontier,
    rank_three_gldim_three_profile_frontier,
)


EXPECTED_PAIR_CENSUS = {
    "dimension": 23,
    "cartan_compositions": 3_108_105,
    "det_minus_one_labeled_cartans": 25_917,
    "strongly_connected_labeled_pairs": 7_912_806,
    "nonnegative_syzygy_labeled_pairs": 2_395_623,
    "j3_capacity_labeled_pairs": 2_081_139,
    "pair_frontier_cartan_orbits": 1_301,
    "pair_orbits": 173_750,
    "pair_orbit_size_distribution": {"3": 5, "6": 636, "12": 173_109},
}
EXPECTED_PAIR_RELAY_STATUSES = {
    "left_betti_capacity": 161_393,
    "left_q2_relay_p01": 408,
    "left_terminal_p01": 11_843,
    "not_excluded": 7,
    "right_betti_capacity": 63,
    "right_q2_relay_p01": 22,
    "right_terminal_p01": 14,
}
EXPECTED_PROFILE_CENSUS = {
    "pair_representatives": 7,
    "fixed_pair_profile_occurrences": 32,
    "fixed_pair_status_counts": {
        "left_betti_capacity": 1,
        "left_maximal_loewy": 11,
        "not_excluded": 19,
        "right_maximal_loewy": 1,
    },
    "labeled_profile_checksum": 384,
    "profile_orbits": 32,
    "profile_orbit_size_distribution": {"12": 32},
    "survivor_profile_orbits": 19,
    "survivor_pair_orbits": 6,
}
EXPECTED_PROFILE_RELAY_STATUSES = {
    "left_q2_peirce_injection": 12,
    "left_terminal_all_depth": 7,
}


def matrix_rows(matrix):
    return [list(row) for row in matrix]


def pair_row(pair):
    cartan, arrows = pair
    return {
        "cartan": matrix_rows(cartan),
        "arrows": matrix_rows(arrows),
    }


def profile_row(profile):
    cartan, arrows, layers = profile
    return {
        **pair_row((cartan, arrows)),
        "layers": [matrix_rows(layer) for layer in layers],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    started_at = datetime.now().astimezone().isoformat(timespec="seconds")
    total_started = time.perf_counter()

    pair_started = time.perf_counter()
    pair_frontier = rank_three_gldim_three_pair_frontier(23)
    pair_seconds = time.perf_counter() - pair_started
    pair_census = pair_frontier.census_dict()
    if pair_census != EXPECTED_PAIR_CENSUS:
        raise RuntimeError("the exact dimension-23 pair census changed")
    print(
        json.dumps(
            {
                "stage": "pair_frontier",
                "pair_orbits": pair_census["pair_orbits"],
                "runtime_seconds": pair_seconds,
            }
        ),
        flush=True,
    )

    pair_relay_started = time.perf_counter()
    pair_relay_statuses = collections.Counter()
    pair_survivors = []
    pair_survivor_rows = []
    for pair in pair_frontier.representatives:
        screen = gldim_three_pair_relay_profile_screen(*pair)
        pair_relay_statuses[screen.status] += 1
        if screen.not_excluded:
            pair_survivors.append(pair)
            pair_survivor_rows.append(
                {
                    **pair_row(pair),
                    "pair_relay_screen": screen.to_dict(),
                }
            )
    pair_relay_seconds = time.perf_counter() - pair_relay_started
    pair_relay_status_dict = dict(sorted(pair_relay_statuses.items()))
    if pair_relay_status_dict != EXPECTED_PAIR_RELAY_STATUSES:
        raise RuntimeError("the dimension-23 pair-relay partition changed")
    if len(pair_survivors) != 7:
        raise RuntimeError("the dimension-23 pair survivor set changed")
    del pair_frontier
    gc.collect()
    print(
        json.dumps(
            {
                "stage": "pair_relay",
                "status_counts": pair_relay_status_dict,
                "survivors": len(pair_survivors),
                "runtime_seconds": pair_relay_seconds,
            }
        ),
        flush=True,
    )

    profile_started = time.perf_counter()
    profile_frontier = rank_three_gldim_three_profile_frontier(
        tuple(pair_survivors)
    )
    profile_seconds = time.perf_counter() - profile_started
    profile_census = profile_frontier.census_dict()
    if profile_census != EXPECTED_PROFILE_CENSUS:
        raise RuntimeError("the targeted dimension-23 profile census changed")

    relay_started = time.perf_counter()
    relay_statuses = collections.Counter()
    relay_rows = []
    relay_survivors = []
    for profile in profile_frontier.surviving_profiles:
        screen = gldim_three_terminal_relay_profile_screen(*profile)
        relay_statuses[screen.status] += 1
        row = {
            **profile_row(profile),
            "terminal_relay_screen": screen.to_dict(),
        }
        relay_rows.append(row)
        if screen.not_excluded:
            relay_survivors.append(row)
    relay_seconds = time.perf_counter() - relay_started
    relay_status_dict = dict(sorted(relay_statuses.items()))
    if relay_status_dict != EXPECTED_PROFILE_RELAY_STATUSES:
        raise RuntimeError("the dimension-23 profile-relay partition changed")
    if relay_survivors:
        raise RuntimeError("a dimension-23 gldim-three profile survives")

    output = {
        "schema": "rank-three-dimension23-gldim3-pair-relay-v1",
        "scope": {
            "rank": 3,
            "dimension": 23,
            "determinant": -1,
            "split_basic": True,
            "field": "arbitrary",
            "global_dimension_box": "gldim <= 3",
            "pair_scope": "loopless strongly connected Cartan/arrow pairs",
            "symmetry": "six vertex permutations times opposition",
        },
        "run": {
            "started_at": started_at,
            "python": platform.python_version(),
            "pair_frontier_seconds": pair_seconds,
            "pair_relay_seconds": pair_relay_seconds,
            "targeted_profile_seconds": profile_seconds,
            "profile_relay_seconds": relay_seconds,
            "total_seconds": time.perf_counter() - total_started,
            "max_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            "nondeterminism": "none in mathematical output or ordering",
        },
        "pair_census": pair_census,
        "pair_relay_status_counts": pair_relay_status_dict,
        "pair_relay_survivors": pair_survivor_rows,
        "targeted_profile_census": profile_census,
        "profile_relay_status_counts": relay_status_dict,
        "old_screen_survivors": relay_rows,
        "terminal_relay_survivors": [],
        "conclusion": (
            "every split-basic exactly-three-simple algebra over an "
            "arbitrary field with dimension at most 23 and determinant -1 "
            "has global dimension greater than three"
        ),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "stage": "complete",
                "pair_census": pair_census,
                "pair_relay_status_counts": pair_relay_status_dict,
                "targeted_profile_census": profile_census,
                "profile_relay_status_counts": relay_status_dict,
                "run": output["run"],
            }
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
