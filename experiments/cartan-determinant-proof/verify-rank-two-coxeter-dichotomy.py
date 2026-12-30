#!/usr/bin/env python3
"""Exact checks for the durable rank-two Coxeter/Hochschild dichotomy.

This is deliberately a small standard-library verifier.  It checks the
identities used in REPORT.md over many positive unimodular matrices and checks
the even/odd Fibonacci Cartan matrices from Happel's two-simple family.
"""

from fractions import Fraction
from math import gcd


def det(matrix):
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def transpose(matrix):
    return [[matrix[0][0], matrix[1][0]], [matrix[0][1], matrix[1][1]]]


def multiply(left, right):
    return [
        [sum(left[i][k] * right[k][j] for k in range(2)) for j in range(2)]
        for i in range(2)
    ]


def inverse(matrix):
    delta = det(matrix)
    return [
        [Fraction(matrix[1][1], delta), Fraction(-matrix[0][1], delta)],
        [Fraction(-matrix[1][0], delta), Fraction(matrix[0][0], delta)],
    ]


def negate(matrix):
    return [[-entry for entry in row] for row in matrix]


def add(left, right):
    return [[left[i][j] + right[i][j] for j in range(2)] for i in range(2)]


def coxeter(matrix):
    # Campaign convention: Phi=-C^{-T}C.
    return negate(multiply(transpose(inverse(matrix)), matrix))


def trace(matrix):
    return matrix[0][0] + matrix[1][1]


def quadratic(euler, vector):
    x, y = vector
    return (
        euler[0][0] * x * x + (euler[0][1] + euler[1][0]) * x * y + euler[1][1] * y * y
    )


def primitive(vector):
    divisor = gcd(abs(vector[0]), abs(vector[1]))
    return (vector[0] // divisor, vector[1] // divisor)


def fibonacci(index):
    first, second = 0, 1
    for _ in range(index):
        first, second = second, first + second
    return first


def check_positive_unimodular_matrices(bound=30):
    identity = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    negative_count = 0
    positive_count = 0
    symmetric_negative_count = 0

    for a in range(1, bound + 1):
        for b in range(1, bound + 1):
            for c in range(1, bound + 1):
                for d in range(1, bound + 1):
                    matrix = [[a, b], [c, d]]
                    delta = det(matrix)
                    if delta not in (-1, 1):
                        continue

                    phi = coxeter(matrix)
                    m2 = (b - c) ** 2
                    assert det(phi) == 1
                    assert det(add(identity, phi)) == Fraction(m2, delta)
                    assert trace(phi) == Fraction(b * b + c * c - 2 * a * d, delta)

                    hochschild_euler = -trace(phi)
                    if delta == -1:
                        negative_count += 1
                        assert hochschild_euler == m2 + 2
                        assert trace(phi) == -m2 - 2
                        if b == c:
                            symmetric_negative_count += 1
                            assert phi == negate(identity)
                            assert b * b == a * d + 1

                            euler = transpose(inverse(matrix))
                            ray_minus = (a, b - 1)
                            ray_plus = (a, b + 1)
                            assert quadratic(euler, ray_minus) == 0
                            assert quadratic(euler, ray_plus) == 0
                            assert quadratic(euler, primitive(ray_minus)) == 0
                            assert quadratic(euler, primitive(ray_plus)) == 0
                    else:
                        positive_count += 1
                        assert hochschild_euler == 2 - m2

    assert negative_count and positive_count and symmetric_negative_count
    return negative_count, positive_count, symmetric_negative_count


def check_happel_fibonacci_family(max_half_index=12):
    identity = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]

    for n in range(1, max_half_index + 1):
        even = [
            [fibonacci(2 * n + 1), fibonacci(2 * n)],
            [fibonacci(2 * n), fibonacci(2 * n - 1)],
        ]
        assert det(even) == 1
        assert even[0][1] == even[1][0]
        assert coxeter(even) == negate(identity)
        assert -trace(coxeter(even)) == 2
        even_euler = transpose(inverse(even))
        even_discriminant = (even_euler[0][1] + even_euler[1][0]) ** 2 - 4 * even_euler[
            0
        ][0] * even_euler[1][1]
        assert even_discriminant == -4

        odd = [
            [fibonacci(2 * n - 1), fibonacci(2 * n - 2)],
            [fibonacci(2 * n), fibonacci(2 * n - 1)],
        ]
        assert det(odd) == 1
        asymmetry = fibonacci(2 * n - 1)
        assert odd[0][1] - odd[1][0] == -asymmetry
        assert -trace(coxeter(odd)) == 2 - asymmetry * asymmetry
        odd_euler = transpose(inverse(odd))
        odd_discriminant = (odd_euler[0][1] + odd_euler[1][0]) ** 2 - 4 * odd_euler[0][
            0
        ] * odd_euler[1][1]
        assert odd_discriminant == asymmetry * asymmetry - 4


def main():
    counts = check_positive_unimodular_matrices()
    check_happel_fibonacci_family()
    print(
        "verified exact rank-two identities on "
        f"{counts[0]} determinant-negative and {counts[1]} "
        "determinant-positive positive matrices"
    )
    print(
        f"verified {counts[2]} symmetric determinant-negative matrices "
        "with two primitive positive isotropic rays"
    )
    print("verified Happel even/odd Fibonacci stress tests through A_24/A_23")


if __name__ == "__main__":
    main()
