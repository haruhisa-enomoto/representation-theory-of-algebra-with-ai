#!/usr/bin/env python3
"""GS-2E: single-line degree-3 extensions of Gorenstein quadratic points.

For every Gorenstein row of a merged GS-2 data file, enlarge the degree-3
relation space by each of the `2^q - 1` lines of the quotient (q = codim of
the generated degree-3 part), keeping the quadratic part fixed.  Each
extension is a new length-homogeneous algebra sitting between the Gorenstein
point and deeper truncations; the two-sided verdict is run on each.

Counterexamples, if any, live at the boundary of the finite locus, which is
why the extensions are anchored at the Gorenstein points.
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

_SPEC = importlib.util.spec_from_file_location(
    "stratum1",
    Path(__file__).with_name("stratum1-two-vertex-three-arrow-loewy4-gf2.py"),
)
stratum1 = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(stratum1)


def rebuild_choices(key, spaces):
    choice2 = {
        tuple(component): frozenset(members)
        for (component, members) in key[0]
    }
    choice3 = {
        tuple(component): frozenset(members)
        for (component, members) in key[1]
    }
    if set(choice2) != set(spaces[2]) or set(choice3) != set(spaces[3]):
        raise ValueError("key components do not match the quiver spaces")
    return choice2, choice3


def quotient_lines(space_dimension, subspace):
    """One representative vector per line of F_2^d / subspace."""

    basis = sorted(
        stratum1.xor_basis(sorted(subspace)), key=int.bit_length, reverse=True
    )

    def reduce(vector):
        for pivot in basis:
            high = pivot.bit_length() - 1
            if vector >> high & 1:
                vector ^= pivot
        return vector

    seen = set()
    for vector in range(1, 1 << space_dimension):
        reduced = reduce(vector)
        if reduced == 0 or reduced in seen:
            continue
        seen.add(reduced)
        yield reduced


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

        gorenstein_rows = [
            row for row in source["rows"] if row["status"] == "gorenstein"
        ]
        counters[f"anchor_points_{quiver_name}"] = len(gorenstein_rows)
        for anchor in gorenstein_rows:
            choice2, choice3 = rebuild_choices(anchor["key"], spaces)
            for component in components3:
                space = spaces[3][component]
                for line in quotient_lines(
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
                        "anchor_id": anchor["left_selfinjective_dimension"],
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
                            f"[GS-2E] computed={counters['computed']} "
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
        "schema": "gorenstein-symmetry-extension-gf2-v1",
        "description": (
            "single-line degree-3 extensions of Gorenstein "
            "quadratic-generated points"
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
