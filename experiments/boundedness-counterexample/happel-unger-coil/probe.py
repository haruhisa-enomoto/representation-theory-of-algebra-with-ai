"""Prime-field reconstruction of Happel--Unger's non-brick rigid module."""

from __future__ import annotations

import argparse
import itertools

import qpa


VERTICES = ("v1", "v2", "v3", "v4", "v5", "v6", "v7")
ARROWS = (
    ("v1", "v2", "a"),
    ("v2", "v3", "b"),
    ("v3", "v4", "g"),
    ("v5", "v3", "d"),
    ("v3", "v6", "e"),
    ("v6", "v7", "n"),
)


def build(prime: int):
    field = qpa.Field.prime(prime)
    parent = qpa.PathAlgebra(field, qpa.Quiver(list(VERTICES), list(ARROWS)))
    a, b, g, d, e, n = (parent.generator(name) for name in "abgden")
    quotient = parent.quotient([a * b * g, d * e * n, a * b * e * n])
    return field, quotient, qpa.QuiverAlgebra.from_quotient_algebra(quotient)


def module_z(field, algebra):
    zero = field.element(0)
    one = field.element(1)
    module = algebra.right_module_over_path_algebra_with_dimensions(
        [1, 2, 3, 1, 1, 2, 1],
        [
            ("a", [[one, zero]]),
            ("b", [[one, zero, zero], [zero, zero, one]]),
            ("g", [[zero], [one], [one]]),
            ("d", [[zero, one, zero]]),
            ("e", [[one, zero], [one, zero], [zero, one]]),
            ("n", [[zero], [one]]),
        ],
    )
    if module is None:
        raise RuntimeError("QPA rejected the published matrices")
    return module


def projective_dimension(module, bound: int = 8):
    current = module
    for degree in range(bound + 1):
        syzygy = current.first_syzygy()
        if syzygy.is_zero:
            return degree
        current = syzygy
    return None


def isomorphic(left, right):
    return left.dimension_vector == right.dimension_vector and left.isomorphic_to(right)


def ext_profile(source, target, depth: int = 4):
    current = source
    values = []
    for _ in range(depth):
        values.append(current.ext1(target).dimension)
        current = current.first_syzygy()
        if current.is_zero:
            values.extend([0] * (depth - len(values)))
            break
    return values


def maximum_clique(vertices, edges, required=()):
    edge_set = {tuple(sorted(edge)) for edge in edges}
    best = ()
    for size in range(1, len(vertices) + 1):
        found = next(
            (
                choice
                for choice in itertools.combinations(vertices, size)
                if set(required).issubset(choice)
                and all(
                    tuple(sorted(pair)) in edge_set
                    for pair in itertools.combinations(choice, 2)
                )
            ),
            None,
        )
        if found is None:
            break
        best = found
    return best


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime", type=int, default=2)
    parser.add_argument("--depth", type=int, default=4)
    args = parser.parse_args()
    field, quotient, algebra = build(args.prime)
    z = module_z(field, algebra)
    simples = quotient.simple_modules()
    simple_pds = [projective_dimension(module) for module in simples]
    print(
        {
            "field": f"GF({args.prime})",
            "algebra_dimension": quotient.dimension(),
            "rank": len(simples),
            "simple_projective_dimensions": simple_pds,
            "global_dimension": max(simple_pds),
            "z_dimension_vector": list(z.dimension_vector),
            "z_indecomposable": z.is_indecomposable,
            "z_endomorphism_dimension": len(z.hom_basis_to(z)),
            "z_projective_dimension": projective_dimension(z),
            "z_injective": z.is_injective,
            "z_self_ext": ext_profile(z, z, args.depth),
        },
        flush=True,
    )

    candidates = [("Z", z)]
    for family, modules in (
        ("P", quotient.indecomposable_projectives()),
        ("I", quotient.indecomposable_injectives()),
    ):
        for index, module in enumerate(modules):
            if any(isomorphic(module, old) for _, old in candidates):
                continue
            candidates.append((f"{family}{index + 1}", module))
    edges = []
    obstructions = []
    for left_index, right_index in itertools.combinations(range(len(candidates)), 2):
        left_label, left = candidates[left_index]
        right_label, right = candidates[right_index]
        left_right = ext_profile(left, right, args.depth)
        right_left = ext_profile(right, left, args.depth)
        if not any(left_right) and not any(right_left):
            edges.append((left_index, right_index))
        else:
            obstructions.append(
                {
                    "pair": [left_label, right_label],
                    "left_right": left_right,
                    "right_left": right_left,
                }
            )
    clique = maximum_clique(list(range(len(candidates))), edges)
    z_clique = maximum_clique(list(range(len(candidates))), edges, required=(0,))
    print(
        {
            "candidates": [
                {
                    "label": label,
                    "dimension_vector": list(module.dimension_vector),
                    "projective": module.is_projective,
                    "injective": module.is_injective,
                }
                for label, module in candidates
            ],
            "edges": [
                [candidates[left][0], candidates[right][0]] for left, right in edges
            ],
            "maximum_clique": len(clique),
            "maximum_clique_labels": [candidates[index][0] for index in clique],
            "maximum_clique_dimension_vectors": [
                list(candidates[index][1].dimension_vector) for index in clique
            ],
            "maximum_z_clique": len(z_clique),
            "maximum_z_clique_labels": [candidates[index][0] for index in z_clique],
            "obstructions": obstructions,
        },
        flush=True,
    )


if __name__ == "__main__":
    main()
