#!/usr/bin/env python3
"""Verify the explicit v2-transport pair and its tensor-square capacity."""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.boundedness_qpa import (  # noqa: E402
    isomorphism_type_index,
    orthogonal_using_closure,
    self_orthogonal_closure,
)


M2_MATRICES = [
    [
        [0, 1, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 1, 0, 0],
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 1],
        [0, 0, 0, 0, 0, 0],
    ],
    [[0, 0], [1, 0], [0, 1], [0, 1], [0, 0], [0, 0]],
    [[0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0]],
]


def build_algebra():
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(
        ["v1", "v2"],
        [("v1", "v1", "a"), ("v1", "v2", "c"), ("v2", "v1", "d")],
    )
    parent = qpa.PathAlgebra(field, quiver)
    generators = {name: parent.generator(name) for name in "acd"}

    def word(letters):
        result = generators[letters[0]]
        for letter in letters[1:]:
            result = result * generators[letter]
        return result

    return parent.quotient(
        [word("aa"), word("dcdc"), word("dc") - word("dac")]
    )


def explicit_modules(algebra):
    m1 = algebra.module_from_integer_matrices(
        [2, 0], [("a", [[0, 1], [0, 0]])]
    )
    m2 = algebra.module_from_integer_matrices(
        [6, 2], list(zip(("a", "c", "d"), M2_MATRICES))
    )
    modules = []
    labels = []
    for prefix, family in (
        ("P", algebra.indecomposable_projectives()),
        ("I", algebra.indecomposable_injectives()),
    ):
        for position, module in enumerate(family, 1):
            if isomorphism_type_index(modules, module) is None:
                modules.append(module)
                labels.append(f"{prefix}{position}")
    for label, module in (("M1", m1), ("M2", m2)):
        if isomorphism_type_index(modules, module) is None:
            modules.append(module)
            labels.append(label)
    return labels, modules


def residue_degree(module):
    end = module.endomorphism_algebra()
    return end.dimension - len(end.radical_basis_matrices)


def maximum_clique(adjacency):
    best = []

    def expand(clique, candidates):
        nonlocal best
        if len(clique) + len(candidates) <= len(best):
            return
        while candidates:
            vertex = candidates.pop()
            next_candidates = [
                other for other in candidates if other in adjacency[vertex]
            ]
            next_clique = clique + [vertex]
            if len(next_clique) > len(best):
                best = next_clique
            expand(next_clique, next_candidates)

    expand([], list(range(len(adjacency))))
    return best


def direction_vanishes(left, right, positive, strong):
    return any(strong[a, b] for a, b in zip(left, right)) or all(
        positive[a, b] for a, b in zip(left, right)
    )


def word_graph(modules, positive, strong, separation):
    words = list(itertools.product(range(len(modules)), repeat=2))
    dimensions = [
        tuple(
            x * y
            for x in modules[left].dimension_vector
            for y in modules[right].dimension_vector
        )
        for left, right in words
    ]
    adjacency = [set() for _ in words]
    for left_index, left in enumerate(words):
        for right_index in range(left_index + 1, len(words)):
            right = words[right_index]
            if not (
                direction_vanishes(left, right, positive, strong)
                and direction_vanishes(right, left, positive, strong)
            ):
                continue
            separated = dimensions[left_index] != dimensions[right_index] or any(
                strong[a, b] or strong[b, a] for a, b in zip(left, right)
            )
            if separation == "unrestricted" or separated:
                adjacency[left_index].add(right_index)
                adjacency[right_index].add(left_index)
    return words, adjacency


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    algebra = build_algebra()
    labels, modules = explicit_modules(algebra)
    closures = [self_orthogonal_closure(module, 100, 600) for module in modules]
    if any(closure.status != "certified" for closure in closures):
        raise RuntimeError("an elementary all-degree closure was not certified")

    positive = {}
    strong = {}
    hom = {}
    for left, right in itertools.product(range(len(modules)), repeat=2):
        positive[left, right] = orthogonal_using_closure(
            modules[left], closures[left], modules[right]
        )
        hom[left, right] = len(modules[left].hom_basis_to(modules[right]))
        strong[left, right] = positive[left, right] and hom[left, right] == 0

    direct_adjacency = [set() for _ in modules]
    for left in range(len(modules)):
        for right in range(left + 1, len(modules)):
            if positive[left, right] and positive[right, left]:
                direct_adjacency[left].add(right)
                direct_adjacency[right].add(left)
    direct_clique = maximum_clique(direct_adjacency)

    claim20 = []
    for x, y, z in itertools.permutations(range(len(modules)), 3):
        if (
            positive[x, y]
            and positive[y, x]
            and positive[x, z]
            and positive[z, x]
            and positive[y, z]
            and strong[x, y]
            and strong[x, z]
            and strong[y, z]
        ):
            claim20.append([labels[x], labels[y], labels[z]])

    tensor_results = {}
    for separation in ("unrestricted", "dimension_or_strong"):
        words, adjacency = word_graph(modules, positive, strong, separation)
        clique = maximum_clique(adjacency)
        tensor_results[separation] = {
            "vertices": len(words),
            "edges": sum(len(neighbors) for neighbors in adjacency) // 2,
            "maximum_clique": len(clique),
            "clique": [[labels[x], labels[y]] for x, y in (words[v] for v in clique)],
        }

    result = {
        "field": "GF(2)",
        "module_side": "right",
        "rank": 2,
        "algebra_dimension": int(algebra.dimension()),
        "presentation": {
            "arrows": ["a:v1->v1", "c:v1->v2", "d:v2->v1"],
            "relations": ["aa", "dcdc", "dc-dac"],
        },
        "m2_arrow_order": ["a", "c", "d"],
        "m2_arrow_matrices": M2_MATRICES,
        "certified_elementary_types": len(modules),
        "modules": [
            {
                "position": index,
                "label": labels[index],
                "dimension_vector": module.dimension_vector,
            }
            for index, module in enumerate(modules)
        ],
        "letters": [
            {
                "position": index,
                "label": labels[index],
                "dimension_vector": module.dimension_vector,
                "projective": module.is_projective,
                "injective": module.is_injective,
                "endomorphism_residue_degree": residue_degree(module),
                "closure_type_dimension_vectors": [
                    item.dimension_vector for item in closures[index].types
                ],
            }
            for index, module in enumerate(modules)
        ],
        "positive_edges": [
            [left, right]
            for (left, right), value in positive.items()
            if value
        ],
        "positive_edges_named": [
            [labels[left], labels[right]]
            for (left, right), value in positive.items()
            if value
        ],
        "strong_edges": [
            [labels[left], labels[right]]
            for (left, right), value in strong.items()
            if value
        ],
        "strong_edges_list": [
            [left, right]
            for (left, right), value in strong.items()
            if value
        ],
        "hom_dimensions": [
            [labels[left], labels[right], dimension]
            for (left, right), dimension in hom.items()
        ],
        "direct": {
            "maximum_clique": len(direct_clique),
            "clique": [labels[index] for index in direct_clique],
        },
        "claim20_patterns": claim20,
        "tensor_square": tensor_results,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
