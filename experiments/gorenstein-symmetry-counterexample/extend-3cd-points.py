#!/usr/bin/env python3
"""GS-5E: single-line degree-3 extensions of the 3CD Gorenstein anchors.

Same rationale as GS-2E, for the three-simple class `3CD`: enlarge the
degree-3 relation space of each Gorenstein anchor by one quotient line and
rerun the two-sided verdict.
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
        name.replace("-", "_"),
        Path(__file__).with_name(name),
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


stratum1 = load("stratum1-two-vertex-three-arrow-loewy4-gf2.py")
stratum5 = load("stratum5-three-simples-quadratic-gf2.py")


def build_extended(parent, generators, spaces, choice2, choice3):
    relations = []
    for degree, choice in ((2, choice2), (3, choice3)):
        for component, space in spaces[degree].items():
            for mask in stratum1.xor_basis(sorted(choice[component])):
                element = None
                for position in range(space.dimension):
                    if mask >> position & 1:
                        term = None
                        for name in space.paths[position]:
                            factor = generators[name]
                            term = (
                                factor if term is None else term * factor
                            )
                        element = term if element is None else element + term
                relations.append(element)
    for component, space in spaces[4].items():
        for path in space.paths:
            term = None
            for name in path:
                factor = generators[name]
                term = factor if term is None else term * factor
            relations.append(term)
    return parent.quotient(relations)


def quotient_lines(space_dimension, subspace):
    basis = sorted(
        stratum1.xor_basis(sorted(subspace)),
        key=int.bit_length,
        reverse=True,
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
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--bound", type=int, default=8)
    parser.add_argument("--cap", type=int, default=200)
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args()

    source = json.loads(arguments.data.read_text())
    quiver_name = source["quiver"]
    configuration = stratum5.QUIVERS3[quiver_name]
    arrows = configuration["arrows"]
    spaces = stratum5.build_spaces3(arrows)
    quiver = qpa.Quiver.indexed(3, [(s, t, n) for n, s, t in arrows])
    parent = qpa.PathAlgebra(stratum1.FIELD, quiver)
    generators = {name: parent.generator(name) for name, _, _ in arrows}
    components3 = sorted(spaces[3])
    dim3 = sum(spaces[3][c].dimension for c in components3)

    counters = Counter()
    rows = []
    candidates = []
    started = time.time()
    anchors = [
        row for row in source["rows"] if row["status"] == "gorenstein"
    ]
    counters["anchor_points"] = len(anchors)
    for anchor in anchors:
        choice2 = {
            tuple(component): frozenset(members)
            for (component, members) in anchor["key"][0]
        }
        choice3 = {
            tuple(component): frozenset(members)
            for (component, members) in anchor["key"][1]
        }
        for component in components3:
            space = spaces[3][component]
            for line in quotient_lines(space.dimension, choice3[component]):
                extended = dict(choice3)
                extended[component] = stratum1.span(
                    sorted(choice3[component] | {line}), space.dimension
                )
                counters["extensions_enumerated"] += 1
                total3 = sum(
                    stratum1.subspace_dimension(extended[c])
                    for c in components3
                )
                if total3 == dim3:
                    counters["excluded_loewy_length_below_4"] += 1
                    continue
                algebra = build_extended(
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

    summary = {
        "schema": "gorenstein-symmetry-extension-3cd-gf2-v1",
        "field": "GF(2)",
        "engine": source["engine"],
        "syzygy_bound": arguments.bound,
        "syzygy_dimension_cap": arguments.cap,
        "source_data": str(arguments.data),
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
