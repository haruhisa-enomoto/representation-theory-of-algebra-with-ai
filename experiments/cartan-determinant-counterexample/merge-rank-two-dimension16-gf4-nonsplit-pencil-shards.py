#!/usr/bin/env python3
"""Merge disjoint dimension-16 GF(4) fixed-anchor shards with coverage checks."""

from __future__ import annotations

import argparse
import copy
import json
import sys
from collections import Counter
from pathlib import Path


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def stable_enumeration(data: dict) -> dict:
    result = copy.deepcopy(data["enumeration"])
    result.pop("enumeration_seconds", None)
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("shards", nargs="+", type=Path)
    args = parser.parse_args()

    shards = [load(path) for path in args.shards]
    reference_enumeration = stable_enumeration(shards[0])
    if any(stable_enumeration(shard) != reference_enumeration for shard in shards[1:]):
        raise ValueError("shard enumerations disagree")

    records = sorted(
        (record for shard in shards for record in shard["qpa_records"]),
        key=lambda record: record["orbit_index"],
    )
    scoped_count = shards[0]["enumeration"]["scoped_orbit_count"]
    indices = [record["orbit_index"] for record in records]
    if indices != list(range(1, scoped_count + 1)):
        raise ValueError(f"incomplete or overlapping orbit coverage: {indices}")

    enumeration = shards[0]["enumeration"]
    records_by_index = {
        record["orbit_index"]: record for record in enumeration["scoped_orbit_records"]
    }
    outcome_counts = Counter(record["outcome"] for record in records)
    weighted_outcomes = {
        outcome: sum(
            records_by_index[record["orbit_index"]]["top_safe_nonzero_points"]
            for record in records
            if record["outcome"] == outcome
        )
        for outcome in outcome_counts
    }
    terminated_traces = [
        {
            "orbit_index": record["orbit_index"],
            "simple_index": trace["simple_index"],
            "trace": trace,
        }
        for record in records
        for trace in record["simple_screen"]["traces"]
        if trace["status"] == "terminated"
    ]

    metadata = copy.deepcopy(shards[0]["metadata"])
    metadata["scope"] = (
        "exact fixed-Qw GF(4) all-tail slice in tight G=(8,6), "
        "Aker=(7,5), with structural routing and depth-four QPA screens "
        "of all 149 affine-gauge orbits, run as three disjoint shards"
    )
    metadata["command"] = " ".join(sys.argv)
    metadata["QW_basis_symbolic"] = [
        "c*a*",
        "d*b*+e*f*",
        "e*b*+w*d*f*+e*f*",
    ]
    metadata["shard_commands"] = [shard["metadata"]["command"] for shard in shards]
    metadata["merged_from"] = [str(path) for path in args.shards]

    output = {
        "metadata": metadata,
        "enumeration": enumeration,
        "selected_orbit_count": len(records),
        "selected_orbit_indices": indices,
        "qpa_records": records,
        "qpa_outcome_counts": dict(sorted(outcome_counts.items())),
        "qpa_outcome_tail_vector_counts": dict(sorted(weighted_outcomes.items())),
        "effective_simple_screen_status_counts": dict(
            sorted(
                Counter(record["simple_screen"]["status"] for record in records).items()
            )
        ),
        "terminated_simple_trace_count": len(terminated_traces),
        "terminated_simple_traces": terminated_traces,
        "finite_global_dimension_candidate_orbits": [
            record["orbit_index"]
            for record in records
            if record["outcome"] == "finite_gldim_candidate_terminating_resolutions"
        ],
        "parallel_shard_elapsed_seconds": [
            shard["elapsed_seconds"] for shard in shards
        ],
        "maximum_shard_elapsed_seconds": max(
            shard["elapsed_seconds"] for shard in shards
        ),
        "aggregate_qpa_record_elapsed_seconds": sum(
            record["elapsed_seconds"] for record in records
        ),
    }
    args.output.write_text(
        json.dumps(output, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
