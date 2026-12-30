#!/usr/bin/env python3
"""Certify the nonstandard three-Kronecker relative-completion wall.

Over GF(5), construct the six-summand module

    T1 + T2 + I2 + X + Omega(I1) + Omega(X)

over the trivial extension of the three-arrow Kronecker algebra.  Its Hom
determinant is -1.  QPA's source-faithful relative simple-resolution routine
then certifies two alternating doubling recurrences.  The same calculation
checks that adjoining the first missing kernel Omega(I2) flips the determinant
to +1.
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
                    work[row][target] * value - work[row][column] * work[column][target]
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


def relevant_modules(quotient, algebra, prime: int, arrow_count: int = 3):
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

    p1 = inflated(
        [1, arrow_count],
        [
            [[one if column == arrow else zero for column in range(arrow_count)]]
            for arrow in range(arrow_count)
        ],
    )
    i1 = inflated([1, 0], [zero_matrix(1, 0) for _ in range(arrow_count)])
    i2 = inflated(
        [arrow_count, 1],
        [
            [[one if row == arrow else zero] for row in range(arrow_count)]
            for arrow in range(arrow_count)
        ],
    )
    brick = inflated(
        [1, 1],
        [[[one]] if index == 0 else [[zero]] for index in range(arrow_count)],
    )
    projectives = list(quotient.indecomposable_projectives())
    modules = {
        "T1": projectives[0],
        "T2": projectives[1],
        "I2": i2,
        "X": brick,
        "Omega(I1)": i1.first_syzygy(),
        "Omega(X)": brick.first_syzygy(),
        "Omega^2(X)": brick.first_syzygy().first_syzygy(),
        "Omega(I2)": i2.first_syzygy(),
        "coOmega(P1)": p1.injective_envelope().cokernel(),
    }
    return modules


def hom_matrix(modules) -> list[list[int]]:
    return [
        [len(source.hom_basis_to(target) or []) for target in modules]
        for source in modules
    ]


def copies(module, multiplicity: int):
    return qpa.MatrixModule.direct_sum([module] * multiplicity)


def is_copies(module, model, multiplicity: int) -> bool:
    repeated = copies(model, multiplicity)
    return (
        repeated is not None
        and module.dimension_vector == repeated.dimension_vector
        and module.isomorphic_to(repeated)
    )


def verify(prime: int) -> dict[str, object]:
    quotient, algebra = build_trivial_kronecker(prime)
    named = relevant_modules(quotient, algebra, prime)
    labels = ["T1", "T2", "I2", "X", "Omega(I1)", "Omega(X)"]
    modules = [named[label] for label in labels]
    matrix = hom_matrix(modules)
    if determinant(matrix) != -1:
        raise RuntimeError(f"unexpected Hom determinant: {matrix}")

    finite_simple_pds = {}
    for one_based_index in [1, 2, 3, 5]:
        result = qpa.MatrixModule.projective_resolution_of_simple_module_over_endo(
            modules, one_based_index, 4
        )
        if result.projective_dimension != 2 or result.syzygies:
            raise RuntimeError(
                f"simple {one_based_index}: expected projective dimension 2"
            )
        finite_simple_pds[str(one_based_index)] = 2

    fourth = qpa.MatrixModule.projective_resolution_of_simple_module_over_endo(
        modules, 4, 6
    ).syzygies
    sixth = qpa.MatrixModule.projective_resolution_of_simple_module_over_endo(
        modules, 6, 6
    ).syzygies
    if len(fourth) != 4 or len(sixth) != 4:
        raise RuntimeError("relative resolution did not return four kernels")

    fourth_certificate = [
        is_copies(fourth[2], fourth[0], 2),
        is_copies(fourth[3], fourth[1], 2),
    ]
    sixth_certificate = [
        is_copies(sixth[2], sixth[0], 2),
        is_copies(sixth[3], sixth[1], 2),
    ]
    cross_certificate = [
        is_copies(fourth[0], sixth[1], 1),
        is_copies(fourth[1], sixth[0], 2),
    ]
    if not all([*fourth_certificate, *sixth_certificate, *cross_certificate]):
        raise RuntimeError("alternating relative-kernel certificate failed")

    extension_determinants = {
        "plus_fourth_simple_first_kernel": determinant(
            hom_matrix([*modules, fourth[0]])
        ),
        "plus_sixth_simple_first_kernel": determinant(hom_matrix([*modules, sixth[0]])),
        "plus_both_first_kernels": determinant(
            hom_matrix([*modules, fourth[0], sixth[0]])
        ),
    }
    expected_extensions = {
        "plus_fourth_simple_first_kernel": 1,
        "plus_sixth_simple_first_kernel": 1,
        "plus_both_first_kernels": 1,
    }
    if extension_determinants != expected_extensions:
        raise RuntimeError(
            f"unexpected extension determinants: {extension_determinants}"
        )

    omega2_modules = [*modules, named["Omega^2(X)"]]
    omega2_matrix = hom_matrix(omega2_modules)
    if determinant(omega2_matrix) != -1:
        raise RuntimeError("Omega^2(X) did not preserve the negative determinant")
    omega2_finite_simple_pds = {}
    for one_based_index, expected in ((1, 2), (2, 2), (3, 3), (5, 2), (7, 2)):
        result = qpa.MatrixModule.projective_resolution_of_simple_module_over_endo(
            omega2_modules, one_based_index, 5
        )
        if result.projective_dimension != expected:
            raise RuntimeError(
                f"Omega^2(X) enlargement, simple {one_based_index}: "
                f"expected projective dimension {expected}"
            )
        omega2_finite_simple_pds[str(one_based_index)] = expected

    omega2_fourth = qpa.MatrixModule.projective_resolution_of_simple_module_over_endo(
        omega2_modules, 4, 6
    ).syzygies
    omega2_sixth = qpa.MatrixModule.projective_resolution_of_simple_module_over_endo(
        omega2_modules, 6, 6
    ).syzygies
    if len(omega2_fourth) != 4 or len(omega2_sixth) != 4:
        raise RuntimeError("Omega^2(X) enlargement did not return four kernels")
    omega2_u = omega2_fourth[0]
    omega2_v = omega2_sixth[0]
    omega2_recurrence = {
        "Omega(U)=V^2": is_copies(omega2_fourth[1], omega2_v, 2),
        "Omega^2(U)=U^2": is_copies(omega2_fourth[2], omega2_u, 2),
        "Omega^3(U)=V^4": is_copies(omega2_fourth[3], omega2_v, 4),
        "Omega(V)=U": is_copies(omega2_sixth[1], omega2_u, 1),
        "Omega^2(V)=V^2": is_copies(omega2_sixth[2], omega2_v, 2),
        "Omega^3(V)=U^2": is_copies(omega2_sixth[3], omega2_u, 2),
    }
    if not all(omega2_recurrence.values()):
        raise RuntimeError("Omega^2(X) enlargement changed the bad recurrence")

    return {
        "backend": "qpa Python binding (source-faithful Rust QPA port)",
        "qpa_port_commit": qpa.PORT_GIT_COMMIT,
        "field": f"GF({prime})",
        "module_side": "right",
        "host": "trivial extension of the three-arrow Kronecker path algebra",
        "host_dimension": int(quotient.dimension()),
        "summands": [[label, list(named[label].dimension_vector)] for label in labels],
        "hom_matrix": matrix,
        "hom_determinant": determinant(matrix),
        "endomorphism_dimension": sum(sum(row) for row in matrix),
        "finite_simple_projective_dimensions": finite_simple_pds,
        "fourth_simple_relative_kernel_vectors": [
            list(module.dimension_vector) for module in fourth
        ],
        "fourth_simple_certificate": fourth_certificate,
        "sixth_simple_relative_kernel_vectors": [
            list(module.dimension_vector) for module in sixth
        ],
        "sixth_simple_certificate": sixth_certificate,
        "cross_simple_alternating_pair_certificate": cross_certificate,
        "alternating_doubling_certifies_infinite_global_dimension": True,
        "extension_determinants": extension_determinants,
        "omega2_x_enlargement": {
            "summand_dimension_vector": list(named["Omega^2(X)"].dimension_vector),
            "hom_matrix": omega2_matrix,
            "hom_determinant": determinant(omega2_matrix),
            "endomorphism_dimension": sum(sum(row) for row in omega2_matrix),
            "finite_simple_projective_dimensions": omega2_finite_simple_pds,
            "fourth_simple_relative_kernel_vectors": [
                list(module.dimension_vector) for module in omega2_fourth
            ],
            "sixth_simple_relative_kernel_vectors": [
                list(module.dimension_vector) for module in omega2_sixth
            ],
            "recurrence_certificate": omega2_recurrence,
            "infinite_global_dimension": True,
        },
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
