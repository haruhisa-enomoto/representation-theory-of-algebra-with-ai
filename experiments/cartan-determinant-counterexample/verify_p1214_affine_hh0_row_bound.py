#!/usr/bin/env python3
"""Recheck the affine HH0 row-count bound on the completed P1214 cover."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from lib.cartan_campaign.census import RankTwoProfile
from lib.cartan_rank_two import (
    deserialize_bipartite_signature,
    filtered_ideal_row_templates,
    gf2_bipartite_affine_ideal_hh0_universal_certificate,
    gf2_minimal_bipartite_relation_layers,
    gf2_same_parity_tail_slots,
)


PROFILE_ID = "D31-S046-(4,2)-P1214"
EXPECTED_PROFILE = RankTwoProfile(
    id=PROFILE_ID,
    dimension=31,
    state_index=46,
    profile_index=1214,
    cartan=((6, 5), (11, 9)),
    arrows=(4, 2),
    layers=((4, 2), (2, 6), (5, 2), (2, 2), (2, 1), (1, 0)),
)
EXPECTED_ROW_COUNT_CLOSURES = {
    3: (24, 32768),
    4: (24, 32768),
    13: (24, 32768),
    17: (24, 32768),
    22: (22, 16384),
    23: (22, 32768),
}


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def _verify_old_flat_hh0_closure(
    orbit: dict[str, object],
    *,
    tail_slot_count: int,
    expected_flat_count: int,
) -> None:
    orbit_index = orbit["homogeneous_orbit"]
    tail_census = orbit.get("tail_census")
    closure = orbit.get("zeroth_hochschild_homology_closure")
    _require(
        isinstance(tail_census, dict) and isinstance(closure, dict),
        f"orbit {orbit_index} lacks its old exact tail/HH0 closure",
    )
    screen = closure.get("affine_ideal_hh0_screen")
    _require(
        isinstance(screen, dict),
        f"orbit {orbit_index} lacks its old affine HH0 screen",
    )
    recorded_closed = orbit.get(
        "zeroth_hochschild_homology_closed_flat_tail_assignments"
    )
    terminal_tails = tail_census.get("terminal_flat_tails")
    _require(
        tail_census.get("raw_tail_assignments") == 1 << tail_slot_count
        and tail_census.get("terminal_flat_tail_count")
        == expected_flat_count
        and isinstance(terminal_tails, list)
        and len(terminal_tails) == expected_flat_count
        and recorded_closed == expected_flat_count
        and screen.get("input_tail_count") == expected_flat_count
        and screen.get("closed_tail_count") == expected_flat_count
        and screen.get("compatible_tail_count") == 0
        and screen.get("compatible_tails") == []
        and orbit.get(
            "zeroth_hochschild_homology_compatible_flat_tail_assignments"
        )
        == 0,
        f"orbit {orbit_index} has inconsistent old tail/HH0 counts",
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    with args.source.open(encoding="utf-8") as source:
        payload = json.load(source)
    _require(
        payload.get("schema") == "cartan-campaign-profile-result-v1"
        and payload.get("outcome") == "closed"
        and payload.get("closed_by") == "presentation-qpa"
        and payload.get("global_dimension_bound") == 5,
        "source is not the completed bound-five P1214 profile artifact",
    )
    profile = RankTwoProfile.from_dict(payload["profile"])
    _require(
        profile == EXPECTED_PROFILE,
        f"expected the exact {PROFILE_ID} profile",
    )
    presentation = payload.get("presentation_qpa")
    _require(
        isinstance(presentation, dict)
        and presentation.get("schema")
        == "cartan-campaign-presentation-qpa-v13"
        and presentation.get("profile") == PROFILE_ID
        and presentation.get("complete") is True
        and presentation.get("decision") == "closed",
        "source is not the completed P1214 presentation-v13 cover",
    )
    orbits = presentation.get("orbits")
    _require(
        isinstance(orbits, list)
        and [orbit.get("homogeneous_orbit") for orbit in orbits]
        == list(range(1, 31)),
        "source does not contain the 30 contiguous P1214 orbit rows",
    )

    rows = []
    for orbit in orbits:
        signature = deserialize_bipartite_signature(
            orbit["homogeneous_signature"]
        )
        minimal = gf2_minimal_bipartite_relation_layers(
            signature,
            profile.arrows,
        )
        slots = gf2_same_parity_tail_slots(
            signature,
            minimal,
            profile.arrows,
        )
        templates = filtered_ideal_row_templates(
            profile.arrows,
            minimal,
            slots,
            len(profile.layers),
        )
        certificate = (
            gf2_bipartite_affine_ideal_hh0_universal_certificate(
                profile.arrows,
                templates,
                max_degree=len(profile.layers),
                tail_coordinate_count=len(slots),
            )
        )
        if (
            certificate.evaluated_projected_ideal_rank_upper_bound
            >= certificate.cyclic_trace_dimension
            or certificate.coefficient_span_rank
            < certificate.cyclic_trace_dimension
        ):
            continue

        orbit_index = orbit["homogeneous_orbit"]
        _require(
            orbit_index in EXPECTED_ROW_COUNT_CLOSURES,
            f"unexpected row-count-only closure at orbit {orbit_index}",
        )
        expected_slots, expected_flat = EXPECTED_ROW_COUNT_CLOSURES[
            orbit_index
        ]
        _require(
            len(slots) == expected_slots
            and certificate.cyclic_trace_dimension == 220
            and certificate.coefficient_span_rank == 220
            and certificate.fixed_projected_ideal_rank == 211
            and certificate.residual_cyclic_trace_dimension == 9
            and certificate.residual_affine_row_count == 8
            and certificate.evaluated_projected_ideal_rank_upper_bound
            == 219
            and certificate.closes_prescribed_profile,
            f"orbit {orbit_index} has an unexpected row-count certificate",
        )
        _verify_old_flat_hh0_closure(
            orbit,
            tail_slot_count=len(slots),
            expected_flat_count=expected_flat,
        )
        rows.append(
            {
                "homogeneous_orbit": orbit_index,
                "tail_slot_count": len(slots),
                "raw_tail_assignment_count": 1 << len(slots),
                "recorded_closed_flat_tail_assignments": expected_flat,
                "cyclic_trace_dimension": certificate.cyclic_trace_dimension,
                "coefficient_span_rank": certificate.coefficient_span_rank,
                "fixed_projected_ideal_rank": (
                    certificate.fixed_projected_ideal_rank
                ),
                "residual_cyclic_trace_dimension": (
                    certificate.residual_cyclic_trace_dimension
                ),
                "residual_affine_row_count": (
                    certificate.residual_affine_row_count
                ),
                "evaluated_projected_ideal_rank_upper_bound": (
                    certificate.evaluated_projected_ideal_rank_upper_bound
                ),
            }
        )

    _require(
        [row["homogeneous_orbit"] for row in rows]
        == list(EXPECTED_ROW_COUNT_CLOSURES),
        "the exact six P1214 row-count closures were not recovered",
    )
    result = {
        "schema": "p1214-affine-hh0-row-bound-audit-v1",
        "source": str(args.source),
        "profile": profile.to_dict(),
        "homogeneous_orbit_count": len(orbits),
        "new_row_count_only_closure_orbits": rows,
        "new_row_count_only_closure_orbit_count": len(rows),
        "newly_avoided_raw_tail_assignments": sum(
            row["raw_tail_assignment_count"] for row in rows
        ),
        "previously_enumerated_flat_tail_assignments": sum(
            row["recorded_closed_flat_tail_assignments"] for row in rows
        ),
    }
    _require(
        result["newly_avoided_raw_tail_assignments"] == 75_497_472
        and result["previously_enumerated_flat_tail_assignments"] == 180_224,
        "aggregate P1214 savings changed",
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
