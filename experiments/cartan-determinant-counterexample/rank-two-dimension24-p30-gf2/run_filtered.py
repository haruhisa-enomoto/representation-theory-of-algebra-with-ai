#!/usr/bin/env python3
"""Run and summarize every D24 P30 filtered-action orbit."""

from __future__ import annotations

import argparse
import collections
import concurrent.futures
import json
import platform
import shlex
import subprocess
import sys
import time
from pathlib import Path


EXPECTED_ORBITS = 29


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--program", required=True, type=Path)
    parser.add_argument("--output-directory", required=True, type=Path)
    parser.add_argument("--output-prefix", default="filtered-orbit")
    parser.add_argument("--summary", required=True, type=Path)
    parser.add_argument("--workers", type=int, default=3)
    args = parser.parse_args()
    if args.workers <= 0:
        raise ValueError("--workers must be positive")

    started = time.perf_counter()
    args.output_directory.mkdir(parents=True, exist_ok=True)

    def run(orbit):
        output = (
            args.output_directory / f"{args.output_prefix}{orbit}.json"
        )
        command = [
            sys.executable,
            str(args.program),
            "--census",
            str(args.census),
            "--orbit",
            str(orbit),
            "--output",
            str(output),
        ]
        orbit_started = time.perf_counter()
        print(f"starting filtered orbit {orbit}", flush=True)
        subprocess.run(command, check=True)
        print(f"completed filtered orbit {orbit}", flush=True)
        return orbit, output, time.perf_counter() - orbit_started

    with concurrent.futures.ThreadPoolExecutor(
        max_workers=args.workers
    ) as executor:
        completed = tuple(executor.map(run, range(1, EXPECTED_ORBITS + 1)))

    totals = collections.Counter()
    rows = []
    for orbit, path, wall_seconds in completed:
        data = json.loads(path.read_text())
        if (
            not data["complete"]
            or int(data["homogeneous_orbit"]) != orbit
        ):
            raise RuntimeError(f"filtered orbit {orbit} is incomplete")
        counts = data["counts"]
        totals.update(
            {
                key: int(counts[key])
                for key in (
                    "exact_target_raw_tails",
                    "equal_ideal_classes",
                    "filtered_isomorphism_orbits",
                    "input_structural_residual_raw_tails",
                    "residuals_closed_by_orbit_saturation",
                    "qpa_residual_filtered_orbits",
                    "qpa_residual_raw_tail_weight",
                )
            }
        )
        rows.append(
            {
                "homogeneous_orbit": orbit,
                "artifact": str(path),
                "counts": counts,
                "program_seconds": data["seconds"],
                "worker_wall_seconds": wall_seconds,
            }
        )

    output = {
        "schema": "rank-two-dimension24-p30-gf2-filtered-summary-v1",
        "status": "verified-computationally",
        "complete": True,
        "scope": "all 29 P30 homogeneous arrow-change orbits",
        "sources": {
            "census": str(args.census),
            "program": str(args.program),
        },
        "software": {"python": platform.python_version()},
        "workers": args.workers,
        "counts": dict(totals),
        "rows": rows,
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.summary.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))
    print(f"seconds={output['seconds']:.3f}")


if __name__ == "__main__":
    main()
