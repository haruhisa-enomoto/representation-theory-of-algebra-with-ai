"""Vary Kronecker relation lines in the amalgamated RS construction over GF(2)."""

from __future__ import annotations

import argparse
import importlib.util
import itertools
import json
import sys
import time
from pathlib import Path

import qpa


HERE = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.boundedness_qpa import mutually_orthogonal, self_orthogonal_closure  # noqa: E402


specification = importlib.util.spec_from_file_location(
    "rs_amalgam", HERE / "amalgamated_arms.py"
)
if specification is None or specification.loader is None:
    raise RuntimeError("could not load amalgamated_arms.py")
amalgam = importlib.util.module_from_spec(specification)
sys.modules["rs_amalgam"] = amalgam
specification.loader.exec_module(amalgam)


LINE_NAMES = ("b", "g", "b+g")


def orbit_representatives(arms):
    """Parameter multisets modulo arm permutations and GL(2,2) on lines."""

    line_permutations = tuple(itertools.permutations(range(3)))
    arm_types = tuple(itertools.product(range(3), repeat=2))

    def canonical(arm_multiset):
        images = []
        for permutation in line_permutations:
            image = tuple(
                sorted(
                    (permutation[left], permutation[right])
                    for left, right in arm_multiset
                )
            )
            images.append(image)
        return min(images)

    representatives = {}
    for arm_multiset in itertools.combinations_with_replacement(arm_types, arms):
        key = canonical(arm_multiset)
        representatives.setdefault(key, arm_multiset)
    return tuple(
        tuple(code for arm_type in representative for code in arm_type)
        for representative in sorted(representatives)
    )


def line(b, g, code):
    return (b, g, b + g)[code]


def clique_of_size(adjacency, size):
    """Return a clique of the requested size by an exact pruned search."""

    def search(clique, candidates):
        if len(clique) == size:
            return tuple(clique)
        while candidates:
            if len(clique) + len(candidates) < size:
                return ()
            vertex = candidates.pop()
            result = search(
                [*clique, vertex],
                [other for other in candidates if other in adjacency[vertex]],
            )
            if result:
                return result
        return ()

    vertices = sorted(range(len(adjacency)), key=lambda vertex: len(adjacency[vertex]))
    return search([], vertices)


def build(arms, parameters):
    vertices = [*(f"u{i}" for i in range(arms)), "v", "w"]
    arrows = [
        *((f"u{i}", "v", f"a{i}") for i in range(arms)),
        ("v", "w", "b"),
        ("v", "w", "g"),
        *(("w", f"u{i}", f"d{i}") for i in range(arms)),
    ]
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2), qpa.Quiver(vertices, arrows)
    )
    b = parent.generator("b")
    g = parent.generator("g")
    relations = []
    for index in range(arms):
        left_code = parameters[2 * index]
        right_code = parameters[2 * index + 1]
        a = parent.generator(f"a{index}")
        d = parent.generator(f"d{index}")
        relations.extend(
            [a * line(b, g, left_code), line(b, g, right_code) * d, d * a]
        )
    quotient = parent.quotient(relations)
    return quotient, qpa.QuiverAlgebra.from_quotient_algebra(quotient)


