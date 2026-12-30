"""Check the integral Euler determinant of the five-component two-sided leaf model."""

import json
import sys

import sympy as sp


def main() -> None:
    h = [0, 1, 1, 1, 3]
    j = sp.Matrix(
        [
            [2, 2, 0, 1, 1],
            [0, 2, 0, 2, 0],
            [2, 2, 2, 3, 3],
            [0, 2, 0, 2, 2],
            [1, 1, 1, 0, 2],
        ]
    )
    contractions = sp.Matrix(
        [
            [-10, 3, 1, 2, 2],
            [-5, 1, 0, 1, 1],
            [1, 0, 0, 0, 0],
            [-14, 3, 0, 3, 2],
            [-14, 3, 0, 2, 3],
        ]
    )
    identity = sp.eye(5)
    zero = sp.zeros(5)
    edges = sp.ones(5) - identity
    multiplicities = sp.BlockMatrix(
        [
            [2 * identity, zero, zero, edges, edges],
            [zero, j, zero, zero, zero],
            [zero, zero, sp.diag(*h), zero, zero],
            [4 * edges, zero, zero, zero, zero],
            [4 * edges, zero, zero, zero, zero],
        ]
    ).as_explicit()
    assert all(0 <= value <= 4 for value in h)
    assert all(j[i, i] == 2 for i in range(5))
    assert all(0 <= j[i, k] <= 3 for i in range(5) for k in range(5) if i != k)
    euler = sp.eye(25) + sp.kronecker_product(contractions, identity) * multiplicities
    determinant = int(euler.det(method="domain-ge"))
    assert determinant == -1
    record = {
        "python": sys.version.split()[0],
        "sympy": sp.__version__,
        "h_diagonal": h,
        "j": [[int(x) for x in row] for row in j.tolist()],
        "matrix_order": euler.rows,
        "determinant": determinant,
    }
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
