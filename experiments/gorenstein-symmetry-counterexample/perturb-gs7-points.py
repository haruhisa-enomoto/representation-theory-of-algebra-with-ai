#!/usr/bin/env python3
"""GS-7T: cubic-tail perturbations of GF(2) three-simple Gorenstein anchors.

For each Gorenstein row of the given GS-7 data files, each I_2 basis
relation `r` in component `c`, and each nonzero coset of the degree-3
quotient in `c` (cosets are the exact dedup: tails differing by an ideal
element generate the same ideal), run the verdict on the algebra with `r`
replaced by `r + t`, keeping `J^4` in the ideal.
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
stratum5 = load("stratum5-three-simples-quadratic-gf2.py")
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


def build_perturbed(
    parent, generators, spaces, choice2,
    tail_component, tail_relation_mask, tail_mask,
):
    relations = []
    for component, space in spaces[2].items():
        for mask in stratum1.xor_basis(sorted(choice2[component])):
            element = mask_element(generators, space, mask)
            if component == tail_component and mask == tail_relation_mask:
                element = element + mask_element(
                    generators, spaces[3][component], tail_mask
                )
            relations.append(element)
    for component, space in spaces[4].items():
        for path in space.paths:
            relations.append(path_element(generators, path))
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
        configuration = stratum5.QUIVERS3[quiver_name]
        arrows = configuration["arrows"]
        spaces = stratum5.build_spaces3(arrows)
        quiver = qpa.Quiver.indexed(3, [(s, t, n) for n, s, t in arrows])
        parent = qpa.PathAlgebra(stratum1.FIELD, quiver)
        generators = {name: parent.generator(name) for name, _, _ in arrows}

        anchors = [
            row for row in source["rows"] if row["status"] == "gorenstein"
        ]
        counters[f"anchor_points_{quiver_name}"] = len(anchors)
        for anchor in anchors:
            choice2 = {
                tuple(component): frozenset(members)
                for (component, members) in anchor["key"][0]
            }
            choice3 = {
                tuple(component): frozenset(members)
                for (component, members) in anchor["key"][1]
            }
            for component, subspace in choice2.items():
                if component not in spaces[3]:
                    continue
                for relation_mask in stratum1.xor_basis(sorted(subspace)):
                    for tail in extend2.quotient_lines(
                        spaces[3][component].dimension, choice3[component]
                    ):
                        counters["tails_enumerated"] += 1
                        algebra = build_perturbed(
                            parent, generators, spaces, choice2,
                            component, relation_mask, tail,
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
                            "anchor_id": anchor[
                                "left_selfinjective_dimension"
                            ],
                            "tail_component": list(component),
                            "tail_relation_mask": relation_mask,
                            "tail_mask": tail,
                            "algebra_dimension": int(
                                str(algebra.dimension())
                            ),
                            "status": verdict.status,
                            "left_selfinjective_dimension": verdict.left_id,
                            "right_selfinjective_dimension":
                                verdict.right_id,
                            "left_stop_reason": verdict.left_run.stop_reason,
                            "right_stop_reason":
                                verdict.right_run.stop_reason,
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
        "schema": "gorenstein-symmetry-perturbation-gs7-gf2-v1",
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
