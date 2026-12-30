#!/usr/bin/env python3
"""Exact verification of the durable tau-Hochschild orientation boundary.

This is a numerical/formal countermodel only.  It does not construct an
algebra or a minimal bimodule differential.
"""

from __future__ import annotations

from typing import Iterable

Matrix = tuple[tuple[int, ...], ...]


def matrix(rows: Iterable[Iterable[int]]) -> Matrix:
    return tuple(tuple(row) for row in rows)


def zeros(n: int) -> Matrix:
    return tuple(tuple(0 for _ in range(n)) for _ in range(n))


def identity(n: int) -> Matrix:
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def matrix_add(left: Matrix, right: Matrix) -> Matrix:
    n = len(left)
    return matrix([left[i][j] + right[i][j] for j in range(n)] for i in range(n))


def matrix_sub(left: Matrix, right: Matrix) -> Matrix:
    n = len(left)
    return matrix([left[i][j] - right[i][j] for j in range(n)] for i in range(n))


def scale(coefficient: int, value: Matrix) -> Matrix:
    return matrix(
        [coefficient * value[i][j] for j in range(len(value))]
        for i in range(len(value))
    )


def multiply(left: Matrix, right: Matrix) -> Matrix:
    n = len(left)
    return matrix(
        [sum(left[i][k] * right[k][j] for k in range(n)) for j in range(n)]
        for i in range(n)
    )


def transpose(value: Matrix) -> Matrix:
    return matrix(zip(*value))


def alternating_sum(values: list[Matrix], start: int = 0) -> Matrix:
    total = zeros(len(values[0]))
    for offset, value in enumerate(values[start:]):
        total = matrix_add(total, scale((-1) ** offset, value))
    return total


def nonnegative(value: Matrix) -> bool:
    return all(entry >= 0 for row in value for entry in row)


def determinant_2(value: Matrix) -> int:
    return value[0][0] * value[1][1] - value[0][1] * value[1][0]


def frobenius(left: Matrix, right: Matrix) -> int:
    return sum(
        left[i][j] * right[i][j] for i in range(len(left)) for j in range(len(left))
    )


def main() -> None:
    c = matrix([[2, 3], [3, 4]])
    betti = [
        identity(2),
        matrix([[0, 2], [2, 0]]),
        matrix([[5, 1], [1, 3]]),
        matrix([[6, 0], [0, 5]]),
        matrix([[0, 4], [4, 0]]),
        matrix([[4, 0], [0, 1]]),
    ]
    x = [
        identity(2),
        matrix([[1, 3], [3, 3]]),
        matrix([[5, 1], [5, 3]]),
        matrix([[8, 10], [14, 12]]),
        matrix([[4, 5], [4, 8]]),
        matrix([[8, 3], [12, 4]]),
        zeros(2),
    ]
    z = [
        identity(2),
        matrix([[1, 3], [3, 3]]),
        matrix([[5, 5], [1, 3]]),
        matrix([[8, 14], [10, 12]]),
        matrix([[4, 4], [5, 8]]),
        matrix([[8, 12], [3, 4]]),
        zeros(2),
    ]

    assert determinant_2(c) == -1
    assert alternating_sum(betti) == matrix([[-4, 3], [3, -2]])
    for degree, term in enumerate(betti):
        assert multiply(c, term) == matrix_add(x[degree], x[degree + 1])
        assert multiply(term, c) == matrix_add(z[degree], z[degree + 1])

    # Injective-coefficient cochain terms C B_i C.  Component terms of the
    # Nakayama-twisted complex are C^T B_i C^T; here all matrices are symmetric.
    injective_terms = [multiply(multiply(c, term), c) for term in betti]
    cycle_terms = [
        multiply(multiply(transpose(c), term), transpose(c)) for term in betti
    ]
    assert injective_terms == cycle_terms
    assert alternating_sum(injective_terms) == c

    # Every injective-coefficient alternating tail is already the left
    # syzygy matrix X_m times C (and, in this symmetric table, C times Z_m).
    tails = [zeros(2)] + [
        alternating_sum(injective_terms, start=degree)
        for degree in range(1, len(injective_terms))
    ]
    for degree in range(1, len(injective_terms)):
        assert tails[degree] == multiply(x[degree], c)
        assert tails[degree] == multiply(c, z[degree])
        assert nonnegative(tails[degree])

    # A componentwise complex for the Nakayama-twisted terms.  rho_n is the
    # rank matrix of the degree-n differential.  Reducing the exact top rank
    # by Delta makes the top cycle/translate nonzero while preserving all
    # cycle, boundary, and homology nonnegativity.
    delta = matrix([[1, 0], [0, 0]])
    rho = [zeros(2)] + tails[1:] + [zeros(2)]
    rho[5] = matrix_sub(rho[5], delta)

    cycles: list[Matrix] = []
    homology: list[Matrix] = []
    for degree, term in enumerate(cycle_terms):
        cycles.append(matrix_sub(term, rho[degree]))
        homology.append(matrix_sub(matrix_sub(term, rho[degree]), rho[degree + 1]))
    assert all(nonnegative(value) for value in rho + cycles + homology)
    assert homology == [c, zeros(2), zeros(2), zeros(2), delta, delta]
    assert cycles[-1] == delta
    assert alternating_sum(homology) == c

    # The regular-coefficient Hochschild chain dimensions also admit complete
    # positive-degree exactness (the full Han--Keller numerical constraint).
    regular_terms = [frobenius(c, term) for term in betti]
    assert regular_terms == [6, 12, 28, 32, 24, 12]
    regular_ranks = [0] * (len(regular_terms) + 1)
    for degree in range(len(regular_terms) - 1, 0, -1):
        regular_ranks[degree] = regular_terms[degree] - regular_ranks[degree + 1]
    assert regular_ranks[1:-1] == [4, 8, 20, 12, 12]
    assert regular_terms[0] - regular_ranks[1] == 2
    assert all(
        regular_terms[degree] == regular_ranks[degree] + regular_ranks[degree + 1]
        for degree in range(1, len(regular_terms))
    )

    print("C determinant:", determinant_2(c))
    print("injective/cycle term matrices:")
    for degree, term in enumerate(injective_terms):
        print(f"N_{degree}={term}")
    print("injective alternating-tail rank matrices:")
    for degree in range(1, len(tails)):
        print(f"R_{degree}={tails[degree]}")
    print("formal cycle matrices:")
    for degree, term in enumerate(cycles):
        print(f"K_{degree}={term}, det={determinant_2(term)}")
    print("formal derived-shadow homology matrices:")
    for degree, term in enumerate(homology):
        print(f"U_{degree}={term}")
    print("regular terms:", regular_terms)
    print("regular positive-degree ranks:", regular_ranks[1:-1])
    print("all tau-Hochschild orientation countermodel checks passed")


if __name__ == "__main__":
    main()
