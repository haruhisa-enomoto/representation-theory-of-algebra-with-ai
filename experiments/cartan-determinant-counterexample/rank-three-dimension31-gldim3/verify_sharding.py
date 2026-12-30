#!/usr/bin/env python3
"""Run the maintained complete fixture for exact profile-shard merging."""

from __future__ import annotations

import runpy
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
FIXTURE = (
    ROOT
    / "experiments/cartan-determinant-counterexample"
    / "rank-three-dimension30-gldim3"
    / "verify_sharding.py"
)


if __name__ == "__main__":
    runpy.run_path(str(FIXTURE), run_name="__main__")
