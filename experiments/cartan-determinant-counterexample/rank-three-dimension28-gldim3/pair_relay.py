#!/usr/bin/env python3
"""Dimension-28 rank-three gldim-three pair/profile relay census."""

from __future__ import annotations

import argparse
import collections
import gc
import json
import platform
import shlex
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_search import (  # noqa: E402
    gldim_three_pair_relay_profile_screen,
    gldim_three_terminal_relay_profile_screen,
)
from lib.cartan_search.rank_three_frontier import (  # noqa: E402
    rank_three_gldim_three_pair_frontier,
    rank_three_gldim_three_profile_frontier,
)


DIMENSION = 28


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    total_started = time.perf_counter()

    started = time.perf_counter()
    pair_frontier = rank_three_gldim_three_pair_frontier(DIMENSION)
    pair_seconds = time.perf_counter() - started
    pair_census = pair_frontier.census_dict()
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
    del pair_frontier
    gc.collect()
    print(
        json.dumps(
            {
                "stage": "pair_relay",
                "statuses": dict(sorted(pair_statuses.items())),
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

    output = {
        "schema": "rank-three-dimension28-gldim3-pair-relay-v1",
        "status": "verified-computationally",
        "scope": {
            "rank": 3,
            "dimension": DIMENSION,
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
        "pair_relay_status_counts": dict(sorted(pair_statuses.items())),
        "pair_relay_survivor_count": len(pair_survivors),
        "pair_relay_survivors": pair_survivors,
        "profile_census": profile_census,
        "profile_relay_status_counts": dict(sorted(profile_statuses.items())),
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
            "the exact arbitrary-field dimension-28 gldim-at-most-three "
            "frontier is reduced to the recorded terminal radical-layer "
            "profiles"
        ),
        "command": "uv run python " + shlex.join(sys.argv),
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
