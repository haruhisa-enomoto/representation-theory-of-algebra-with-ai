"""Amalgamate several Rickard--Schofield gadgets over one Kronecker core."""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.boundedness_qpa import mutually_orthogonal, self_orthogonal_closure  # noqa: E402


def build(arms, prime):
    vertices = [*(f"u{i}" for i in range(arms)), "v", "w"]
    arrows = [
        *((f"u{i}", "v", f"a{i}") for i in range(arms)),
        ("v", "w", "b"),
        ("v", "w", "g"),
        *(("w", f"u{i}", f"d{i}") for i in range(arms)),
    ]
    parent = qpa.PathAlgebra(
        qpa.Field.prime(prime), qpa.Quiver(vertices, arrows)
    )
    b = parent.generator("b")
    g = parent.generator("g")
    relations = []
    for index in range(arms):
        a = parent.generator(f"a{index}")
        d = parent.generator(f"d{index}")
        relations.extend([a * b, g * d, d * a])
    quotient = parent.quotient(relations)
    expected = 5 * arms + 4
    if quotient.dimension() != str(expected):
        raise RuntimeError((arms, expected, quotient.dimension()))
    return quotient, qpa.QuiverAlgebra.from_quotient_algebra(quotient)


def isomorphic(left, right):
    return left.dimension_vector == right.dimension_vector and left.isomorphic_to(right)


def maximum_clique(adjacency):
    best = []

    def expand(clique, candidates):
        nonlocal best
        while candidates:
            if len(clique) + len(candidates) <= len(best):
                return
            vertex = candidates.pop()
            next_clique = clique + [vertex]
            if len(next_clique) > len(best):
                best = next_clique
            expand(
                next_clique,
                [other for other in candidates if other in adjacency[vertex]],
            )

    expand([], list(range(len(adjacency))))
    return tuple(sorted(best))


def maximum_clique_containing(adjacency, required):
    if not required:
        return ()
    if any(
        right not in adjacency[left]
        for position, left in enumerate(required)
        for right in required[position + 1 :]
    ):
        return ()
    best = list(required)

    def expand(clique, candidates):
        nonlocal best
        while candidates:
            if len(clique) + len(candidates) <= len(best):
                return
            vertex = candidates.pop()
            next_clique = clique + [vertex]
            if len(next_clique) > len(best):
                best = next_clique
            expand(
                next_clique,
                [other for other in candidates if other in adjacency[vertex]],
            )

    candidates = [
        vertex
        for vertex in range(len(adjacency))
        if vertex not in required
        and all(vertex in adjacency[fixed] for fixed in required)
    ]
    expand(list(required), candidates)
    return tuple(sorted(best))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime", type=int, default=2)
    parser.add_argument("--arms", type=int, default=2)
    parser.add_argument("--bound", type=int, default=4)
    args = parser.parse_args()
    started = time.perf_counter()
    quotient, algebra = build(args.arms, args.prime)
    raw_modules = algebra.all_indec_modules_of_length_at_most(args.bound)
    candidates = []

    def append(label, module):
        if any(isomorphic(module, old) for _, old in candidates):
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
    clique_positions = maximum_clique(adjacency)
    clique = [certified[position] for position in clique_positions]
    rank = args.arms + 2

    simples = quotient.simple_modules()
    leaf_simple_indices = []
    for leaf in range(args.arms):
        index = next(
            (
                candidate_index
                for candidate_index, (_, candidate) in enumerate(candidates)
                if isomorphic(candidate, simples[leaf])
            ),
            None,
        )
        leaf_simple_indices.append(index)
    leaf_pair_data = []
    for left in range(args.arms):
        for right in range(left + 1, args.arms):
            left_module = simples[left]
            right_module = simples[right]
            left_closure = self_orthogonal_closure(left_module, 256, 1024)
            right_closure = self_orthogonal_closure(right_module, 256, 1024)
            leaf_pair_data.append(
                {
                    "pair": [left, right],
                    "left_status": left_closure.status,
                    "right_status": right_closure.status,
                    "mutually_orthogonal": (
                        left_closure.status == "certified"
                        and right_closure.status == "certified"
                        and mutually_orthogonal(
                            left_module, left_closure, right_module, right_closure
                        )
                    ),
                }
            )
    leaf_certified_positions = [
        position_of[index]
        for index in leaf_simple_indices
        if index is not None and index in position_of
    ]
    leaf_clique_positions = maximum_clique_containing(
        adjacency, leaf_certified_positions
    )
    leaf_clique = [certified[position] for position in leaf_clique_positions]

    result = {
        "field": f"GF({args.prime})",
        "arms": args.arms,
        "rank": rank,
        "algebra_dimension": int(quotient.dimension()),
        "bound": args.bound,
        "enumerated_indec": len(raw_modules),
        "candidate_isomorphism_types": len(candidates),
        "certified": len(certified),
        "unresolved": unresolved,
        "edges": sum(map(len, adjacency)) // 2,
        "maximum_clique": len(clique),
        "clique": [
            {
                "label": candidates[index][0],
                "dimension_vector": list(candidates[index][1].dimension_vector),
                "dimension": candidates[index][1].dimension,
                "syzygy_types": len(closures[index].types),
            }
            for index in clique
        ],
        "leaf_simple_candidate_indices": leaf_simple_indices,
        "leaf_pair_data": leaf_pair_data,
        "maximum_clique_containing_all_leaf_simples": len(leaf_clique),
        "leaf_clique": [
            {
                "label": candidates[index][0],
                "dimension_vector": list(candidates[index][1].dimension_vector),
            }
            for index in leaf_clique
        ],
        "witness": len(clique) > rank,
        "seconds": round(time.perf_counter() - started, 3),
    }
    print(json.dumps(result), flush=True)
    if result["witness"]:
        total = qpa.MatrixModule.direct_sum([candidates[index][1] for index in clique])
        if total is None:
            raise RuntimeError("could not form witness")
        total_closure = self_orthogonal_closure(total, 1024, 4096)
        print(json.dumps({"witness_closure": total_closure.status}), flush=True)
        if total_closure.status == "certified":
            print("CERTIFIED-WITNESS", flush=True)


if __name__ == "__main__":
    main()
