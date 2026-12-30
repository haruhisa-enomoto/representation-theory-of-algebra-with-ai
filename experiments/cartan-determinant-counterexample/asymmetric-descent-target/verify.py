#!/usr/bin/env python3
"""Verify the asymmetric rank-three quadratic-descent lattice."""

from __future__ import annotations

import json

import sympy as sp


SIZE = 6


def elementary(source: int, target: int, sign: int = 1) -> sp.Matrix:
    result = sp.eye(SIZE)
    result[source, target] += sign
    return result


def paired(kind: str, source: int, target: int) -> sp.Matrix:
    if kind == "parallel":
        return elementary(source, target) * elementary(source + 3, target + 3)
    if kind == "crossed":
        return elementary(source, target + 3) * elementary(source + 3, target)
    raise ValueError(kind)


def signed_swap(left: int, right: int) -> sp.Matrix:
    return (
        elementary(left, right) * elementary(right, left, -1) * elementary(left, right)
    )


def rows(matrix: sp.Matrix) -> list[list[int]]:
    return [[int(matrix[i, j]) for j in range(matrix.cols)] for i in range(matrix.rows)]


def verify() -> dict[str, object]:
    q = sp.zeros(SIZE)
    for index in range(3):
        q[index, index + 3] = 1
        q[index + 3, index] = 1

    sigma = sp.Matrix([[0, 0, 1], [0, 1, 0], [1, 0, 0]])
    permutation = sp.diag(sigma, sigma)
    permutation_word = (
        signed_swap(0, 2) * signed_swap(3, 5) * signed_swap(0, 3) * signed_swap(0, 3)
    )
    assert permutation_word == permutation

    left_word = (("crossed", 0, 2), ("parallel", 1, 0))
    right_word = (
        ("crossed", 0, 2),
        ("parallel", 2, 1),
        ("parallel", 1, 0),
    )
    left = sp.eye(SIZE)
    right = sp.eye(SIZE)
    for factor in left_word:
        left *= paired(*factor)
    for factor in right_word:
        right *= paired(*factor)

    assert left * q == q * left
    assert right * q == q * right
    assert permutation * q == q * permutation

    cartan = left * permutation * right.T
    expected = sp.Matrix(
        [
            [1, 0, 1, 2, 1, 1],
            [0, 1, 2, 2, 0, 0],
            [1, 1, 1, 1, 0, 0],
            [2, 1, 1, 1, 0, 1],
            [2, 0, 0, 0, 1, 2],
            [1, 0, 0, 1, 1, 1],
        ]
    )
    assert cartan == expected
    assert cartan != cartan.T
    assert cartan * q == q * cartan

    p = cartan[:3, :3]
    cross = cartan[:3, 3:]
    assert cartan[3:, :3] == cross
    assert cartan[3:, 3:] == p
    invariant = p + cross
    anti_invariant = p - cross
    assert invariant.det() == -1
    assert anti_invariant.det() == -1
    assert cartan.det() == 1

    euler = cartan.inv().T
    assert list(euler.diagonal()) == [1] * SIZE
    coxeter = -euler.inv() * euler.T
    assert sp.factor(coxeter.charpoly().as_expr()) == (sp.Symbol("lambda") + 1) ** SIZE
    assert coxeter != -sp.eye(SIZE)

    for modifier in (left, right):
        a = modifier[:3, :3]
        b = modifier[:3, 3:]
        assert (a + b).det() == 1
        assert (a - b).det() == 1

    return {
        "rank": 6,
        "free_involution": [[0, 3], [1, 4], [2, 5]],
        "factorization": "C = U Pi V^T",
        "left_paired_word": left_word,
        "right_paired_word": right_word,
        "permutation_word": "W_02 W_35 W_03 W_03",
        "elementary_factor_count": 22,
        "negative_elementary_factor_count": 4,
        "cartan": rows(cartan),
        "cartan_dimension": int(sum(cartan)),
        "cartan_determinant": int(cartan.det()),
        "invariant_sector": rows(invariant),
        "anti_invariant_sector": rows(anti_invariant),
        "sector_determinants": [int(invariant.det()), int(anti_invariant.det())],
        "euler": rows(euler),
        "euler_diagonal": [int(value) for value in euler.diagonal()],
        "coxeter_polynomial": "(lambda + 1)^6",
        "coxeter_is_minus_identity": False,
    }


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
