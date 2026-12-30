#!/usr/bin/env python3
"""Exact actual-algebra check for the three-overlap two-boundary model."""

from __future__ import annotations

from fractions import Fraction

import qpa


def determinant(matrix: list[list[int]]) -> int:
    n = len(matrix)
    value = [[Fraction(x) for x in row] for row in matrix]
    answer = Fraction(1)
    for column in range(n):
        pivot = next((i for i in range(column, n) if value[i][column]), None)
        if pivot is None:
            return 0
        if pivot != column:
            value[column], value[pivot] = value[pivot], value[column]
            answer = -answer
        scalar = value[column][column]
        answer *= scalar
        value[column] = [x / scalar for x in value[column]]
        for i in range(column + 1, n):
            scalar = value[i][column]
            value[i] = [x - scalar * y for x, y in zip(value[i], value[column], strict=True)]
    assert answer.denominator == 1
    return answer.numerator


def main() -> None:
    vertices = [f"v{i}" for i in range(10)]
    arrows = [(f"v{i}", f"v{i + 1}", f"a{i}") for i in range(9)]
    parent = qpa.PathAlgebra(qpa.Field.rational(), qpa.Quiver(vertices, arrows))
    a = [parent.generator(f"a{i}") for i in range(9)]

    relations = [
        a[0] * a[1] * a[2],
        a[1] * a[2] * a[3] * a[4] * a[5] * a[6] * a[7],
        a[6] * a[7] * a[8],
    ]
    algebra = parent.quotient(relations)

    dimension = int(algebra.dimension())
    assert dimension == 41
    simples = algebra.simple_modules()
    # QPA simple_modules() are right modules.
    pds = [simple.projective_dimension(8) for simple in simples]
    assert pds == [4, 3, 1, 1, 1, 1, 2, 1, 1, 0]
    gldim = max(pds)
    assert gldim == 4

    wrapped = qpa.QuiverAlgebra.from_quotient_algebra(algebra)
    cartan = [list(map(int, row)) for row in wrapped.cartan_matrix()]
    assert determinant(cartan) == 1

    betti: list[list[list[int]]] = []
    for degree in range(gldim + 1):
        matrix = [[0 for _ in simples] for _ in simples]
        for source, simple in enumerate(simples):
            top = simple.projective_resolution().object(degree).top().dimension_vector
            for target, multiplicity in enumerate(top):
                matrix[target][source] = int(multiplicity)
        betti.append(matrix)

    for simple, pd in zip(simples, pds, strict=True):
        assert simple.projective_resolution().object(pd + 1).is_zero

    words = [tuple(range(0, 3)), tuple(range(1, 8)), tuple(range(6, 9))]
    for i, word in enumerate(words):
        for j, other in enumerate(words):
            if i == j or len(other) > len(word):
                continue
            assert all(
                word[k : k + len(other)] != other
                for k in range(len(word) - len(other) + 1)
            )

    print("dimension", dimension)
    print("right-simple projective dimensions", pds)
    print("global dimension", gldim)
    print("Cartan determinant", determinant(cartan))
    print("Betti nonzero positions by degree")
    for degree, matrix in enumerate(betti):
        positions = [
            (row, column, value)
            for row, values in enumerate(matrix)
            for column, value in enumerate(values)
            if value
        ]
        print(degree, positions)
    print("minimal relation antichain: PASS")
    print("all right-simple resolutions terminate: PASS")


if __name__ == "__main__":
    main()
