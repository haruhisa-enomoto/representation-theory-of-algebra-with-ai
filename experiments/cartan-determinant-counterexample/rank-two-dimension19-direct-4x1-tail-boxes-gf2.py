#!/usr/bin/env python3
"""Project higher tails for the exact P12/P13 GL(4,2) orbit representatives."""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_minimal_bipartite_relation_layers,
)


ARROWS = (4, 1)
def tail_box(serialized):
    signature = tuple(
        (
            tuple(layer["h0_basis"]),
            tuple(layer["h1_basis"]),
        )
        for layer in serialized
    )
    truncated = (*signature, ((), ()))
    minimal = gf2_minimal_bipartite_relation_layers(truncated, ARROWS)
    blocks = []
    for degree in range(2, len(truncated) + 1):
        for start in (0, 1):
            relation_count = len(minimal[degree - 1][start])
            if not relation_count:
                continue
            for target_degree in range(degree + 2, len(truncated) + 1, 2):
                target_dimension = len(truncated[target_degree - 1][start])
                if target_dimension:
                    blocks.append(
                        {
                            "leading_degree": degree,
                            "start": start,
                            "minimal_relation_count": relation_count,
                            "target_degree": target_degree,
                            "target_dimension": target_dimension,
                            "coordinate_count": relation_count * target_dimension,
                        }
                    )
    coordinate_count = sum(block["coordinate_count"] for block in blocks)
    return {
        "minimal_relation_dimensions": [
            [len(layer[0]), len(layer[1])] for layer in minimal
        ],
        "tail_blocks": blocks,
        "tail_coordinate_count": coordinate_count,
        "projected_tail_assignment_count": 1 << coordinate_count,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--orbits-12", required=True, type=Path)
    parser.add_argument("--orbits-13", required=True, type=Path)
    args = parser.parse_args()
    profile_files = {
        12: args.orbits_12,
        13: args.orbits_13,
    }
    started = time.monotonic()
    profiles = []
    for profile_index, filename in profile_files.items():
        source = json.loads(filename.read_text(encoding="utf-8"))
        assert source["profile_index"] == profile_index
        rows = []
        coordinate_distribution = Counter()
        projected_assignment_count = 0
        for orbit_index, serialized in enumerate(
            source["orbit_representatives"],
            start=1,
        ):
            box = tail_box(serialized)
            coordinate_distribution[box["tail_coordinate_count"]] += 1
            projected_assignment_count += box["projected_tail_assignment_count"]
            rows.append(
                {
                    "graded_orbit_index": orbit_index,
                    **box,
                }
            )
        assert len(rows) == source["arrow_change_orbit_count"]
        profiles.append(
            {
                "profile_index": profile_index,
                "source_orbit_file": str(filename),
                "graded_orbit_count": len(rows),
                "tail_coordinate_count_distribution": {
                    str(coordinates): count
                    for coordinates, count in sorted(
                        coordinate_distribution.items()
                    )
                },
                "projected_tail_assignment_count_before_filtered_gauge": (
                    projected_assignment_count
                ),
                "orbit_tail_boxes": rows,
            }
        )
    print(
        json.dumps(
            {
                "field": "GF(2)",
                "direct_arrows": list(ARROWS),
                "profile_indices": list(profile_files),
                "profiles": profiles,
                "elapsed_seconds": time.monotonic() - started,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
