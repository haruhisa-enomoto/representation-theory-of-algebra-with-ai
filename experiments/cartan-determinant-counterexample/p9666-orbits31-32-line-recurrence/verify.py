#!/usr/bin/env python3
"""Certify the ``x0+x1`` line recurrence on P9666 orbits 31--32."""

from __future__ import annotations

import argparse
from importlib import metadata
import json
from pathlib import Path
import platform
import sys
import time


ROOT = Path(__file__).resolve().parents[3]
DEFAULT_OUTPUT_DIR = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "p9666-orbits31-32-line-recurrence"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_campaign.known import (  # noqa: E402
    P9666_ORBIT31_HOMOGENEOUS_SIGNATURE,
    P9666_ORBIT32_HOMOGENEOUS_SIGNATURE,
)
from lib.cartan_campaign.p9666 import (  # noqa: E402
    P9666_FLAT_CHART_WORK_LIMITS,
    P9666LineOmega2Spec,
    p9666_line_omega2_record,
)


MINIMAL_RELATION_COUNTS = (
    (0, 0),
    (5, 4),
    (0, 1),
    (0, 0),
    (0, 0),
    (0, 0),
    (0, 1),
    (1, 0),
    (0, 0),
)
SPECS = (
    P9666LineOmega2Spec(
        orbit_index=31,
        homogeneous_signature=P9666_ORBIT31_HOMOGENEOUS_SIGNATURE,
        minimal_relation_counts=MINIMAL_RELATION_COUNTS,
        tail_slot_count=43,
        flat_parameter_count=21,
        forward_arrow_scalars=(1, 1),
        sample_assignments=(0, 1),
        expected_omega1_dimension=(7, 8),
        expected_omega1_top=(0, 1),
        expected_omega2_dimension=(2, 2),
        expected_unit_ranks=(1, 1, 3),
        expected_residual_rank_caps=(0, 0, 0),
        expected_sample_pairing_ranks=(1, 1),
    ),
    P9666LineOmega2Spec(
        orbit_index=32,
        homogeneous_signature=P9666_ORBIT32_HOMOGENEOUS_SIGNATURE,
        minimal_relation_counts=MINIMAL_RELATION_COUNTS,
        tail_slot_count=43,
        flat_parameter_count=21,
        forward_arrow_scalars=(1, 1),
        sample_assignments=(0, 1),
        expected_omega1_dimension=(7, 8),
        expected_omega1_top=(0, 1),
        expected_omega2_dimension=(2, 2),
        expected_unit_ranks=(1, 1, 3),
        expected_residual_rank_caps=(0, 0, 0),
        expected_sample_pairing_ranks=(1, 1),
    ),
)


def _software() -> dict[str, str]:
    try:
        qpa_version = metadata.version("qpa-rust")
    except metadata.PackageNotFoundError:
        qpa_version = "importable-unversioned"
    return {
        "python": platform.python_version(),
        "qpa_engine": "qpa Python binding; source-faithful Rust port",
        "qpa_package": qpa_version,
    }


def _one(spec: P9666LineOmega2Spec) -> dict[str, object]:
    started = time.perf_counter()
    print(
        f"orbit {spec.orbit_index}: exact chart, symbolic line, QPA fibers",
        flush=True,
    )
    record = p9666_line_omega2_record(spec)
    record["runtime_seconds"] = time.perf_counter() - started
    return record


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    started = time.perf_counter()
    records = [_one(spec) for spec in SPECS]
    certificate = {
        "schema": "p9666-orbits31-32-line-omega2-recurrence-v1",
        "status": "verified-computationally",
        "field": "GF(2)",
        "module_side": "right",
        "path_multiplication": "left-to-right",
        "orbits": records,
        "software": _software(),
        "work_limits": {
            "maximum_active_dimension": (
                P9666_FLAT_CHART_WORK_LIMITS.maximum_active_dimension
            ),
            "maximum_active_assignments": (
                P9666_FLAT_CHART_WORK_LIMITS.maximum_active_assignments
            ),
            "maximum_graph_projection_trials": (
                P9666_FLAT_CHART_WORK_LIMITS.maximum_graph_projection_trials
            ),
            "limits_are_completion_safe": True,
            "limit_miss_is_not_a_closure": True,
        },
        "conclusion": {
            "every_flat_tail_is_recurrence_closed": True,
            "every_flat_algebra_has_infinite_global_dimension": True,
            "homogeneous_orbits_closed": [31, 32],
        },
        "verification_program": str(Path(__file__).resolve()),
        "exact_command": (
            "uv run python "
            "experiments/cartan-determinant-counterexample/"
            "p9666-orbits31-32-line-recurrence/verify.py"
        ),
        "runtime_seconds": time.perf_counter() - started,
    }
    if (
        [record["profile"]["flat_tail_assignment_count"] for record in records]
        != [1 << 21, 1 << 21]
        or any(
            [
                block["unit_rank"]
                for block in record["recurrence"][
                    "coordinate_rank_blocks"
                ].values()
            ]
            != [1, 1, 3]
            for record in records
        )
        or any(
            [
                sample["composition_pairing"]["rank"]
                for sample in record["qpa_oracle_samples"]
            ]
            != [1, 1]
            for record in records
        )
    ):
        raise RuntimeError("the consolidated orbit-31--32 certificate changed")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    output = args.output_dir / "certificate.json"
    output.write_text(
        json.dumps(certificate, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        {
            "output": str(output),
            "orbits": [
                {
                    "orbit": record["profile"]["homogeneous_orbit"],
                    "flat_tails": record["profile"][
                        "flat_tail_assignment_count"
                    ],
                    "block_ranks": [
                        block["unit_rank"]
                        for block in record["recurrence"][
                            "coordinate_rank_blocks"
                        ].values()
                    ],
                    "qpa_pairing_ranks": [
                        sample["composition_pairing"]["rank"]
                        for sample in record["qpa_oracle_samples"]
                    ],
                }
                for record in records
            ],
            "runtime_seconds": certificate["runtime_seconds"],
        },
        flush=True,
    )


if __name__ == "__main__":
    main()
