#!/usr/bin/env python3
"""Generate the three-round closed-point mutation pool used in claim 29."""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

import qpa


def build():
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(
        ["v0", "v1", "v2"],
        [
            ("v0", "v1", "a"),
            ("v0", "v1", "b"),
            ("v1", "v2", "c"),
            ("v1", "v2", "d"),
        ],
    )
    parent = qpa.PathAlgebra(field, quiver)
    a, b, c, d = (parent.generator(name) for name in "abcd")
    quotient = parent.quotient(
        [a * d - b * c, b * d + b * c + a * c]
    )
    identity = [[1, 0], [0, 1]]
    companion = [[0, 1], [1, 1]]
    module = quotient.module_from_integer_matrices(
        [2, 2, 2],
        [("a", identity), ("b", companion), ("c", identity), ("d", companion)],
    )
    return field, quotient, module


def pd(module, bound=8):
    current = module
    for degree in range(1, bound + 1):
        current = current.first_syzygy()
        if current.is_zero:
            return degree - 1
    return None


def ext_profile(source, target, depth=6):
    result = []
    current = source
    for _ in range(depth):
        result.append(current.ext1(target).dimension)
        current = current.first_syzygy()
        if current.is_zero:
            result.extend([0] * (depth - len(result)))
            break
    return result


def end_data(module):
    endomorphisms = module.endomorphism_algebra()
    radical = len(endomorphisms.radical_basis_matrices)
    return [endomorphisms.dimension, radical, endomorphisms.dimension - radical]


def integer_arrow_matrices(module):
    return [
        [
            [int(entry.representative) for entry in row]
            for row in matrix
        ]
        for matrix in module.arrow_matrices
    ]


def describe(label, module):
    return {
        "label": label,
        "dimension_vector": module.dimension_vector,
        "indecomposable": module.is_indecomposable,
        "projective_dimension": pd(module),
        "endomorphism": end_data(module) if module.is_indecomposable else None,
        "self_ext": ext_profile(module, module),
    }


def extensions(field, source, target):
    ext = source.ext1(target)
    if ext.dimension == 0:
        return []
    result = []
    for coefficients in itertools.product((0, 1), repeat=ext.dimension):
        if not any(coefficients):
            continue
        cocycle = None
        for coefficient, basis in zip(coefficients, ext.basis):
            if not coefficient:
                continue
            term = basis.scale(field.element(1))
            cocycle = term if cocycle is None else cocycle.add(term)
        pushout = ext.syzygy_inclusion.push_out_with(cocycle)
        if pushout is None:
            raise RuntimeError("pushout failed")
        result.append((coefficients, pushout[0].range))
    return result


def first_clique(adjacency, target):
    def search(clique, candidates):
        if len(clique) == target:
            return clique
        if len(clique) + len(candidates) < target:
            return None
        while candidates:
            vertex = candidates.pop()
            answer = search(
                clique + [vertex],
                [other for other in candidates if other in adjacency[vertex]],
            )
            if answer is not None:
                return answer
        return None

    return search([], list(range(len(adjacency))))


