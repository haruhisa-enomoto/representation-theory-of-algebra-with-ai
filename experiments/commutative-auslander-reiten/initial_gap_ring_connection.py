"""Native finite check of a varying nonsplit coefficient algebra.

Scope: Q, parameter a=1. The all-parameter connection obstruction is
proved separately in the linked research note.
"""

import argparse
import json
from importlib.metadata import version
from pathlib import Path

import qpa


def calculate():
    field = qpa.Field.rational()
    scalar = field.element
    names = ["b", "x", "y", "s", "u", "v", "w", "z", "t"]
    path = qpa.PathAlgebra(
        field, qpa.Quiver(["p"], [("p", "p", name) for name in names])
    )
    # Relations are stored as (integer coefficient, two generator indices).
    base_relations = [
        [(1, 0, 0)], [(1, 3, 3)], [(1, 1, 2)],
        [(1, 0, 1), (2, 1, 3)], [(1, 0, 2), (1, 2, 3)],
        [(1, 0, 1), (1, 2, 2)], [(1, 0, 2), (-1, 1, 1)],
    ]
    fiber_relations = [
        [(1, 4, 4)], [(1, 5, 5)], [(1, 6, 7)],
        [(2, 4, 6), (1, 5, 6)], [(1, 4, 7), (1, 5, 7)],
        [(1, 6, 6), (2, 4, 8), (-1, 5, 8), (-1, 0, 6)],
        [(1, 7, 7), (1, 4, 8), (-1, 5, 8), (-1, 0, 7)],
        [(1, 6, 8)], [(1, 7, 8)], [(1, 8, 8)],
    ]
    variables = [path.generator(name) for name in names]
    relations = []
    for terms in base_relations + fiber_relations:
        relation = path.zero()
        for coefficient, i, j in terms:
            relation = relation + (variables[i] * variables[j]).scale_left(scalar(coefficient))
        relations.append(relation)
    relations.extend(
        variables[j] * variables[i] - variables[i] * variables[j]
        for i in range(9) for j in range(i + 1, 9)
    )
    ring = path.quotient(relations)
    assert ring.dimension() == "96"
    variables = [ring.generator(name) for name in names]

    def word(indices):
        value = ring.one()
        for index in indices:
            value = value * variables[index]
        return value

    def key(native_path):
        return () if list(native_path) == [1] else tuple(i - 2 for i in native_path)

    basis = ring.canonical_basis()
    basis_words = [key(element.external_representation[0][0]) for element in basis]
    positions = {indices: i for i, indices in enumerate(basis_words)}
    quadratic_words = [indices for indices in basis_words if len(indices) == 2]
    quadratic_positions = {indices: i for i, indices in enumerate(quadratic_words)}

    def coordinates(element, pos):
        row = [scalar(0) for _ in pos]
        for native_path, coefficient in element.external_representation:
            row[pos[key(native_path)]] = coefficient
        return row

    vector_algebra = qpa.PathAlgebra(field, qpa.Quiver(["k"], []))
    spaces = {}

    def space(dimension):
        if dimension not in spaces:
            spaces[dimension] = vector_algebra.module_from_matrices([dimension], [])
        return spaces[dimension]

    def matrix(rows, columns):
        return space(len(rows)).homomorphism_to(space(columns), [rows])

    # A B-basis lifted from the twelve fiber monomials.
    fiber_words = [(), (4,), (5,), (6,), (7,), (8,),
                   (4, 5), (4, 6), (4, 7), (4, 8), (5, 8), (4, 5, 8)]
    base_words = [(), (0,), (1,), (2,), (3,), (0, 1), (0, 2), (0, 3)]
    basis_rows = [coordinates(word(b + g), positions) for g in fiber_words for b in base_words]
    assert matrix(basis_rows, 96).is_isomorphism

    # A homogeneous connection fixing B has 5*9 unknown coefficients.
    rows = []
    unknowns = []
    for source in range(4, 9):
        for target in range(9):
            unknowns.append([names[source], names[target]])
            row = []
            for terms in fiber_relations:
                value = ring.zero()
                for coefficient, i, j in terms:
                    if i == source:
                        value = value + (variables[target] * variables[j]).scale_left(scalar(coefficient))
                    if j == source:
                        value = value + (variables[i] * variables[target]).scale_left(scalar(coefficient))
                row.extend(coordinates(value, quadratic_positions))
            rows.append(row)
    columns = 10 * len(quadratic_words)
    differential = matrix(rows, columns)
    kernel = differential.kernel_inclusion()
    kernel_basis = [kernel.image(v).basis_coefficients for v in kernel.source.basis_elements()]
    rank = differential.image_module().dimension
    assert rank == 44 and len(kernel_basis) == 1

    def target_vector(change_a, change_b):
        result = []
        for i in range(10):
            value = ring.zero()
            if i == 5:
                value = (variables[0] * variables[6]).scale_left(scalar(change_a))
            if i == 6:
                value = (variables[0] * variables[7]).scale_left(scalar(change_b))
            result.extend(coordinates(value, quadratic_positions))
        return result

    ratio_target = target_vector(0, 1)
    scaling_target = target_vector(1, 1)
    ratio_rank = matrix(rows + [ratio_target], columns).image_module().dimension
    scaling_rank = matrix(rows + [scaling_target], columns).image_module().dimension
    assert ratio_rank == 45 and scaling_rank == 44

    def sparse(row):
        return [[i, str(value)] for i, value in enumerate(row) if not value.is_zero]

    return {
        "schema": "positive-gap-ring-connection-v1", "engine": version("qpa-rust"),
        "field": "Q", "parameter": "1", "variables": names,
        "base_relations": base_relations, "fiber_relations": fiber_relations,
        "ring_dimension": 96, "hilbert_function": [basis_words.count(())] + [sum(len(w) == i for w in basis_words) for i in range(1, 6)],
        "B_basis": [[names[i] for i in w] for w in fiber_words], "B_free_rank": 12,
        "unknown_order": unknowns, "quadratic_basis": [[names[i] for i in w] for w in quadratic_words],
        "constraint_matrix_sparse": [sparse(row) for row in rows],
        "constraint_rank": rank, "kernel_basis": [[str(c) for c in row] for row in kernel_basis],
        "ratio_target": sparse(ratio_target), "ratio_augmented_rank": ratio_rank,
        "scaling_target": sparse(scaling_target), "scaling_augmented_rank": scaling_rank,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--generate", type=Path)
    mode.add_argument("--verify", type=Path)
    args = parser.parse_args()
    actual = json.loads(json.dumps(calculate()))
    if args.verify:
        expected = json.loads(args.verify.read_text())
        assert {k: v for k, v in actual.items() if k != "engine"} == {
            k: v for k, v in expected.items() if k != "engine"
        }, "The connection certificate differs from its native reconstruction."
        print("Verified Q, a=1: dimension 96; B-free rank 12; connection ranks 44,45,44.")
    else:
        args.generate.parent.mkdir(parents=True, exist_ok=True)
        args.generate.write_text(json.dumps(actual, indent=2) + "\n")
        print(f"Saved {args.generate}: dimension 96; B-free rank 12; connection ranks 44,45,44.")


if __name__ == "__main__":
    main()
