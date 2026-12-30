#!/usr/bin/env python3
"""Stratum GS-6: two-vertex quadratic-generated Loewy-4 GF(3) sieve.

The GS-2 quadratic campaign rerun over GF(3) for the quiver classes whose
degree-2 components stay small (L, T, 3T, LL, LT).  Subspaces of F_3^d are
enumerated canonically as reduced row echelon forms; the ideal is
`<I_2> + J^4` with quotient Loewy length exactly 4; folding, monomial and
Loewy filters as in the GF(2) campaign; the two-sided bounded-syzygy
verdict is unchanged.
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

Q = 3


def rref(rows, dimension):
    """Canonical reduced row echelon form of the span of `rows`."""

    matrix = [list(row) for row in rows if any(row)]
    rank = 0
    for column in range(dimension):
        pivot = None
        for index in range(rank, len(matrix)):
            if matrix[index][column] % Q:
                pivot = index
                break
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inverse = pow(matrix[rank][column], Q - 2, Q)
        matrix[rank] = [(value * inverse) % Q for value in matrix[rank]]
        for index in range(len(matrix)):
            if index != rank and matrix[index][column] % Q:
                factor = matrix[index][column]
                matrix[index] = [
                    (matrix[index][j] - factor * matrix[rank][j]) % Q
                    for j in range(dimension)
                ]
        rank += 1
        if rank == len(matrix):
            break
    return tuple(tuple(row) for row in matrix[:rank])


def all_subspaces_f3(dimension):
    """Every subspace of F_3^dimension as a canonical RREF tuple."""

    result = [()]
    for rank in range(1, dimension + 1):
        for pivots in itertools.combinations(range(dimension), rank):
            free_slots = [
                (row_index, column)
                for row_index, pivot in enumerate(pivots)
                for column in range(pivot + 1, dimension)
                if column not in pivots
            ]
            for values in itertools.product(range(Q), repeat=len(free_slots)):
                rows = [[0] * dimension for _ in range(rank)]
                for row_index, pivot in enumerate(pivots):
                    rows[row_index][pivot] = 1
                for (row_index, column), value in zip(free_slots, values):
                    rows[row_index][column] = value
                result.append(tuple(tuple(row) for row in rows))
    return result


def subspace_rank(subspace):
    return len(subspace)


def is_coordinate(subspace):
    return all(sum(1 for value in row if value) == 1 for row in subspace)


QUIVER_NAMES = ["L", "T", "3T", "LL", "LT", "DD"]


def build_component_spaces(arrows):
    return {
        degree: {
            component: stratum1.ComponentSpace(component, paths)
            for component, paths in stratum1.paths_of_degree(
                arrows, degree
            ).items()
        }
        for degree in (2, 3, 4)
    }


def generated_degree_three_f3(arrows, spaces, choice2):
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
                    target_space = spaces[3][new_component]
                    vector = [0] * target_space.dimension
                    for path, value in entries:
                        vector[target_space.index[(name,) + path]] = value
                    generated[new_component].append(vector)
                if arrow_source == target:
                    new_component = (source, arrow_target)
                    target_space = spaces[3][new_component]
                    vector = [0] * target_space.dimension
                    for path, value in entries:
                        vector[target_space.index[path + (name,)]] = value
                    generated[new_component].append(vector)
    return {
        component: rref(vectors, spaces[3][component].dimension)
        for component, vectors in generated.items()
    }


def opposite_choices_f3(choices, spaces, op_names, swap_vertices):
    def op_vertex(vertex):
        return {1: 2, 2: 1}[vertex] if swap_vertices else vertex

    answer = {}
    for degree in (2, 3):
        transformed = {}
        for component, space in spaces[degree].items():
            source, target = component
            op_component = (op_vertex(target), op_vertex(source))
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
            transformed[op_component] = rref(vectors, op_space.dimension)
        answer[degree] = transformed
    return answer


def presentation_key_f3(choices, spaces):
    return tuple(
        tuple(
            (component, choices[degree][component])
            for component in sorted(spaces[degree])
        )
        for degree in (2, 3)
    )


def build_algebra_f3(parent, generators, spaces, choice2):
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
    parser.add_argument("--quiver", required=True, choices=QUIVER_NAMES)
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
    op_names = configuration["op_arrow_names"]
    swap_vertices = configuration["op_swaps_vertices"]
    spaces = build_component_spaces(arrows)
    components2 = sorted(spaces[2])
    components3 = sorted(spaces[3])
    dim2 = sum(space.dimension for space in spaces[2].values())
    dim3 = sum(space.dimension for space in spaces[3].values())
    field = qpa.Field.prime(Q)
    quiver = qpa.Quiver.indexed(2, [(s, t, n) for n, s, t in arrows])
    parent = qpa.PathAlgebra(field, quiver)
    generators = {name: parent.generator(name) for name, _, _ in arrows}

    choices2 = [
        dict(zip(components2, selection))
        for selection in itertools.product(
            *[
                all_subspaces_f3(spaces[2][component].dimension)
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
        choice3 = generated_degree_three_f3(arrows, spaces, choice2)
        choices = {2: choice2, 3: choice3}
        totals = {
            2: sum(subspace_rank(choice2[c]) for c in components2),
            3: sum(subspace_rank(choice3[c]) for c in components3),
        }
        if totals[3] == dim3:
            counters["excluded_loewy_length_below_4"] += 1
            continue
        key = presentation_key_f3(choices, spaces)
        if op_names is not None:
            op_key = presentation_key_f3(
                opposite_choices_f3(
                    choices, spaces, op_names, swap_vertices
                ),
                spaces,
            )
            if op_key < key:
                counters["folded_into_opposite"] += 1
                continue
        if all(
            is_coordinate(choices[degree][component])
            for degree in (2, 3)
            for component in spaces[degree]
        ):
            counters["excluded_visibly_monomial"] += 1
            continue
        expected_dimension = 2 + len(arrows) + (dim2 - totals[2]) + (
            dim3 - totals[3]
        )
        if not (
            arguments.min_dim <= expected_dimension <= arguments.max_dim
        ):
            counters["skipped_dimension_range"] += 1
            continue
        algebra = build_algebra_f3(parent, generators, spaces, choice2)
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
                f"[GS6 {arguments.quiver} shard {arguments.shard_index}] "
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
        "schema": "gorenstein-symmetry-stratum6-gf3-v1",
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
