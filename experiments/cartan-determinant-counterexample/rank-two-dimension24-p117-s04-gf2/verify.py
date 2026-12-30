#!/usr/bin/env python3
"""Verify the complete D24 S04 P117 cover and GSZ shard union."""

from __future__ import annotations

import argparse
import json
import platform
import shlex
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
DEFAULT_DIRECTORY = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "rank-two-dimension24-p117-s04-gf2"
)
LABEL = "D24-S04-(2,2)-P117"
LAYERS = [[2, 2], [3, 2], [3, 3], [1, 3], [1, 1], [0, 1]]
GSZ_SCHEMA = "d24-p117-s04-gf2-gsz-qpa-v1"
EXPECTED_STRUCTURE = {
    "dimension": 24,
    "is_admissible": True,
    "loewy_length": 7,
    "qpa_row_projective_cartan": [[5, 6], [6, 7]],
    "repository_cartan": [[5, 6], [6, 7]],
}
EXPECTED_CENSUS = {
    "homogeneous_orbits": 129,
    "covered_raw_homogeneous_flags": 2_421,
    "representative_raw_multi_jump_tails": 125_440,
    "terminal_flat_raw_tails": 34_432,
    "exclusive_structural_categories": {
        "path_length_graded": 13,
        "positive_weight": 4_928,
        "qpa_residual": 28_470,
        "quadratic_top_socle": 232,
        "saorin_guard_only": 789,
    },
    "qpa_residual_raw_tails": 28_470,
}
EXPECTED_FILTERED = {
    "exact_target_raw_tails": 34_432,
    "equal_ideal_classes": 34_432,
    "filtered_isomorphism_orbits": 1_880,
    "input_structural_residual_raw_tails": 28_470,
    "residuals_closed_by_orbit_saturation": 19_478,
    "qpa_residual_filtered_orbits": 573,
    "qpa_residual_raw_tail_weight": 8_992,
}


def read_json(path: Path):
    return json.loads(path.read_text())


