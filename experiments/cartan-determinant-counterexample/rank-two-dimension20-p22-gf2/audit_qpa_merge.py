#!/usr/bin/env python3
"""Audit the complete per-orbit P22 QPA merge against its exact census."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path


EXPECTED_STRUCTURE = {
    "dimension": 20,
    "is_admissible": True,
    "loewy_length": 7,
    "qpa_row_projective_cartan": [[4, 5], [5, 6]],
    "repository_cartan": [[4, 5], [5, 6]],
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--merge", required=True, type=Path)
    parser.add_argument("--qpa-pilot", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    census = json.loads(args.census.read_text())
    merge = json.loads(args.merge.read_text())
    pilot = json.loads(args.qpa_pilot.read_text())
    if (
        not merge["all_41_orbits_complete"]
        or merge["counts"]["complete_orbits"] != 41
        or merge["counts"]["complete_raw_presentations"] != 2_003
        or merge["counts"]["closure_distribution"]
        != {
            "global_dimension_greater_than_5": 2_001,
            "not_admissible": 2,
        }
        or merge["counts"]["unresolved_complete_raw_presentations"] != 0
        or merge["counts"]["partial_orbits_ignored"] != 0
        or merge["counts"]["missing_orbits"] != 0
        or merge["counts"][
            "remaining_raw_presentations_outside_complete_orbits"
        ]
        != 0
    ):
        raise RuntimeError("the complete merged QPA counts changed")

    expected_keys = {
        (row["homogeneous_orbit"], row["tail"])
        for row in census["residual_rows"]
    }
    rows_by_key = {
        (row["homogeneous_orbit"], row["tail"]): row
        for row in merge["rows"]
    }
    if len(rows_by_key) != 2_003 or set(rows_by_key) != expected_keys:
        raise RuntimeError("merged QPA rows do not exactly cover the residuals")

    sixth_side_masks = Counter()
    sixth_witness_count = 0
    nonadmissible_keys = []
    for key, row in rows_by_key.items():
        if row["closure"] == "not_admissible":
            if row["structure"] != {
                "dimension": None,
                "is_admissible": False,
                "loewy_length": None,
                "qpa_row_projective_cartan": None,
                "repository_cartan": None,
            }:
                raise RuntimeError("nonadmissible structure row changed")
            if (
                row["simple_syzygies_through_depth_6"]
                or row["nonzero_sixth_syzygy_witnesses"]
            ):
                raise RuntimeError("nonadmissible row has module calculations")
            nonadmissible_keys.append(key)
            continue

        if row["closure"] != "global_dimension_greater_than_5":
            raise RuntimeError("unexpected merged closure category")
        if row["structure"] != EXPECTED_STRUCTURE:
            raise RuntimeError("an admissible QPA structure row changed")
        traces = {
            trace["simple_index"]: trace
            for trace in row["simple_syzygies_through_depth_6"]
        }
        witnesses = row["nonzero_sixth_syzygy_witnesses"]
        if not witnesses:
            raise RuntimeError("gldim>5 row lacks a sixth syzygy witness")
        side_mask = 0
        for witness in witnesses:
            simple = witness["simple_index"]
            side_mask |= 1 << simple
            depth_six = next(
                trace_row
                for trace_row in traces[simple]["rows"]
                if trace_row["depth"] == 6
            )
            if (
                depth_six["is_zero"]
                or depth_six["dimension_vector"]
                != witness["dimension_vector"]
                or depth_six["is_projective"] != witness["is_projective"]
            ):
                raise RuntimeError("sixth syzygy witness disagrees with trace")
        sixth_side_masks[side_mask] += 1
        sixth_witness_count += len(witnesses)

    if sorted(nonadmissible_keys) != [(31, 14), (34, 14)]:
        raise RuntimeError("nonadmissible P22 keys changed")

    pilot_keys = [
        (row["homogeneous_orbit"], row["tail"])
        for row in pilot["rows"]
    ]
    if pilot_keys != [(1, 22), (1, 50), (1, 54), (1, 82), (1, 84)]:
        raise RuntimeError("the separate five-case pilot changed")
    for pilot_row in pilot["rows"]:
        key = (pilot_row["homogeneous_orbit"], pilot_row["tail"])
        merged_row = rows_by_key[key]
        if (
            pilot_row["relation_components"]
            != merged_row["relation_components"]
            or pilot_row["structure"] != merged_row["structure"]
            or pilot_row["bounded_simple_syzygy_screen_depth_6"]["status"]
            != "recurrence_certified"
            or merged_row["closure"] != "global_dimension_greater_than_5"
        ):
            raise RuntimeError("pilot and merged row disagree")

    output = {
        "schema": "rank2-d20-p22-gf2-qpa-merge-audit-v1",
        "status": "verified-computationally",
        "scope": (
            "key-exact coverage of all 2,003 residual raw presentations, "
            "QPA structures, every nonzero sixth-syzygy witness, both "
            "nonadmissible cases, and agreement with the separate pilot"
        ),
        "checks": {
            "exact_residual_key_cover": 2_003,
            "qpa_admissible_structures": 2_001,
            "nonzero_sixth_syzygy_presentations": 2_001,
            "nonzero_sixth_syzygy_witnesses": sixth_witness_count,
            "sixth_syzygy_simple_side_mask_distribution": {
                str(key): value
                for key, value in sorted(sixth_side_masks.items())
            },
            "nonadmissible_keys": [
                list(key) for key in sorted(nonadmissible_keys)
            ],
            "pilot_rows_reconciled": 5,
            "unresolved_presentations": 0,
        },
        "canonicalization_guard": (
            "all 2,003 QPA residual raw presentations are closed: 2,001 by "
            "a nonzero sixth syzygy and two by nonadmissibility"
        ),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["checks"], indent=2))


if __name__ == "__main__":
    main()