def direction_vanishes(left, right, positive, strong):
    return any(strong[a, b] for a, b in zip(left, right)) or all(
        positive[a, b] for a, b in zip(left, right)
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    field, quotient, closed = build()
    simples = quotient.simple_modules()
    rows = [describe("M", closed)]
    seen = [closed]
    seen_labels = ["M"]
    seeds = [("M", closed)] + [(f"S{i}", module) for i, module in enumerate(simples)]
    for left_label, left in seeds:
        for right_label, right in seeds:
            if left_label == right_label:
                continue
            for coefficients, middle in extensions(field, left, right):
                for part_index, part in enumerate(middle.decompose()):
                    if any(part.isomorphic_to(old) for old in seen):
                        continue
                    seen.append(part)
                    seen_labels.append(
                        f"E({left_label},{right_label},{coefficients}).{part_index}"
                    )
                    rows.append(
                        describe(
                            seen_labels[-1],
                            part,
                        )
                    )
    first_rigid = [
        (label, module)
        for label, module in zip(seen_labels, seen)
        if label.startswith("E(") and not any(ext_profile(module, module))
    ]
    second_seeds = first_rigid + [(f"S{i}", module) for i, module in enumerate(simples)]
    for left_label, left in second_seeds:
        for right_label, right in second_seeds:
            if left_label == right_label or not (
                left_label.startswith("E(") or right_label.startswith("E(")
            ):
                continue
            ext = left.ext1(right)
            if ext.dimension > 6:
                continue
            for coefficients, middle in extensions(field, left, right):
                for part_index, part in enumerate(middle.decompose()):
                    if any(part.isomorphic_to(old) for old in seen):
                        continue
                    seen.append(part)
                    seen_labels.append(
                        f"E2({left_label},{right_label},{coefficients}).{part_index}"
                    )
                    rows.append(describe(seen_labels[-1], part))
    euler_compatible_exotic = [
        (label, module)
        for label, module in zip(seen_labels, seen)
        if end_data(module) == [4, 2, 2]
    ]
    third_partners = (
        [("M", closed)]
        + first_rigid
        + [(f"S{i}", module) for i, module in enumerate(simples)]
    )
    for exotic_label, exotic in euler_compatible_exotic:
        for partner_label, partner in third_partners:
            for left_label, left, right_label, right in (
                (exotic_label, exotic, partner_label, partner),
                (partner_label, partner, exotic_label, exotic),
            ):
                ext = left.ext1(right)
                if ext.dimension == 0 or ext.dimension > 8:
                    continue
                for coefficients, middle in extensions(field, left, right):
                    for part_index, part in enumerate(middle.decompose()):
                        if any(part.isomorphic_to(old) for old in seen):
                            continue
                        seen.append(part)
                        seen_labels.append(
                            f"E3({left_label},{right_label},{coefficients}).{part_index}"
                        )
                        rows.append(describe(seen_labels[-1], part))
    candidates = []
    candidate_labels = []
    for prefix, family in (
        ("P", quotient.indecomposable_projectives()),
        ("I", quotient.indecomposable_injectives()),
    ):
        for position, module in enumerate(family):
            if any(module.isomorphic_to(old) for old in candidates):
                continue
            candidates.append(module)
            candidate_labels.append(f"{prefix}{position}")
    for label, module in zip(seen_labels, seen):
        if any(ext_profile(module, module)):
            continue
        if any(module.isomorphic_to(old) for old in candidates):
            continue
        candidates.append(module)
        candidate_labels.append(label)
    positive = {}
    strong = {}
    for left, right in itertools.product(range(len(candidates)), repeat=2):
        positive[left, right] = not any(
            ext_profile(candidates[left], candidates[right])
        )
        strong[left, right] = positive[left, right] and not candidates[
            left
        ].hom_basis_to(candidates[right])
    base_adjacency = [set() for _ in candidates]
    for left in range(len(candidates)):
        for right in range(left + 1, len(candidates)):
            if positive[left, right] and positive[right, left]:
                base_adjacency[left].add(right)
                base_adjacency[right].add(left)
    direct = first_clique(base_adjacency, 4)
    words = list(itertools.product(range(len(candidates)), repeat=2))
    dimensions = [
        tuple(
            x * y
            for x in candidates[left].dimension_vector
            for y in candidates[right].dimension_vector
        )
        for left, right in words
    ]
    word_adjacency = [set() for _ in words]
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
            if separated:
                word_adjacency[left_index].add(right_index)
                word_adjacency[right_index].add(left_index)
    tensor = first_clique(word_adjacency, 10)
    result = {
                "field": "GF(2)",
                "module_side": "right",
                "algebra_dimension": int(quotient.dimension()),
                "rank": 3,
                "presentation": {
                    "arrows": ["a,b:v0->v1", "c,d:v1->v2"],
                    "relations": ["a*d-b*c", "b*d+b*c+a*c"],
                },
                "simple_projective_dimensions": [pd(module) for module in simples],
                "mutation_scope": {
                    "round_1": "all nonzero Ext1 classes among M,S0,S1,S2",
                    "round_2": "all nonzero Ext1 classes involving a round-1 self-orthogonal extension and S0,S1,S2 or another such extension; Ext dimension at most 6",
                    "round_3": "all nonzero Ext1 classes between an End=(4,2,2) round-2 module and M, the round-1 self-orthogonal extensions, or S0,S1,S2; Ext dimension at most 8",
                },
                "certified_elementary_types": len(candidates),
                "closed_point": describe("M", closed),
                "types": rows,
                "modules": [
                    {
                        "position": index,
                        "label": candidate_labels[index],
                        "dimension_vector": candidates[index].dimension_vector,
                        "arrow_matrices": integer_arrow_matrices(candidates[index]),
                    }
                    for index in range(len(candidates))
                ],
                "arrow_order": ["a", "b", "c", "d"],
                "elementary_pool": [
                    {
                        "label": candidate_labels[index],
                        "dimension_vector": candidates[index].dimension_vector,
                        "endomorphism": end_data(candidates[index]),
                    }
                    for index in range(len(candidates))
                ],
                "positive_edges": [
                    [left, right]
                    for left, right in positive
                    if positive[left, right]
                ],
                "strong_edges": [
                    [left, right] for left, right in strong if strong[left, right]
                ],
                "strong_edges_list": [
                    [left, right] for left, right in strong if strong[left, right]
                ],
                "direct_clique4": None
                if direct is None
                else [candidate_labels[index] for index in direct],
                "tensor_clique10": None
                if tensor is None
                else [
                    [candidate_labels[left], candidate_labels[right]]
                    for left, right in (words[index] for index in tensor)
                ],
            }
    encoded = json.dumps(result, sort_keys=True)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(encoded + "\n", encoding="utf-8")
    print(encoded, flush=True)


if __name__ == "__main__":
    main()
