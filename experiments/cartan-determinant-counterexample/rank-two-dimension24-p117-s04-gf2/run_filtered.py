#!/usr/bin/env python3
"""Run and summarize every D24 S04 P117 filtered-action orbit."""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import shlex
import subprocess
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.d24_multitail_cover import (  # noqa: E402
    P117_PROFILE,
    summarize_filtered_orbits,
)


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
        subprocess.run(command, check=True)
        return (
            str(output),
            json.loads(output.read_text()),
            time.perf_counter() - orbit_started,
        )

    with concurrent.futures.ThreadPoolExecutor(
        max_workers=args.workers
    ) as executor:
        completed = tuple(
            executor.map(
                run,
                range(1, P117_PROFILE.homogeneous_orbits + 1),
            )
        )
    output = summarize_filtered_orbits(
        P117_PROFILE,
        completed,
        census_source=str(args.census),
        program_source=str(args.program),
        workers=args.workers,
        seconds=time.perf_counter() - started,
    )
    output["command"] = "uv run python " + shlex.join(sys.argv)
    args.summary.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))


if __name__ == "__main__":
    main()
