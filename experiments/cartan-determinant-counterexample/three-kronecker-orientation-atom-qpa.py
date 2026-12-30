#!/usr/bin/env python3
"""Verify the first three-Kronecker singular-host orientation atom.

Over GF(p), construct the trivial extension of the three-arrow Kronecker
algebra and the five-summand module

    T1 + T2 + P2 + X + Omega(X).

QPA computes the endomorphism algebra and certifies the exact recurrence
Omega^4(S1) = Omega^2(S1)^2.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import qpa


def determinant(matrix: list[list[int]]) -> int:
    work = [row[:] for row in matrix]
    size = len(work)
    sign = 1
    previous = 1
    for column in range(size - 1):
        pivot = next(
            (row for row in range(column, size) if work[row][column]),
            None,
        )
        if pivot is None:
            return 0
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            sign = -sign
        value = work[column][column]
        for row in range(column + 1, size):
            for target in range(column + 1, size):
                work[row][target] = (
                    work[row][target] * value
                    - work[row][column] * work[column][target]
                ) // previous
        previous = value
    return sign * work[-1][-1]


def build_trivial_kronecker(prime: int, arrow_count: int = 3):
    field = qpa.Field.prime(prime)
    arrows = []
    for index in range(arrow_count):
        arrows.extend(
            [
                ("v1", "v2", f"a{index}"),
                ("v2", "v1", f"c{index}"),
            ]
        )
    parent = qpa.PathAlgebra(field, qpa.Quiver(["v1", "v2"], arrows))
    forward = [parent.generator(f"a{index}") for index in range(arrow_count)]
    reverse = [parent.generator(f"c{index}") for index in range(arrow_count)]
    relations = []
    for left in range(arrow_count):
        for right in range(arrow_count):
            if left != right:
                relations.extend(
                    [
                        forward[left] * reverse[right],
                        reverse[left] * forward[right],
                    ]
                )
    for index in range(1, arrow_count):
        relations.extend(
            [
                forward[index] * reverse[index] - forward[0] * reverse[0],
                reverse[index] * forward[index] - reverse[0] * forward[0],
            ]
        )
    quotient = parent.quotient(relations)
    expected_dimension = 2 * arrow_count + 4
    if int(quotient.dimension()) != expected_dimension:
        raise RuntimeError(
            f"host dimension: expected {expected_dimension}, got {quotient.dimension()}"
        )
    return quotient, qpa.QuiverAlgebra.from_quotient_algebra(quotient)


def selected_modules(quotient, algebra, prime: int, arrow_count: int = 3):
    field = qpa.Field.prime(prime)
    zero = field.element(0, 1)
    one = field.element(1, 1)

    def zero_matrix(rows: int, columns: int):
        return [[zero for _ in range(columns)] for _ in range(rows)]

    def inflated(dimensions: list[int], forward_matrices):
        actions = []
        if dimensions[0] and dimensions[1]:
            for index in range(arrow_count):
                actions.extend(
                    [
                        (f"a{index}", forward_matrices[index]),
                        (
                            f"c{index}",
                            zero_matrix(dimensions[1], dimensions[0]),
                        ),
                    ]
                )
        return algebra.right_module_over_path_algebra_with_dimensions(
            dimensions, actions
        )

    p2 = inflated(
        [0, 1], [zero_matrix(0, 1) for _ in range(arrow_count)]
    )
    brick = inflated(
        [1, 1],
        [
            [[one]] if index == 0 else [[zero]]
            for index in range(arrow_count)
        ],
    )
    omega_brick = brick.first_syzygy()
    projectives = list(quotient.indecomposable_projectives())
    return [
        ("T1", projectives[0]),
        ("T2", projectives[1]),
        ("P2", p2),
        ("X", brick),
        ("Omega(X)", omega_brick),
    ]


def hom_matrix(modules) -> list[list[int]]:
    return [
        [len(source.hom_basis_to(target) or []) for target in modules]
        for source in modules
    ]


def verify(prime: int) -> dict[str, object]:
    quotient, algebra = build_trivial_kronecker(prime)
    labelled = selected_modules(quotient, algebra, prime)
    labels = [label for label, _ in labelled]
    modules = [module for _, module in labelled]
    matrix = hom_matrix(modules)
    if determinant(matrix) != -1:
        raise RuntimeError(f"unexpected Hom determinant: {matrix}")

    converted = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
        modules, 16
    )
    endomorphisms = converted.quotient_algebra
    if endomorphisms is None or converted.relations_may_be_incomplete:
        raise RuntimeError("QPA did not return a complete endomorphism presentation")
    simple = endomorphisms.simple_modules()[0]
    omega_two = simple.nth_syzygy(2)
    omega_four = simple.nth_syzygy(4)
    doubled = qpa.MatrixModule.direct_sum([omega_two, omega_two])
    recurrence = (
        not omega_two.is_zero
        and omega_four.dimension_vector == doubled.dimension_vector
        and omega_four.isomorphic_to(doubled)
    )
    if not recurrence:
        raise RuntimeError("the expected syzygy-doubling certificate failed")

    cartan = [
        list(map(int, projective.dimension_vector))
        for projective in endomorphisms.indecomposable_projectives()
    ]
    minimal_relations = [
        relation.print_obj()
        for relation in endomorphisms.ideal.minimal_generating_set()
    ]
    return {
        "backend": "qpa Python binding (source-faithful Rust QPA port)",
        "qpa_port_commit": qpa.PORT_GIT_COMMIT,
        "field": f"GF({prime})",
        "module_side": "right",
        "host": "trivial extension of the three-arrow Kronecker path algebra",
        "host_dimension": int(quotient.dimension()),
        "summands": [
            [label, list(module.dimension_vector)]
            for label, module in labelled
        ],
        "hom_matrix": matrix,
        "hom_determinant": determinant(matrix),
        "endomorphism_dimension": int(endomorphisms.dimension()),
        "endomorphism_cartan": cartan,
        "endomorphism_cartan_determinant": determinant(cartan),
        "quiver_arrows": [list(arrow) for arrow in endomorphisms.quiver.arrows],
        "minimal_relations": minimal_relations,
        "relations_may_be_incomplete": converted.relations_may_be_incomplete,
        "witness_simple_index": 0,
        "omega_two_dimension_vector": list(omega_two.dimension_vector),
        "omega_four_dimension_vector": list(omega_four.dimension_vector),
        "omega_four_is_two_copies_of_omega_two": recurrence,
        "infinite_projective_dimension_certified": recurrence,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime", type=int, default=5)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = verify(args.prime)
    print(json.dumps(result, indent=2, sort_keys=True), flush=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(result, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
