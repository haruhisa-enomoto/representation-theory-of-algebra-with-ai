#!/usr/bin/env python3
"""Run and summarize all 62 exact P96 filtered-action shards."""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import platform
import shlex
import subprocess
import sys
import time
from pathlib import Path


def completed_shard(path: Path, orbit: int) -> bool:
    if not path.exists():
        return False
    try:
        data = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError):
        return False
    return (
        data.get("complete") is True
        and int(data["scope"]["homogeneous_orbit"]) == orbit
    )


def run_shard(
    *,
    driver: Path,
    cost: Path,
    staged: Path,
    structural: Path,
    output_dir: Path,
    orbit: int,
) -> dict[str, object]:
    output = output_dir / f"action-orbit-{orbit:03d}.json"
    log = output_dir / f"action-orbit-{orbit:03d}.log"
    if completed_shard(output, orbit):
        return {"orbit": orbit, "status": "reused", "output": str(output)}
    command = [
        sys.executable,
        str(driver),
        "--cost",
        str(cost),
        "--staged",
        str(staged),
        "--structural",
        str(structural),
        "--orbit",
        str(orbit),
        "--output",
        str(output),
    ]
    started = time.perf_counter()
    with log.open("w") as stream:
        completed = subprocess.run(
            command,
            stdout=stream,
            stderr=subprocess.STDOUT,
            check=False,
        )
    if completed.returncode != 0:
        return {
            "orbit": orbit,
            "status": "failed",
            "returncode": completed.returncode,
            "log": str(log),
            "seconds": time.perf_counter() - started,
        }
    if not completed_shard(output, orbit):
        return {
            "orbit": orbit,
            "status": "invalid-output",
            "log": str(log),
            "seconds": time.perf_counter() - started,
        }
    return {
        "orbit": orbit,
        "status": "computed",
        "output": str(output),
        "seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cost", required=True, type=Path)
    parser.add_argument("--staged", required=True, type=Path)
    parser.add_argument("--structural", required=True, type=Path)
    parser.add_argument("--driver", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--summary", required=True, type=Path)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    if args.workers < 1:
        raise ValueError("workers must be positive")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    started = time.perf_counter()
    jobs = []
    with concurrent.futures.ThreadPoolExecutor(
        max_workers=args.workers
    ) as executor:
        futures = {
            executor.submit(
                run_shard,
                driver=args.driver,
                cost=args.cost,
                staged=args.staged,
                structural=args.structural,
                output_dir=args.output_dir,
                orbit=orbit,
            ): orbit
            for orbit in range(1, 63)
        }
        for future in concurrent.futures.as_completed(futures):
            row = future.result()
            jobs.append(row)
            print(json.dumps(row), flush=True)
    jobs.sort(key=lambda row: int(row["orbit"]))
    failed = [
        row
        for row in jobs
        if row["status"] not in {"computed", "reused"}
    ]
    if failed:
        raise RuntimeError(f"{len(failed)} action shards failed: {failed}")

    shards = []
    for orbit in range(1, 63):
        path = args.output_dir / f"action-orbit-{orbit:03d}.json"
        shard = json.loads(path.read_text())
        if not completed_shard(path, orbit):
            raise RuntimeError(f"incomplete action shard: {path}")
        shards.append(shard)

    count_keys = (
        "exact_target_raw_tails",
        "equal_ideal_classes",
        "filtered_isomorphism_orbits",
        "structurally_closed_filtered_orbits",
        "qpa_residual_filtered_orbits",
        "qpa_residual_raw_tail_weight",
    )
    totals = {
        key: sum(int(shard["counts"][key]) for shard in shards)
        for key in count_keys
    }
    summary = {
        "schema": "rank-two-dimension25-p96-gf2-action-summary-v1",
        "status": "verified-computationally",
        "complete": True,
        "scope": {
            "label": "D25-S15-(3,2)-P96",
            "field": "GF(2)",
            "homogeneous_orbits": 62,
        },
        "sources": {
            "cost": str(args.cost),
            "staged": str(args.staged),
            "structural": str(args.structural),
            "action_driver": str(args.driver),
            "shard_directory": str(args.output_dir),
        },
        "counts": totals,
        "shards": [
            {
                "homogeneous_orbit": int(
                    shard["scope"]["homogeneous_orbit"]
                ),
                "counts": shard["counts"],
                "seconds": shard["seconds"],
            }
            for shard in shards
        ],
        "jobs": jobs,
        "software": {"python": platform.python_version()},
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.summary.write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(totals, indent=2), flush=True)


if __name__ == "__main__":
    main()
