#!/usr/bin/env python3
"""Build one exact filtered-action orbit record for D24 S04 P117."""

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
    build_filtered_orbit,
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--orbit", required=True, type=int)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--generator-limit", type=int)
    args = parser.parse_args()
    output = build_filtered_orbit(
        P117_PROFILE,
        json.loads(args.census.read_text()),
        args.orbit,
        source=str(args.census),
        generator_limit=args.generator_limit,
    )
    output["command"] = "uv run python " + shlex.join(sys.argv)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))


if __name__ == "__main__":
    main()
