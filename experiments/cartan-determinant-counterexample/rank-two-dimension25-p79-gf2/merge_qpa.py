#!/usr/bin/env python3
"""Merge disjoint P79 per-orbit QPA runs into one exact residual union."""

from __future__ import annotations

import argparse
import json
import platform
import shlex
import sys
import time
from pathlib import Path


LABEL = "D25-S15-(3,2)-P79"
ACTION_SCHEMA = "rank-two-dimension25-p79-gf2-action-shard-v3"
PILOT_SCHEMA = "rank-two-dimension25-p79-gf2-gsz-pilot-v1"
OUTPUT_SCHEMA = "rank-two-dimension25-p79-gf2-gsz-v1"


def work_key(orbit: int, row: dict[str, object]) -> tuple[int, int, int, int]:
    return (
        orbit,
        int(row["filtered_orbit"]),
        int(row["representative_tail"]),
        int(row["raw_tail_weight"]),
    )


def expected_work(directory: Path) -> list[tuple[int, dict[str, object]]]:
    work = []
    for orbit in range(1, 201):
        path = directory / f"action-orbit-{orbit:03d}.json"
        payload = json.loads(path.read_text())
        if (
            payload.get("schema") != ACTION_SCHEMA
            or payload.get("complete") is not True
            or payload["scope"]["label"] != LABEL
            or int(payload["scope"]["homogeneous_orbit"]) != orbit
        ):
            raise RuntimeError(f"incompatible action shard: {path}")
        action = payload["row"]
        if int(action["homogeneous_orbit"]) != orbit:
            raise RuntimeError(f"action row changed orbit in {path}")
        work.extend(
            (orbit, row)
            for row in action["qpa_residual_filtered_orbits"]
        )
    keys = [work_key(orbit, row) for orbit, row in work]
    if len(keys) != len(set(keys)):
        raise RuntimeError("expected residual work contains duplicate keys")
    return work


def load_runs(
    directory: Path,
) -> tuple[
    dict[tuple[int, int, int, int], dict[str, object]],
    list[dict[str, object]],
    dict[str, object],
    dict[str, object],
]:
    rows = {}
    source_runs = []
    conventions = None
    software = None
    paths = sorted(directory.glob("orbit-*.json"))
    if not paths:
        raise RuntimeError("the pilot directory contains no orbit runs")
    for path in paths:
        payload = json.loads(path.read_text())
        orbit = int(payload["scope"]["homogeneous_orbit"])
        pilot_rows = payload["rows"]
        raw_weight = sum(int(row["raw_tail_weight"]) for row in pilot_rows)
        if (
            payload.get("schema") != PILOT_SCHEMA
            or payload.get("complete") is not True
            or payload.get("candidate_found")
            or payload["scope"]["label"] != LABEL
            or payload["scope"]["field"] != "GF(2)"
            or int(payload["scope"]["global_dimension_bound"]) != 5
            or int(payload["work"]["total_classes"]) != len(pilot_rows)
            or int(payload["work"]["checked_classes"]) != len(pilot_rows)
            or int(payload["work"]["total_raw_tail_weight"]) != raw_weight
            or payload["counts"]["closure_class_distribution"]
            != {"global_dimension_greater_than_5": len(pilot_rows)}
        ):
            raise RuntimeError(f"incomplete or incompatible pilot: {path}")
        if conventions is None:
            conventions = payload["conventions"]
            software = payload["software"]
        elif (
            payload["conventions"] != conventions
            or payload["software"] != software
        ):
            raise RuntimeError("QPA pilot conventions or software changed")
        local_indices = [int(row["work_index"]) for row in pilot_rows]
        if local_indices != list(range(len(pilot_rows))):
            raise RuntimeError(f"pilot work order changed in {path}")
        for row in pilot_rows:
            if (
                int(row["homogeneous_orbit"]) != orbit
                or row["closure"] != "global_dimension_greater_than_5"
            ):
                raise RuntimeError(f"pilot row scope changed in {path}")
            key = work_key(orbit, row)
            if key in rows:
                raise RuntimeError(f"duplicate QPA residual key: {key}")
            rows[key] = row
        source_runs.append(
            {
                "artifact": str(path),
                "homogeneous_orbit": orbit,
                "classes": len(pilot_rows),
                "raw_tail_weight": raw_weight,
                "seconds": float(payload["seconds"]),
                "command": payload["command"],
            }
        )
    if conventions is None or software is None:
        raise RuntimeError("QPA pilot metadata is missing")
    return rows, source_runs, conventions, software


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--action-directory", required=True, type=Path)
    parser.add_argument("--pilot-directory", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    started = time.perf_counter()

    work = expected_work(args.action_directory)
    pilot_rows, source_runs, conventions, software = load_runs(
        args.pilot_directory
    )
    expected_keys = [work_key(orbit, row) for orbit, row in work]
    if set(pilot_rows) != set(expected_keys):
        missing = sorted(set(expected_keys) - set(pilot_rows))
        extra = sorted(set(pilot_rows) - set(expected_keys))
        raise RuntimeError(
            f"QPA pilot union mismatch: {len(missing)} missing, "
            f"{len(extra)} extra"
        )

    rows = []
    terminal_totals = [0, 0]
    for work_index, key in enumerate(expected_keys):
        row = dict(pilot_rows[key])
        row["work_index"] = work_index
        lower_bound_rows = [
            resolution
            for resolution in row["simple_resolutions"]
            if resolution["status"]
            == "projective_dimension_at_least_term"
        ]
        if not lower_bound_rows:
            raise RuntimeError(f"QPA row has no sixth-term witness: {key}")
        for resolution in lower_bound_rows:
            terminal = resolution[
                "terminal_projective_multiplicity_vector"
            ]
            if not any(map(int, terminal)):
                raise RuntimeError(f"QPA row has a zero sixth term: {key}")
            terminal_totals[0] += int(terminal[0])
            terminal_totals[1] += int(terminal[1])
        rows.append(row)

    raw_weight = sum(int(row["raw_tail_weight"]) for row in rows)
    source_seconds = sum(float(row["seconds"]) for row in source_runs)
    output = {
        "schema": OUTPUT_SCHEMA,
        "status": "verified-computationally",
        "complete": True,
        "candidate_found": False,
        "scope": {
            "label": LABEL,
            "field": "GF(2)",
            "global_dimension_bound": 5,
        },
        "sources": {
            "action_directory": str(args.action_directory),
            "qpa_runs": source_runs,
        },
        "work": {
            "total_classes": len(rows),
            "start_index": 0,
            "stop_index": len(rows),
            "selected_classes": len(rows),
            "checked_classes": len(rows),
            "selected_raw_tail_weight": raw_weight,
            "checked_raw_tail_weight": raw_weight,
        },
        "counts": {
            "closure_class_distribution": {
                "global_dimension_greater_than_5": len(rows)
            },
            "closure_raw_tail_weight_distribution": {
                "global_dimension_greater_than_5": raw_weight
            },
        },
        "rows": rows,
        "terminal_projective_multiplicity_totals": terminal_totals,
        "software": {
            **software,
            "merger_python": platform.python_version(),
        },
        "conventions": conventions,
        "seconds": source_seconds,
        "merge_and_union_audit_seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    temporary = args.output.with_name(args.output.name + ".tmp")
    temporary.write_text(json.dumps(output, indent=2) + "\n")
    temporary.replace(args.output)
    print(
        json.dumps(
            {
                "classes": len(rows),
                "raw_tail_weight": raw_weight,
                "terminal_projective_multiplicity_totals": terminal_totals,
            },
            indent=2,
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
