#!/usr/bin/env python3
"""Reduce the rank-three dimension-27 gldim-three frontier by relays."""

from __future__ import annotations

import argparse
import collections
import gc
import json
import platform
import sys
import time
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
    "dimension": 27,
    "cartan_compositions": 10_518_300,
    "det_minus_one_labeled_cartans": 52_695,
    "strongly_connected_labeled_pairs": 35_424_330,
    "nonnegative_syzygy_labeled_pairs": 11_978_334,
    "j3_capacity_labeled_pairs": 11_144_241,
    "pair_frontier_cartan_orbits": 2_872,
    "pair_orbits": 929_414,
    "pair_orbit_size_distribution": {
        "3": 9,
        "6": 1_441,
        "12": 927_964,
    },
}
EXPECTED_PAIR_STATUSES = {
    "left_betti_capacity": 845_407,
    "left_q2_relay_p01": 1_620,
    "left_terminal_p01": 80_924,
    "not_excluded": 125,
    "right_betti_capacity": 548,
    "right_q2_relay_p01": 211,
    "right_terminal_p01": 579,
}
EXPECTED_PROFILE_CENSUS = {
    "pair_representatives": 125,
    "fixed_pair_profile_occurrences": 37_137,
    "fixed_pair_status_counts": {
        "left_betti_capacity": 5_352,
        "left_maximal_loewy": 28_243,
        "not_excluded": 1_776,
        "right_maximal_loewy": 1_766,
    },
    "labeled_profile_checksum": 445_632,
    "profile_orbits": 37_137,
    "profile_orbit_size_distribution": {"6": 2, "12": 37_135},
    "survivor_profile_orbits": 1_776,
    "survivor_pair_orbits": 107,
}
EXPECTED_PROFILE_STATUSES = {
    "left_q2_peirce_injection": 766,
    "left_terminal_all_depth": 965,
    "not_excluded": 9,
    "right_q2_peirce_injection": 16,
    "right_terminal_all_depth": 20,
}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    total_started = time.perf_counter()

    started = time.perf_counter()
    pair_frontier = rank_three_gldim_three_pair_frontier(27)
    pair_seconds = time.perf_counter() - started
    pair_census = pair_frontier.census_dict()
    if pair_census != EXPECTED_PAIR_CENSUS:
        raise RuntimeError("the exact dimension-27 pair census changed")
    print(
        json.dumps(
            {
                "stage": "pair_frontier",
                "pair_orbits": pair_census["pair_orbits"],
                "seconds": pair_seconds,
            }
        ),
        flush=True,
    )

    started = time.perf_counter()
    pair_statuses: collections.Counter[str] = collections.Counter()
    pair_survivors = []
    for pair in pair_frontier.representatives:
        screen = gldim_three_pair_relay_profile_screen(*pair)
        pair_statuses[screen.status] += 1
        if screen.not_excluded:
            pair_survivors.append(pair)
    pair_relay_seconds = time.perf_counter() - started
    pair_status_counts = dict(sorted(pair_statuses.items()))
    if pair_status_counts != EXPECTED_PAIR_STATUSES:
        raise RuntimeError("the dimension-27 pair-relay partition changed")
    del pair_frontier
    gc.collect()
    print(
        json.dumps(
            {
                "stage": "pair_relay",
                "statuses": pair_status_counts,
                "survivors": len(pair_survivors),
                "seconds": pair_relay_seconds,
            }
        ),
        flush=True,
    )

    started = time.perf_counter()
    profile_frontier = rank_three_gldim_three_profile_frontier(
        tuple(pair_survivors)
    )
    profile_seconds = time.perf_counter() - started
    profile_census = profile_frontier.census_dict()
    if profile_census != EXPECTED_PROFILE_CENSUS:
        raise RuntimeError("the exact dimension-27 profile census changed")
    print(
        json.dumps(
            {
                "stage": "profile_frontier",
                "census": profile_census,
                "seconds": profile_seconds,
            }
        ),
        flush=True,
    )

    started = time.perf_counter()
    profile_statuses: collections.Counter[str] = collections.Counter()
    terminal_survivors = []
    for profile in profile_frontier.surviving_profiles:
        screen = gldim_three_terminal_relay_profile_screen(*profile)
        profile_statuses[screen.status] += 1
        if screen.not_excluded:
            terminal_survivors.append(profile)
    profile_relay_seconds = time.perf_counter() - started
    profile_status_counts = dict(sorted(profile_statuses.items()))
    if profile_status_counts != EXPECTED_PROFILE_STATUSES:
        raise RuntimeError("the dimension-27 terminal partition changed")
    if len(terminal_survivors) != 9:
        raise RuntimeError("the dimension-27 relay residual changed")

    output = {
        "schema": "rank-three-dimension27-gldim3-pair-relay-v1",
        "status": "verified-computationally",
        "scope": {
            "rank": 3,
            "dimension": 27,
            "determinant": -1,
            "split_basic": True,
            "field": "arbitrary",
            "global_dimension_box": "gldim <= 3",
            "pair_scope": "loopless strongly connected Cartan/arrow pairs",
            "symmetry": "six vertex permutations times opposition",
        },
        "software": {
            "python": platform.python_version(),
            "engine": "repository maintained lib.cartan_search API",
        },
        "pair_census": pair_census,
        "pair_relay_status_counts": pair_status_counts,
        "pair_relay_survivor_count": len(pair_survivors),
        "pair_relay_survivors": pair_survivors,
        "profile_census": profile_census,
        "profile_relay_status_counts": profile_status_counts,
        "terminal_relay_survivor_count": len(terminal_survivors),
        "terminal_relay_survivors": terminal_survivors,
        "timings": {
            "pair_frontier_seconds": pair_seconds,
            "pair_relay_seconds": pair_relay_seconds,
            "profile_frontier_seconds": profile_seconds,
            "profile_relay_seconds": profile_relay_seconds,
            "total_seconds": time.perf_counter() - total_started,
        },
        "conclusion": (
            "the exact arbitrary-field dimension-27 gldim-at-most-three "
            "frontier is reduced to nine radical-layer profiles"
        ),
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "rank-three-dimension27-gldim3-pair-relay.py "
            f"--output {args.output}"
        ),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "stage": "complete",
                "profile_statuses": output[
                    "profile_relay_status_counts"
                ],
                "terminal_survivors": len(terminal_survivors),
                "seconds": output["timings"]["total_seconds"],
            }
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
