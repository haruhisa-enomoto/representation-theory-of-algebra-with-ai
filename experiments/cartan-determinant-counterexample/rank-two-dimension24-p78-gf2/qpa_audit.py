#!/usr/bin/env python3
"""Run the complete bounded-QPA audit of filtered-isomorphism P78 residuals."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import shlex
import sys
import time
from importlib.metadata import version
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
    all_same_parity_tail_slots,
    assert_target_structure,
    build_qpa_quotient,
    deserialize_signature,
    filtered_relation_components,
    qpa_structure,
)


LABEL = "D24-S04-(2,2)-P78"
EXPECTED_LOEWY_LENGTH = 6
EXPECTED_ACTION_ORBITS = {1, 2, 60, 61, 62, 63, 64}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument(
        "--actions",
        required=True,
        type=Path,
        nargs="+",
    )
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--bound", type=int, default=5)
    parser.add_argument("--limit-classes", type=int)
    args = parser.parse_args()

    started = time.perf_counter()
    census = json.loads(args.census.read_text())
    if census["label"] != LABEL or not census["complete"]:
        raise RuntimeError("census has incompatible P78 scope")
    census_by_orbit = {
        int(row["homogeneous_orbit"]): row for row in census["orbits"]
    }

    action_rows = []
    for path in args.actions:
        action = json.loads(path.read_text())
        orbit = int(action["homogeneous_orbit"])
        if (
            not action["complete"]
            or action["sources"]["census"] != str(args.census)
            or orbit in {int(row["homogeneous_orbit"]) for row in action_rows}
        ):
            raise RuntimeError("action artifacts have incompatible P78 scope")
        action_rows.append(action)
    action_orbits = {
        int(row["homogeneous_orbit"]) for row in action_rows
    }
    if action_orbits != EXPECTED_ACTION_ORBITS:
        raise RuntimeError(
            f"expected action orbits {EXPECTED_ACTION_ORBITS}, "
            f"got {action_orbits}"
        )

    work = []
    orbit_data = {}
    for action in sorted(
        action_rows,
        key=lambda row: int(row["homogeneous_orbit"]),
    ):
        orbit = int(action["homogeneous_orbit"])
        census_orbit = census_by_orbit[orbit]
        nonzero_signature = deserialize_signature(
            census_orbit["signature"]
        )
        signature = (*nonzero_signature, ((), ()))
        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        slots = all_same_parity_tail_slots(signature, minimal)
        orbit_data[orbit] = (minimal, slots)
        for filtered in action["qpa_residual_filtered_orbits"]:
            if (
                not filtered["requires_qpa"]
                or filtered["structurally_closed_raw_tails"]
                or not filtered["structural_residual_raw_tails"]
            ):
                raise RuntimeError("invalid filtered residual partition")
            work.append((orbit, filtered))

    selected_work_count = len(work)
    if args.limit_classes is not None:
        if args.limit_classes <= 0:
            raise ValueError("--limit-classes must be positive")
        work = work[: args.limit_classes]

    closures = collections.Counter()
    closure_weights = collections.Counter()
    rows = []
    for ordinal, (orbit, filtered) in enumerate(work, start=1):
        class_started = time.perf_counter()
        minimal, slots = orbit_data[orbit]
        tail = int(filtered["representative_tail"])
        quotient = build_qpa_quotient(minimal, slots, tail)
        structure = qpa_structure(quotient)
        assert_target_structure(
            structure,
            expected_loewy_length=EXPECTED_LOEWY_LENGTH,
        )
        algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
        bounded = bounded_right_global_dimension(
            algebra,
            bound=args.bound,
        )
        closure = (
            f"global_dimension_greater_than_{args.bound}"
            if bounded.status == "exceeds_bound"
            else f"candidate_global_dimension_{bounded.global_dimension}"
        )
        weight = int(filtered["raw_tail_weight"])
        closures[closure] += 1
        closure_weights[closure] += weight
        rows.append(
            {
                "homogeneous_orbit": orbit,
                "filtered_orbit": int(filtered["filtered_orbit"]),
                "representative_tail": tail,
                "raw_tail_weight": weight,
                "structural_residual_raw_tails": filtered[
                    "structural_residual_raw_tails"
                ],
                "relation_components": [
                    [list(component) for component in relation]
                    for relation in filtered_relation_components(
                        minimal,
                        slots,
                        tail,
                    )
                ],
                "structure": structure,
                "bounded_right_global_dimension": bounded.to_dict(),
                "closure": closure,
                "seconds": time.perf_counter() - class_started,
            }
        )
        print(
            f"QPA {ordinal}/{len(work)} orbit={orbit} "
            f"class={filtered['filtered_orbit']} {closure}",
            file=sys.stderr,
            flush=True,
        )

    unresolved = {
        key: value
        for key, value in closures.items()
        if key.startswith("candidate_global_dimension_")
    }
    complete = len(work) == selected_work_count
    output = {
        "schema": "rank-two-dimension24-p78-gf2-bounded-qpa-v1",
        "status": "verified-computationally" if complete else "pilot",
        "complete": complete,
        "outcome": (
            f"exact_exclusion_for_global_dimension_at_most_{args.bound}"
            if complete and not unresolved
            else "bounded_residual_or_pilot_remains"
        ),
        "scope": (
            f"right-module QPA bound on {len(work)} of "
            f"{selected_work_count} filtered-isomorphism P78 residuals"
        ),
        "sources": {
            "census": str(args.census),
            "actions": [str(path) for path in args.actions],
        },
        "software": {
            "python": platform.python_version(),
            "qpa_python_binding": str(Path(qpa.__file__).resolve()),
            "qpa_engine": f"qpa-rust {version('qpa-rust')}",
        },
        "conventions": {
            "field": "GF(2)",
            "arrow_counts": list(ARROWS),
            "path_multiplication": "left-to-right",
            "qpa_module_side": "right",
            "global_dimension_bound": args.bound,
        },
        "counts": {
            "action_homogeneous_orbits": len(action_rows),
            "input_qpa_residual_filtered_orbits": selected_work_count,
            "input_qpa_residual_raw_tail_weight": sum(
                int(
                    row["counts"]["qpa_residual_raw_tail_weight"]
                )
                for row in action_rows
            ),
            "checked_qpa_residual_filtered_orbits": len(work),
            "checked_qpa_residual_raw_tail_weight": sum(
                row["raw_tail_weight"] for row in rows
            ),
            "closure_orbit_distribution": dict(sorted(closures.items())),
            "closure_raw_tail_weight_distribution": dict(
                sorted(closure_weights.items())
            ),
            "unresolved_orbit_distribution": dict(sorted(unresolved.items())),
        },
        "rows": rows,
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))
    print(f"seconds={output['seconds']:.3f}")


if __name__ == "__main__":
    main()
