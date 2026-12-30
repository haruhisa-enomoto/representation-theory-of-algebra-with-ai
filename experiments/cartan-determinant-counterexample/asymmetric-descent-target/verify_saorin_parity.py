#!/usr/bin/env python3
"""Verify that Saorin's corrected presentation has only coboundary arrow gradings."""

from __future__ import annotations

import itertools

import qpa


VERTICES = ("v1", "v2", "v3", "v4")
ARROWS = (
    ("v1", "v2", "a1"),
    ("v2", "v1", "a2"),
    ("v1", "v3", "a3"),
    ("v2", "v3", "a4"),
    ("v3", "v2", "a5"),
    ("v2", "v4", "a6"),
    ("v3", "v4", "a7"),
    ("v4", "v3", "a8"),
)


def determinant_bareiss(matrix: list[list[int]]) -> int:
    values = [row[:] for row in matrix]
    previous = 1
    sign = 1
    for pivot_index in range(len(values) - 1):
        if values[pivot_index][pivot_index] == 0:
            swap = next(
                row
                for row in range(pivot_index + 1, len(values))
                if values[row][pivot_index] != 0
            )
            values[pivot_index], values[swap] = values[swap], values[pivot_index]
            sign = -sign
        pivot = values[pivot_index][pivot_index]
        for row in range(pivot_index + 1, len(values)):
            for column in range(pivot_index + 1, len(values)):
                numerator = (
                    values[row][column] * pivot
                    - values[row][pivot_index] * values[pivot_index][column]
                )
                assert numerator % previous == 0
                values[row][column] = numerator // previous
        previous = pivot
    return sign * values[-1][-1]


def build_corrected_saorin_algebra() -> qpa.QuotientAlgebra:
    parent = qpa.PathAlgebra(
        qpa.Field.rational(), qpa.Quiver(list(VERTICES), list(ARROWS))
    )
    a = {f"a{i}": parent.generator(f"a{i}") for i in range(1, 9)}
    relations = [
        a["a1"] * a["a2"],
        a["a3"] * a["a7"],
        a["a4"] * a["a5"] * a["a2"],
        a["a3"] * a["a5"] * a["a4"],
        a["a6"] * a["a8"] * a["a5"] * a["a2"],
        a["a7"] * a["a8"] * a["a5"] * a["a2"],
        a["a4"] * a["a5"] - a["a2"] * a["a1"],
        a["a2"] * a["a3"] - a["a6"] * a["a8"],
        a["a7"] * a["a8"] - a["a5"] * a["a4"],
        a["a1"] * a["a6"] - a["a3"] * a["a5"] * a["a6"],
        a["a1"] * a["a6"] - a["a1"] * a["a4"] * a["a7"],
        # The source presentation omits this forced zero composition.
        a["a3"] * a["a5"] * a["a2"],
    ]
    return parent.quotient(relations)


def relation_homogeneous(bits: tuple[int, ...]) -> bool:
    p = (0, *bits)
    return all(
        equation % 2 == 0
        for equation in (
            p[4] + p[5] - p[2] - p[1],
            p[2] + p[3] - p[6] - p[8],
            p[7] + p[8] - p[5] - p[4],
            p[1] - p[3] - p[5],
            p[6] - p[4] - p[7],
        )
    )


def coboundary_bits(vertex_bits: tuple[int, ...]) -> tuple[int, ...]:
    positions = {vertex: index for index, vertex in enumerate(VERTICES)}
    return tuple(
        vertex_bits[positions[source]] ^ vertex_bits[positions[target]]
        for source, target, _ in ARROWS
    )


def super_cartan(basis_paths: list[qpa.Path], bits: tuple[int, ...]) -> list[list[int]]:
    positions = {vertex: index for index, vertex in enumerate(VERTICES)}
    answer = [[0] * len(VERTICES) for _ in VERTICES]
    for path in basis_paths:
        parity = 0
        if path.length:
            for arrow in path.walk_or_vertex():
                parity ^= bits[int(arrow.name[1:]) - 1]
        answer[positions[path.source]][positions[path.target]] += (
            1 if parity == 0 else -1
        )
    return answer


def main() -> None:
    quotient = build_corrected_saorin_algebra()
    assert quotient.is_admissible
    assert int(quotient.dimension()) == 41
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    cartan = algebra.cartan_matrix()
    assert cartan == [
        [1, 2, 2, 1],
        [1, 3, 3, 3],
        [1, 3, 4, 4],
        [1, 3, 4, 5],
    ]
    assert determinant_bareiss(cartan) == 1
    assert [simple.projective_dimension(8) for simple in quotient.simple_modules()] == [
        3,
        2,
        2,
        1,
    ]

    homogeneous = {
        bits
        for bits in itertools.product(range(2), repeat=len(ARROWS))
        if relation_homogeneous(bits)
    }
    coboundaries = {
        coboundary_bits(vertex_bits)
        for vertex_bits in itertools.product(range(2), repeat=len(VERTICES))
    }
    assert homogeneous == coboundaries
    assert len(homogeneous) == 8

    basis_paths = quotient.groebner_basis.completely_reduced_basis().nontips()
    assert len(basis_paths) == 41
    determinants = {
        determinant_bareiss(super_cartan(basis_paths, bits)) for bits in homogeneous
    }
    assert determinants == {1}

    print("qpa Python binding, Q, right modules, QPA path order")
    print("corrected Saorin algebra: dimension 41, gldim 3, det C = 1")
    print("homogeneous Z/2 arrow gradings: 8")
    print("all are vertex coboundaries; all super-Cartan determinants are +1")


if __name__ == "__main__":
    main()
