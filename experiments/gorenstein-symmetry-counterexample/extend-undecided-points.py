#!/usr/bin/env python3
"""GS-9: single-line degree-3 extensions of slow-growth undecided points.

The finite-locus boundary approached from the infinite side: take every
escalated row where at least one side survived the full syzygy bound
without hitting the dimension cap (slow growth, behaviorally near the
finite locus), and enlarge its degree-3 relation space by each quotient
line.  One extra relation can break an (apparently periodic) syzygy
pattern on one side only, which is exactly the counterexample profile.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import time
from collections import Counter
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.gorenstein_symmetry_qpa import (  # noqa: E402
    gorenstein_symmetry_verdict,
    recheck_candidate,
)


def load(name):
    spec = importlib.util.spec_from_file_location(
        name.replace("-", "_").replace(".py", ""),
        Path(__file__).with_name(name),
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


stratum1 = load("stratum1-two-vertex-three-arrow-loewy4-gf2.py")
extend2 = load("extend-gorenstein-points.py")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, required=True, nargs="+")
    parser.add_argument("--bound", type=int, default=8)
    parser.add_argument("--cap", type=int, default=200)
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args()

    counters = Counter()
    rows = []
    candidates = []
    started = time.time()
    engine = None
    for data_path in arguments.data:
        source = json.loads(data_path.read_text())
        engine = source["engine"]
        quiver_name = source["quiver"]
        configuration = stratum1.QUIVERS[quiver_name]
        arrows = configuration["arrows"]
        stratum1._OP_SWAPS_VERTICES = configuration["op_swaps_vertices"]
        spaces = stratum1.build_spaces(arrows)
        quiver = qpa.Quiver.indexed(2, [(s, t, n) for n, s, t in arrows])
        parent = qpa.PathAlgebra(stratum1.FIELD, quiver)
        generators = {name: parent.generator(name) for name, _, _ in arrows}
        components3 = sorted(spaces[3])
        dim3 = sum(spaces[3][c].dimension for c in components3)

        anchors = [
            row
            for row in source["rows"]
            if row["status"] == "undecided"
            and (
                row["left_stop_reason"] == "bound"
                or row["right_stop_reason"] == "bound"
            )
        ]
        counters[f"anchor_points_{quiver_name}"] += len(anchors)
        for anchor in anchors:
            choice2, choice3 = extend2.rebuild_choices(
                anchor["key"], spaces
            )
            for component in components3:
                space = spaces[3][component]
                for line in extend2.quotient_lines(
                    space.dimension, choice3[component]
                ):
                    extended = dict(choice3)
                    extended[component] = stratum1.span(
                        sorted(choice3[component] | {line}),
                        space.dimension,
                    )
                    counters["extensions_enumerated"] += 1
                    total3 = sum(
                        stratum1.subspace_dimension(extended[c])
                        for c in components3
                    )
                    if total3 == dim3:
                        counters["excluded_loewy_length_below_4"] += 1
                        continue
                    algebra = stratum1.build_algebra(
                        parent, generators, spaces, choice2, extended
                    )
                    verdict = gorenstein_symmetry_verdict(
                        algebra,
                        bound=arguments.bound,
                        dimension_cap=arguments.cap,
                    )
                    counters[f"verdict_{verdict.status}"] += 1
                    counters["computed"] += 1
                    row = {
                        "quiver": quiver_name,
                        "anchor_key": anchor["key"],
                        "anchor_stop_reasons": [
                            anchor["left_stop_reason"],
                            anchor["right_stop_reason"],
                        ],
                        "extension_component": list(component),
                        "extension_line": line,
                        "algebra_dimension": int(str(algebra.dimension())),
                        "status": verdict.status,
                        "left_selfinjective_dimension": verdict.left_id,
                        "right_selfinjective_dimension": verdict.right_id,
                        "left_stop_reason": verdict.left_run.stop_reason,
                        "right_stop_reason": verdict.right_run.stop_reason,
                    }
                    if verdict.status == "counterexample_candidate":
                        recheck = recheck_candidate(
                            algebra, verdict, extra_depth=20
                        )
                        row["recheck"] = recheck.to_dict()
                        row["verdict_detail"] = verdict.to_dict()
                        candidates.append(row)
                        print("CANDIDATE:", json.dumps(row), flush=True)
                    rows.append(row)
                    if counters["computed"] % 50 == 0:
                        print(
                            f"[GS-9] computed={counters['computed']} "
                            + json.dumps(
                                {
                                    k: v
                                    for k, v in counters.items()
                                    if k.startswith("verdict_")
                                }
                            ),
                            flush=True,
                        )

    summary = {
        "schema": "gorenstein-symmetry-extension-undecided-gf2-v1",
        "description": (
            "single-line degree-3 extensions of slow-growth undecided "
            "points (escalated rows with at least one uncapped side)"
        ),
        "field": "GF(2)",
        "engine": engine,
        "syzygy_bound": arguments.bound,
        "syzygy_dimension_cap": arguments.cap,
        "source_data": [str(path) for path in arguments.data],
        "counters": dict(sorted(counters.items())),
        "candidates": candidates,
        "elapsed_seconds": round(time.time() - started, 2),
        "rows": rows,
    }
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary["counters"], indent=1))


if __name__ == "__main__":
    main()
