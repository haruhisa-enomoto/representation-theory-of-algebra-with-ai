#!/usr/bin/env python3
"""Merge and cross-check the four exact P20 PBW chunks."""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
DATA = ROOT / "data/cartan-determinant-counterexample"
SOURCES = (
    DATA / "rank-two-dimension20-p20-gf2-pbw-o001-170.json",
    DATA / "rank-two-dimension20-p20-gf2-pbw-o171-340.json",
    DATA / "rank-two-dimension20-p20-gf2-pbw-o341-510.json",
    DATA / "rank-two-dimension20-p20-gf2-pbw-o511-680.json",
)
CAPACITY = DATA / "rank-two-dimension20-p20-gf2-capacity.json"
OUTPUT = DATA / "rank-two-dimension20-p20-gf2-pbw.json"


def main():
    chunks = [json.loads(path.read_text()) for path in SOURCES]
    capacity = json.loads(CAPACITY.read_text())
    rows = [row for chunk in chunks for row in chunk["rows"]]
    rows.sort(key=lambda row: row["homogeneous_orbit"])
    if [row["homogeneous_orbit"] for row in rows] != list(range(1, 681)):
        raise RuntimeError("PBW chunks do not partition homogeneous orbits 1..680")
    if sum(row["gauge_coset_count"] for row in rows) != capacity["counts"][
        "gauge_cover_cosets_upper_bound"
    ]:
        raise RuntimeError("PBW gauge-coset total disagrees with capacity pilot")

    dimensions = Counter()
    for row in rows:
        dimensions.update(
            {
                int(key): value
                for key, value in row[
                    "truncated_quotient_dimension_distribution"
                ].items()
            }
        )
        if sum(
            row["truncated_quotient_dimension_distribution"].values()
        ) != row["gauge_coset_count"]:
            raise RuntimeError("one PBW row has an incomplete dimension census")
    counts = {
        "raw_homogeneous_flags": 218_673,
        "homogeneous_orbits": 680,
        "gauge_cosets_checked": sum(
            row["gauge_coset_count"] for row in rows
        ),
        "truncated_quotient_dimension_distribution": {
            str(key): value for key, value in sorted(dimensions.items())
        },
        "flat_gauge_cosets": sum(
            row["flat_gauge_coset_count"] for row in rows
        ),
        "flat_representative_raw_tails": sum(
            row["flat_raw_tail_count"] for row in rows
        ),
        "flat_full_raw_flag_tails": sum(
            row["flat_raw_tail_count"] * row["homogeneous_orbit_size"]
            for row in rows
        ),
        "homogeneous_orbits_with_flat_tail": sum(
            bool(row["flat_gauge_coset_count"]) for row in rows
        ),
    }
    output = {
        "schema": "rank2-d20-p20-gf2-pbw-complete-v1",
        "status": "verified-computationally",
        "scope": (
            "every cubic-arrow-gauge coset on all 680 exact homogeneous "
            "P20 representatives"
        ),
        "sources": [str(path.name) for path in SOURCES],
        "conventions": chunks[0]["conventions"],
        "counts": counts,
        "rows": rows,
        "commands": [chunk["command"] for chunk in chunks],
    }
    OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(counts, indent=2))
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
