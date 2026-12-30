#!/usr/bin/env python3
"""GS-6E: single-line degree-3 extensions of GF(3) Gorenstein anchors.

For each Gorenstein row of the given GS-6 data files, enlarge the degree-3
relation space by each line of the quotient (line representatives are
normalized to leading coefficient 1) and rerun the two-sided verdict.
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
gs6 = load("stratum6-gf3-quadratic-loewy4.py")

Q = 3


def quotient_line_reps(dimension, subspace_rows):
    """One leading-1 representative per line of F_3^d modulo the subspace."""

    pivots = {}
    for row in subspace_rows:
        for column, value in enumerate(row):
            if value:
                pivots[column] = row
                break

    def reduce(vector):
        vector = list(vector)
        for column in range(dimension):
            if vector[column] and column in pivots:
                factor = vector[column]
                row = pivots[column]
                vector = [
                    (vector[j] - factor * row[j]) % Q
                    for j in range(dimension)
                ]
        return tuple(vector)

    seen = set()
    import itertools

    for vector in itertools.product(range(Q), repeat=dimension):
        if not any(vector):
            continue
        reduced = reduce(vector)
        if not any(reduced) or reduced in seen:
            continue
        first = next(v for v in reduced if v)
        inverse = pow(first, Q - 2, Q)
        normalized = tuple((v * inverse) % Q for v in reduced)
        if normalized in seen:
            continue
        seen.add(normalized)
        seen.add(tuple((2 * v) % Q for v in normalized))
        yield normalized


def build_extended(parent, generators, spaces, choice2, extra):
    relations = []
    for component, space in spaces[2].items():
        for row in choice2[component]:
            element = None
            for position, value in enumerate(row):
                if not value:
                    continue
                term = None
                for name in space.paths[position]:
                    factor = generators[name]
                    term = factor if term is None else term * factor
                for _ in range(value):
                    element = term if element is None else element + term
            relations.append(element)
    extra_component, extra_row = extra
    space = spaces[3][extra_component]
    element = None
    for position, value in enumerate(extra_row):
        if not value:
            continue
        term = None
        for name in space.paths[position]:
            factor = generators[name]
            term = factor if term is None else term * factor
        for _ in range(value):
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
        spaces = gs6.build_component_spaces(arrows)
        field = qpa.Field.prime(Q)
        quiver = qpa.Quiver.indexed(2, [(s, t, n) for n, s, t in arrows])
        parent = qpa.PathAlgebra(field, quiver)
        generators = {name: parent.generator(name) for name, _, _ in arrows}
        components3 = sorted(spaces[3])
        dim3 = sum(spaces[3][c].dimension for c in components3)

        anchors = [
            row for row in source["rows"] if row["status"] == "gorenstein"
        ]
        counters[f"anchor_points_{quiver_name}"] = len(anchors)
        for anchor in anchors:
            choice2 = {
                tuple(component): tuple(tuple(r) for r in rows_)
                for (component, rows_) in anchor["key"][0]
            }
            choice3 = {
                tuple(component): tuple(tuple(r) for r in rows_)
                for (component, rows_) in anchor["key"][1]
            }
            for component in components3:
                space = spaces[3][component]
                for line in quotient_line_reps(
                    space.dimension, choice3[component]
                ):
                    counters["extensions_enumerated"] += 1
                    extended_rank = sum(
                        len(choice3[c]) for c in components3
                    ) + 1
                    if extended_rank == dim3:
                        counters["excluded_loewy_length_below_4"] += 1
                        continue
                    algebra = build_extended(
                        parent, generators, spaces, choice2,
                        (component, line),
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
                        "extension_line": list(line),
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
                            f"[GS-6E] computed={counters['computed']}",
                            flush=True,
                        )

    summary = {
        "schema": "gorenstein-symmetry-extension-gf3-v1",
        "field": "GF(3)",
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
