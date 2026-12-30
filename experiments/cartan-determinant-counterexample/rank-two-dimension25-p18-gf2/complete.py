#!/usr/bin/env python3
"""Close the complete Claim-171 D25 P18 filtered stratum over GF(2)."""

from __future__ import annotations

import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.d25_filtered_cover import (  # noqa: E402
    P18_PROFILE,
    run_profile,
)


if __name__ == "__main__":
    run_profile(P18_PROFILE)
