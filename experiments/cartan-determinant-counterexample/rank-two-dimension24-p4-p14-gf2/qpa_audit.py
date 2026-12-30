#!/usr/bin/env python3
"""QPA target and bounded-homology audit of a D24 filtered census."""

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
    TARGET_DIMENSION,
    all_same_parity_tail_slots,
    assert_target_structure,
    build_qpa_quotient,
    deserialize_signature,
    filtered_relation_components,
    qpa_structure,
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--bound", type=int, default=5)
    parser.add_argument("--limit-residuals", type=int)
    parser.add_argument(
        "--resume",
        type=Path,
        help="reuse a prior audit's complete structure table and checked rows",
    )
    args = parser.parse_args()

    started = time.perf_counter()
    source = json.loads(args.census.read_text())
    if (
        not source["complete"]
        or source["full_tail_cover"][
            "target_dimension_raw_tail_count"
        ]
        != len(source["flat_tails"])
    ):
        raise RuntimeError("input census is not a complete flat-tail cover")
    signature = deserialize_signature(source["signature"])
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    slots = all_same_parity_tail_slots(signature, minimal)
    if len(slots) != source["full_tail_cover"]["tail_slot_count"]:
        raise RuntimeError("full tail capacity reconstruction changed")

    expected_loewy = len(signature)
    flat_tails = tuple(int(tail) for tail in source["flat_tails"])
    residual_tails = tuple(
        int(row["tail"]) for row in source["residual_rows"]
    )
    residual_set = set(residual_tails)
    if len(residual_set) != len(residual_tails):
        raise RuntimeError("residual tails are not unique")
    if not residual_set <= set(flat_tails):
        raise RuntimeError("a residual is not in the flat cover")

    resumed_rows = {}
    if args.resume is not None:
        resume = json.loads(args.resume.read_text())
        if (
            resume["source"] != str(args.census)
            or resume["counts"]["qpa_structurally_validated"]
            != len(flat_tails)
        ):
            raise RuntimeError("resume artifact has incompatible scope")
        structures = resume["structures_by_tail"]
        if set(structures) != {str(tail) for tail in flat_tails}:
            raise RuntimeError("resume structure keys do not cover flat tails")
        for structure in structures.values():
            assert_target_structure(structure, expected_loewy)
        resumed_rows = {
            int(row["tail"]): row for row in resume["rows"]
        }
        if len(resumed_rows) != len(resume["rows"]):
            raise RuntimeError("resume homology rows are not unique")
        if not set(resumed_rows) <= residual_set:
            raise RuntimeError("resume contains a nonresidual tail")
    else:
        structures = {}
        for ordinal, tail in enumerate(flat_tails, start=1):
            quotient = build_qpa_quotient(minimal, slots, tail)
            structure = qpa_structure(quotient)
            assert_target_structure(structure, expected_loewy)
            structures[str(tail)] = structure
            if ordinal % 50 == 0:
                print(
                    f"structure {ordinal}/{len(flat_tails)}",
                    file=sys.stderr,
                    flush=True,
                )

    checked_residuals = residual_tails
    if args.limit_residuals is not None:
        if args.limit_residuals <= 0:
            raise ValueError("--limit-residuals must be positive")
        checked_residuals = residual_tails[: args.limit_residuals]

    checked_set = set(checked_residuals)
    rows = [
        resumed_rows[tail]
        for tail in checked_residuals
        if tail in resumed_rows
    ]
    closures = collections.Counter(row["closure"] for row in rows)
    new_tails = tuple(
        tail for tail in checked_residuals if tail not in resumed_rows
    )
    for ordinal, tail in enumerate(new_tails, start=1):
        quotient = build_qpa_quotient(minimal, slots, tail)
        algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
        bounded_result = bounded_right_global_dimension(
            algebra,
            bound=args.bound,
        )
        bounded = bounded_result.to_dict()
        if bounded_result.status == "exceeds_bound":
            closure = f"global_dimension_greater_than_{args.bound}"
        else:
            closure = (
                f"candidate_global_dimension_{bounded_result.global_dimension}"
            )
        closures[closure] += 1
        rows.append(
            {
                "tail": tail,
                "relation_components": [
                    [list(component) for component in relation]
                    for relation in filtered_relation_components(
                        minimal,
                        slots,
                        tail,
                    )
                ],
                "structure": structures[str(tail)],
                "root_simple_syzygy_cycle": None,
                "bounded_right_global_dimension": bounded,
                "closure": closure,
            }
        )
        if ordinal % 20 == 0:
            print(
                f"new homology {ordinal}/{len(new_tails)}",
                file=sys.stderr,
                flush=True,
            )

    rows.sort(key=lambda row: residual_tails.index(int(row["tail"])))
    if {int(row["tail"]) for row in rows} != checked_set:
        raise RuntimeError("merged homology rows do not match requested scope")
    complete = len(checked_residuals) == len(residual_tails)
    unresolved_categories = {
        key: value
        for key, value in closures.items()
        if key.startswith("candidate_global_dimension_")
    }
    output = {
        "schema": (
            f"rank-two-dimension24-{source['profile'].lower()}-"
            "gf2-qpa-audit-v1"
        ),
        "status": "verified-computationally" if complete else "pilot",
        "complete": complete,
        "outcome": (
            f"exact_complete_exclusion_for_global_dimension_at_most_{args.bound}"
            if complete and not unresolved_categories
            else "bounded_residual_or_pilot_remains"
        ),
        "scope": (
            f"QPA structure on all {len(flat_tails)} raw target tails and "
            f"right-module homology on {len(checked_residuals)} of "
            f"{len(residual_tails)} structural residuals"
        ),
        "source": str(args.census),
        "resume_source": (
            None if args.resume is None else str(args.resume)
        ),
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
            "target_dimension": TARGET_DIMENSION,
            "target_profile": source["conventions"]["profile_layers"],
            "global_dimension_bound": args.bound,
        },
        "counts": {
            "input_flat_raw_tails": len(flat_tails),
            "qpa_structurally_validated": len(structures),
            "input_structural_residual_raw_tails": len(residual_tails),
            "checked_structural_residual_raw_tails": len(checked_residuals),
            "closure_distribution": dict(sorted(closures.items())),
            "unresolved_category_distribution": dict(
                sorted(unresolved_categories.items())
            ),
        },
        "structures_by_tail": structures,
        "rows": rows,
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))
    print(f"seconds={output['seconds']:.3f}")


if __name__ == "__main__":
    main()
