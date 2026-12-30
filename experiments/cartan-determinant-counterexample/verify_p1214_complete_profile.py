#!/usr/bin/env python3
"""Verify the complete binary P1214 presentation-family closure.

The verifier reconstructs every homogeneous orbit of the profile, applies the
completion-safe symbolic family screens, and asserts that all raw filtered
tail charts close before enumeration, isomorphism reduction, or QPA.
"""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime
import json
from pathlib import Path
import platform

import z3

from lib.cartan_campaign.census import RankTwoProfile
from lib.cartan_campaign.models import CampaignLimits, PRESENTATION_SCHEMA
from lib.cartan_campaign.presentations import analyze_profile_presentations


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_OUTPUT = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "p1214-complete-profile-closure.json"
)

PROFILE = RankTwoProfile(
    id="D31-S046-(4,2)-P1214",
    dimension=31,
    state_index=46,
    profile_index=1_214,
    cartan=((6, 5), (11, 9)),
    arrows=(4, 2),
    layers=((4, 2), (2, 6), (5, 2), (2, 2), (2, 1), (1, 0)),
)

EXPECTED_COUNTS = {
    "homogeneous_orbits": 30,
    "homogeneous_orbits_processed": 30,
    "filtered_family_relation_socle_closed_homogeneous_orbits": 24,
    "filtered_family_relation_socle_closed_raw_tail_assignments": 289_406_976,
    "zeroth_hochschild_homology_closed_homogeneous_orbits": 6,
    "zeroth_hochschild_homology_closed_raw_tail_assignments": 75_497_472,
    "flat_tail_assignments": 0,
    "equal_ideal_classes": 0,
    "filtered_isomorphism_classes": 0,
    "filtered_action_steps": 0,
    "qpa_representatives": 0,
}
EXPECTED_METHODS = {
    "boolean-unit-pivot-certified-minimal-relation-v2": 18,
    "boolean-unit-pivot-certified-minimal-affine-relation-v4": 3,
    "boolean-unit-pivot-fixed-dual-minimal-relation-v3": 2,
    "boolean-unit-pivot-W-adjusted-relation-incidence-v1": 1,
}
EXPECTED_HH0_ORBITS = {3, 4, 13, 17, 22, 23}
ZERO_FALLBACK_TIMINGS = (
    "filtered_tail_census",
    "ideal_equality_deduplication",
    "filtered_action_deduplication",
    "qpa_verification",
    "qpa_verification_worker_seconds",
)


