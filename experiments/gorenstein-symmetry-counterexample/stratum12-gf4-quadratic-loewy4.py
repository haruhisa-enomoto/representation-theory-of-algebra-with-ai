#!/usr/bin/env python3
"""Stratum GS-12: two-vertex quadratic-generated Loewy-4 GF(4) sieve.

The GS-1/GS-2 two-vertex classes over the non-prime field GF(4)
(Conway model, elements encoded 0, 1, 2 = z, 3 = z + 1; addition is
xor, multiplication by table).  Ideals `<I_2> + J^4`, Loewy length
exactly 4, subspaces enumerated as canonical RREFs, opposite folding by
the class involution.  No Frobenius folding: presentations conjugate
under the field automorphism are recomputed (exact counts stay exact;
redundancy only costs time).
"""

from __future__ import annotations

import argparse
import itertools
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

Q = 4
# GF(4) = {0, 1, z, z+1} encoded 0..3; addition is xor.
MUL = [
    [0, 0, 0, 0],
    [0, 1, 2, 3],
    [0, 2, 3, 1],
    [0, 3, 1, 2],
]
INV = {1: 1, 2: 3, 3: 2}

QUIVER_NAMES = ["L", "T", "3T", "LL", "LT"]


def rref(rows, dimension):
    """Canonical reduced row echelon form over GF(4)."""

    matrix = [list(row) for row in rows if any(row)]
    pivots = []
    reduced = []
    for column in range(dimension):
        pivot_row = None
        for row in matrix:
            if row[column] and all(row[c] == 0 for c in range(column)):
                pivot_row = row
                break
        if pivot_row is None:
            continue
        matrix.remove(pivot_row)
        scale = INV[pivot_row[column]]
        pivot_row = [MUL[scale][v] for v in pivot_row]
        for other in matrix:
            if other[column]:
                factor = other[column]
                for c in range(dimension):
                    other[c] ^= MUL[factor][pivot_row[c]]
        for other in reduced:
            if other[column]:
                factor = other[column]
                for c in range(dimension):
                    other[c] ^= MUL[factor][pivot_row[c]]
        reduced.append(pivot_row)
        pivots.append(column)
    order = sorted(range(len(reduced)), key=lambda i: pivots[i])
    return tuple(tuple(reduced[i]) for i in order)


def all_subspaces_f4(dimension):
    """All subspaces of F_4^dimension as canonical RREF tuples."""

    answer = [()]
    columns = list(range(dimension))
    for rank in range(1, dimension + 1):
        for pivot_columns in itertools.combinations(columns, rank):
            free_positions = []
            for row_index, pivot in enumerate(pivot_columns):
                for column in range(pivot + 1, dimension):
                    if column in pivot_columns:
                        continue
                    free_positions.append((row_index, column))
            for values in itertools.product(
                range(Q), repeat=len(free_positions)
            ):
                rows = [[0] * dimension for _ in range(rank)]
                for row_index, pivot in enumerate(pivot_columns):
                    rows[row_index][pivot] = 1
                for (row_index, column), value in zip(
                    free_positions, values
                ):
                    rows[row_index][column] = value
                answer.append(tuple(tuple(row) for row in rows))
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
        component: rref(vectors, spaces[3][component].dimension)
        for component, vectors in generated.items()
    }


def opposite_choices(choices, spaces, op_names, swap_vertices):
    answer = {}
    for degree in (2, 3):
        transformed = {}
        for component, space in spaces[degree].items():
            source, target = component
            if swap_vertices:
                op_component = (
                    3 - target if target in (1, 2) else target,
                    3 - source if source in (1, 2) else source,
                )
            else:
                op_component = (target, source)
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


def presentation_key(choices, spaces):
    return tuple(
        tuple(
            (component, choices[degree][component])
            for component in sorted(spaces[degree])
        )
        for degree in (2, 3)
    )


def is_coordinate(subspace):
    return all(
        sum(1 for value in row if value) == 1 for row in subspace
    )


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


def value_element(generators, space, row, primitive):
    element = None
    for position, value in enumerate(row):
        if not value:
            continue
        term = None
        for name in space.paths[position]:
            factor = generators[name]
            term = factor if term is None else term.multiply(factor)
        if value == 2:
            term = term.scale_left(primitive)
        elif value == 3:
            term = term.add(term.scale_left(primitive))
        element = term if element is None else element.add(term)
    return element


def build_algebra_f4(parent, generators, spaces, choice2, primitive):
    relations = []
    for component, space in spaces[2].items():
        for row in choice2[component]:
            relations.append(
                value_element(generators, space, row, primitive)
            )
    for component, space in spaces[4].items():
        for path in space.paths:
            term = None
            for name in path:
                factor = generators[name]
                term = factor if term is None else term.multiply(factor)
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
    field = qpa.Field.extension(2, 2)
    primitive = field.primitive_element()
    quiver = qpa.Quiver.indexed(2, [(s, t, n) for n, s, t in arrows])
    parent = qpa.PathAlgebra(field, quiver)
    generators = {name: parent.generator(name) for name, _, _ in arrows}

    combos = list(
        itertools.product(
            *[
                all_subspaces_f4(spaces[2][component].dimension)
                for component in components2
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
        if op_names is not None:
            op_key = presentation_key(
                opposite_choices(choices, spaces, op_names, swap_vertices),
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
        algebra = build_algebra_f4(
            parent, generators, spaces, choice2, primitive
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
        if counters["computed"] % 50 == 0:
            elapsed = time.time() - started
            print(
                f"[GS12 {arguments.quiver} shard {arguments.shard_index}] "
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
        "schema": "gorenstein-symmetry-stratum12-gf4-v1",
        "quiver": arguments.quiver,
        "arrows": [list(row) for row in arrows],
        "field": "GF(4) (Conway model, z = primitive element)",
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
        "frobenius_folding": False,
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
