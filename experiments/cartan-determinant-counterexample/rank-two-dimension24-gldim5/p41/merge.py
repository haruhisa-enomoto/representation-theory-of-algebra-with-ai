#!/usr/bin/env python3
"""Merge and audit the four D24 P41 QPA shards."""

from __future__ import annotations

import argparse
import collections
import json
import shlex
import sys
from pathlib import Path


EXPECTED_RANGES = [(1, 3), (4, 6), (7, 8), (9, 10)]


def structure_key(row):
    return (
        row["dimension"],
        row["admissible"],
        row["loewy_length"],
        tuple(tuple(values) for values in row["repository_cartan"]),
    )


def structure_row(key, count):
    dimension, admissible, loewy_length, cartan = key
    return {
        "dimension": dimension,
        "admissible": admissible,
        "loewy_length": loewy_length,
        "repository_cartan": [list(row) for row in cartan],
        "count": count,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--direct", required=True, type=Path)
    parser.add_argument("--shard-dir", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    direct = json.loads(args.direct.read_text())
    paths = sorted(args.shard_dir.glob("qpa-shard-*.json"))
    if len(paths) != 4:
        raise RuntimeError(f"expected four QPA shards, found {len(paths)}")
    shards = [json.loads(path.read_text()) for path in paths]
    ranges = [
        (row["orbit_range"]["start"], row["orbit_range"]["stop"])
        for row in shards
    ]
    if ranges != EXPECTED_RANGES:
        raise RuntimeError("the P41 QPA shard ranges changed")

    structures = collections.Counter()
    orbit_rows = []
    for shard in shards:
        for row in shard["counts"]["structure_distribution"]:
            structures[structure_key(row)] += int(row["count"])
        orbit_rows.extend(shard["rows"])
    if [row["homogeneous_orbit"] for row in orbit_rows] != list(
        range(1, 11)
    ):
        raise RuntimeError("the P41 homogeneous orbits are not exhaustive")
    checked = sum(int(row["checked_tail_classes"]) for row in orbit_rows)
    if checked != direct["counts"]["tail_gauge_cover_classes"]:
        raise RuntimeError("the P41 QPA cover count changed")

    output = {
        "schema": "rank-two-dimension24-p41-gf2-qpa-audit-v1",
        "status": "verified-computationally",
        "scope": "all complete D24 P41 filtered-tail classes",
        "source": str(args.direct),
        "engine": shards[0]["engine"],
        "shards": [
            {
                "shard_artifact": path.name,
                "orbit_range": shard["orbit_range"],
                "checked_tail_classes": shard["counts"][
                    "checked_tail_classes"
                ],
                "runtime_seconds": shard["runtime_seconds"],
            }
            for path, shard in zip(paths, shards, strict=True)
        ],
        "counts": {
            "checked_tail_classes": checked,
            "structure_distribution": [
                structure_row(key, count)
                for key, count in sorted(
                    structures.items(),
                    key=lambda item: str(item[0]),
                )
            ],
            "direct_exclusive_categories": direct["counts"][
                "exclusive_categories"
            ],
        },
        "orbit_rows": orbit_rows,
        "runtime": {
            "sum_shard_seconds": sum(
                float(shard["runtime_seconds"]) for shard in shards
            ),
            "max_shard_seconds": max(
                float(shard["runtime_seconds"]) for shard in shards
            ),
        },
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))


if __name__ == "__main__":
    main()
