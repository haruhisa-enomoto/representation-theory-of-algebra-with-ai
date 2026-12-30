#!/usr/bin/env python3
"""GS-3: single cubic-tail perturbations of Gorenstein anchor points.

For every Gorenstein row of the given stratum data files, replace one
echelon basis relation `r` (degree 2, component `(s, t)`) by `r + p` where
`p` runs over the degree-3 basis paths `s -> t` outside the recorded
degree-3 relation space.  All other relations, the degree-3 relation space,
and the `J^4` truncation stay.  The resulting algebras are in general not
length-graded; the engine dimension is recorded without a combinatorial
assertion.

Rationale: a Gorenstein symmetry counterexample must sit on the boundary of
the finite locus, and nonhomogeneous deformation is the direction the
homogeneous strata cannot see.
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


def build_perturbed_algebra(
    parent, generators, spaces, choice2, choice3,
    tail_component, tail_relation_mask, tail_mask,
):
    relations = []
    for component, space in spaces[2].items():
        for mask in stratum1.xor_basis(sorted(choice2[component])):
            element = mask_element(generators, space, mask)
            if component == tail_component and mask == tail_relation_mask:
                tail_space = spaces[3][component]
                element = element + mask_element(
                    generators, tail_space, tail_mask
                )
            relations.append(element)
    for component, space in spaces[3].items():
        for mask in stratum1.xor_basis(sorted(choice3[component])):
            relations.append(mask_element(generators, space, mask))
    for component, space in spaces[4].items():
        for path in space.paths:
            relations.append(path_element(generators, path))
    return parent.quotient(relations)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, required=True, nargs="+")
    parser.add_argument("--bound", type=int, default=8)
    parser.add_argument("--cap", type=int, default=200)
    parser.add_argument("--shard-index", type=int, default=0)
    parser.add_argument("--shard-count", type=int, default=1)
    parser.add_argument("--all-tails", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args()

    tasks = []
    engine = None
    for data_path in arguments.data:
        source = json.loads(data_path.read_text())
        engine = source["engine"]
        for row in source["rows"]:
            if row["status"] == "gorenstein":
                tasks.append((source["quiver"], row))
    tasks = tasks[arguments.shard_index :: arguments.shard_count]

    counters = Counter()
    rows = []
    candidates = []
    started = time.time()
    built = {}
    for quiver_name, anchor in tasks:
        if quiver_name not in built:
            configuration = stratum1.QUIVERS[quiver_name]
            arrows = configuration["arrows"]
            stratum1._OP_SWAPS_VERTICES = configuration["op_swaps_vertices"]
            spaces = stratum1.build_spaces(arrows)
            quiver = qpa.Quiver.indexed(
                2, [(s, t, n) for n, s, t in arrows]
            )
            parent = qpa.PathAlgebra(stratum1.FIELD, quiver)
            generators = {
                name: parent.generator(name) for name, _, _ in arrows
            }
            built[quiver_name] = (spaces, parent, generators)
        spaces, parent, generators = built[quiver_name]
        stratum1._OP_SWAPS_VERTICES = stratum1.QUIVERS[quiver_name][
            "op_swaps_vertices"
        ]
        choice2, choice3 = rebuild_choices(anchor["key"], spaces)
        counters[f"anchor_points_{quiver_name}"] += 1
        for component in sorted(spaces[2]):
            if component not in spaces[3]:
                continue
            tail_space = spaces[3][component]
            in_ideal = choice3[component]
            if arguments.all_tails:
                ideal_basis = sorted(
                    stratum1.xor_basis(sorted(in_ideal)),
                    key=int.bit_length,
                    reverse=True,
                )

                def reduce(vector):
                    for pivot in ideal_basis:
                        if vector >> (pivot.bit_length() - 1) & 1:
                            vector ^= pivot
                    return vector

                seen = set()
                tails = []
                for vector in range(1, 1 << tail_space.dimension):
                    reduced = reduce(vector)
                    if reduced and reduced not in seen:
                        seen.add(reduced)
                        tails.append(reduced)
            else:
                tails = []
                for position in range(tail_space.dimension):
                    if (1 << position) in in_ideal:
                        counters["skipped_tail_inside_ideal"] += 1
                        continue
                    tails.append(1 << position)
            for mask in stratum1.xor_basis(sorted(choice2[component])):
                for tail in tails:
                    counters["perturbations_enumerated"] += 1
                    algebra = build_perturbed_algebra(
                        parent, generators, spaces, choice2, choice3,
                        component, mask, tail,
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
                        "tail_relation_mask": mask,
                        "tail_mask": tail,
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
                            f"[GS-3 shard {arguments.shard_index}] "
                            f"computed={counters['computed']} "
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
        "schema": "gorenstein-symmetry-cubic-tail-gf2-v1",
        "description": (
            "single cubic-tail perturbations of Gorenstein anchors: one "
            "degree-2 echelon relation gets one degree-3 basis path tail "
            "outside the recorded degree-3 relation space"
        ),
        "field": "GF(2)",
        "engine": engine,
        "syzygy_bound": arguments.bound,
        "syzygy_dimension_cap": arguments.cap,
        "source_data": [str(path) for path in arguments.data],
        "shard": {
            "index": arguments.shard_index,
            "count": arguments.shard_count,
        },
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
