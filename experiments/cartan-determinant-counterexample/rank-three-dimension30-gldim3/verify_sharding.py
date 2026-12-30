#!/usr/bin/env python3
"""Verify profile-shard additivity against a complete small fixture."""

from __future__ import annotations

import collections
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_search.rank_three_frontier import (  # noqa: E402
    rank_three_gldim_three_pair_frontier,
    rank_three_gldim_three_profile_frontier,
)


def main() -> None:
    pairs = rank_three_gldim_three_pair_frontier(13).representatives
    serial = rank_three_gldim_three_profile_frontier(pairs)
    shards = tuple(
        rank_three_gldim_three_profile_frontier(pairs[index::3])
        for index in range(3)
    )

    if sum(row.pair_representatives for row in shards) != len(pairs):
        raise AssertionError("shards do not cover the pair list")
    for attribute in (
        "fixed_pair_profile_occurrences",
        "labeled_profile_checksum",
        "profile_orbits",
    ):
        if sum(getattr(row, attribute) for row in shards) != getattr(
            serial,
            attribute,
        ):
            raise AssertionError(f"shard sum failed for {attribute}")
    statuses = collections.Counter()
    orbit_sizes = collections.Counter()
    survivors = set()
    for row in shards:
        statuses.update(dict(row.fixed_pair_status_counts))
        orbit_sizes.update(dict(row.profile_orbit_size_distribution))
        survivors.update(row.surviving_profiles)
    if statuses != collections.Counter(dict(serial.fixed_pair_status_counts)):
        raise AssertionError("shard status merge differs from serial")
    if orbit_sizes != collections.Counter(
        dict(serial.profile_orbit_size_distribution)
    ):
        raise AssertionError("shard orbit-size merge differs from serial")
    if survivors != set(serial.surviving_profiles):
        raise AssertionError("shard survivor merge differs from serial")

    print(
        json.dumps(
            {
                "verified": True,
                "fixture_dimension": 13,
                "shards": 3,
                "pairs": len(pairs),
                "profile_orbits": serial.profile_orbits,
                "survivors": len(serial.surviving_profiles),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
