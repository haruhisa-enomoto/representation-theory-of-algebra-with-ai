#!/usr/bin/env python3
"""Exact partial-generator screen for a cluster-tilted algebra of type D5."""

from __future__ import annotations

import json
from argparse import ArgumentParser
from itertools import combinations
from pathlib import Path

import qpa
from sympy import Matrix


PRIME = 3
EXPECTED_CATALOG_SIZE = 20


def build_host():
    """Build the Jacobian algebra of the one-step-mutated D5 QP."""

    quiver = qpa.Quiver(
        ["c", "x", "y", "z", "t"],
        [
            ("c", "x", "a"),
            ("x", "z", "b"),
            ("c", "y", "d"),
            ("y", "z", "e"),
            ("z", "c", "f"),
            ("z", "t", "g"),
        ],
    )
    parent = qpa.PathAlgebra(qpa.Field.prime(PRIME), quiver)
    arrow = {name: parent.generator(name) for _, _, name in quiver.arrows}
    relations = [
        arrow["b"] * arrow["f"],
        arrow["f"] * arrow["a"],
        arrow["e"] * arrow["f"],
        arrow["f"] * arrow["d"],
        arrow["a"] * arrow["b"] + arrow["d"] * arrow["e"],
    ]
    quotient = parent.quotient(relations)
    return quotient, qpa.QuiverAlgebra.from_quotient_algebra(quotient)


def hom_matrix(modules) -> Matrix:
    return Matrix(
        [[len(source.hom_basis_to(target) or []) for target in modules] for source in modules]
    )


def class_index(modules, candidate) -> int:
    for index, module in enumerate(modules):
        if module.dimension_vector == candidate.dimension_vector and module.isomorphic_to(
            candidate
        ):
            return index
    raise RuntimeError(f"module class not found: {candidate.dimension_vector}")


def multiplicity_vector(modules, module) -> list[int]:
    counts = [0] * len(modules)
    if module.is_zero:
        return counts
    parts = [module] if module.is_indecomposable else module.decompose()
    for part in parts:
        counts[class_index(modules, part)] += 1
    return counts


def matrix_rows(matrix: Matrix) -> list[list[int]]:
    return [
        [int(matrix[i, j]) for j in range(matrix.cols)]
        for i in range(matrix.rows)
    ]


def support_edges(matrix: Matrix) -> list[list[int]]:
    return [
        [target, source]
        for target in range(matrix.cols)
        for source in range(matrix.rows)
        if matrix[source, target] > 0
    ]


def directed_cycle(matrix: Matrix) -> list[int] | None:
    adjacency = [[] for _ in range(matrix.cols)]
    for target, source in support_edges(matrix):
        adjacency[target].append(source)
    state = [0] * matrix.cols
    stack: list[int] = []
    position: dict[int, int] = {}

    def visit(vertex: int) -> list[int] | None:
        state[vertex] = 1
        position[vertex] = len(stack)
        stack.append(vertex)
        for successor in adjacency[vertex]:
            if state[successor] == 0:
                found = visit(successor)
                if found is not None:
                    return found
            elif state[successor] == 1:
                start = position[successor]
                return stack[start:] + [successor]
        stack.pop()
        position.pop(vertex)
        state[vertex] = 2
        return None

    for vertex in range(matrix.cols):
        if state[vertex] == 0:
            found = visit(vertex)
            if found is not None:
                return found
    return None


def nilpotence_index(matrix: Matrix) -> int | None:
    power = Matrix.eye(matrix.rows)
    for exponent in range(1, matrix.rows + 1):
        power *= matrix
        if power.is_zero_matrix:
            return exponent
    return None


