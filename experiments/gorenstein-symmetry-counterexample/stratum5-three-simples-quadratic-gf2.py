#!/usr/bin/env python3
"""Stratum GS-5: three-simple quadratic-generated Loewy-4 GF(2) sieve.

Three-vertex quivers built from the oriented 3-cycle `a: 1->2`, `b: 2->3`,
`c: 3->1` plus one extra arrow:

- `3CL`: loop `x: 1->1`;
- `3CD`: parallel arrow `e: 1->2`;
- `3CR`: reverse arrow `d: 2->1`.

Each class is isomorphic to its opposite through the recorded vertex
permutation, so presentations are folded under that involution.  Ideals are
`<I_2> + J^4` with quotient Loewy length exactly 4, `I_2` any componentwise
GF(2) subspace of the degree-2 path space.  Verdict method as in GS-1.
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

_SPEC = importlib.util.spec_from_file_location(
    "stratum1",
    Path(__file__).with_name("stratum1-two-vertex-three-arrow-loewy4-gf2.py"),
)
stratum1 = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(stratum1)

QUIVERS3 = {
    "3CL": {
        "arrows": [
            ("x", 1, 1), ("a", 1, 2), ("b", 2, 3), ("c", 3, 1),
        ],
        "op_arrow_names": {"x": "x", "a": "c", "b": "b", "c": "a"},
        "op_vertex_map": {1: 1, 2: 3, 3: 2},
    },
    "3CD": {
        "arrows": [
            ("a", 1, 2), ("e", 1, 2), ("b", 2, 3), ("c", 3, 1),
        ],
        "op_arrow_names": {"a": "a", "e": "e", "b": "c", "c": "b"},
        "op_vertex_map": {1: 2, 2: 1, 3: 3},
    },
    "3CR": {
        "arrows": [
            ("a", 1, 2), ("b", 2, 3), ("c", 3, 1), ("d", 2, 1),
        ],
        "op_arrow_names": {"a": "a", "b": "c", "c": "b", "d": "d"},
        "op_vertex_map": {1: 2, 2: 1, 3: 3},
    },
    "3CDD": {
        "arrows": [
            ("a", 1, 2), ("e", 1, 2), ("b", 2, 3), ("f", 2, 3),
            ("c", 3, 1),
        ],
        "op_arrow_names": {"a": "b", "b": "a", "e": "f", "f": "e", "c": "c"},
        "op_vertex_map": {1: 3, 2: 2, 3: 1},
    },
    "3CDR": {
        "arrows": [
            ("a", 1, 2), ("e", 1, 2), ("b", 2, 3), ("c", 3, 1),
            ("d", 2, 1),
        ],
        "op_arrow_names": {"a": "a", "e": "e", "b": "c", "c": "b", "d": "d"},
        "op_vertex_map": {1: 2, 2: 1, 3: 3},
    },
    "3CT": {
        "arrows": [
            ("a", 1, 2), ("e", 1, 2), ("g", 1, 2), ("b", 2, 3),
            ("c", 3, 1),
        ],
        "op_arrow_names": {"a": "a", "e": "e", "g": "g", "b": "c", "c": "b"},
        "op_vertex_map": {1: 2, 2: 1, 3: 3},
    },
}


def build_spaces3(arrows):
    return {
        degree: {
            component: stratum1.ComponentSpace(component, paths)
            for component, paths in stratum1.paths_of_degree(
                arrows, degree
            ).items()
        }
        for degree in (2, 3, 4)
    }


def presentation_key3(choices, spaces):
    return tuple(
        tuple(
            (component, stratum1.subspace_key(choices[degree][component]))
            for component in sorted(spaces[degree])
        )
        for degree in (2, 3)
    )


def opposite_choices3(choices, spaces, op_names, op_vertices):
    answer = {}
    for degree in (2, 3):
        transformed = {}
        for component, space in spaces[degree].items():
            source, target = component
            op_component = (op_vertices[target], op_vertices[source])
            op_space = spaces[degree][op_component]
            members = set()
            for mask in choices[degree][component]:
                vector = 0
                for position in range(space.dimension):
                    if mask >> position & 1:
                        path = space.paths[position]
                        op_path = tuple(
                            op_names[name] for name in reversed(path)
                        )
                        vector |= 1 << op_space.index[op_path]
                members.add(vector)
            transformed[op_component] = frozenset(members)
        answer[degree] = transformed
    return answer


def generated_degree_three3(arrows, spaces, choice2):
    endpoints = {name: (source, target) for name, source, target in arrows}
    generated = {component: set() for component in spaces[3]}
    for component, space in spaces[2].items():
        subspace = choice2[component]
        source, target = component
        for mask in stratum1.xor_basis(sorted(subspace)):
            paths = [
                space.paths[position]
                for position in range(space.dimension)
                if mask >> position & 1
            ]
            for name, (arrow_source, arrow_target) in endpoints.items():
                if arrow_target == source:
                    new_component = (arrow_source, target)
                    if new_component not in spaces[3]:
                        continue
                    target_space = spaces[3][new_component]
                    vector = 0
                    for path in paths:
                        vector |= 1 << target_space.index[(name,) + path]
                    generated[new_component].add(vector)
                if arrow_source == target:
                    new_component = (source, arrow_target)
                    if new_component not in spaces[3]:
                        continue
                    target_space = spaces[3][new_component]
                    vector = 0
                    for path in paths:
                        vector |= 1 << target_space.index[path + (name,)]
                    generated[new_component].add(vector)
    return {
        component: stratum1.span(
            sorted(vectors), spaces[3][component].dimension
        )
        for component, vectors in generated.items()
    }


def build_algebra3(parent, generators, spaces, choice2):
    relations = []
    for component, space in spaces[2].items():
        for mask in stratum1.xor_basis(sorted(choice2[component])):
            element = None
            for position in range(space.dimension):
                if mask >> position & 1:
                    term = None
                    for name in space.paths[position]:
                        factor = generators[name]
                        term = factor if term is None else term * factor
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
    parser.add_argument("--quiver", required=True, choices=sorted(QUIVERS3))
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

    configuration = QUIVERS3[arguments.quiver]
    arrows = configuration["arrows"]
    op_names = configuration["op_arrow_names"]
    op_vertices = configuration["op_vertex_map"]
    spaces = build_spaces3(arrows)
    components2 = sorted(spaces[2])
    components3 = sorted(spaces[3])
    dim2 = sum(space.dimension for space in spaces[2].values())
    dim3 = sum(space.dimension for space in spaces[3].values())
    quiver = qpa.Quiver.indexed(3, [(s, t, n) for n, s, t in arrows])
    parent = qpa.PathAlgebra(stratum1.FIELD, quiver)
    generators = {name: parent.generator(name) for name, _, _ in arrows}

    choices2 = [
        dict(zip(components2, selection))
        for selection in itertools.product(
            *[
                stratum1.all_subspaces(spaces[2][component].dimension)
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
        choice3 = generated_degree_three3(arrows, spaces, choice2)
        choices = {2: choice2, 3: choice3}
        totals = {
            2: sum(
                stratum1.subspace_dimension(choice2[c]) for c in components2
            ),
            3: sum(
                stratum1.subspace_dimension(choice3[c]) for c in components3
            ),
        }
        if totals[3] == dim3:
            counters["excluded_loewy_length_below_4"] += 1
            continue
        key = presentation_key3(choices, spaces)
        op_key = presentation_key3(
            opposite_choices3(choices, spaces, op_names, op_vertices), spaces
        )
        if op_key < key:
            counters["folded_into_opposite"] += 1
            continue
        if all(
            stratum1.is_coordinate_subspace(
                choices[degree][component],
                spaces[degree][component].dimension,
            )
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
        algebra = build_algebra3(parent, generators, spaces, choice2)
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
                [[list(component), sorted(subspace)]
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
                f"[GS5 {arguments.quiver} shard {arguments.shard_index}] "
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
        "schema": "gorenstein-symmetry-stratum5-three-simples-gf2-v1",
        "quiver": arguments.quiver,
        "arrows": [list(row) for row in arrows],
        "field": "GF(2)",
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
