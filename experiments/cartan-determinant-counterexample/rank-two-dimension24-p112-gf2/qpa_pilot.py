#!/usr/bin/env python3
"""Run untruncated-QPA structure and bounded-homology checks for P112."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import shlex
import sys
import time
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.bounded_global_dimension_qpa import (  # noqa: E402
    bounded_right_global_dimension,
)
from lib.cartan_rank_two import (  # noqa: E402
    gf2_minimal_bipartite_relation_layers,
)
from lib.cartan_rank_two.d24_multitail import (  # noqa: E402
    ARROWS,
    TARGET_CARTAN,
    TARGET_DIMENSION,
    all_same_parity_tail_slots,
    build_qpa_quotient,
    canonical_groebner_signature,
    deserialize_signature,
    qpa_structure,
)


LABEL = "D24-S04-(2,2)-P112"
EXPECTED_LOEWY_LENGTH = 7


def assert_target(structure):
    if (
        structure["dimension"] != TARGET_DIMENSION
        or not structure["is_admissible"]
        or structure["loewy_length"] != EXPECTED_LOEWY_LENGTH
        or tuple(tuple(row) for row in structure["repository_cartan"])
        != TARGET_CARTAN
    ):
        raise RuntimeError(f"unexpected untruncated QPA structure: {structure}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--bound", type=int, default=5)
    parser.add_argument("--limit-targets", type=int)
    parser.add_argument(
        "--residual-only",
        action="store_true",
        help="restrict the measured work list to structural residuals",
    )
    parser.add_argument(
        "--structures-only",
        action="store_true",
        help="skip bounded resolutions even on structural residuals",
    )
    args = parser.parse_args()

    started = time.perf_counter()
    source = json.loads(args.census.read_text())
    if source["label"] != LABEL or not source["complete"]:
        raise RuntimeError("census has incompatible or incomplete P112 scope")

    work = []
    orbit_data = {}
    for orbit in source["orbits"]:
        orbit_index = int(orbit["homogeneous_orbit"])
        signature = (
            *deserialize_signature(orbit["signature"]),
            ((), ()),
        )
        minimal = gf2_minimal_bipartite_relation_layers(
            signature,
            ARROWS,
        )
        slots = all_same_parity_tail_slots(signature, minimal)
        residuals = {
            int(row["tail"]) for row in orbit["residual_rows"]
        }
        orbit_data[orbit_index] = (minimal, slots)
        work.extend(
            (orbit_index, int(tail), int(tail) in residuals)
            for tail in orbit["terminal_flat_tails"]
        )
    if len(work) != source["counts"]["terminal_flat_raw_tails"]:
        raise RuntimeError("terminal-flat work reconstruction changed")
    if args.residual_only:
        work = tuple(row for row in work if row[2])
    selected_work_count = len(work)
    if args.limit_targets is not None:
        if args.limit_targets <= 0:
            raise ValueError("--limit-targets must be positive")
        work = work[: args.limit_targets]

    rows = []
    closures = collections.Counter()
    phase_seconds = collections.Counter()
    for ordinal, (orbit_index, tail, is_residual) in enumerate(work, start=1):
        minimal, slots = orbit_data[orbit_index]

        phase_started = time.perf_counter()
        quotient = build_qpa_quotient(minimal, slots, tail)
        structure = qpa_structure(quotient)
        assert_target(structure)
        signature = canonical_groebner_signature(quotient)
        phase_seconds["structure_and_signature"] += (
            time.perf_counter() - phase_started
        )

        bounded = None
        closure = "structural_gate"
        if is_residual and not args.structures_only:
            phase_started = time.perf_counter()
            algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
            result = bounded_right_global_dimension(
                algebra,
                bound=args.bound,
            )
            phase_seconds["bounded_homology"] += (
                time.perf_counter() - phase_started
            )
            bounded = result.to_dict()
            closure = (
                f"global_dimension_greater_than_{args.bound}"
                if result.status == "exceeds_bound"
                else f"candidate_global_dimension_{result.global_dimension}"
            )
        closures[closure] += 1
        rows.append(
            {
                "homogeneous_orbit": orbit_index,
                "tail": tail,
                "structural_residual": is_residual,
                "structure": structure,
                "canonical_groebner_signature": list(signature),
                "bounded_right_global_dimension": bounded,
                "closure": closure,
            }
        )
        if ordinal % 100 == 0 or ordinal == len(work):
            print(
                f"QPA {ordinal}/{len(work)} orbit={orbit_index} tail={tail} "
                f"closure={closure}",
                file=sys.stderr,
                flush=True,
            )

    equal_ideal_counts = {}
    for orbit_index in sorted(orbit_data):
        signatures = collections.Counter(
            tuple(row["canonical_groebner_signature"])
            for row in rows
            if row["homogeneous_orbit"] == orbit_index
        )
        equal_ideal_counts[str(orbit_index)] = {
            "checked_tails": sum(signatures.values()),
            "distinct_ideal_signatures": len(signatures),
            "class_size_distribution": dict(
                sorted(collections.Counter(signatures.values()).items())
            ),
        }

    complete = (
        not args.residual_only
        and len(work) == source["counts"]["terminal_flat_raw_tails"]
    )
    output = {
        "schema": "rank-two-dimension24-p112-gf2-qpa-pilot-v1",
        "status": "verified-computationally" if complete else "pilot",
        "complete": complete,
        "scope": (
            f"untruncated QPA structure and canonical ideals on {len(work)} "
            "terminal-flat P112 raw tails"
        ),
        "source": str(args.census),
        "software": {
            "python": platform.python_version(),
            "qpa_python_binding": str(Path(qpa.__file__).resolve()),
            "qpa_engine": "qpa-rust 0.1.0",
        },
        "conventions": {
            "field": "GF(2)",
            "arrow_counts": list(ARROWS),
            "path_multiplication": "left-to-right",
            "qpa_module_side": "right",
            "global_dimension_bound": args.bound,
        },
        "counts": {
            "input_terminal_flat_raw_tails": source["counts"][
                "terminal_flat_raw_tails"
            ],
            "selected_work_raw_tails_before_limit": selected_work_count,
            "checked_terminal_flat_raw_tails": len(work),
            "checked_structural_residual_raw_tails": sum(
                row["structural_residual"] for row in rows
            ),
            "closure_distribution": dict(sorted(closures.items())),
            "equal_ideal_counts_by_homogeneous_orbit": equal_ideal_counts,
        },
        "phase_seconds": dict(sorted(phase_seconds.items())),
        "rows": rows,
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "counts": output["counts"],
                "phase_seconds": output["phase_seconds"],
                "seconds": output["seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
