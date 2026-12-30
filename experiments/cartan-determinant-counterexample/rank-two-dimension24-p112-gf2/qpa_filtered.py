#!/usr/bin/env python3
"""Run a bounded QPA audit of one post-orbit D24 P112 shard."""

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
    all_same_parity_tail_slots,
    assert_target_structure,
    build_qpa_quotient,
    deserialize_signature,
    filtered_relation_components,
    qpa_structure,
)


LABEL = "D24-S04-(2,2)-P112"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--orbits", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--bound", type=int, default=5)
    parser.add_argument("--limit-orbits", type=int)
    parser.add_argument("--shard-count", type=int, default=1)
    parser.add_argument("--shard-index", type=int, default=0)
    args = parser.parse_args()

    started = time.perf_counter()
    census = json.loads(args.census.read_text())
    orbit_source = json.loads(args.orbits.read_text())
    homogeneous_orbit = int(orbit_source["homogeneous_orbit"])
    if (
        census["label"] != LABEL
        or not census["complete"]
        or orbit_source["sources"]["census"] != str(args.census)
    ):
        raise RuntimeError("input artifacts have incompatible P112 scope")
    try:
        census_orbit = next(
            row
            for row in census["orbits"]
            if int(row["homogeneous_orbit"]) == homogeneous_orbit
        )
    except StopIteration as error:
        raise RuntimeError("filtered shard names an absent orbit") from error

    residual_orbits = tuple(
        orbit_source["qpa_residual_filtered_orbits"]
    )
    if (
        args.shard_count <= 0
        or args.shard_index < 0
        or args.shard_index >= args.shard_count
    ):
        raise ValueError("invalid shard count or index")
    checked_orbits = residual_orbits[
        args.shard_index :: args.shard_count
    ]
    if args.limit_orbits is not None:
        if args.limit_orbits <= 0:
            raise ValueError("--limit-orbits must be positive")
        checked_orbits = checked_orbits[: args.limit_orbits]

    nonzero_signature = deserialize_signature(census_orbit["signature"])
    signature = (*nonzero_signature, ((), ()))
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    slots = all_same_parity_tail_slots(signature, minimal)
    if (
        len(slots)
        != census_orbit["full_multi_jump"]["tail_slot_count"]
    ):
        raise RuntimeError("P112 tail reconstruction changed")

    closures = collections.Counter()
    closure_weights = collections.Counter()
    rows = []
    for ordinal, orbit in enumerate(checked_orbits, start=1):
        tail = int(orbit["representative_tail"])
        quotient = build_qpa_quotient(minimal, slots, tail)
        structure = qpa_structure(quotient)
        assert_target_structure(structure, expected_loewy_length=7)
        algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
        bounded = bounded_right_global_dimension(
            algebra,
            bound=args.bound,
        )
        if bounded.status == "exceeds_bound":
            closure = f"global_dimension_greater_than_{args.bound}"
        else:
            closure = f"candidate_global_dimension_{bounded.global_dimension}"
        weight = int(orbit["raw_tail_weight"])
        closures[closure] += 1
        closure_weights[closure] += weight
        rows.append(
            {
                "homogeneous_orbit": homogeneous_orbit,
                "filtered_orbit": orbit["filtered_orbit"],
                "representative_tail": tail,
                "raw_tail_weight": weight,
                "structural_residual_raw_tails": orbit[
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
            }
        )
        print(
            f"orbit {homogeneous_orbit} QPA "
            f"{ordinal}/{len(checked_orbits)} {closure}",
            file=sys.stderr,
            flush=True,
        )

    complete = (
        args.shard_count == 1
        and len(checked_orbits) == len(residual_orbits)
    )
    unresolved = {
        key: value
        for key, value in closures.items()
        if key.startswith("candidate_global_dimension_")
    }
    output = {
        "schema": "rank-two-dimension24-p112-gf2-bounded-qpa-shard-v1",
        "status": "verified-computationally" if complete else "pilot",
        "complete": complete,
        "outcome": (
            f"exact_shard_exclusion_for_global_dimension_at_most_{args.bound}"
            if complete and not unresolved
            else "bounded_residual_or_pilot_remains"
        ),
        "scope": (
            f"right-module QPA bound on {len(checked_orbits)} of "
            f"{len(residual_orbits)} post-filtered-orbit P112 residuals "
            f"in homogeneous orbit {homogeneous_orbit}"
        ),
        "sources": {
            "census": str(args.census),
            "orbits": str(args.orbits),
        },
        "homogeneous_orbit": homogeneous_orbit,
        "shard": {
            "count": args.shard_count,
            "index": args.shard_index,
        },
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
            "input_qpa_residual_filtered_orbits": len(residual_orbits),
            "input_qpa_residual_raw_tail_weight": orbit_source["counts"][
                "qpa_residual_raw_tail_weight"
            ],
            "checked_qpa_residual_filtered_orbits": len(checked_orbits),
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
