#!/usr/bin/env python3
"""Exact dimension-31 rank-three pair census and terminal relay screen."""

from __future__ import annotations

import argparse
import collections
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
)
from lib.cartan_search.rank_three_frontier import (  # noqa: E402
    rank_three_gldim_three_pair_frontier,
)


DIMENSION = 31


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
    statuses: collections.Counter[str] = collections.Counter()
    survivors = []
    for pair in pair_frontier.representatives:
        screen = gldim_three_pair_relay_profile_screen(*pair)
        statuses[screen.status] += 1
        if screen.not_excluded:
            survivors.append(pair)
    relay_seconds = time.perf_counter() - started

    output = {
        "schema": "rank-three-dimension31-gldim3-pair-relay-v1",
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
            "implementation": platform.python_implementation(),
            "engine": "repository maintained lib.cartan_search API",
        },
        "pair_census": pair_census,
        "pair_relay_status_counts": dict(sorted(statuses.items())),
        "pair_relay_survivor_count": len(survivors),
        "pair_relay_survivors": survivors,
        "timings": {
            "pair_frontier_seconds": pair_seconds,
            "pair_relay_seconds": relay_seconds,
            "total_seconds": time.perf_counter() - total_started,
        },
        "conclusion": (
            "the exact arbitrary-field dimension-31 pair frontier is "
            "reduced to the recorded pair-relay survivors"
        ),
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "stage": "complete",
                "statuses": output["pair_relay_status_counts"],
                "survivors": len(survivors),
                "seconds": output["timings"]["total_seconds"],
            }
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
