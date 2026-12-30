#!/usr/bin/env python3
"""Merge and audit the D23 P25 GF(2) QPA residual shards."""

from __future__ import annotations

import argparse
import collections
import json
import shlex
import sys
from pathlib import Path


EXPECTED_SHARDS = 20
EXPECTED_RESIDUAL_ORBITS = 1_037
EXPECTED_RESIDUAL_WEIGHT = 1_577
EXPECTED_STRUCTURE = {
    "dimension": 23,
    "is_admissible": True,
    "loewy_length": 5,
    "qpa_row_projective_cartan": [[3, 7], [4, 9]],
    "repository_cartan": [[3, 4], [7, 9]],
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shard-dir", required=True, type=Path)
    parser.add_argument("--stabilizer", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    paths = sorted(args.shard_dir.glob("qpa-shard-*.json"))
    require(
        len(paths) == EXPECTED_SHARDS,
        f"expected {EXPECTED_SHARDS} QPA shards, found {len(paths)}",
    )
    shards = [json.loads(path.read_text()) for path in paths]
    stabilizer = json.loads(args.stabilizer.read_text())
    residuals = stabilizer["qpa_residual_filtered_orbits"]
    require(
        len(residuals) == EXPECTED_RESIDUAL_ORBITS,
        "the P25 stabilizer residual-orbit count changed",
    )
    require(
        stabilizer["counts"]["post_stabilizer_residual_gauge_classes"]
        == EXPECTED_RESIDUAL_WEIGHT,
        "the P25 stabilizer residual cover weight changed",
    )

    expected_start = 1
    for shard in shards:
        residual_range = shard["residual_range"]
        start = int(residual_range["start"])
        stop = int(residual_range["stop"])
        require(
            start == expected_start and stop >= start,
            "P25 QPA shard ranges overlap or leave a gap",
        )
        require(
            int(residual_range["full_residual_orbit_count"])
            == EXPECTED_RESIDUAL_ORBITS,
            "a P25 QPA shard records the wrong full scope",
        )
        require(
            int(shard["counts"]["input_filtered_orbits"])
            == stop - start + 1
            == len(shard["rows"]),
            "a P25 QPA shard row count does not match its range",
        )
        expected_start = stop + 1
    require(
        expected_start == EXPECTED_RESIDUAL_ORBITS + 1,
        "P25 QPA shard ranges do not reach the final residual",
    )

    rows = sorted(
        (row for shard in shards for row in shard["rows"]),
        key=lambda row: int(row["residual_index"]),
    )
    require(
        [int(row["residual_index"]) for row in rows]
        == list(range(1, EXPECTED_RESIDUAL_ORBITS + 1)),
        "P25 merged QPA rows are incomplete or duplicated",
    )

    closures = collections.Counter()
    closure_weights = collections.Counter()
    cycle_lengths = collections.Counter()
    cycle_length_weights = collections.Counter()
    for row, residual in zip(rows, residuals, strict=True):
        weight = int(row["stabilizer_cover_weight"])
        require(
            int(row["homogeneous_orbit"])
            == int(residual["homogeneous_orbit"])
            and int(row["canonical_tail"])
            == int(residual["canonical_tail"])
            and row["stabilizer_cover_tails"]
            == residual["constituent_cover_tails"]
            and weight == int(residual["gauge_coset_orbit_size"]),
            "a merged QPA row does not match its stabilizer representative",
        )
        require(
            row["structure"] == EXPECTED_STRUCTURE,
            "a P25 QPA structural record changed",
        )
        cycle = row["syzygy_summand_cycle"]
        require(
            row["closure"] == "infinite_projective_dimension_cycle"
            and cycle["status"] == "cycle_certified"
            and cycle["cycle_edges_reverified_as_direct_summands"] is True
            and cycle[
                "access_and_cycle_edges_reverified_as_direct_summands"
            ]
            is True,
            "a P25 QPA cycle certificate is incomplete",
        )
        require(
            row["bounded_simple_syzygy_screen_depth_6"] is None
            and not row["nonzero_sixth_syzygy_witnesses"],
            "a cycle-certified P25 row has unexpected fallback data",
        )
        closure = row["closure"]
        cycle_length = int(cycle["cycle_length"])
        require(cycle_length > 0, "a P25 cycle has nonpositive length")
        closures[closure] += 1
        closure_weights[closure] += weight
        cycle_lengths[cycle_length] += 1
        cycle_length_weights[cycle_length] += weight

    input_weight = sum(
        int(row["stabilizer_cover_weight"]) for row in rows
    )
    require(
        len(rows) == EXPECTED_RESIDUAL_ORBITS
        and input_weight == EXPECTED_RESIDUAL_WEIGHT,
        "P25 merged QPA input arithmetic failed",
    )
    require(
        closures == {
            "infinite_projective_dimension_cycle": EXPECTED_RESIDUAL_ORBITS
        }
        and closure_weights
        == {"infinite_projective_dimension_cycle": EXPECTED_RESIDUAL_WEIGHT},
        "P25 QPA did not close every residual by a syzygy cycle",
    )

    output = {
        "schema": "rank-two-dimension23-p25-gf2-qpa-audit-v1",
        "status": "verified-computationally",
        "command": "uv run python "
        + " ".join(shlex.quote(part) for part in sys.argv),
        "outcome": (
            "all_post_stabilizer_residuals_have_infinite_projective_"
            "dimension"
        ),
        "scope": (
            "one QPA representative of every post-stabilizer P25 "
            "filtered-isomorphism orbit over GF(2)"
        ),
        "source": {
            "stabilizer": str(args.stabilizer),
            "shards": [str(path) for path in paths],
        },
        "software": shards[0]["software"],
        "conventions": shards[0]["conventions"],
        "counts": {
            "input_filtered_orbits": len(rows),
            "input_cover_weight": input_weight,
            "closure_orbit_distribution": dict(sorted(closures.items())),
            "closure_cover_weight_distribution": dict(
                sorted(closure_weights.items())
            ),
            "cycle_length_orbit_distribution": {
                str(key): value
                for key, value in sorted(cycle_lengths.items())
            },
            "cycle_length_cover_weight_distribution": {
                str(key): value
                for key, value in sorted(cycle_length_weights.items())
            },
            "remaining_filtered_orbits": 0,
            "remaining_cover_weight": 0,
        },
        "shards": [
            {
                "path": str(path),
                "residual_range": shard["residual_range"],
                "input_filtered_orbits": shard["counts"][
                    "input_filtered_orbits"
                ],
                "input_cover_weight": shard["counts"][
                    "input_cover_weight"
                ],
                "seconds": shard["seconds"],
            }
            for path, shard in zip(paths, shards, strict=True)
        ],
        "rows": rows,
        "timing": {
            "sum_shard_seconds": sum(
                float(shard["seconds"]) for shard in shards
            ),
            "max_shard_seconds": max(
                float(shard["seconds"]) for shard in shards
            ),
        },
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))


if __name__ == "__main__":
    main()
