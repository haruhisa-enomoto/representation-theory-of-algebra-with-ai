#!/usr/bin/env python3
"""Stratum GS-4: Loewy-length-5 quadratic-generated GF(2) sieve.

Algebras `kQ / (<I_2> + J^5)` for every GF(2) quadratic relation subspace
`I_2` on the seven two-vertex quiver classes of the GS-1/GS-2 campaigns,
with quotient Loewy length exactly 5.  The case list per class equals the
GS-2 quadratic list (the ideal is determined by `I_2`); the algebras carry
one more radical layer.  Same two-sided bounded-syzygy verdict as GS-1/GS-2.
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


def build_spaces5(arrows):
    return {
        degree: {
            component: stratum1.ComponentSpace(component, paths)
            for component, paths in stratum1.paths_of_degree(
                arrows, degree
            ).items()
        }
        for degree in (2, 3, 4, 5)
    }


def generated_next(arrows, spaces, choice, degree):
    """Componentwise degree+1 span generated from a degree-`degree` choice."""

    endpoints = {name: (source, target) for name, source, target in arrows}
    generated = {component: set() for component in spaces[degree + 1]}
    for component, space in spaces[degree].items():
        subspace = choice[component]
        source, target = component
        for mask in stratum1.xor_basis(sorted(subspace)):
            if not mask:
                continue
            paths = [
                space.paths[position]
                for position in range(space.dimension)
                if mask >> position & 1
            ]
            for name, (arrow_source, arrow_target) in endpoints.items():
                if arrow_target == source:
                    new_component = (arrow_source, target)
                    target_space = spaces[degree + 1][new_component]
                    vector = 0
                    for path in paths:
                        vector |= 1 << target_space.index[(name,) + path]
                    generated[new_component].add(vector)
                if arrow_source == target:
                    new_component = (source, arrow_target)
                    target_space = spaces[degree + 1][new_component]
                    vector = 0
                    for path in paths:
                        vector |= 1 << target_space.index[path + (name,)]
                    generated[new_component].add(vector)
    return {
        component: stratum1.span(
            sorted(vectors), spaces[degree + 1][component].dimension
        )
        for component, vectors in generated.items()
    }


def presentation_key5(choices, spaces):
    return tuple(
        tuple(
            (component, stratum1.subspace_key(choices[degree][component]))
            for component in sorted(spaces[degree])
        )
        for degree in (2, 3, 4)
    )


def opposite_choices5(choices, spaces, op_names):
    answer = {}
    for degree in (2, 3, 4):
        transformed = {}
        for component, space in spaces[degree].items():
            source, target = component
            op_component = (
                stratum1._op_vertex(target),
                stratum1._op_vertex(source),
            )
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


def build_algebra5(parent, generators, spaces, choice2):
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
    for component, space in spaces[5].items():
        for path in space.paths:
            term = None
            for name in path:
                factor = generators[name]
                term = factor if term is None else term * factor
            relations.append(term)
    return parent.quotient(relations)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--quiver", required=True, choices=sorted(stratum1.QUIVERS)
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

    configuration = stratum1.QUIVERS[arguments.quiver]
    arrows = configuration["arrows"]
    stratum1._OP_SWAPS_VERTICES = configuration["op_swaps_vertices"]
    op_names = configuration["op_arrow_names"]
    spaces = build_spaces5(arrows)
    components2 = sorted(spaces[2])
    dims = {
        degree: sum(space.dimension for space in spaces[degree].values())
        for degree in (2, 3, 4, 5)
    }
    quiver = qpa.Quiver.indexed(2, [(s, t, n) for n, s, t in arrows])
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
        choice3 = generated_next(arrows, spaces, choice2, 2)
        choice4 = generated_next(arrows, spaces, choice3, 3)
        choices = {2: choice2, 3: choice3, 4: choice4}
        totals = {
            degree: sum(
                stratum1.subspace_dimension(choices[degree][component])
                for component in spaces[degree]
            )
            for degree in (2, 3, 4)
        }
        if totals[4] == dims[4]:
            counters["excluded_loewy_length_below_5"] += 1
            continue
        key = presentation_key5(choices, spaces)
        if op_names is not None:
            op_key = presentation_key5(
                opposite_choices5(choices, spaces, op_names), spaces
            )
            if op_key < key:
                counters["folded_into_opposite"] += 1
                continue
        if all(
            stratum1.is_coordinate_subspace(
                choices[degree][component], spaces[degree][component].dimension
            )
            for degree in (2, 3, 4)
            for component in spaces[degree]
        ):
            counters["excluded_visibly_monomial"] += 1
            continue
        expected_dimension = 2 + len(arrows) + sum(
            dims[degree] - totals[degree] for degree in (2, 3, 4)
        )
        if not (
            arguments.min_dim <= expected_dimension <= arguments.max_dim
        ):
            counters["skipped_dimension_range"] += 1
            continue
        algebra = build_algebra5(parent, generators, spaces, choice2)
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
                f"[GS4 {arguments.quiver} shard {arguments.shard_index}] "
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
        "schema": "gorenstein-symmetry-stratum4-loewy5-gf2-v1",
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
        "loewy_length": "exactly 5 (J^5 contained in I, J^4 not)",
        "ideal_class": "quadratic-generated plus J^5 truncation",
        "opposite_folding": op_names is not None,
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
