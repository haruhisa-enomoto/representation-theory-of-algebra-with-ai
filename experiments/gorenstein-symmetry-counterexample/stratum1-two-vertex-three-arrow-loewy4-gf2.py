#!/usr/bin/env python3
"""Stratum GS-1: two-vertex three-arrow Loewy-length-4 GF(2) GSC sieve.

Enumerates every length-homogeneous admissible ideal `I` with
`J^4 <= I <= J^2` whose quotient has Loewy length exactly 4, on the two
quiver classes with three arrows and a two-way connection:

  L: loop x at vertex 1, a: 1 -> 2, b: 2 -> 1;
  T: a, b: 1 -> 2, c: 2 -> 1.

Presentations are folded under the opposite-algebra involution (and reported
exactly).  Visibly monomial presentations (all relation components coordinate
subspaces) are excluded by the recorded finitistic-dimension theory guard.
Each surviving algebra receives a two-sided self-injective dimension verdict
from lib.gorenstein_symmetry_qpa.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
import time
from collections import Counter
from importlib.metadata import version
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.gorenstein_symmetry_qpa import (  # noqa: E402
    gorenstein_symmetry_verdict,
    recheck_candidate,
)


FIELD = qpa.Field.prime(2)

QUIVERS = {
    # Three-arrow classes (stratum GS-1).
    "L": {
        "arrows": (("x", 1, 1), ("a", 1, 2), ("b", 2, 1)),
        "op_arrow_names": {"x": "x", "a": "b", "b": "a"},
        "op_swaps_vertices": False,
    },
    "T": {
        "arrows": (("a", 1, 2), ("b", 1, 2), ("c", 2, 1)),
        # op reverses arrows onto the vertex-swapped quiver: a,b become the
        # forward double arrow again and c the backward arrow.
        "op_arrow_names": {"a": "a", "b": "b", "c": "c"},
        "op_swaps_vertices": True,
    },
    # Four-arrow classes (stratum GS-2). Classes are chosen up to quiver
    # isomorphism and opposite: the mirror class of LT (loop, single
    # forward, double backward) is intentionally absent.
    "2L": {
        "arrows": (("x", 1, 1), ("y", 1, 1), ("a", 1, 2), ("b", 2, 1)),
        "op_arrow_names": {"x": "x", "y": "y", "a": "b", "b": "a"},
        "op_swaps_vertices": False,
    },
    "LT": {
        "arrows": (("x", 1, 1), ("a", 1, 2), ("b", 1, 2), ("c", 2, 1)),
        "op_arrow_names": None,
        "op_swaps_vertices": False,
    },
    "LL": {
        "arrows": (("x", 1, 1), ("y", 2, 2), ("a", 1, 2), ("b", 2, 1)),
        "op_arrow_names": {"x": "x", "y": "y", "a": "b", "b": "a"},
        "op_swaps_vertices": False,
    },
    "DD": {
        "arrows": (("a", 1, 2), ("b", 1, 2), ("c", 2, 1), ("d", 2, 1)),
        "op_arrow_names": {"a": "c", "b": "d", "c": "a", "d": "b"},
        "op_swaps_vertices": False,
    },
    "3T": {
        "arrows": (("a", 1, 2), ("b", 1, 2), ("c", 1, 2), ("d", 2, 1)),
        "op_arrow_names": {"a": "a", "b": "b", "c": "c", "d": "d"},
        "op_swaps_vertices": True,
    },
}


def paths_of_degree(arrows, degree):
    """All composable arrow-name tuples of the given length, sorted."""

    by_source = {}
    for name, source, target in arrows:
        by_source.setdefault(source, []).append((name, target))
    endpoints = {name: (source, target) for name, source, target in arrows}
    answer = []

    def extend(prefix, position):
        if len(prefix) == degree:
            answer.append(tuple(prefix))
            return
        for name, target in by_source.get(position, ()):
            extend(prefix + [name], target)

    for name, source, target in arrows:
        extend([name], target)
    answer = [row for row in answer if len(row) == degree]
    answer.sort()

    def path_component(path):
        return endpoints[path[0]][0], endpoints[path[-1]][1]

    components = {}
    for path in answer:
        components.setdefault(path_component(path), []).append(path)
    return components


def xor_basis(vectors):
    """Echelon GF(2) basis keyed by leading bit; order is deterministic."""

    basis = {}
    for vector in vectors:
        while vector:
            leading = vector.bit_length() - 1
            if leading in basis:
                vector ^= basis[leading]
            else:
                basis[leading] = vector
                break
    return [basis[leading] for leading in sorted(basis, reverse=True)]


def span(vectors, dimension):
    """Full member set of the GF(2) span of the given bitmask vectors."""

    members = {0}
    for pivot in xor_basis(vectors):
        members |= {value ^ pivot for value in members}
    return frozenset(members)


def all_subspaces(dimension):
    """Every subspace of GF(2)^dimension as a frozenset of members."""

    vectors = list(range(1, 1 << dimension))
    seen = set()
    order = [frozenset({0})]
    frontier = [frozenset({0})]
    while frontier:
        next_frontier = []
        for subspace in frontier:
            for vector in vectors:
                if vector in subspace:
                    continue
                grown = frozenset(
                    subspace | {vector ^ value for value in subspace}
                )
                if grown not in seen:
                    seen.add(grown)
                    order.append(grown)
                    next_frontier.append(grown)
        frontier = next_frontier
    return order


def subspace_dimension(subspace):
    return len(subspace).bit_length() - 1


def is_coordinate_subspace(subspace, dimension):
    coordinates = [1 << index for index in range(dimension)]
    generators = [value for value in coordinates if value in subspace]
    return span(generators, dimension) == subspace


class ComponentSpace:
    """Ordered path basis for one (source, target) component and degree."""

    def __init__(self, component, paths):
        self.component = component
        self.paths = tuple(paths)
        self.index = {path: position for position, path in enumerate(paths)}
        self.dimension = len(self.paths)


def build_spaces(arrows):
    return {
        degree: {
            component: ComponentSpace(component, paths)
            for component, paths in paths_of_degree(arrows, degree).items()
        }
        for degree in (2, 3, 4)
    }


def generated_degree_three(arrows, spaces, choice2):
    """Componentwise degree-3 span of the ideal generated by the choice."""

    endpoints = {name: (source, target) for name, source, target in arrows}
    generated = {component: set() for component in spaces[3]}
    for component, space in spaces[2].items():
        subspace = choice2[component]
        source, target = component
        for mask in subspace:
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
                    target_space = spaces[3][new_component]
                    vector = 0
                    for path in paths:
                        vector |= 1 << target_space.index[(name,) + path]
                    generated[new_component].add(vector)
                if arrow_source == target:
                    new_component = (source, arrow_target)
                    target_space = spaces[3][new_component]
                    vector = 0
                    for path in paths:
                        vector |= 1 << target_space.index[path + (name,)]
                    generated[new_component].add(vector)
    return {
        component: span(vectors, spaces[3][component].dimension)
        for component, vectors in generated.items()
    }


def subspace_key(subspace):
    return tuple(sorted(subspace))


def presentation_key(choice2, choice3, spaces):
    return (
        tuple(
            (component, subspace_key(choice2[component]))
            for component in sorted(spaces[2])
        ),
        tuple(
            (component, subspace_key(choice3[component]))
            for component in sorted(spaces[3])
        ),
    )


def opposite_presentation(choice2, choice3, spaces, op_names):
    """Map a presentation to its opposite-algebra presentation."""

    def transform(choice, degree):
        answer = {}
        for component, space in spaces[degree].items():
            source, target = component
            op_component = (
                _op_vertex(target), _op_vertex(source)
            )
            op_space = spaces[degree][op_component]
            members = set()
            for mask in choice[component]:
                vector = 0
                for position in range(space.dimension):
                    if mask >> position & 1:
                        path = space.paths[position]
                        op_path = tuple(
                            op_names[name] for name in reversed(path)
                        )
                        vector |= 1 << op_space.index[op_path]
                members.add(vector)
            answer[op_component] = frozenset(members)
        return answer

    return transform(choice2, 2), transform(choice3, 3)


def _op_vertex(vertex):
    return {1: 2, 2: 1}.get(vertex, vertex) if _OP_SWAPS_VERTICES else vertex


_OP_SWAPS_VERTICES = False


def build_algebra(parent, generators_by_name, spaces, choice2, choice3):
    relations = []
    for degree, choice in ((2, choice2), (3, choice3)):
        for component, space in spaces[degree].items():
            subspace = choice[component]
            for mask in xor_basis(sorted(subspace)):
                element = None
                for position in range(space.dimension):
                    if mask >> position & 1:
                        term = None
                        for name in space.paths[position]:
                            factor = generators_by_name[name]
                            term = factor if term is None else term * factor
                        element = term if element is None else element + term
                relations.append(element)
    for component, space in spaces[4].items():
        for path in space.paths:
            term = None
            for name in path:
                factor = generators_by_name[name]
                term = factor if term is None else term * factor
            relations.append(term)
    return parent.quotient(relations)


def run(
    quiver_name,
    bound,
    dimension_cap,
    limit,
    progress_path,
    shard_index=0,
    shard_count=1,
    quadratic_only=False,
    min_dimension=0,
    max_dimension=10**6,
):
    configuration = QUIVERS[quiver_name]
    arrows = configuration["arrows"]
    global _OP_SWAPS_VERTICES
    _OP_SWAPS_VERTICES = configuration["op_swaps_vertices"]
    fold_opposite = configuration["op_arrow_names"] is not None
    spaces = build_spaces(arrows)
    dim2 = sum(space.dimension for space in spaces[2].values())
    dim3 = sum(space.dimension for space in spaces[3].values())
    subspace_cache = {}

    def subspaces(dimension):
        if dimension not in subspace_cache:
            subspace_cache[dimension] = all_subspaces(dimension)
        return subspace_cache[dimension]

    quiver = qpa.Quiver.indexed(
        2, [(source, target, name) for name, source, target in arrows]
    )
    parent = qpa.PathAlgebra(FIELD, quiver)
    generators_by_name = {
        name: parent.generator(name) for name, _, _ in arrows
    }

    counters = Counter()
    verdict_rows = []
    candidates = []
    started = time.time()
    components2 = sorted(spaces[2])
    components3 = sorted(spaces[3])
    seen_keys = set()

    choices2 = [
        dict(zip(components2, selection))
        for selection in itertools.product(
            *[subspaces(spaces[2][component].dimension) for component in components2]
        )
    ]
    choices2 = choices2[shard_index::shard_count]
    progress_handle = open(progress_path, "w", encoding="utf-8")
    done = False
    for choice2 in choices2:
        if done:
            break
        generated3 = generated_degree_three(arrows, spaces, choice2)
        if quadratic_only:
            options3 = [[generated3[component]] for component in components3]
        else:
            options3 = [
                [
                    subspace
                    for subspace in subspaces(spaces[3][component].dimension)
                    if generated3[component] <= subspace
                ]
                for component in components3
            ]
        for selection in itertools.product(*options3):
            choice3 = dict(zip(components3, selection))
            counters["ideal_pairs_enumerated"] += 1
            total3 = sum(
                subspace_dimension(choice3[component])
                for component in components3
            )
            if total3 == dim3:
                counters["excluded_loewy_length_below_4"] += 1
                continue
            key = presentation_key(choice2, choice3, spaces)
            if fold_opposite:
                op2, op3 = opposite_presentation(
                    choice2, choice3, spaces, configuration["op_arrow_names"]
                )
                op_key = presentation_key(op2, op3, spaces)
                if op_key < key:
                    counters["folded_into_opposite"] += 1
                    continue
            if key in seen_keys:
                raise RuntimeError("duplicate presentation key")
            seen_keys.add(key)
            if all(
                is_coordinate_subspace(
                    choice2[component], spaces[2][component].dimension
                )
                for component in components2
            ) and all(
                is_coordinate_subspace(
                    choice3[component], spaces[3][component].dimension
                )
                for component in components3
            ):
                counters["excluded_visibly_monomial"] += 1
                continue
            total2 = sum(
                subspace_dimension(choice2[component])
                for component in components2
            )
            expected_dimension = 2 + len(arrows) + (dim2 - total2) + (
                dim3 - total3
            )
            if not (
                min_dimension <= expected_dimension <= max_dimension
            ):
                counters["skipped_dimension_range"] += 1
                continue
            algebra = build_algebra(
                parent, generators_by_name, spaces, choice2, choice3
            )
            actual_dimension = int(str(algebra.dimension()))
            if actual_dimension != expected_dimension:
                raise RuntimeError(
                    f"dimension mismatch: expected {expected_dimension}, "
                    f"engine returned {actual_dimension} for key {key}"
                )
            verdict = gorenstein_symmetry_verdict(
                algebra, bound=bound, dimension_cap=dimension_cap
            )
            counters[f"verdict_{verdict.status}"] += 1
            counters["computed"] += 1
            row = {
                "key": _serializable_key(key),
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
            if counters["computed"] % 200 == 0:
                elapsed = time.time() - started
                rate = counters["computed"] / elapsed
                print(
                    f"[{quiver_name}] computed={counters['computed']} "
                    f"rate={rate:.1f}/s statuses="
                    + json.dumps(
                        {
                            k: v
                            for k, v in counters.items()
                            if k.startswith("verdict_")
                        }
                    ),
                    flush=True,
                )
            if limit and counters["computed"] >= limit:
                done = True
                break
    progress_handle.close()
    elapsed = time.time() - started
    gorenstein_values = Counter(
        row["left_selfinjective_dimension"]
        for row in verdict_rows
        if row["status"] == "gorenstein"
    )
    return {
        "schema": "gorenstein-symmetry-stratum1-gf2-v1",
        "quiver": quiver_name,
        "arrows": [list(row) for row in arrows],
        "field": "GF(2)",
        "engine": {
            "package": "qpa",
            "version": version("qpa-rust"),
            "module_side": "right",
            "path_product_convention": "left to right",
        },
        "conventions": (
            "id(_A A) = pd over A of the direct sum of indecomposable "
            "injective right A-modules; id(A_A) is the same over A^op; "
            "one-sided termination with the other side surviving the bound "
            "is a counterexample candidate modulo Zaks's theorem"
        ),
        "syzygy_bound": bound,
        "syzygy_dimension_cap": dimension_cap,
        "loewy_length": "exactly 4 (J^4 contained in I, J^3 not)",
        "ideal_class": (
            "quadratic-generated plus J^4 truncation"
            if quadratic_only
            else "length-homogeneous, J^4 <= I <= J^2"
        ),
        "opposite_folding": fold_opposite,
        "dimension_range": [min_dimension, max_dimension],
        "shard": {"index": shard_index, "count": shard_count},
        "counters": dict(sorted(counters.items())),
        "gorenstein_value_distribution": {
            str(k): v for k, v in sorted(gorenstein_values.items())
        },
        "candidates": candidates,
        "elapsed_seconds": round(elapsed, 2),
        "limit": limit,
        "rows": verdict_rows,
    }


def _serializable_key(key):
    return [
        [
            [list(component), sorted(subspace)]
            for component, subspace in part
        ]
        for part in key
    ]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--quiver", choices=tuple(QUIVERS), required=True)
    parser.add_argument("--bound", type=int, default=10)
    parser.add_argument("--cap", type=int, default=400)
    parser.add_argument("--quadratic", action="store_true")
    parser.add_argument("--min-dim", type=int, default=0)
    parser.add_argument("--max-dim", type=int, default=10**6)
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--shard-index", type=int, default=0)
    parser.add_argument("--shard-count", type=int, default=1)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--progress", type=Path, required=True)
    arguments = parser.parse_args()
    summary = run(
        arguments.quiver,
        arguments.bound,
        arguments.cap,
        arguments.limit,
        arguments.progress,
        shard_index=arguments.shard_index,
        shard_count=arguments.shard_count,
        quadratic_only=arguments.quadratic,
        min_dimension=arguments.min_dim,
        max_dimension=arguments.max_dim,
    )
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(json.dumps(summary, indent=1))
    print(
        json.dumps(
            {
                key: value
                for key, value in summary.items()
                if key not in {"rows", "candidates"}
            },
            indent=1,
        )
    )
    print(f"candidates: {len(summary['candidates'])}")


if __name__ == "__main__":
    main()
