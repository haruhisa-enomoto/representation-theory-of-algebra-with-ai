#!/usr/bin/env python3
"""Merge only complete per-orbit P22 QPA chunks."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--orbit-dir", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--require-all", action="store_true")
    args = parser.parse_args()

    census = json.loads(args.census.read_text())
    expected = {
        orbit: [
            row["tail"]
            for row in census["residual_rows"]
            if row["homogeneous_orbit"] == orbit
        ]
        for orbit in range(1, 42)
    }
    complete = {}
    partial = {}
    missing = []
    for orbit in range(1, 42):
        path = args.orbit_dir / f"orbit-{orbit:02d}.json"
        if not path.exists():
            missing.append(orbit)
            continue
        data = json.loads(path.read_text())
        if (
            data["schema"]
            not in {
                "rank2-d20-p22-gf2-qpa-orbit-v1",
                "scratch-rank2-d20-p22-gf2-qpa-orbit-v1",
            }
            or data["homogeneous_orbit"] != orbit
            or data["input_residual_tails"] != expected[orbit]
        ):
            raise RuntimeError(f"orbit {orbit} checkpoint is incompatible")
        if data["complete_orbit_run"]:
            if [row["tail"] for row in data["rows"]] != expected[orbit]:
                raise RuntimeError(f"orbit {orbit} complete rows changed")
            complete[orbit] = data
        else:
            partial[orbit] = data["counts"]

    if args.require_all and (partial or missing):
        raise RuntimeError(
            f"incomplete QPA cover: partial={sorted(partial)}, "
            f"missing={missing}"
        )

    rows = [
        row
        for orbit in sorted(complete)
        for row in complete[orbit]["rows"]
    ]
    closures = Counter(row["closure"] for row in rows)
    keys = {
        (row["homogeneous_orbit"], row["tail"])
        for row in rows
    }
    if len(keys) != len(rows):
        raise RuntimeError("complete orbit chunks contain duplicate cases")
    complete_chunks = [complete[orbit] for orbit in sorted(complete)]
    software = {
        json.dumps(chunk["software"], sort_keys=True)
        for chunk in complete_chunks
    }
    conventions = {
        json.dumps(chunk["conventions"], sort_keys=True)
        for chunk in complete_chunks
    }
    if len(software) > 1 or len(conventions) > 1:
        raise RuntimeError("complete orbit chunks use inconsistent metadata")

    output = {
        "schema": "rank2-d20-p22-gf2-qpa-complete-orbit-merge-v1",
        "status": "verified-computationally",
        "scope": (
            "only complete per-homogeneous-orbit QPA chunks from the exact "
            "2,003-presentation P22 GF(2) residual cover"
        ),
        "software": (
            complete_chunks[0]["software"] if complete_chunks else None
        ),
        "conventions": (
            complete_chunks[0]["conventions"] if complete_chunks else None
        ),
        "all_41_orbits_complete": len(complete) == 41,
        "counts": {
            "complete_orbits": len(complete),
            "complete_orbit_indices": sorted(complete),
            "complete_raw_presentations": len(rows),
            "closure_distribution": dict(sorted(closures.items())),
            "unresolved_complete_raw_presentations": closures[
                "global_dimension_at_most_5_candidate"
            ],
            "partial_orbits_ignored": len(partial),
            "missing_orbits": len(missing),
            "remaining_raw_presentations_outside_complete_orbits": (
                2_003 - len(rows)
            ),
        },
        "partial_orbits_ignored": {
            str(key): value for key, value in sorted(partial.items())
        },
        "missing_orbit_indices": missing,
        "rows": rows,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))


if __name__ == "__main__":
    main()