def _orbit_summaries(result: dict[str, object]) -> list[dict[str, object]]:
    summaries: list[dict[str, object]] = []
    for row in result["orbits"]:
        orbit = row["homogeneous_orbit"]
        slots = row["tail_slot_count"]
        if "filtered_family_relation_socle_closure" in row:
            closure = row["filtered_family_relation_socle_closure"]
            certificate = closure["filtered_family_relation_socle_certificate"]
            kind = "relation-socle"
            method = certificate["method"]
            raw = row[
                "filtered_family_relation_socle_closed_raw_tail_assignments"
            ]
        elif "zeroth_hochschild_homology_closure" in row:
            certificate = row["zeroth_hochschild_homology_closure"]
            kind = "HH0"
            method = None
            raw = row[
                "zeroth_hochschild_homology_closed_raw_tail_assignments"
            ]
        else:
            raise RuntimeError(f"homogeneous orbit {orbit} has no closure")
        if raw != 1 << slots:
            raise RuntimeError(
                f"orbit {orbit} does not cover its complete raw tail cube"
            )
        summaries.append(
            {
                "homogeneous_orbit": orbit,
                "tail_coordinate_count": slots,
                "raw_tail_assignment_count": raw,
                "closure_kind": kind,
                "certificate_method": method,
            }
        )
    return summaries


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    arguments = parser.parse_args()

    limits = CampaignLimits()
    if limits.has_coverage_caps:
        raise RuntimeError("the complete replay unexpectedly has a coverage cap")

    result = analyze_profile_presentations(
        PROFILE,
        global_dimension_bound=5,
        limits=limits,
        stop_on_candidate=False,
    )
    if result["schema"] != PRESENTATION_SCHEMA:
        raise RuntimeError("the presentation schema changed")
    if result["decision"] != "closed" or result["complete"] is not True:
        raise RuntimeError("P1214 is no longer completely closed")

    counts = result["counts"]
    for key, expected in EXPECTED_COUNTS.items():
        if counts[key] != expected:
            raise RuntimeError(
                f"P1214 count {key} changed: {counts[key]} != {expected}"
            )

    closures = result["filtered_family_relation_socle_closures"]
    method_counts = Counter(
        row["filtered_family_relation_socle_certificate"]["method"]
        for row in closures
    )
    if dict(method_counts) != EXPECTED_METHODS:
        raise RuntimeError("the symbolic certificate distribution changed")
    module_side_counts = Counter(
        row["filtered_family_relation_socle_certificate"]["module_side"]
        for row in closures
    )
    if dict(module_side_counts) != {"right": 24}:
        raise RuntimeError("the symbolic certificate module sides changed")

    adjusted_orbits = [
        row["homogeneous_orbit"]
        for row in closures
        if row["filtered_family_relation_socle_certificate"]["method"]
        == "boolean-unit-pivot-W-adjusted-relation-incidence-v1"
    ]
    if adjusted_orbits != [29]:
        raise RuntimeError("the W-adjusted fallback is no longer confined to orbit 29")

    orbit_summaries = _orbit_summaries(result)
    if [row["homogeneous_orbit"] for row in orbit_summaries] != list(
        range(1, 31)
    ):
        raise RuntimeError("the complete homogeneous-orbit indexing changed")
    hh0_orbits = {
        row["homogeneous_orbit"]
        for row in orbit_summaries
        if row["closure_kind"] == "HH0"
    }
    if hh0_orbits != EXPECTED_HH0_ORBITS:
        raise RuntimeError("the universal-HH0 closure orbits changed")

    orbit_30 = result["orbits"][29][
        "filtered_family_relation_socle_closure"
    ]["filtered_family_relation_socle_certificate"]
    expected_orbit_30 = {
        "method": "boolean-unit-pivot-certified-minimal-relation-v2",
        "tail_coordinate_count": 22,
        "raw_tail_assignment_count": 1 << 22,
        "ideal_row_template_count": 3_670,
        "homogeneous_ideal_rank": 1_577,
        "flatness_equation_count": 8,
        "radical_multiple_row_template_count": 13_168,
        "homogeneous_radical_multiple_rank": 4_637,
        "module_side": "right",
        "relation_start": 1,
        "relation_end": 1,
        "channel_count": 4,
        "nonzero_channel_residual_count": 0,
        "witness_relation_components": [[1, 6, 1 << 43]],
    }
    for key, expected in expected_orbit_30.items():
        if orbit_30[key] != expected:
            raise RuntimeError(
                f"orbit-30 certificate field {key} changed"
            )

    timings = result["timings"]
    for stage in ZERO_FALLBACK_TIMINGS:
        if timings[stage] != 0.0:
            raise RuntimeError(f"downstream fallback {stage} unexpectedly ran")

    covered_raw_tails = (
        counts["filtered_family_relation_socle_closed_raw_tail_assignments"]
        + counts["zeroth_hochschild_homology_closed_raw_tail_assignments"]
    )
    if covered_raw_tails != 364_904_448:
        raise RuntimeError("the complete P1214 raw-tail cover changed")

    output = {
        "generated_at": datetime.now().astimezone().isoformat(),
        "agent": "codex",
        "profile": PROFILE.id,
        "cartan": PROFILE.cartan,
        "arrows": PROFILE.arrows,
        "radical_layers": PROFILE.layers,
        "field": "GF(2)",
        "global_dimension_bound": 5,
        "module_convention": "right modules; left-to-right path multiplication",
        "schema": result["schema"],
        "decision": result["decision"],
        "complete": result["complete"],
        "has_coverage_caps": limits.has_coverage_caps,
        "covered_raw_tail_assignments": covered_raw_tails,
        "counts": {key: counts[key] for key in EXPECTED_COUNTS},
        "symbolic_certificate_methods": dict(sorted(method_counts.items())),
        "symbolic_certificate_module_sides": dict(
            sorted(module_side_counts.items())
        ),
        "universal_hh0_orbits": sorted(hh0_orbits),
        "w_adjusted_fallback_orbits": adjusted_orbits,
        "orbit_summaries": orbit_summaries,
        "orbit_30_decisive_invariants": expected_orbit_30,
        "completion_fallbacks": {
            "filtered_tail_census_invoked": False,
            "ideal_equality_invoked": False,
            "filtered_action_invoked": False,
            "qpa_invoked": False,
        },
        "seconds": result["seconds"],
        "timings": timings,
        "software": {
            "python": platform.python_version(),
            "z3": z3.get_version_string(),
            "qpa": "not used",
        },
    }
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(
        json.dumps(output, indent=2, sort_keys=True) + "\n"
    )
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
