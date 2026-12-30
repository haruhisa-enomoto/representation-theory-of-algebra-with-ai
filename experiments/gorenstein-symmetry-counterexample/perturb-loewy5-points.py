#!/usr/bin/env python3
"""GS-4T: tail perturbations of Loewy-5 quadratic Gorenstein anchors.

For each Gorenstein row of the given GS-4 data files, each I_2 basis
relation `r` in component `c`, and each nonzero pair of coset
representatives `(t3, t4)` of the degree-3 and degree-4 quotients in `c`
(cosets modulo the ideal parts are the exact dedup), run the verdict on
the algebra with `r` replaced by `r + t3 + t4`, keeping `J^5` in the
ideal.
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


def build_perturbed(
    parent, generators, spaces, choice2,
    tail_component, tail_relation_mask, tail3, tail4,
):
    relations = []
    for component, space in spaces[2].items():
        for mask in stratum1.xor_basis(sorted(choice2[component])):
            element = mask_element(generators, space, mask)
            if component == tail_component and mask == tail_relation_mask:
                for degree, tail in ((3, tail3), (4, tail4)):
                    if tail:
                        element = element + mask_element(
                            generators, spaces[degree][component], tail
                        )
            relations.append(element)
    for component, space in spaces[5].items():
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
        configuration = stratum1.QUIVERS[quiver_name]
        arrows = configuration["arrows"]
        spaces = stratum4.build_spaces5(arrows)
        quiver = qpa.Quiver.indexed(2, [(s, t, n) for n, s, t in arrows])
        parent = qpa.PathAlgebra(stratum1.FIELD, quiver)
        generators = {name: parent.generator(name) for name, _, _ in arrows}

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
            for component, subspace in choices[2].items():
                reps3 = [0]
                if component in spaces[3]:
                    reps3 += list(
                        extend2.quotient_lines(
                            spaces[3][component].dimension,
                            choices[3][component],
                        )
                    )
                reps4 = [0]
                if component in spaces[4]:
                    reps4 += list(
                        extend2.quotient_lines(
                            spaces[4][component].dimension,
                            choices[4][component],
                        )
                    )
                for relation_mask in stratum1.xor_basis(sorted(subspace)):
                    for tail3 in reps3:
                        for tail4 in reps4:
                            if not tail3 and not tail4:
                                continue
                            counters["tails_enumerated"] += 1
                            algebra = build_perturbed(
                                parent, generators, spaces, choices[2],
                                component, relation_mask, tail3, tail4,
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
                                "tail3_mask": tail3,
                                "tail4_mask": tail4,
                                "algebra_dimension": int(
                                    str(algebra.dimension())
                                ),
                                "status": verdict.status,
                                "left_selfinjective_dimension":
                                    verdict.left_id,
                                "right_selfinjective_dimension":
                                    verdict.right_id,
                                "left_stop_reason":
                                    verdict.left_run.stop_reason,
                                "right_stop_reason":
                                    verdict.right_run.stop_reason,
                            }
                            if (
                                verdict.status
                                == "counterexample_candidate"
                            ):
                                recheck = recheck_candidate(
                                    algebra, verdict, extra_depth=20
                                )
                                row["recheck"] = recheck.to_dict()
                                row["verdict_detail"] = verdict.to_dict()
                                candidates.append(row)
                                print(
                                    "CANDIDATE:", json.dumps(row),
                                    flush=True,
                                )
                            rows.append(row)
                            if counters["computed"] % 50 == 0:
                                print(
                                    "[GS-4T] computed="
                                    f"{counters['computed']}",
                                    flush=True,
                                )

    summary = {
        "schema": "gorenstein-symmetry-perturbation-loewy5-gf2-v1",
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
