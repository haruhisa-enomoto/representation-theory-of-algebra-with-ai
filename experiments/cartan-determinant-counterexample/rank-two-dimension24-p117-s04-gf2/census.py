#!/usr/bin/env python3
"""Build the complete staged D24 S04 P117 ideal census."""

from __future__ import annotations

import argparse
import json
import shlex
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.d24_multitail_cover import (  # noqa: E402
    P117_PROFILE,
    build_census,
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--capacity", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--orbit-limit", type=int)
    args = parser.parse_args()
    output = build_census(
        P117_PROFILE,
        json.loads(args.capacity.read_text()),
        source=str(args.capacity),
        orbit_limit=args.orbit_limit,
    )
    output["command"] = "uv run python " + shlex.join(sys.argv)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))


if __name__ == "__main__":
    main()
