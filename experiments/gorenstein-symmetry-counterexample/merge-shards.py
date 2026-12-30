#!/usr/bin/env python3
"""Merge sharded stratum outputs into one data file with summed counters.

All shards must come from the same program, quiver, field, engine, bound,
and cap; the shard key is replaced by the number of merged shards.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

CONSISTENT_KEYS = [
    "schema",
    "quiver",
    "field",
    "engine",
    "syzygy_bound",
    "syzygy_dimension_cap",
    "ideal_class",
    "opposite_folding",
]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("shards", type=Path, nargs="+")
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args()

    loaded = [json.loads(path.read_text()) for path in arguments.shards]
    merged = dict(loaded[0])
    for other in loaded[1:]:
        for key in CONSISTENT_KEYS:
            if other.get(key) != merged.get(key):
                raise SystemExit(
                    f"shard mismatch on {key}: "
                    f"{other.get(key)!r} vs {merged.get(key)!r}"
                )
    merged.pop("shard", None)
    merged["shards_merged"] = len(loaded)
    merged["rows"] = [row for shard in loaded for row in shard["rows"]]
    counters = {}
    for shard in loaded:
        for key, value in shard["counters"].items():
            counters[key] = counters.get(key, 0) + value
    merged["counters"] = dict(sorted(counters.items()))
    merged["candidates"] = [
        candidate for shard in loaded for candidate in shard.get("candidates", [])
    ]
    values = {}
    for shard in loaded:
        for key, count in shard.get("gorenstein_value_distribution", {}).items():
            values[key] = values.get(key, 0) + count
    merged["gorenstein_value_distribution"] = dict(sorted(values.items()))
    merged["elapsed_seconds"] = round(
        sum(shard["elapsed_seconds"] for shard in loaded), 2
    )
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(json.dumps(merged, indent=1))
    print(
        f"{merged['quiver']}: {len(merged['rows'])} rows, "
        f"{merged['counters']}, {len(merged['candidates'])} candidates"
    )


if __name__ == "__main__":
    main()
