#!/usr/bin/env python3
"""Close the rank-three dimension-24 gldim-three frontier by pair relay."""

from __future__ import annotations

import argparse
import collections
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
)
from lib.cartan_search.rank_three_frontier import (  # noqa: E402
    rank_three_gldim_three_pair_frontier,
)


EXPECTED_PAIR_CENSUS = {
    "dimension": 24,
    "cartan_compositions": 4_292_145,
    "det_minus_one_labeled_cartans": 22_092,
    "strongly_connected_labeled_pairs": 7_975_206,
    "nonnegative_syzygy_labeled_pairs": 2_497_956,
    "j3_capacity_labeled_pairs": 2_246_208,
    "pair_frontier_cartan_orbits": 1_048,
    "pair_orbits": 187_454,
    "pair_orbit_size_distribution": {"6": 540, "12": 186_914},
}
EXPECTED_PAIR_RELAY_STATUSES = {
    "left_betti_capacity": 172_043,
    "left_q2_relay_p01": 69,
    "left_terminal_p01": 15_253,
    "right_betti_capacity": 56,
    "right_terminal_p01": 33,
}


def matrix_rows(matrix):
    return [list(row) for row in matrix]


def pair_row(pair):
    cartan, arrows = pair
    return {
        "cartan": matrix_rows(cartan),
        "arrows": matrix_rows(arrows),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    started_at = datetime.now().astimezone().isoformat(timespec="seconds")
    total_started = time.perf_counter()

    pair_started = time.perf_counter()
    pair_frontier = rank_three_gldim_three_pair_frontier(24)
    pair_seconds = time.perf_counter() - pair_started
    pair_census = pair_frontier.census_dict()
    if pair_census != EXPECTED_PAIR_CENSUS:
        raise RuntimeError("the exact dimension-24 pair census changed")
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

    relay_started = time.perf_counter()
    relay_statuses = collections.Counter()
    relay_survivors = []
    for pair in pair_frontier.representatives:
        screen = gldim_three_pair_relay_profile_screen(*pair)
        relay_statuses[screen.status] += 1
        if screen.not_excluded:
            relay_survivors.append(
                {
                    **pair_row(pair),
                    "pair_relay_screen": screen.to_dict(),
                }
            )
    relay_seconds = time.perf_counter() - relay_started
    relay_status_dict = dict(sorted(relay_statuses.items()))
    if relay_status_dict != EXPECTED_PAIR_RELAY_STATUSES:
        raise RuntimeError("the dimension-24 pair-relay partition changed")
    if relay_survivors:
        raise RuntimeError("a dimension-24 gldim-three pair survives")

    output = {
        "schema": "rank-three-dimension24-gldim3-pair-relay-v1",
        "scope": {
            "rank": 3,
            "dimension": 24,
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
            "pair_relay_seconds": relay_seconds,
            "total_seconds": time.perf_counter() - total_started,
            "max_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            "nondeterminism": "none in mathematical output or ordering",
        },
        "pair_census": pair_census,
        "pair_relay_status_counts": relay_status_dict,
        "pair_relay_survivors": [],
        "conclusion": (
            "every split-basic exactly-three-simple algebra over an "
            "arbitrary field with dimension at most 24 and determinant -1 "
            "has global dimension greater than three"
        ),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "stage": "complete",
                "pair_census": pair_census,
                "pair_relay_status_counts": relay_status_dict,
                "run": output["run"],
            }
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
