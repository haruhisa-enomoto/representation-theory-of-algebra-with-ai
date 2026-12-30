#!/usr/bin/env python3
"""Targeted consistency audit for the exact P22 filtered-tail cover."""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "rank2_d20_p22_census",
    HERE / "census.py",
)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("could not load P22 census helpers")
CENSUS_MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = CENSUS_MODULE
SPEC.loader.exec_module(CENSUS_MODULE)

from lib.cartan_rank_two import (  # noqa: E402
    gf2_bipartite_tail_slots,
    gf2_filtered_ideal_basis,
    gf2_filtered_quotient_dimension,
    gf2_minimal_bipartite_relation_layers,
)


ARROWS = CENSUS_MODULE.ARROWS


def deserialize_signature(serialized):
    return tuple(
        (
            tuple(layer["h0_basis"]),
            tuple(layer["h1_basis"]),
        )
        for layer in serialized
    )


def maintained_tail_in_generic_coordinates(maintained, generic, bits):
    generic_lookup = {
        (
            slot.degree,
            slot.start,
            slot.relation_index,
            slot.target_degree,
            slot.target_index,
            slot.relation,
            slot.target_representative,
        ): index
        for index, slot in enumerate(generic)
    }
    answer = 0
    for index, slot in enumerate(maintained):
        if not bits >> index & 1:
            continue
        key = (
            slot.degree,
            slot.start,
            slot.relation_index,
            slot.target_degree,
            slot.target_index,
            slot.relation,
            slot.target_representative,
        )
        answer |= 1 << generic_lookup[key]
    return answer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--qpa-pilot", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    census = json.loads(args.census.read_text())
    pilot = json.loads(args.qpa_pilot.read_text())
    counts = census["counts"]
    if not census["complete_41_orbit_run"]:
        raise RuntimeError("the P22 census is partial")
    if (
        counts["processed_homogeneous_arrow_orbits"] != 41
        or counts["covered_raw_homogeneous_flags"] != 837
        or counts["representative_raw_tail_assignments"] != 24_320
        or counts["representative_pbw_flat_raw_tails"] != 3_296
        or counts["qpa_residual_raw_tails"] != 2_003
    ):
        raise RuntimeError("aggregate P22 counts changed")

    category_counts = Counter(
        counts["exclusive_flat_raw_tail_categories"]
    )
    if sum(category_counts.values()) != 3_296:
        raise RuntimeError("flat category partition does not total 3,296")
    if (
        category_counts["path_length_graded"]
        + category_counts["positive_weight"]
        + category_counts["quadratic_top_socle"]
        + category_counts["saorin_guard_only"]
        != 1_293
    ):
        raise RuntimeError("structural closure count changed")
    residual_keys = {
        (row["homogeneous_orbit"], row["tail"])
        for row in census["residual_rows"]
    }
    if len(residual_keys) != 2_003:
        raise RuntimeError("residual rows are not unique")

    zero_tail_dimensions = Counter()
    one_jump_checks = []
    for orbit_row in census["orbit_rows"]:
        signature = deserialize_signature(orbit_row["signature"])
        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        generic = tuple(
            CENSUS_MODULE.TailSlot(**slot)
            for slot in orbit_row["tail_slots"]
        )
        templates = CENSUS_MODULE.row_templates(minimal, generic)
        zero_dimension = CENSUS_MODULE.truncated_dimension(templates, 0)
        zero_tail_dimensions[zero_dimension] += 1
        if zero_dimension != 20:
            raise RuntimeError(
                f"orbit {orbit_row['homogeneous_orbit']} lost its zero tail"
            )

        if orbit_row["homogeneous_orbit"] not in (1, 3):
            continue
        maintained = gf2_bipartite_tail_slots(
            signature,
            minimal,
            ARROWS,
            relation_degrees=(2, 3, 4, 5),
        )
        probes = tuple(
            dict.fromkeys(
                (
                    0,
                    *(1 << index for index in range(len(maintained))),
                    (1 << len(maintained)) - 1,
                )
            )
        )
        for maintained_tail in probes:
            generic_tail = maintained_tail_in_generic_coordinates(
                maintained,
                generic,
                maintained_tail,
            )
            generic_dimension = CENSUS_MODULE.truncated_dimension(
                templates,
                generic_tail,
            )
            ideal = gf2_filtered_ideal_basis(
                minimal,
                maintained,
                maintained_tail,
                ARROWS,
                max_degree=7,
            )
            maintained_dimension = gf2_filtered_quotient_dimension(
                ideal,
                ARROWS,
                max_degree=7,
            )
            if generic_dimension != maintained_dimension:
                raise RuntimeError(
                    "generic multi-jump ideal disagrees with maintained "
                    "one-jump ideal"
                )
            one_jump_checks.append(
                {
                    "homogeneous_orbit": orbit_row["homogeneous_orbit"],
                    "maintained_tail": maintained_tail,
                    "generic_tail": generic_tail,
                    "quotient_dimension": generic_dimension,
                }
            )

    if (
        pilot["counts"]["input_structural_residual_raw_tails"] != 5
        or pilot["counts"]["qpa_structurally_validated"] != 5
        or pilot["counts"]["remaining_after_qpa"] != 0
        or pilot["counts"]["closure_distribution"]
        != {"infinite_projective_dimension_recurrence": 5}
    ):
        raise RuntimeError("the five-case QPA pilot changed")

    output = {
        "schema": "rank-two-dimension20-p22-gf2-audit-v1",
        "status": "verified-computationally",
        "scope": (
            "aggregate arithmetic, zero tails on all 41 homogeneous orbits, "
            "representative agreement with the maintained one-jump ideal "
            "engine, and the recorded five-case QPA pilot"
        ),
        "sources": [str(args.census), str(args.qpa_pilot)],
        "checks": {
            "aggregate_counts": "passed",
            "flat_category_partition": "passed",
            "residual_key_uniqueness": "passed",
            "zero_tail_dimensions": {
                str(key): value
                for key, value in sorted(zero_tail_dimensions.items())
            },
            "maintained_one_jump_comparison_count": len(one_jump_checks),
            "qpa_pilot_structurally_validated": 5,
            "qpa_pilot_recurrence_certified": 5,
        },
        "one_jump_comparisons": one_jump_checks,
        "canonicalization_guard": (
            "the exact reduction to 2,003 raw QPA residual presentations is "
            "audited; the P22 box is not closed because the complete QPA "
            "batch reached the one-hour cutoff without an output checkpoint"
        ),
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "rank-two-dimension20-p22-gf2/audit.py "
            f"--census {args.census} --qpa-pilot {args.qpa_pilot} "
            f"--output {args.output}"
        ),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["checks"], indent=2))


if __name__ == "__main__":
    main()
