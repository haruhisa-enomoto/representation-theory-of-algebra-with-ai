#!/usr/bin/env python3
"""Merge and audit disjoint D23 P25 GF(2) census shards."""

from __future__ import annotations

import argparse
import collections
import json
import shlex
import sys
from pathlib import Path


EXPECTED_ORBITS = 1_387
EXPECTED_RAW_WEIGHT = 834_939
EXPECTED_COVER = 25_203
EXPECTED_SHARDS = 20


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shard-dir", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    paths = sorted(args.shard_dir.glob("census-shard-*.json"))
    if len(paths) != EXPECTED_SHARDS:
        raise RuntimeError(f"expected 20 shards, found {len(paths)}")
    shards = [json.loads(path.read_text()) for path in paths]
    ranges = [
        (row["orbit_range"]["start"], row["orbit_range"]["stop"])
        for row in shards
    ]
    expected_start = 1
    for start, stop in ranges:
        if start != expected_start or stop < start:
            raise RuntimeError("P25 shard ranges overlap or leave a gap")
        expected_start = stop + 1
    if expected_start != EXPECTED_ORBITS + 1:
        raise RuntimeError("P25 shard ranges do not end at orbit 1387")

    orbit_rows = sorted(
        (
            row
            for shard in shards
            for row in shard["orbit_rows"]
        ),
        key=lambda row: row["homogeneous_orbit"],
    )
    if [row["homogeneous_orbit"] for row in orbit_rows] != list(
        range(1, EXPECTED_ORBITS + 1)
    ):
        raise RuntimeError("P25 merged orbit rows are incomplete")
    residual_rows = sorted(
        (
            row
            for shard in shards
            for row in shard["residual_rows"]
        ),
        key=lambda row: (
            row["homogeneous_orbit"],
            row["cover_index"],
        ),
    )
    dimensions = collections.Counter()
    categories = collections.Counter()
    for shard in shards:
        dimensions.update(
            {
                int(key): int(value)
                for key, value in shard["counts"][
                    "quotient_dimension_distribution"
                ].items()
            }
        )
        categories.update(shard["counts"]["exclusive_categories"])

    raw_weight = sum(
        shard["counts"]["raw_homogeneous_flag_weight"]
        for shard in shards
    )
    cover = sum(
        shard["counts"]["tail_gauge_cover_classes"]
        for shard in shards
    )
    if (
        raw_weight != EXPECTED_RAW_WEIGHT
        or len(orbit_rows) != EXPECTED_ORBITS
        or cover != EXPECTED_COVER
        or dimensions != {23: EXPECTED_COVER}
        or sum(categories.values()) != EXPECTED_COVER
        or len(residual_rows) != categories["qpa_residual"]
    ):
        raise RuntimeError("P25 merged census arithmetic failed")

    output = {
        "schema": "rank-two-dimension23-p25-gf2-census-v1",
        "status": "verified-computationally",
        "command": "uv run python "
        + " ".join(shlex.quote(part) for part in sys.argv),
        "scope": (
            "all filtered tail-gauge classes over all 1387 exact P25 "
            "homogeneous GF(2) arrow-change orbits"
        ),
        "source": shards[0]["source"],
        "software": shards[0]["software"],
        "conventions": shards[0]["conventions"],
        "shards": [
            {
                "path": str(path),
                "orbit_range": shard["orbit_range"],
                "cover_classes": shard["counts"][
                    "tail_gauge_cover_classes"
                ],
                "seconds": shard["seconds"],
            }
            for path, shard in zip(paths, shards, strict=True)
        ],
        "counts": {
            "raw_homogeneous_flags": raw_weight,
            "homogeneous_orbits": len(orbit_rows),
            "tail_gauge_cover_classes": cover,
            "quotient_dimension_distribution": {
                str(key): value
                for key, value in sorted(dimensions.items())
            },
            "flat_gauge_classes": sum(categories.values()),
            "exclusive_categories": dict(sorted(categories.items())),
            "qpa_residual_gauge_classes": len(residual_rows),
        },
        "residual_rows": residual_rows,
        "orbit_rows": orbit_rows,
        "timing": {
            "sum_shard_seconds": sum(
                float(shard["seconds"]) for shard in shards
            ),
            "max_shard_seconds": max(
                float(shard["seconds"]) for shard in shards
            ),
        },
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))


if __name__ == "__main__":
    main()
