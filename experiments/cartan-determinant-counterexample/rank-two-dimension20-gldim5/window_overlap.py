#!/usr/bin/env python3
"""Apply every two-window tensor-overlap bound to the D20 frontier."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_window_overlap_violations,
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    data = json.loads(args.input.read_text())
    rows = []
    for source in data["profiles"]:
        if not source["two_sided_survivor"]:
            continue
        violations = [
            row.to_dict()
            for row in bipartite_window_overlap_violations(
                source["source_layers"]
            )
        ]
        rows.append(
            {
                "label": source["label"],
                "source_layers": source["source_layers"],
                "survives_all_window_overlap_bounds": not violations,
                "violations": violations,
            }
        )
    survivors = [
        row["label"]
        for row in rows
        if row["survives_all_window_overlap_bounds"]
    ]
    if len(rows) != 7 or len(survivors) != 6:
        raise AssertionError(
            f"all-window overlap partition changed: {len(rows)}, "
            f"{len(survivors)}"
        )

    output = {
        "schema": "rank-two-d20-gldim5-window-overlap-v1",
        "status": "verified-computationally",
        "scope": (
            "all seven survivors of the adjacent all-degree tensor-overlap "
            "and filtration screens"
        ),
        "method": (
            "for every d=a+b+c with a,b,c positive, use "
            "dim H_d^s <= dim H_(a+b)^s * dim H_(b+c)^(s+a)"
        ),
        "counts": {
            "input_profiles": len(rows),
            "structurally_impossible_profiles": len(rows) - len(survivors),
            "survivors": len(survivors),
        },
        "survivor_labels": survivors,
        "profiles": rows,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
