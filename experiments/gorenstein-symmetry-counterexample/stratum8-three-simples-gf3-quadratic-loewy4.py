#!/usr/bin/env python3
"""Stratum GS-8: three-simple quadratic-generated Loewy-4 GF(3) sieve.

The GS-5/GS-7 three-simple quiver classes rerun over GF(3): the 3-cycle
plus one or two extra arrows, quadratic-generated ideals `<I_2> + J^4`,
Loewy length exactly 4.  F_3 subspaces are enumerated as canonical RREFs
(machinery shared with GS-6); opposite folding uses each class's validated
vertex involution.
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


stratum1 = load("stratum1-two-vertex-three-arrow-loewy4-gf2.py")
stratum5 = load("stratum5-three-simples-quadratic-gf2.py")
gs6 = load("stratum6-gf3-quadratic-loewy4.py")

Q = 3


def opposite_choices(choices, spaces, op_names, op_vertices):
    answer = {}
    for degree in (2, 3):
        transformed = {}
        for component, space in spaces[degree].items():
            source, target = component
            op_component = (op_vertices[target], op_vertices[source])
            op_space = spaces[degree][op_component]
            vectors = []
            for row in choices[degree][component]:
                vector = [0] * op_space.dimension
                for position, value in enumerate(row):
                    if value:
                        path = space.paths[position]
                        op_path = tuple(
                            op_names[name] for name in reversed(path)
                        )
                        vector[op_space.index[op_path]] = value
                vectors.append(vector)
            transformed[op_component] = gs6.rref(
                vectors, op_space.dimension
            )
        answer[degree] = transformed
    return answer


def generated_degree_three(arrows, spaces, choice2):
    endpoints = {name: (source, target) for name, source, target in arrows}
    generated = {component: [] for component in spaces[3]}
    for component, space in spaces[2].items():
        source, target = component
        for row in choice2[component]:
            entries = [
                (space.paths[position], value)
                for position, value in enumerate(row)
                if value
            ]
            for name, (arrow_source, arrow_target) in endpoints.items():
                if arrow_target == source:
                    new_component = (arrow_source, target)
                    if new_component not in spaces[3]:
                        continue
                    target_space = spaces[3][new_component]
                    vector = [0] * target_space.dimension
                    for path, value in entries:
                        vector[target_space.index[(name,) + path]] = value
                    generated[new_component].append(vector)
                if arrow_source == target:
                    new_component = (source, arrow_target)
                    if new_component not in spaces[3]:
                        continue
                    target_space = spaces[3][new_component]
                    vector = [0] * target_space.dimension
                    for path, value in entries:
                        vector[target_space.index[path + (name,)]] = value
                    generated[new_component].append(vector)
    return {
        component: gs6.rref(vectors, spaces[3][component].dimension)
        for component, vectors in generated.items()
    }


def presentation_key(choices, spaces):
    return tuple(
        tuple(
            (component, choices[degree][component])
            for component in sorted(spaces[degree])
        )
        for degree in (2, 3)
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--quiver", required=True, choices=sorted(stratum5.QUIVERS3)
    )
    parser.add_argument("--bound", type=int, default=8)
    parser.add_argument("--cap", type=int, default=200)
    parser.add_argument("--min-dim", type=int, default=0)
    parser.add_argument("--max-dim", type=int, default=10**6)
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--shard-index", type=int, default=0)
    parser.add_argument("--shard-count", type=int, default=1)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--progress", type=Path, required=True)
    arguments = parser.parse_args()

    configuration = stratum5.QUIVERS3[arguments.quiver]
    arrows = configuration["arrows"]
    op_names = configuration["op_arrow_names"]
    op_vertices = configuration["op_vertex_map"]
    spaces = stratum5.build_spaces3(arrows)
    components2 = sorted(spaces[2])
    components3 = sorted(spaces[3])
    dim2 = sum(space.dimension for space in spaces[2].values())
    dim3 = sum(space.dimension for space in spaces[3].values())
    field = qpa.Field.prime(Q)
    quiver = qpa.Quiver.indexed(3, [(s, t, n) for n, s, t in arrows])
    parent = qpa.PathAlgebra(field, quiver)
    generators = {name: parent.generator(name) for name, _, _ in arrows}

    choices2 = [
        dict(zip(components2, selection))
        for selection in itertools.product(
            *[
                gs6.all_subspaces_f3(spaces[2][component].dimension)
                for component in components2
            ]
        )
    ]
    choices2 = choices2[arguments.shard_index :: arguments.shard_count]

    counters = Counter()
    verdict_rows = []
    candidates = []
    started = time.time()
    arguments.progress.parent.mkdir(parents=True, exist_ok=True)
    progress_handle = open(arguments.progress, "w", encoding="utf-8")
    for choice2 in choices2:
        counters["ideal_pairs_enumerated"] += 1
        choice3 = generated_degree_three(arrows, spaces, choice2)
        choices = {2: choice2, 3: choice3}
        totals = {
            2: sum(len(choice2[c]) for c in components2),
            3: sum(len(choice3[c]) for c in components3),
        }
        if totals[3] == dim3:
            counters["excluded_loewy_length_below_4"] += 1
            continue
        key = presentation_key(choices, spaces)
        op_key = presentation_key(
            opposite_choices(choices, spaces, op_names, op_vertices), spaces
        )
        if op_key < key:
            counters["folded_into_opposite"] += 1
            continue
        if all(
            gs6.is_coordinate(choices[degree][component])
            for degree in (2, 3)
            for component in spaces[degree]
        ):
            counters["excluded_visibly_monomial"] += 1
            continue
        expected_dimension = 3 + len(arrows) + (dim2 - totals[2]) + (
            dim3 - totals[3]
        )
        if not (
            arguments.min_dim <= expected_dimension <= arguments.max_dim
        ):
            counters["skipped_dimension_range"] += 1
            continue
        algebra = gs6.build_algebra_f3(parent, generators, spaces, choice2)
        actual_dimension = int(str(algebra.dimension()))
        if actual_dimension != expected_dimension:
            raise RuntimeError(
                f"dimension mismatch: expected {expected_dimension}, "
                f"engine returned {actual_dimension}"
            )
        verdict = gorenstein_symmetry_verdict(
            algebra, bound=arguments.bound, dimension_cap=arguments.cap
        )
        counters[f"verdict_{verdict.status}"] += 1
        counters["computed"] += 1
        row = {
            "key": [
                [[list(component), [list(r) for r in subspace]]
                 for component, subspace in part]
                for part in key
            ],
            "algebra_dimension": actual_dimension,
            "status": verdict.status,
            "left_selfinjective_dimension": verdict.left_id,
            "right_selfinjective_dimension": verdict.right_id,
            "left_stop_reason": verdict.left_run.stop_reason,
            "right_stop_reason": verdict.right_run.stop_reason,
        }
        if verdict.status == "counterexample_candidate":
            recheck = recheck_candidate(algebra, verdict, extra_depth=20)
            row["recheck"] = recheck.to_dict()
            row["verdict_detail"] = verdict.to_dict()
            candidates.append(row)
            print("CANDIDATE:", json.dumps(row), flush=True)
        verdict_rows.append(row)
        progress_handle.write(json.dumps(row) + "\n")
        progress_handle.flush()
        if counters["computed"] % 100 == 0:
            elapsed = time.time() - started
            print(
                f"[GS8 {arguments.quiver} shard {arguments.shard_index}] "
                f"computed={counters['computed']} "
                f"rate={counters['computed'] / elapsed:.2f}/s",
                flush=True,
            )
        if arguments.limit and counters["computed"] >= arguments.limit:
            break
    progress_handle.close()

    gorenstein_values = Counter(
        row["left_selfinjective_dimension"]
        for row in verdict_rows
        if row["status"] == "gorenstein"
    )
    summary = {
        "schema": "gorenstein-symmetry-stratum8-three-simples-gf3-v1",
        "quiver": arguments.quiver,
        "arrows": [list(row) for row in arrows],
        "field": "GF(3)",
        "engine": {
            "package": "qpa",
            "version": stratum1.version("qpa-rust"),
            "module_side": "right",
            "path_product_convention": "left to right",
        },
        "syzygy_bound": arguments.bound,
        "syzygy_dimension_cap": arguments.cap,
        "loewy_length": "exactly 4 (J^4 contained in I, J^3 not)",
        "ideal_class": "quadratic-generated plus J^4 truncation",
        "opposite_folding": True,
        "dimension_range": [arguments.min_dim, arguments.max_dim],
        "shard": {
            "index": arguments.shard_index,
            "count": arguments.shard_count,
        },
        "counters": dict(sorted(counters.items())),
        "gorenstein_value_distribution": {
            str(k): v for k, v in sorted(gorenstein_values.items())
        },
        "candidates": candidates,
        "elapsed_seconds": round(time.time() - started, 2),
        "limit": arguments.limit,
        "rows": verdict_rows,
    }
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary["counters"], indent=1))


if __name__ == "__main__":
    main()
