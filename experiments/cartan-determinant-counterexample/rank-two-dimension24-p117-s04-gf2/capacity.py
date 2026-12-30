#!/usr/bin/env python3
"""Build the complete D24 S04 P117 same-parity tail capacity."""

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
    build_capacity,
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--homogeneous", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    output = build_capacity(
        P117_PROFILE,
        json.loads(args.homogeneous.read_text()),
        source=str(args.homogeneous),
    )
    output["command"] = "uv run python " + shlex.join(sys.argv)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["homogeneous"], indent=2))
    print(
        "complete_same_parity_cover_count="
        f"{output['complete_same_parity_cover_count']}"
    )


if __name__ == "__main__":
    main()
