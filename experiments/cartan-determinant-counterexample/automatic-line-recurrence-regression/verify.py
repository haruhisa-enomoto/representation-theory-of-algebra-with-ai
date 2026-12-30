#!/usr/bin/env python3
"""Exercise the generic automatic line-recurrence screen on P9666 orbit 35."""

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
    "automatic-line-recurrence-regression"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_campaign.automatic_recurrence import (  # noqa: E402
    automatic_gf2_line_omega2_recurrence,
)
from lib.cartan_campaign.known import (  # noqa: E402
    P9666_ORBIT35_HOMOGENEOUS_SIGNATURE,
)
from lib.cartan_rank_two.filtered_tail_rank import (  # noqa: E402
    gf2_same_parity_tail_slots,
)
from lib.cartan_rank_two.flags import (  # noqa: E402
    gf2_minimal_bipartite_relation_layers,
)


ARROWS = (2, 4)
LAYERS = (
    (2, 4),
    (3, 4),
    (3, 2),
    (2, 2),
    (2, 2),
    (2, 2),
    (2, 1),
    (0, 1),
    (0, 0),
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()

    minimal = gf2_minimal_bipartite_relation_layers(
        P9666_ORBIT35_HOMOGENEOUS_SIGNATURE,
        ARROWS,
    )
    slots = gf2_same_parity_tail_slots(
        P9666_ORBIT35_HOMOGENEOUS_SIGNATURE,
        minimal,
        ARROWS,
    )
    started = time.perf_counter()
    attempt = automatic_gf2_line_omega2_recurrence(
        dimension=36,
        arrows=ARROWS,
        quotient_layers=LAYERS,
        homogeneous_signature=P9666_ORBIT35_HOMOGENEOUS_SIGNATURE,
        minimal_relations=minimal,
        slots=slots,
    )
    runtime_seconds = time.perf_counter() - started
    closure = attempt.closure
    if closure is None:
        raise RuntimeError(f"the generic regression missed: {attempt.reason}")
    certificate = closure.get("certificate")
    if not isinstance(certificate, dict):
        raise RuntimeError("the generic recurrence certificate is malformed")
    observed = {
        "covered_raw_tail_assignments": closure.get(
            "covered_raw_tail_assignments"
        ),
        "closed_flat_tail_assignments": closure.get(
            "closed_flat_tail_assignments"
        ),
        "selected_line_source_vertex": certificate.get(
            "selected_line_source_vertex"
        ),
        "selected_line": certificate.get("selected_line"),
        "flat_family_parameter_dimension": certificate.get(
            "flat_family_parameter_dimension"
        ),
        "pairing_rank_lower_bound": certificate.get("line_record", {}).get(
            "pairing_rank_lower_bound"
        ),
    }
    if observed != {
        "covered_raw_tail_assignments": 1 << 46,
        "closed_flat_tail_assignments": 1 << 22,
        "selected_line_source_vertex": 0,
        "selected_line": [0, 1],
        "flat_family_parameter_dimension": 22,
        "pairing_rank_lower_bound": 1,
    }:
        print({"unexpected_regression": observed}, flush=True)
        raise RuntimeError("the generic orbit-35 regression changed")

    result = {
        "schema": "gf2-automatic-line-recurrence-regression-v1",
        "status": "verified-computationally",
        "scope": {
            "profile": "D36-S042-(2,4)-P9666",
            "homogeneous_orbit": 35,
            "field": "GF(2)",
            "module_side": "right",
            "path_multiplication": "left-to-right",
        },
        "attempt": {
            "reason": attempt.reason,
            "lines_attempted": attempt.lines_attempted,
            "flat_parameter_count": attempt.flat_parameter_count,
        },
        "closure": closure,
        "software": {
            "python": platform.python_version(),
            "implementation": (
                "lib.cartan_campaign.automatic_recurrence."
                "automatic_gf2_line_omega2_recurrence"
            ),
        },
        "exact_command": (
            "uv run python "
            "experiments/cartan-determinant-counterexample/"
            "automatic-line-recurrence-regression/verify.py"
        ),
        "runtime_seconds": runtime_seconds,
    }
    args.output_dir.mkdir(parents=True, exist_ok=True)
    output = args.output_dir / "certificate.json"
    output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        {
            "output": str(output),
            "selected_line": certificate["selected_line"],
            "flat_tails": closure["closed_flat_tail_assignments"],
            "runtime_seconds": runtime_seconds,
        },
        flush=True,
    )


if __name__ == "__main__":
    main()
