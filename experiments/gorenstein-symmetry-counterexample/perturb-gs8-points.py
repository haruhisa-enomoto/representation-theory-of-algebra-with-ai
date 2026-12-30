#!/usr/bin/env python3
"""GS-8T: cubic-tail perturbations of GF(3) three-simple Gorenstein anchors.

For each Gorenstein row of the given GS-8 data files, each RREF basis
relation `r` in component `c`, and each nonzero coset of the degree-3
quotient in `c`, run the verdict on the algebra with `r` replaced by
`r + t`.  Full cosets (not lines): over GF(3) the tails `t` and `2t`
give different ideals in general (they correspond to perturbing `r` and
`2r`), and enumerating full cosets on RREF rows covers both.
"""

from __future__ import annotations

import argparse
import importlib.util
import itertools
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


stratum5 = load("stratum5-three-simples-quadratic-gf2.py")

Q = 3


def quotient_coset_reps(dimension, subspace_rows):
    """All nonzero reduced coset representatives of F_3^d mod subspace."""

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
    for vector in itertools.product(range(Q), repeat=dimension):
        reduced = reduce(vector)
        if not any(reduced) or reduced in seen:
            continue
        seen.add(reduced)
        yield reduced


def value_element(generators, space, vector):
    element = None
    for position, value in enumerate(vector):
        if not value:
            continue
        term = None
        for name in space.paths[position]:
            factor = generators[name]
            term = factor if term is None else term * factor
        for _ in range(value):
            element = term if element is None else element + term
    return element


def build_perturbed(
    parent, generators, spaces, choice2,
    tail_component, tail_relation_row, tail_vector,
):
    relations = []
    for component, space in spaces[2].items():
        for row in choice2[component]:
            element = value_element(generators, space, row)
            if component == tail_component and row == tail_relation_row:
                element = element + value_element(
                    generators, spaces[3][component], tail_vector
                )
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
        configuration = stratum5.QUIVERS3[quiver_name]
        arrows = configuration["arrows"]
        spaces = stratum5.build_spaces3(arrows)
        field = qpa.Field.prime(Q)
        quiver = qpa.Quiver.indexed(3, [(s, t, n) for n, s, t in arrows])
        parent = qpa.PathAlgebra(field, quiver)
        generators = {name: parent.generator(name) for name, _, _ in arrows}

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
            for component, relation_rows in choice2.items():
                if component not in spaces[3]:
                    continue
                for relation_row in relation_rows:
                    for tail in quotient_coset_reps(
                        spaces[3][component].dimension, choice3[component]
                    ):
                        counters["tails_enumerated"] += 1
                        algebra = build_perturbed(
                            parent, generators, spaces, choice2,
                            component, relation_row, tail,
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
                            "tail_relation_row": list(relation_row),
                            "tail_vector": list(tail),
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
        "schema": "gorenstein-symmetry-perturbation-gs8-gf3-v1",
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
