#!/usr/bin/env python3
"""Stratum GS-11: four-simple quadratic-generated Loewy-4 GF(2) sieve.

Four-vertex quivers containing the oriented 4-cycle `a: 1->2, b: 2->3,
c: 3->4, d: 4->1` plus parallel structure (classes without parallel
arrows are visibly monomial throughout, as in GS-5): ideals
`<I_2> + J^4`, Loewy length exactly 4.  All classes are isomorphic to
their opposites; the involutions are machine-validated at startup.
Reuses the generic component/opposite/generated machinery of stratum 5.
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

QUIVERS4 = {
    # doubled edge 1->2 on the 4-cycle
    "4CD": {
        "arrows": [
            ("a", 1, 2), ("e", 1, 2), ("b", 2, 3), ("c", 3, 4),
            ("d", 4, 1),
        ],
        "op_arrow_names": {"a": "a", "e": "e", "b": "d", "d": "b",
                           "c": "c"},
        "op_vertex_map": {1: 2, 2: 1, 3: 4, 4: 3},
    },
    # doubled opposite edges 1->2 and 3->4
    "4CDDo": {
        "arrows": [
            ("a", 1, 2), ("e", 1, 2), ("b", 2, 3), ("c", 3, 4),
            ("f", 3, 4), ("d", 4, 1),
        ],
        "op_arrow_names": {"a": "a", "e": "e", "b": "d", "d": "b",
                           "c": "c", "f": "f"},
        "op_vertex_map": {1: 2, 2: 1, 3: 4, 4: 3},
    },
    # doubled adjacent edges 1->2 and 2->3
    "4CDDa": {
        "arrows": [
            ("a", 1, 2), ("e", 1, 2), ("b", 2, 3), ("f", 2, 3),
            ("c", 3, 4), ("d", 4, 1),
        ],
        "op_arrow_names": {"a": "b", "b": "a", "e": "f", "f": "e",
                           "c": "d", "d": "c"},
        "op_vertex_map": {1: 3, 2: 2, 3: 1, 4: 4},
    },
    # tripled edge 1->2 on the 4-cycle
    "4CT": {
        "arrows": [
            ("a", 1, 2), ("e", 1, 2), ("g", 1, 2), ("b", 2, 3),
            ("c", 3, 4), ("d", 4, 1),
        ],
        "op_arrow_names": {"a": "a", "e": "e", "g": "g", "b": "d",
                           "d": "b", "c": "c"},
        "op_vertex_map": {1: 2, 2: 1, 3: 4, 4: 3},
    },
}


def validate_involution(configuration, spaces):
    """The op maps must square to the identity on every component space."""

    op_names = configuration["op_arrow_names"]
    op_vertices = configuration["op_vertex_map"]
    endpoints = {n: (s, t) for n, s, t in configuration["arrows"]}
    for vertex, image in op_vertices.items():
        if op_vertices[image] != vertex:
            raise ValueError("vertex map is not an involution")
    for name, image in op_names.items():
        if op_names[image] != name:
            raise ValueError("arrow map is not an involution")
        source, target = endpoints[name]
        op_source, op_target = endpoints[image]
        if (op_source, op_target) != (
            op_vertices[target], op_vertices[source]
        ):
            raise ValueError(f"arrow {name} op image has wrong endpoints")
    full = {
        2: {c: frozenset(range(1 << sp.dimension))
            for c, sp in spaces[2].items()},
        3: {c: frozenset(range(1 << sp.dimension))
            for c, sp in spaces[3].items()},
    }
    once = stratum5.opposite_choices3(full, spaces, op_names, op_vertices)
    twice = stratum5.opposite_choices3(once, spaces, op_names, op_vertices)
    if stratum5.presentation_key3(
        twice, spaces
    ) != stratum5.presentation_key3(full, spaces):
        raise ValueError("opposite transform does not square to identity")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--quiver", required=True, choices=sorted(QUIVERS4))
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

    configuration = QUIVERS4[arguments.quiver]
    arrows = configuration["arrows"]
    op_names = configuration["op_arrow_names"]
    op_vertices = configuration["op_vertex_map"]
    spaces = stratum5.build_spaces3(arrows)
    validate_involution(configuration, spaces)
    components2 = sorted(spaces[2])
    components3 = sorted(spaces[3])
    dim2 = sum(space.dimension for space in spaces[2].values())
    dim3 = sum(space.dimension for space in spaces[3].values())
    quiver = qpa.Quiver.indexed(4, [(s, t, n) for n, s, t in arrows])
    parent = qpa.PathAlgebra(stratum1.FIELD, quiver)
    generators = {name: parent.generator(name) for name, _, _ in arrows}

    combos = list(
        itertools.product(
            *[
                stratum1.all_subspaces(spaces[2][c].dimension)
                for c in components2
            ]
        )
    )
    combos = combos[arguments.shard_index :: arguments.shard_count]

    counters = Counter()
    verdict_rows = []
    candidates = []
    started = time.time()
    arguments.progress.parent.mkdir(parents=True, exist_ok=True)
    progress_handle = open(arguments.progress, "w", encoding="utf-8")
    for combo in combos:
        counters["ideal_pairs_enumerated"] += 1
        choice2 = dict(zip(components2, combo))
        choice3 = stratum5.generated_degree_three3(arrows, spaces, choice2)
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
        key = stratum5.presentation_key3(choices, spaces)
        op_key = stratum5.presentation_key3(
            stratum5.opposite_choices3(
                choices, spaces, op_names, op_vertices
            ),
            spaces,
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
        expected_dimension = 4 + len(arrows) + (dim2 - totals[2]) + (
            dim3 - totals[3]
        )
        if not (
            arguments.min_dim <= expected_dimension <= arguments.max_dim
        ):
            counters["skipped_dimension_range"] += 1
            continue
        algebra = stratum5.build_algebra3(
            parent, generators, spaces, choice2
        )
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
                for part in [
                    [(c, choices[d][c]) for c in sorted(spaces[d])]
                    for d in (2, 3)
                ]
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
        if counters["computed"] % 50 == 0:
            elapsed = time.time() - started
            print(
                f"[GS11 {arguments.quiver} shard {arguments.shard_index}] "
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
        "schema": "gorenstein-symmetry-stratum11-four-simples-gf2-v1",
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
