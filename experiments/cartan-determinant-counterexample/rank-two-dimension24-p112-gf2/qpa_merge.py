#!/usr/bin/env python3
"""Merge a complete set of bounded-QPA P112 shards."""

from __future__ import annotations

import argparse
import collections
import json
import shlex
import sys
import time
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--orbits", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--shards", required=True, type=Path, nargs="+")
    args = parser.parse_args()

    started = time.perf_counter()
    orbit_source = json.loads(args.orbits.read_text())
    shards = [json.loads(path.read_text()) for path in args.shards]
    homogeneous_orbit = int(orbit_source["homogeneous_orbit"])
    shard_count = len(shards)
    if shard_count == 0:
        raise RuntimeError("no shards supplied")
    if {
        int(shard["homogeneous_orbit"]) for shard in shards
    } != {homogeneous_orbit}:
        raise RuntimeError("shards mix homogeneous orbits")
    if {
        int(shard["shard"]["count"]) for shard in shards
    } != {shard_count}:
        raise RuntimeError("declared shard count does not match inputs")
    if {
        int(shard["shard"]["index"]) for shard in shards
    } != set(range(shard_count)):
        raise RuntimeError("shard indices are not a complete partition")
    if any(
        shard["sources"]["orbits"] != str(args.orbits)
        for shard in shards
    ):
        raise RuntimeError("a shard names another filtered-orbit source")

    rows = [
        row for shard in shards for row in shard["rows"]
    ]
    expected = {
        int(orbit["representative_tail"])
        for orbit in orbit_source["qpa_residual_filtered_orbits"]
    }
    observed = {int(row["representative_tail"]) for row in rows}
    if len(observed) != len(rows) or observed != expected:
        raise RuntimeError("shard rows do not exactly cover residual orbits")

    closures = collections.Counter(row["closure"] for row in rows)
    closure_weights = collections.Counter()
    for row in rows:
        closure_weights[row["closure"]] += int(row["raw_tail_weight"])
    unresolved = {
        key: value
        for key, value in closures.items()
        if key.startswith("candidate_global_dimension_")
    }
    rows.sort(key=lambda row: int(row["filtered_orbit"]))
    output = {
        "schema": "rank-two-dimension24-p112-gf2-bounded-qpa-merge-v1",
        "status": "verified-computationally",
        "complete": True,
        "outcome": (
            "exact_shard_exclusion_for_global_dimension_at_most_5"
            if not unresolved
            else "candidate_global_dimension_at_most_5_present"
        ),
        "homogeneous_orbit": homogeneous_orbit,
        "sources": {
            "orbits": str(args.orbits),
            "shards": [str(path) for path in args.shards],
        },
        "counts": {
            "input_qpa_residual_filtered_orbits": len(expected),
            "input_qpa_residual_raw_tail_weight": orbit_source["counts"][
                "qpa_residual_raw_tail_weight"
            ],
            "checked_qpa_residual_filtered_orbits": len(rows),
            "checked_qpa_residual_raw_tail_weight": sum(
                int(row["raw_tail_weight"]) for row in rows
            ),
            "closure_orbit_distribution": dict(sorted(closures.items())),
            "closure_raw_tail_weight_distribution": dict(
                sorted(closure_weights.items())
            ),
            "unresolved_orbit_distribution": dict(sorted(unresolved.items())),
        },
        "rows": rows,
        "seconds_in_shards": sum(
            float(shard["seconds"]) for shard in shards
        ),
        "merge_seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))


if __name__ == "__main__":
    main()
