#!/usr/bin/env python3
"""Stratum GS-10: Loewy-length-6 quadratic-generated GF(2) sieve.

Same quadratic case lists as GS-2/GS-4 (the ideal is determined by
`I_2`), truncation one layer deeper: ideal `<I_2> + J^6`, Loewy length
exactly 6 (generated degree-5 part proper).  Degree-3/4/5 parts are the
generated ones, computed on basis representations (mask lists) to stay
cheap in the high-degree components.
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

DEGREES = (2, 3, 4, 5, 6)


def build_spaces6(arrows):
    return {
        degree: {
            component: stratum1.ComponentSpace(component, paths)
            for component, paths in stratum1.paths_of_degree(
                arrows, degree
            ).items()
        }
        for degree in DEGREES
    }


def basis_reduce(basis, vector):
    for element in basis:
        vector = min(vector, vector ^ element)
    if vector:
        basis.append(vector)
    return basis


def generated_basis_next(arrows, spaces, basis_by_component, degree):
    """Basis (mask list) of the degree+1 part generated one step up."""

    endpoints = {name: (source, target) for name, source, target in arrows}
    out = {component: [] for component in spaces[degree + 1]}
    for component, space in spaces[degree].items():
        source, target = component
        for mask in basis_by_component.get(component, []):
            paths = [
                space.paths[position]
                for position in range(space.dimension)
                if mask >> position & 1
            ]
            for name, (arrow_source, arrow_target) in endpoints.items():
                if arrow_target == source:
                    new_component = (arrow_source, target)
                    if new_component not in spaces[degree + 1]:
                        continue
                    target_space = spaces[degree + 1][new_component]
                    vector = 0
                    for path in paths:
                        vector |= 1 << target_space.index[(name,) + path]
                    basis_reduce(out[new_component], vector)
                if arrow_source == target:
                    new_component = (source, arrow_target)
                    if new_component not in spaces[degree + 1]:
                        continue
                    target_space = spaces[degree + 1][new_component]
                    vector = 0
                    for path in paths:
                        vector |= 1 << target_space.index[path + (name,)]
                    basis_reduce(out[new_component], vector)
    return out


def canonical_basis_key(basis):
    """Canonical tuple for the span of a mask-list basis (RREF masks)."""

    rows = sorted(stratum1.xor_basis(basis), reverse=True)
    reduced = []
    for row in rows:
        for other in reduced:
            row = min(row, row ^ other)
        reduced.append(row)
    for i in range(len(reduced)):
        for j in range(len(reduced)):
            if i != j:
                high = reduced[j].bit_length() - 1
                if reduced[i] >> high & 1:
                    reduced[i] ^= reduced[j]
    return tuple(sorted(reduced, reverse=True))


def presentation_key6(choices, spaces):
    return tuple(
        tuple(
            (component, canonical_basis_key(choices[degree][component]))
            for component in sorted(spaces[degree])
        )
        for degree in (2, 3, 4, 5)
    )


def opposite_choices6(choices, spaces, op_names):
    answer = {}
    for degree in (2, 3, 4, 5):
        transformed = {}
        for component, space in spaces[degree].items():
            source, target = component
            op_component = (
                stratum1._op_vertex(target),
                stratum1._op_vertex(source),
            )
            op_space = spaces[degree][op_component]
            vectors = []
            for mask in choices[degree][component]:
                vector = 0
                for position in range(space.dimension):
                    if mask >> position & 1:
                        path = space.paths[position]
                        op_path = tuple(
                            op_names[name] for name in reversed(path)
                        )
                        vector |= 1 << op_space.index[op_path]
                vectors.append(vector)
            transformed[op_component] = vectors
        answer[degree] = transformed
    return answer


def is_coordinate_basis(basis, space_dimension):
    """A subspace is coordinate iff its RREF rows all have weight 1."""

    return all(
        row.bit_count() == 1 for row in canonical_basis_key(basis)
    )


def mask_element(generators, space, mask):
    element = None
    for position in range(space.dimension):
        if mask >> position & 1:
            term = None
            for name in space.paths[position]:
                factor = generators[name]
                term = factor if term is None else term * factor
            element = term if element is None else element + term
    return element


def build_algebra6(parent, generators, spaces, choice2_basis):
    relations = []
    for component, space in spaces[2].items():
        for mask in choice2_basis[component]:
            relations.append(mask_element(generators, space, mask))
    for component, space in spaces[6].items():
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
    op_names = configuration["op_arrow_names"]
    stratum1._OP_SWAPS_VERTICES = configuration["op_swaps_vertices"]
    spaces = build_spaces6(arrows)
    components2 = sorted(spaces[2])
    dims = {
        degree: sum(space.dimension for space in spaces[degree].values())
        for degree in DEGREES
    }
    quiver = qpa.Quiver.indexed(2, [(s, t, n) for n, s, t in arrows])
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
        choices = {
            2: {
                c: list(stratum1.xor_basis(sorted(sub)))
                for c, sub in zip(components2, combo)
            }
        }
        for degree in (2, 3, 4):
            choices[degree + 1] = generated_basis_next(
                arrows, spaces, choices[degree], degree
            )
        totals = {
            degree: sum(
                len(choices[degree].get(c, [])) for c in spaces[degree]
            )
            for degree in (2, 3, 4, 5)
        }
        if totals[5] == dims[5]:
            counters["excluded_loewy_length_below_6"] += 1
            continue
        key = presentation_key6(choices, spaces)
        if op_names is not None:
            op_key = presentation_key6(
                opposite_choices6(choices, spaces, op_names), spaces
            )
            if op_key < key:
                counters["folded_into_opposite"] += 1
                continue
        if all(
            is_coordinate_basis(
                choices[degree][component],
                spaces[degree][component].dimension,
            )
            for degree in (2, 3, 4, 5)
            for component in spaces[degree]
        ):
            counters["excluded_visibly_monomial"] += 1
            continue
        expected_dimension = 2 + len(arrows) + sum(
            dims[degree] - totals[degree] for degree in (2, 3, 4, 5)
        )
        if not (
            arguments.min_dim <= expected_dimension <= arguments.max_dim
        ):
            counters["skipped_dimension_range"] += 1
            continue
        algebra = build_algebra6(parent, generators, spaces, choices[2])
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
                [[list(component), list(masks)] for component, masks in part]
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
                f"[GS10 {arguments.quiver} shard {arguments.shard_index}] "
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
        "schema": "gorenstein-symmetry-stratum10-loewy6-gf2-v1",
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
        "loewy_length": "exactly 6 (J^6 contained in I, J^5 not)",
        "ideal_class": "quadratic-generated plus J^6 truncation",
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
