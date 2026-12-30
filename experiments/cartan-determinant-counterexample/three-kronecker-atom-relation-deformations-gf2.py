#!/usr/bin/env python3
"""Verify the binary closing-relation deformations of a negative Cartan atom.

The quiver and monomial relations come from the 31-dimensional endomorphism
algebra in ``three-kronecker-orientation-atom-qpa.py``.  Over GF(2), this
program independently includes or deletes the second term of each of seven
closing binomial relations.  It verifies flatness and the unchanged Cartan
matrix, then certifies a projective-resolution recurrence for the first
simple in every cell.
"""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

import qpa


TARGET_CARTAN = [
    [2, 3, 0, 1, 1],
    [3, 2, 1, 1, 2],
    [0, 1, 1, 1, 0],
    [1, 1, 0, 1, 1],
    [1, 2, 2, 2, 1],
]


def determinant(matrix: list[list[int]]) -> int:
    work = [row[:] for row in matrix]
    sign = 1
    previous = 1
    for column in range(len(work) - 1):
        pivot = next(
            (row for row in range(column, len(work)) if work[row][column]),
            None,
        )
        if pivot is None:
            return 0
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            sign = -sign
        value = work[column][column]
        for row in range(column + 1, len(work)):
            for target in range(column + 1, len(work)):
                work[row][target] = (
                    work[row][target] * value
                    - work[row][column] * work[column][target]
                ) // previous
        previous = value
    return sign * work[-1][-1]


def build(bits: tuple[int, ...]):
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(
        [f"v{i}" for i in range(1, 6)],
        [
            ("v1", "v2", "a1"),
            ("v1", "v2", "a2"),
            ("v1", "v4", "a3"),
            ("v2", "v1", "a4"),
            ("v2", "v5", "a5"),
            ("v2", "v5", "a6"),
            ("v3", "v4", "a7"),
            ("v4", "v2", "a8"),
            ("v4", "v5", "a9"),
            ("v5", "v1", "a10"),
            ("v5", "v3", "a11"),
            ("v5", "v3", "a12"),
        ],
    )
    parent = qpa.PathAlgebra(field, quiver)
    a = {index: parent.generator(f"a{index}") for index in range(1, 13)}

    def switched(first, second, bit: int):
        return first + second if bit else first

    relations = [
        a[1] * a[4],
        a[1] * a[6],
        a[2] * a[4],
        a[2] * a[5],
        switched(a[1] * a[5], a[2] * a[6], bits[0]),
        switched(a[2] * a[6], a[3] * a[9], bits[1]),
        a[4] * a[1],
        a[4] * a[2],
        a[5] * a[12],
        a[6] * a[11],
        switched(a[5] * a[11], a[6] * a[12], bits[2]),
        a[7] * a[9],
        a[8] * a[5],
        a[8] * a[6],
        switched(a[8] * a[4], a[9] * a[10], bits[3]),
        a[9] * a[11],
        a[9] * a[12],
        a[10] * a[3],
        switched(a[4] * a[3], a[5] * a[11] * a[7], bits[4]),
        switched(a[10] * a[1], a[11] * a[7] * a[8], bits[5]),
        switched(a[10] * a[2], a[12] * a[7] * a[8], bits[6]),
    ]
    return parent.quotient(relations)


def verify() -> dict[str, object]:
    rows = []
    for cell_index, bits in enumerate(itertools.product((0, 1), repeat=7)):
        algebra = build(bits)
        dimension = int(algebra.dimension())
        cartan = [
            list(map(int, module.dimension_vector))
            for module in algebra.indecomposable_projectives()
        ]
        if dimension != 31 or cartan != TARGET_CARTAN:
            raise RuntimeError(
                f"cell {cell_index}: flat Cartan data changed: {dimension}, {cartan}"
            )

        simple = algebra.simple_modules()[0]
        omega_two = simple.nth_syzygy(2)
        omega_four = simple.nth_syzygy(4)
        doubled = qpa.MatrixModule.direct_sum([omega_two, omega_two])
        recurrence = (
            not omega_two.is_zero
            and not omega_two.is_projective
            and omega_two.is_direct_summand_of(omega_four)
        )
        doubled_recurrence = (
            omega_four.dimension_vector == doubled.dimension_vector
            and omega_four.isomorphic_to(doubled)
        )
        if not recurrence:
            raise RuntimeError(f"cell {cell_index}: recurrence certificate failed")

        rows.append(
            {
                "cell_index": cell_index,
                "relation_bits": list(bits),
                "algebra_dimension": dimension,
                "cartan_matrix": cartan,
                "cartan_determinant": determinant(cartan),
                "witness_simple_index": 0,
                "omega_two_dimension_vector": list(omega_two.dimension_vector),
                "omega_four_dimension_vector": list(omega_four.dimension_vector),
                "omega_two_nonzero_nonprojective": True,
                "omega_two_is_direct_summand_of_omega_four": recurrence,
                "omega_four_is_two_copies_of_omega_two": doubled_recurrence,
                "infinite_projective_dimension_certified": True,
            }
        )

    return {
        "backend": "qpa Python binding (source-faithful Rust QPA port)",
        "qpa_port_commit": qpa.PORT_GIT_COMMIT,
        "field": "GF(2)",
        "module_side": "right",
        "path_convention": "QPA traversal-order multiplication",
        "cell_count": len(rows),
        "relation_parameter_space": "{0,1}^7",
        "common_algebra_dimension": 31,
        "common_cartan_matrix": TARGET_CARTAN,
        "common_cartan_determinant": determinant(TARGET_CARTAN),
        "all_cells_have_recurrence_certificate": all(
            row["infinite_projective_dimension_certified"] for row in rows
        ),
        "cells_with_exact_doubling": sum(
            bool(row["omega_four_is_two_copies_of_omega_two"]) for row in rows
        ),
        "cells": rows,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = verify()
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    print(rendered, end="")
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
