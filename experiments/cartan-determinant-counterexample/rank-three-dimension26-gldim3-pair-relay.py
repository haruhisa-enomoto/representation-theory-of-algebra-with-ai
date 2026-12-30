#!/usr/bin/env python3
"""Close the rank-three dimension-26 gldim-three frontier by relays."""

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
    "dimension": 26,
    "cartan_compositions": 7_888_725,
    "det_minus_one_labeled_cartans": 37_410,
    "strongly_connected_labeled_pairs": 20_312_514,
    "nonnegative_syzygy_labeled_pairs": 6_625_812,
    "j3_capacity_labeled_pairs": 6_108_918,
    "pair_frontier_cartan_orbits": 1_937,
    "pair_orbits": 510_609,
    "pair_orbit_size_distribution": {"6": 3_065, "12": 507_544},
}
EXPECTED_PAIR_RELAY_STATUSES = {
    "left_betti_capacity": 468_800,
    "left_q2_relay_p01": 451,
    "left_terminal_p01": 40_817,
    "not_excluded": 46,
    "right_betti_capacity": 194,
    "right_q2_relay_p01": 73,
    "right_terminal_p01": 228,
}
EXPECTED_PROFILE_CENSUS = {
    "pair_representatives": 46,
    "fixed_pair_profile_occurrences": 58_691,
    "fixed_pair_status_counts": {
        "left_betti_capacity": 14_665,
        "left_maximal_loewy": 43_524,
        "not_excluded": 282,
        "right_maximal_loewy": 220,
    },
    "labeled_profile_checksum": 700_512,
    "profile_orbits": 58_453,
    "profile_orbit_size_distribution": {"6": 154, "12": 58_299},
    "survivor_profile_orbits": 278,
    "survivor_pair_orbits": 30,
}
EXPECTED_PROFILE_RELAY_STATUSES = {
    "left_q2_peirce_injection": 34,
    "left_terminal_all_depth": 234,
    "right_q2_peirce_injection": 10,
}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    started_at = datetime.now().astimezone().isoformat(timespec="seconds")
    total_started = time.perf_counter()

    pair_started = time.perf_counter()
    pair_frontier = rank_three_gldim_three_pair_frontier(26)
    pair_seconds = time.perf_counter() - pair_started
    pair_census = pair_frontier.census_dict()
    if pair_census != EXPECTED_PAIR_CENSUS:
        raise RuntimeError("the exact dimension-26 pair census changed")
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
    for pair in pair_frontier.representatives:
        screen = gldim_three_pair_relay_profile_screen(*pair)
        pair_relay_statuses[screen.status] += 1
        if screen.not_excluded:
            pair_survivors.append(pair)
    pair_relay_seconds = time.perf_counter() - pair_relay_started
    pair_relay_status_dict = dict(sorted(pair_relay_statuses.items()))
    if pair_relay_status_dict != EXPECTED_PAIR_RELAY_STATUSES:
        raise RuntimeError("the dimension-26 pair-relay partition changed")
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
        raise RuntimeError("the exact dimension-26 profile census changed")

    profile_relay_started = time.perf_counter()
    profile_relay_statuses = collections.Counter()
    terminal_relay_survivors = 0
    for profile in profile_frontier.surviving_profiles:
        screen = gldim_three_terminal_relay_profile_screen(*profile)
        profile_relay_statuses[screen.status] += 1
        terminal_relay_survivors += int(screen.not_excluded)
    profile_relay_seconds = time.perf_counter() - profile_relay_started
    profile_relay_status_dict = dict(sorted(profile_relay_statuses.items()))
    if profile_relay_status_dict != EXPECTED_PROFILE_RELAY_STATUSES:
        raise RuntimeError("the dimension-26 profile-relay partition changed")
    if terminal_relay_survivors:
        raise RuntimeError("a dimension-26 gldim-three profile survives")

    output = {
        "schema": "rank-three-dimension26-gldim3-pair-relay-v1",
        "status": "verified-computationally",
        "scope": {
            "rank": 3,
            "dimension": 26,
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
            "profile_relay_seconds": profile_relay_seconds,
            "total_seconds": time.perf_counter() - total_started,
            "max_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            "nondeterminism": "none in mathematical output or ordering",
        },
        "pair_census": pair_census,
        "pair_relay_status_counts": pair_relay_status_dict,
        "pair_relay_survivor_count": len(pair_survivors),
        "pair_relay_survivors": pair_survivors,
        "profile_census": profile_census,
        "profile_relay_status_counts": profile_relay_status_dict,
        "terminal_relay_survivor_count": 0,
        "terminal_relay_survivors": [],
        "conclusion": (
            "every split-basic exactly-three-simple algebra over an "
            "arbitrary field with dimension at most 26 and determinant -1 "
            "has global dimension greater than three"
        ),
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "rank-three-dimension26-gldim3-pair-relay.py "
            f"--output {args.output}"
        ),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "stage": "complete",
                "pair_census": pair_census,
                "pair_relay_status_counts": pair_relay_status_dict,
                "pair_survivors": len(pair_survivors),
                "targeted_profile_census": profile_census,
                "profile_relay_status_counts": profile_relay_status_dict,
                "terminal_relay_survivors": 0,
                "run": output["run"],
            }
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
