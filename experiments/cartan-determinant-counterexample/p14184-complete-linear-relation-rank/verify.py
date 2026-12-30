#!/usr/bin/env python3
"""Verify the complete-linear relation-socle closure of all P14184 orbits."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import platform
import sys
import time


ROOT = Path(__file__).resolve().parents[3]
DEFAULT_OUTPUT_DIR = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "p14184-complete-linear-relation-rank"
)
sys.path.insert(0, str(ROOT))

import lib.cartan_campaign.presentations as presentations  # noqa: E402
from lib.cartan_campaign.census import RankTwoProfile  # noqa: E402
from lib.cartan_campaign.models import CampaignLimits  # noqa: E402
from lib.cartan_rank_two.filtered_family import (  # noqa: E402
    gf2_complete_linear_family_relation_socle_certificate,
)
from lib.cartan_rank_two.filtered_tail_rank import (  # noqa: E402
    filtered_ideal_row_templates,
    gf2_same_parity_tail_slots,
)
from lib.cartan_rank_two.flags import (  # noqa: E402
    gf2_minimal_bipartite_relation_layers,
)


SCHEMA = "p14184-complete-linear-relation-rank-v1"
PROFILE = RankTwoProfile(
    id="D36-S042-(2,4)-P14184",
    dimension=36,
    state_index=42,
    profile_index=14184,
    cartan=((8, 9), (9, 10)),
    arrows=(2, 4),
    layers=((2, 4), (4, 4), (4, 3), (3, 3), (3, 2), (0, 2)),
)


def verify() -> dict[str, object]:
    """Run the exact terminal-orbit cover and return its certificate summary."""

    captured = {}
    original_stage = presentations.gf2_bipartite_flag_orbit_stage

    def capture_stage(
        parents,
        arrows,
        *,
        degree,
        target_dimensions,
        progress=None,
    ):
        stage = original_stage(
            parents,
            arrows,
            degree=degree,
            target_dimensions=target_dimensions,
            progress=progress,
        )
        captured[degree] = stage.orbits
        return stage

    original_public_stage = presentations.gf2_bipartite_flag_orbit_stage
    presentations.gf2_bipartite_flag_orbit_stage = capture_stage
    started = time.perf_counter()
    try:
        presentations.analyze_profile_presentations(
            PROFILE,
            global_dimension_bound=5,
            limits=CampaignLimits(),
            stop_on_candidate=False,
            _stop_after_homogeneous_degree=6,
        )
    finally:
        presentations.gf2_bipartite_flag_orbit_stage = original_public_stage
    terminal = original_stage(
        captured[6],
        PROFILE.arrows,
        degree=7,
        target_dimensions=(0, 0),
    )
    prefix_seconds = time.perf_counter() - started

    rows = []
    screen_started = time.perf_counter()
    for orbit_index, orbit in enumerate(terminal.orbits, start=1):
        minimal = gf2_minimal_bipartite_relation_layers(
            orbit.signature,
            PROFILE.arrows,
        )
        slots = gf2_same_parity_tail_slots(
            orbit.signature,
            minimal,
            PROFILE.arrows,
        )
        ideal_templates = filtered_ideal_row_templates(
            PROFILE.arrows,
            minimal,
            slots,
            len(PROFILE.layers),
        )
        orbit_started = time.perf_counter()
        certificate = gf2_complete_linear_family_relation_socle_certificate(
            PROFILE.arrows,
            (*PROFILE.layers, (0, 0)),
            minimal,
            slots,
            max_degree=len(PROFILE.layers),
            expected_quotient_dimension=PROFILE.dimension,
            ideal_row_templates=ideal_templates,
        )
        if certificate is None or not certificate.closes_prescribed_profile:
            raise RuntimeError(
                f"P14184 orbit {orbit_index} did not receive a certificate"
            )
        rows.append(
            {
                "orbit_index": orbit_index,
                "raw_weight": orbit.raw_weight,
                "tail_coordinate_count": certificate.tail_coordinate_count,
                "raw_tail_assignment_count": (
                    certificate.raw_tail_assignment_count
                ),
                "flat_parameter_count": certificate.flat_parameter_count,
                "flat_tail_assignment_count": (
                    certificate.flat_tail_assignment_count
                ),
                "module_side": certificate.module_side,
                "relation_endpoint": [
                    certificate.relation_start,
                    certificate.relation_end,
                ],
                "active_parameter_count": len(
                    certificate.active_parameters
                ),
                "tested_active_assignment_count": (
                    certificate.tested_active_assignment_count
                ),
                "minimum_recurrence_rank": (
                    certificate.minimum_recurrence_rank
                ),
                "seconds": time.perf_counter() - orbit_started,
            }
        )
    screen_seconds = time.perf_counter() - screen_started
    return {
        "schema": SCHEMA,
        "scope": {
            "field": "GF(2)",
            "module_side_convention": "right and left tested independently",
            "path_multiplication": "left-to-right",
            "profile": PROFILE.id,
            "dimension": PROFILE.dimension,
            "cartan_matrix": [list(row) for row in PROFILE.cartan],
            "arrow_counts": list(PROFILE.arrows),
            "radical_layers": [list(layer) for layer in PROFILE.layers],
            "global_dimension_bound": 5,
        },
        "method": (
            "complete terminal homogeneous orbit cover followed by the exact "
            "complete-linear flat-family relation-socle rank screen"
        ),
        "counts": {
            "terminal_homogeneous_orbits": len(terminal.orbits),
            "closed_homogeneous_orbits": len(rows),
            "minimum_recurrence_rank": min(
                row["minimum_recurrence_rank"] for row in rows
            ),
            "maximum_active_parameter_count": max(
                row["active_parameter_count"] for row in rows
            ),
        },
        "orbits": rows,
        "timings": {
            "homogeneous_prefix_and_terminal_cover_seconds": prefix_seconds,
            "complete_linear_relation_rank_screen_seconds": screen_seconds,
            "total_seconds": time.perf_counter() - started,
            "interpretation": "informational; not a benchmark contract",
        },
        "software": {
            "python": platform.python_version(),
            "implementation": (
                "lib.cartan_rank_two.filtered_family."
                "gf2_complete_linear_family_relation_socle_certificate"
            ),
            "qpa": "not used",
        },
        "conclusion": (
            "all 47 terminal homogeneous P14184 orbits close before explicit "
            "flat-tail enumeration or QPA"
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
    )
    args = parser.parse_args()
    result = verify()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    output = args.output_dir / "certificate.json"
    output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result["counts"], sort_keys=True))
    print(output)


if __name__ == "__main__":
    main()