def factorization_record(
    modules,
    all_hom: Matrix,
    all_hom_inverse: Matrix,
    omitted: tuple[int, ...],
) -> dict[str, object]:
    omitted_set = set(omitted)
    selected = [index for index in range(len(modules)) if index not in omitted_set]
    base = [modules[index] for index in selected]
    relation_block = all_hom_inverse.extract(omitted, omitted)
    transition_columns = []
    defect_columns = []

    for target_index in omitted:
        approximation = qpa.MatrixModule.right_approximation_by_add_list(
            base, modules[target_index]
        )
        assert approximation.is_surjective
        kernel_vector = Matrix(multiplicity_vector(modules, approximation.kernel()))
        source_vector = Matrix(multiplicity_vector(modules, approximation.source))
        relative_relation = kernel_vector - source_vector
        relative_relation[target_index] += 1
        transition_columns.append(
            Matrix([kernel_vector[index] for index in omitted])
        )
        defect_columns.append(all_hom * relative_relation)

    transition = Matrix.hstack(*transition_columns)
    defect_full = Matrix.hstack(*defect_columns)
    defect = defect_full.extract(omitted, range(len(omitted)))
    identity = Matrix.eye(len(omitted))
    assert defect_full.extract(selected, range(len(omitted))).is_zero_matrix
    assert identity + transition == relation_block * defect
    assert all(value >= 0 and value.denominator == 1 for value in defect)

    endomorphism_cartan = all_hom.extract(selected, selected)
    determinant_relation = int(relation_block.det(method="domain-ge"))
    determinant_endomorphism = int(endomorphism_cartan.det(method="domain-ge"))
    determinant_defect = int(defect.det(method="domain-ge"))
    cycle = directed_cycle(transition)
    assert determinant_relation == determinant_endomorphism == -1
    assert determinant_defect == 1
    assert nilpotence_index(transition) is None
    assert cycle is not None

    return {
        "omitted_catalog_indices": list(omitted),
        "omitted_dimension_vectors": [
            list(modules[index].dimension_vector) for index in omitted
        ],
        "selected_endomorphism_rank": len(selected),
        "ar_relation_block": matrix_rows(relation_block),
        "endomorphism_cartan_determinant": determinant_endomorphism,
        "relative_transition_matrix": matrix_rows(transition),
        "relative_transition_support_edges": support_edges(transition),
        "directed_cycle_on_omitted_positions": cycle,
        "relative_transition_nilpotence_index": None,
        "quotient_hom_matrix": matrix_rows(defect),
        "quotient_hom_determinant": determinant_defect,
        "factorization": "I + F = R[J,J] D",
    }


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    quotient, algebra = build_host()
    modules = algebra.all_indec_modules_of_length_at_most(6)
    assert len(modules) == EXPECTED_CATALOG_SIZE
    projective_indices = [
        index for index, module in enumerate(modules) if module.is_projective
    ]
    nonprojective_indices = tuple(
        index for index, module in enumerate(modules) if not module.is_projective
    )
    assert projective_indices == [4, 12, 13, 14, 18]
    assert len(nonprojective_indices) == 15

    all_hom = hom_matrix(modules)
    assert int(all_hom.det(method="domain-ge")) == 1
    all_hom_inverse = all_hom.inv()
    assert all(value.denominator == 1 for value in all_hom_inverse)

    determinant_counts: dict[int, int] = {}
    determinant_minus_one_sets: list[tuple[int, ...]] = []
    determinant_minus_one_size_counts: dict[int, int] = {}
    for size in range(1, len(nonprojective_indices) + 1):
        for omitted in combinations(nonprojective_indices, size):
            block = all_hom_inverse.extract(omitted, omitted)
            determinant = int(block.det(method="domain-ge"))
            determinant_counts[determinant] = determinant_counts.get(determinant, 0) + 1
            if determinant == -1:
                determinant_minus_one_sets.append(omitted)
                determinant_minus_one_size_counts[size] = (
                    determinant_minus_one_size_counts.get(size, 0) + 1
                )

    assert determinant_counts == {-2: 2, -1: 34, 0: 482, 1: 31481, 2: 724, 3: 44}
    assert determinant_minus_one_size_counts == {8: 6, 9: 14, 10: 10, 11: 3, 12: 1}
    records = [
        factorization_record(modules, all_hom, all_hom_inverse, omitted)
        for omitted in determinant_minus_one_sets
    ]
    assert all(record["quotient_hom_determinant"] == 1 for record in records)
    assert all(
        record["relative_transition_nilpotence_index"] is None for record in records
    )

    result = {
        "schema": "cluster-tilted-d5-relative-minor-screen-v1",
        "qpa_port_commit": qpa.PORT_GIT_COMMIT,
        "field": f"GF({PRIME})",
        "module_side": "right modules",
        "presentation": {
            "vertices": ["c", "x", "y", "z", "t"],
            "arrows": ["a:c->x", "b:x->z", "d:c->y", "e:y->z", "f:z->c", "g:z->t"],
            "relations": ["bf", "fa", "ef", "fd", "ab+de"],
            "quiver_with_potential": "one QP mutation of an acyclic D5 quiver; W=abf+def",
        },
        "host_dimension": int(quotient.dimension()),
        "host_cartan_matrix": algebra.cartan_matrix(),
        "indecomposable_modules": len(modules),
        "projective_catalog_indices": projective_indices,
        "catalog_dimension_vectors": [
            list(module.dimension_vector) for module in modules
        ],
        "full_auslander_hom_determinant": int(
            all_hom.det(method="domain-ge")
        ),
        "nonprojective_modules": len(nonprojective_indices),
        "nonempty_omitted_subsets": sum(determinant_counts.values()),
        "principal_ar_relation_determinant_distribution": dict(
            sorted(determinant_counts.items())
        ),
        "determinant_minus_one_size_distribution": dict(
            sorted(determinant_minus_one_size_counts.items())
        ),
        "determinant_minus_one_records": records,
    }
    assert result["host_dimension"] == 15
    assert result["nonempty_omitted_subsets"] == 2**15 - 1

    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output is None:
        print(rendered, end="")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")


if __name__ == "__main__":
    main()
