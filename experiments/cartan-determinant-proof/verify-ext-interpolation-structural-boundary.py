#!/usr/bin/env python3
"""Exact structural checks for the Ext-interpolation boundary.

This verifier deliberately excludes the exploratory QPA scans.  It checks
only the symbolic statements used by the durable structural claim.
"""

from __future__ import annotations

import sympy as sp


u = sp.symbols("u")


def polynomial_matrix(raw_betti: list[list[list[int]]]) -> sp.Matrix:
    """Return sum_d (-u)^d B_d from exact nonnegative Betti matrices."""
    betti = [sp.Matrix(term) for term in raw_betti]
    assert betti
    rank = betti[0].rows
    assert betti[0] == sp.eye(rank)
    assert all(term.rows == term.cols == rank for term in betti)
    assert all(value.is_Integer and value >= 0 for term in betti for value in term)
    return sum(
        ((-u) ** degree * term for degree, term in enumerate(betti)),
        sp.zeros(rank),
    )


def determinant_from_betti(
    raw_betti: list[list[list[int]]],
) -> tuple[sp.Matrix, sp.Poly]:
    matrix = polynomial_matrix(raw_betti)
    determinant = sp.Poly(sp.expand(matrix.det(method="domain-ge")), u, domain=sp.QQ)
    return matrix, determinant


def check_happel_first_return_boundary() -> None:
    """Check the actual Happel model and its failed absolute Neumann bound."""
    betti = [
        [[1, 0], [0, 1]],
        [[0, 1], [2, 0]],
        [[1, 0], [0, 1]],
        [[0, 0], [1, 0]],
    ]
    matrix, determinant = determinant_from_betti(betti)
    assert matrix == sp.Matrix(
        [
            [1 + u**2, -u],
            [-(2 * u + u**3), 1 + u**2],
        ]
    )
    assert determinant.as_expr() == 1

    signed_first_return = u**2 / (1 + u**2)
    absolute_first_return = 3 * u**2 / (1 - u**2)
    assert signed_first_return.subs(u, sp.Rational(1, 2)) == sp.Rational(1, 5)
    assert absolute_first_return.subs(u, sp.Rational(1, 2)) == 1
    assert absolute_first_return.subs(u, sp.Rational(3, 4)) > 1


def check_contractible_weight_boundary() -> None:
    """Check the two elementary weighted-contraction countertests."""
    weighted_contractible_pair = 1 - u
    assert weighted_contractible_pair != 0
    assert weighted_contractible_pair.subs(u, 1) == 0

    stabilized_denominator = sp.Poly(1 - 5 * u + 5 * u**2, u, domain=sp.QQ)
    assert stabilized_denominator.count_roots(0, 1) == 2


def check_claim12_double() -> None:
    """Reconstruct the formal negative table and its positive-endpoint double."""
    cartan = sp.Matrix([[2, 3], [3, 4]])
    betti = [
        [[1, 0], [0, 1]],
        [[0, 2], [2, 0]],
        [[5, 1], [1, 3]],
        [[6, 0], [0, 5]],
        [[0, 4], [4, 0]],
        [[4, 0], [0, 1]],
    ]
    matrix, determinant = determinant_from_betti(betti)
    assert matrix.subs(u, 1) * cartan == sp.eye(2)

    f = determinant.as_expr()
    assert f == (
        4 * u**10
        + 10 * u**8
        - 17 * u**7
        + 22 * u**6
        - 32 * u**5
        + 14 * u**4
        - 7 * u**3
        + 4 * u**2
        + 1
    )
    assert f.subs(u, 0) == 1
    assert f.subs(u, 1) == -1
    assert f.subs(u, sp.Rational(3, 4)) == sp.Rational(1441, 262144)
    assert f.subs(u, sp.Rational(4, 5)) == -sp.Rational(4552071, 9765625)
    assert sp.Poly(f, u).count_roots(0, 1) == 1

    doubled = sp.Poly(sp.expand(f**2), u, domain=sp.QQ)
    assert doubled.as_expr().subs(u, 0) == doubled.as_expr().subs(u, 1) == 1
    assert doubled.count_roots(0, 1) == 1
    assert any(
        left >= 0 and right <= 1 and multiplicity == 2
        for (left, right), multiplicity in doubled.intervals()
    )


def check_scaling_exponents() -> None:
    """Check the degree exponents in the strict A-infinity scaling formulas."""
    arity, input_degree = sp.symbols("arity input_degree", integer=True)
    output_degree = input_degree + 2 - arity

    # R_t m_r=t^(2-r)m_r(R_t-).
    assert sp.simplify(output_degree - input_degree) == 2 - arity

    # For m_r^(t)=t^(r-2)m_r, R_t:(E,m^(t))->(E,m) is strict.
    assert sp.simplify((arity - 2) + output_degree - input_degree) == 0

    # The unaltered strict degree action is compatible only in arity two.
    assert sp.solve(sp.Eq(output_degree, input_degree), arity) == [2]


def main() -> None:
    check_happel_first_return_boundary()
    check_contractible_weight_boundary()
    check_claim12_double()
    check_scaling_exponents()
    print("Ext-interpolation structural boundary checks: OK")


if __name__ == "__main__":
    main()