def analyze(arms, parameters, bound):
    quotient, algebra = build(arms, parameters)
    raw_modules = algebra.all_indec_modules_of_length_at_most(bound)
    candidates = []

    def append(label, module):
        if any(amalgam.isomorphic(module, old) for _, old in candidates):
            return
        candidates.append((label, module))

    for family, modules in (
        ("P", quotient.indecomposable_projectives()),
        ("I", quotient.indecomposable_injectives()),
    ):
        for position, module in enumerate(modules):
            append(f"{family}{position + 1}", module)
    for position, module in enumerate(raw_modules):
        append(f"M{position}", module)

    certified = []
    closures = {}
    unresolved = 0
    for index, (_, module) in enumerate(candidates):
        closure = self_orthogonal_closure(module, 256, 1024)
        if closure.status == "certified":
            certified.append(index)
            closures[index] = closure
        elif closure.status == "unresolved":
            unresolved += 1
    position_of = {index: position for position, index in enumerate(certified)}
    adjacency = [set() for _ in certified]
    for left_position, left in enumerate(certified):
        for right in certified[left_position + 1 :]:
            if mutually_orthogonal(
                candidates[left][1], closures[left], candidates[right][1], closures[right]
            ):
                right_position = position_of[right]
                adjacency[left_position].add(right_position)
                adjacency[right_position].add(left_position)
    clique_positions = amalgam.maximum_clique(adjacency)
    clique = [certified[position] for position in clique_positions]
    oversized_positions = clique_of_size(adjacency, arms + 3)
    oversized_clique = [certified[position] for position in oversized_positions]
    simples = quotient.simple_modules()
    leaf_positions = []
    for leaf in range(arms):
        candidate_index = next(
            (
                index
                for index, (_, module) in enumerate(candidates)
                if amalgam.isomorphic(module, simples[leaf])
            ),
            None,
        )
        if candidate_index is not None and candidate_index in position_of:
            leaf_positions.append(position_of[candidate_index])
    leaf_clique_positions = amalgam.maximum_clique_containing(
        adjacency, leaf_positions
    )
    leaf_clique = [certified[position] for position in leaf_clique_positions]
    return {
        "parameters": list(parameters),
        "parameter_lines": [LINE_NAMES[code] for code in parameters],
        "algebra_dimension": int(quotient.dimension()),
        "enumerated_indec": len(raw_modules),
        "candidates": len(candidates),
        "certified": len(certified),
        "unresolved": unresolved,
        "edges": sum(map(len, adjacency)) // 2,
        "maximum_clique": len(clique),
        "clique": [
            {
                "label": candidates[index][0],
                "dimension_vector": list(candidates[index][1].dimension_vector),
                "dimension": candidates[index][1].dimension,
            }
            for index in clique
        ],
        "certified_leaf_simples": len(leaf_positions),
        "maximum_leaf_clique": len(leaf_clique),
        "leaf_clique": [candidates[index][0] for index in leaf_clique],
        "witness": bool(oversized_clique),
        "_witness_modules": [
            candidates[index][1]
            for index in (oversized_clique if oversized_clique else clique)
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--arms", type=int, default=2)
    parser.add_argument("--bound", type=int, default=4)
    parser.add_argument("--orbit-representatives", action="store_true")
    parser.add_argument("--parameters", type=int, nargs="+")
    args = parser.parse_args()
    if args.parameters is not None and len(args.parameters) != 2 * args.arms:
        parser.error("--parameters needs exactly two line codes per arm")
    if args.parameters is not None and any(code not in range(3) for code in args.parameters):
        parser.error("parameter line codes must be 0, 1, or 2")
    started = time.perf_counter()
    rows = []
    if args.parameters is not None:
        parameter_sets = (tuple(args.parameters),)
    elif args.orbit_representatives:
        parameter_sets = orbit_representatives(args.arms)
    else:
        parameter_sets = itertools.product(range(3), repeat=2 * args.arms)
    for parameters in parameter_sets:
        row = analyze(args.arms, parameters, args.bound)
        witness_modules = row.pop("_witness_modules")
        rows.append(row)
        print(
            f"parameters={parameters} rigid={row['certified']} "
            f"clique={row['maximum_clique']} leaf={row['maximum_leaf_clique']}",
            file=sys.stderr,
            flush=True,
        )
        if row["witness"]:
            total = qpa.MatrixModule.direct_sum(witness_modules)
            if total is None:
                raise RuntimeError("could not form candidate witness")
            closure = self_orthogonal_closure(total, 2048, 8192)
            print(json.dumps({**row, "direct_sum_closure": closure.status}), flush=True)
            if closure.status == "certified":
                print("CERTIFIED-WITNESS", flush=True)
                return
    distribution = {
        size: sum(row["maximum_clique"] == size for row in rows)
        for size in sorted({row["maximum_clique"] for row in rows})
    }
    print(
        json.dumps(
            {
                "field": "GF(2)",
                "arms": args.arms,
                "rank": args.arms + 2,
                "bound": args.bound,
                "orbit_reduced": args.orbit_representatives,
                "presentations": len(rows),
                "indecomposable_occurrences": sum(row["enumerated_indec"] for row in rows),
                "certified_occurrences": sum(row["certified"] for row in rows),
                "edges": sum(row["edges"] for row in rows),
                "unresolved": sum(row["unresolved"] for row in rows),
                "maximum_clique_distribution": distribution,
                "maximum_leaf_clique": max(row["maximum_leaf_clique"] for row in rows),
                "witnesses": sum(row["witness"] for row in rows),
                "richest": max(
                    rows,
                    key=lambda row: (
                        row["maximum_clique"], row["maximum_leaf_clique"], row["edges"]
                    ),
                ),
                "seconds": round(time.perf_counter() - started, 3),
            }
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
