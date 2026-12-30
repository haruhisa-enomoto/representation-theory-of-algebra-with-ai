#!/usr/bin/env python3
"""GS-4E: single-line homogeneous extensions of Loewy-5 Gorenstein anchors.

For every Gorenstein row of a GS-4 (Loewy 5, quadratic-generated) data
file, enlarge the relation space by one line and rerun the two-sided
verdict.  `--degree 4` adds a line of the degree-4 quotient (socle-level
relation, ideal `<I_2> + line + J^5`); `--degree 3` adds a line of the
degree-3 quotient, which also regenerates the degree-4 part.  Loewy
length must stay exactly 5 (extended degree-4 part proper).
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
stratum4 = load("stratum4-loewy5-quadratic-gf2.py")
extend2 = load("extend-gorenstein-points.py")


def path_element(generators, path):
    element = None
    for name in path:
        factor = generators[name]
        element = factor if element is None else element * factor
    return element


def mask_element(generators, space, mask):
    element = None
    for position in range(space.dimension):
        if mask >> position & 1:
            term = path_element(generators, space.paths[position])
            element = term if element is None else element + term
    return element


def build_extended(parent, generators, spaces, choice2, extra):
    relations = []
    for component, space in spaces[2].items():
        for mask in stratum1.xor_basis(sorted(choice2[component])):
            relations.append(mask_element(generators, space, mask))
    extra_degree, extra_component, extra_mask = extra
    relations.append(
        mask_element(
            generators, spaces[extra_degree][extra_component], extra_mask
        )
    )
    for component, space in spaces[5].items():
        for path in space.paths:
            relations.append(path_element(generators, path))
    return parent.quotient(relations)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, required=True, nargs="+")
    parser.add_argument("--degree", type=int, required=True, choices=[3, 4])
    parser.add_argument("--bound", type=int, default=8)
    parser.add_argument("--cap", type=int, default=200)
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args()

    degree = arguments.degree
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
        spaces = stratum4.build_spaces5(arrows)
        quiver = qpa.Quiver.indexed(2, [(s, t, n) for n, s, t in arrows])
        parent = qpa.PathAlgebra(stratum1.FIELD, quiver)
        generators = {name: parent.generator(name) for name, _, _ in arrows}
        dim4 = sum(space.dimension for space in spaces[4].values())

        anchors = [
            row for row in source["rows"] if row["status"] == "gorenstein"
        ]
        counters[f"anchor_points_{quiver_name}"] = len(anchors)
        for anchor in anchors:
            choices = {
                d: {
                    tuple(component): frozenset(members)
                    for (component, members) in anchor["key"][d - 2]
                }
                for d in (2, 3, 4)
            }
            for component in sorted(spaces[degree]):
                space = spaces[degree][component]
                for line in extend2.quotient_lines(
                    space.dimension, choices[degree][component]
                ):
                    counters["extensions_enumerated"] += 1
                    if degree == 3:
                        extended3 = dict(choices[3])
                        extended3[component] = stratum1.span(
                            sorted(choices[3][component] | {line}),
                            space.dimension,
                        )
                        extended4 = stratum4.generated_next(
                            arrows, spaces, extended3, 3
                        )
                    else:
                        extended4 = dict(choices[4])
                        extended4[component] = stratum1.span(
                            sorted(choices[4][component] | {line}),
                            space.dimension,
                        )
                    total4 = sum(
                        stratum1.subspace_dimension(extended4[c])
                        for c in spaces[4]
                    )
                    if total4 == dim4:
                        counters["excluded_loewy_length_below_5"] += 1
                        continue
                    algebra = build_extended(
                        parent, generators, spaces, choices[2],
                        (degree, component, line),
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
                        "extension_degree": degree,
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
                            f"[GS-4E d{degree}] "
                            f"computed={counters['computed']}",
                            flush=True,
                        )
                    if (
                        arguments.limit
                        and counters["computed"] >= arguments.limit
                    ):
                        break
                else:
                    continue
                break
            else:
                continue
            break
        else:
            continue
        break

    summary = {
        "schema": "gorenstein-symmetry-extension-loewy5-gf2-v1",
        "description": (
            f"single-line degree-{degree} extensions of Loewy-5 "
            "quadratic-generated Gorenstein points"
        ),
        "field": "GF(2)",
        "engine": engine,
        "extension_degree": degree,
        "syzygy_bound": arguments.bound,
        "syzygy_dimension_cap": arguments.cap,
        "source_data": [str(path) for path in arguments.data],
        "counters": dict(sorted(counters.items())),
        "candidates": candidates,
        "elapsed_seconds": round(time.time() - started, 2),
        "limit": arguments.limit,
        "rows": rows,
    }
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary["counters"], indent=1))


if __name__ == "__main__":
    main()