def stable_identity(row):
    return {
        key: row[key]
        for key in (
            "homogeneous_orbit",
            "filtered_orbit",
            "representative_tail",
            "raw_tail_weight",
            "structural_residual_raw_tails",
        )
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--directory",
        type=Path,
        default=DEFAULT_DIRECTORY,
    )
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    started = time.perf_counter()
    directory = args.directory.resolve()

    homogeneous = read_json(directory / "homogeneous.json")
    if len(homogeneous["profiles"]) != 1:
        raise RuntimeError("homogeneous source has the wrong profile count")
    source_profile = homogeneous["profiles"][0]
    if (
        source_profile["label"] != LABEL
        or source_profile["source_layers"] != LAYERS
        or not source_profile["completed"]
        or int(source_profile["raw_homogeneous_flag_count"]) != 2_421
        or int(source_profile["arrow_change_orbit_count"]) != 129
    ):
        raise RuntimeError("homogeneous source has incompatible scope")

    capacity = read_json(directory / "capacity.json")
    if (
        capacity["label"] != LABEL
        or capacity["layers"] != LAYERS
        or capacity["homogeneous"]["raw_flag_count"] != 2_421
        or capacity["homogeneous"]["orbit_count"] != 129
        or capacity["complete_same_parity_cover_count"] != 125_440
        or len(capacity["orbits"]) != 129
    ):
        raise RuntimeError("capacity artifact has incompatible scope")

    census = read_json(directory / "census.json")
    if (
        census["label"] != LABEL
        or census["layers"] != LAYERS
        or not census["complete"]
        or census["counts"] != EXPECTED_CENSUS
        or len(census["orbits"]) != 129
    ):
        raise RuntimeError("census artifact has incompatible scope")

    filtered_summary = read_json(directory / "filtered-summary.json")
    if (
        not filtered_summary["complete"]
        or filtered_summary["counts"] != EXPECTED_FILTERED
    ):
        raise RuntimeError("filtered summary is incomplete")
    if (
        EXPECTED_FILTERED["residuals_closed_by_orbit_saturation"]
        + EXPECTED_FILTERED["qpa_residual_raw_tail_weight"]
        != EXPECTED_FILTERED["input_structural_residual_raw_tails"]
    ):
        raise RuntimeError("the structural residual partition does not add")

    work = []
    action_sums = {key: 0 for key in EXPECTED_FILTERED}
    action_paths = []
    for orbit in range(1, 130):
        path = directory / f"filtered-orbit{orbit}.json"
        action_paths.append(path)
        action = read_json(path)
        if not action["complete"] or int(
            action["homogeneous_orbit"]
        ) != orbit:
            raise RuntimeError(f"filtered action {orbit} is incomplete")
        for key in action_sums:
            action_sums[key] += int(action["counts"][key])
        work.extend(
            (orbit, filtered)
            for filtered in action["qpa_residual_filtered_orbits"]
        )
    if action_sums != EXPECTED_FILTERED:
        raise RuntimeError("the 129 action files do not sum to the summary")
    if len(work) != 573 or sum(
        int(row["raw_tail_weight"]) for _orbit, row in work
    ) != 8_992:
        raise RuntimeError("the reconstructed residual work list changed")

    shard_paths = [
        directory / "qpa-gsz-shard-a.json",
        directory / "qpa-gsz-shard-b.json",
    ]
    audit_rows = []
    for path, interval in zip(shard_paths, ((0, 287), (287, 573))):
        shard = read_json(path)
        shard_work = shard["work"]
        if (
            shard["schema"] != GSZ_SCHEMA
            or not shard["complete"]
            or shard["candidate_found"]
            or shard["externally_stopped"]
            or (
                int(shard_work["start_index"]),
                int(shard_work["stop_index"]),
            )
            != interval
            or int(shard_work["checked_classes"])
            != interval[1] - interval[0]
        ):
            raise RuntimeError(f"invalid complete shard interval {interval}")
        audit_rows.extend(shard["rows"])
    if [int(row["work_index"]) for row in audit_rows] != list(range(573)):
        raise RuntimeError("the shard union is not exactly work 0..572")

    checked_weight = 0
    terminal_totals = [0, 0]
    for index, ((orbit, filtered), row) in enumerate(zip(work, audit_rows)):
        expected_identity = {
            "homogeneous_orbit": orbit,
            "filtered_orbit": int(filtered["filtered_orbit"]),
            "representative_tail": int(filtered["representative_tail"]),
            "raw_tail_weight": int(filtered["raw_tail_weight"]),
            "structural_residual_raw_tails": filtered[
                "structural_residual_raw_tails"
            ],
        }
        if stable_identity(row) != expected_identity:
            raise RuntimeError(f"work identity mismatch at index {index}")
        if (
            row["structure"] != EXPECTED_STRUCTURE
            or row["closure"] != "global_dimension_greater_than_5"
            or len(row["simple_resolutions"]) != 1
        ):
            raise RuntimeError(f"closure mismatch at index {index}")
        resolution = row["simple_resolutions"][0]
        vectors = resolution["projective_term_multiplicity_vectors"]
        terminal = resolution["terminal_projective_multiplicity_vector"]
        if (
            int(resolution["simple_index"]) != 0
            or resolution["status"]
            != "projective_dimension_at_least_term"
            or int(resolution["projective_dimension_lower_bound"]) != 6
            or resolution["finite_at_projective"] is not None
            or len(vectors) != 7
            or vectors[0] != [1, 0]
            or vectors[1] != [0, 2]
            or terminal != vectors[-1]
            or sum(terminal) <= 0
        ):
            raise RuntimeError(
                f"invalid degree-six witness at index {index}"
            )
        checked_weight += int(row["raw_tail_weight"])
        terminal_totals[0] += int(terminal[0])
        terminal_totals[1] += int(terminal[1])
    if checked_weight != 8_992:
        raise RuntimeError("the audited raw-tail weights do not add")

    output = {
        "schema": "d24-p117-s04-gf2-canonical-verification-v1",
        "status": "verified-computationally",
        "complete": True,
        "candidate_found": False,
        "outcome": (
            "all_P117_presentations_have_global_dimension_greater_than_5"
        ),
        "scope": (
            "exact verification of the complete P117 cover, filtered "
            "partition, and 573-class minimal-GSZ shard union"
        ),
        "sources": {
            "directory": str(directory),
            "filtered_actions": [str(path) for path in action_paths],
            "gsz_shards": [str(path) for path in shard_paths],
        },
        "counts": {
            "raw_homogeneous_flags": 2_421,
            "complete_same_parity_tail_cover": 125_440,
            "exact_target_presentations": 34_432,
            "initial_direct_structural_closures": 5_962,
            "initial_structural_residual_presentations": 28_470,
            "residuals_closed_by_filtered_orbit_saturation": 19_478,
            "gsz_residual_filtered_isomorphism_classes": 573,
            "gsz_residual_raw_tail_weight": checked_weight,
            "gsz_degree_6_nonzero_classes": 573,
            "gsz_degree_6_terminal_multiplicity_totals": terminal_totals,
            "candidate_classes": 0,
        },
        "mathematical_criterion": (
            "A nonzero degree-6 projective term in the minimal projective "
            "resolution of a right simple proves projective dimension at "
            "least 6, and hence global dimension greater than 5."
        ),
        "software": {"python": platform.python_version()},
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    if args.output is not None:
        args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))
    print("candidate_found=false")


if __name__ == "__main__":
    main()
