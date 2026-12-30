#!/usr/bin/env python3
"""Exact checks for the rank-two general-coefficient tau-Hochschild boundary.

The tables checked here are formal rank tables.  The program does not claim
to construct an algebra, an A^e-module, or any differential.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

Matrix = tuple[tuple[int, int], tuple[int, int]]
ZERO: Matrix = ((0, 0), (0, 0))
IDENTITY: Matrix = ((1, 0), (0, 1))


def matrix(rows: Iterable[Iterable[int]]) -> Matrix:
    value = tuple(tuple(int(entry) for entry in row) for row in rows)
    assert len(value) == 2 and all(len(row) == 2 for row in value)
    return value  # type: ignore[return-value]


def add(left: Matrix, right: Matrix) -> Matrix:
    return matrix([left[i][j] + right[i][j] for j in range(2)] for i in range(2))


def subtract(left: Matrix, right: Matrix) -> Matrix:
    return matrix([left[i][j] - right[i][j] for j in range(2)] for i in range(2))


def scale(coefficient: int, value: Matrix) -> Matrix:
    return matrix([coefficient * value[i][j] for j in range(2)] for i in range(2))


def multiply(left: Matrix, right: Matrix) -> Matrix:
    return matrix(
        [sum(left[i][k] * right[k][j] for k in range(2)) for j in range(2)]
        for i in range(2)
    )


def transpose(value: Matrix) -> Matrix:
    return matrix(zip(*value))


def determinant(value: Matrix) -> int:
    return value[0][0] * value[1][1] - value[0][1] * value[1][0]


def inverse_unimodular(value: Matrix) -> Matrix:
    det = determinant(value)
    assert abs(det) == 1
    return matrix(
        [
            [value[1][1] // det, -value[0][1] // det],
            [-value[1][0] // det, value[0][0] // det],
        ]
    )


def frobenius(left: Matrix, right: Matrix) -> int:
    return sum(left[i][j] * right[i][j] for i in range(2) for j in range(2))


def trace(value: Matrix) -> int:
    return value[0][0] + value[1][1]


def alternating_sum(values: list[Matrix]) -> Matrix:
    total = ZERO
    for degree, value in enumerate(values):
        total = add(total, scale((-1) ** degree, value))
    return total


def nonnegative(value: Matrix) -> bool:
    return all(entry >= 0 for row in value for entry in row)


def entrywise_le(left: Matrix, right: Matrix) -> bool:
    return all(left[i][j] <= right[i][j] for i in range(2) for j in range(2))


def violating_entries(left: Matrix, right: Matrix) -> list[tuple[int, int, int, int]]:
    """Return entries where the asserted inequality left <= right fails."""

    return [
        (i, j, left[i][j], right[i][j])
        for i in range(2)
        for j in range(2)
        if left[i][j] > right[i][j]
    ]


def derive_syzygies(
    cartan: Matrix, betti: list[Matrix]
) -> tuple[list[Matrix], list[Matrix]]:
    left = [IDENTITY]
    right = [IDENTITY]
    for term in betti:
        left.append(subtract(multiply(cartan, term), left[-1]))
        right.append(subtract(multiply(term, cartan), right[-1]))
    return left, right


def q_left(betti: list[Matrix], left: list[Matrix], syzygy_degree: int) -> list[Matrix]:
    """Q[n](y,j)=dim HH_tau^n(A,Hom_k(Omega^r S_j,S_y))."""

    d = len(betti) - 1
    q = [left[syzygy_degree]]
    for degree in range(1, d + 1):
        correction_degree = syzygy_degree + degree - 1
        correction = betti[correction_degree] if correction_degree <= d else ZERO
        q.append(
            add(
                subtract(multiply(betti[degree], left[syzygy_degree]), q[-1]),
                correction,
            )
        )
    return q


def q_right(
    betti: list[Matrix], right: list[Matrix], cosyzygy_degree: int
) -> list[Matrix]:
    """Q[n](y,x)=dim HH_tau^n(A,Hom_k(S_x,Sigma^r S_y))."""

    d = len(betti) - 1
    q = [right[cosyzygy_degree]]
    for degree in range(1, d + 1):
        correction_degree = cosyzygy_degree + degree - 1
        correction = betti[correction_degree] if correction_degree <= d else ZERO
        q.append(
            add(
                subtract(multiply(right[cosyzygy_degree], betti[degree]), q[-1]),
                correction,
            )
        )
    return q


def mixed_hom_and_q(
    betti: list[Matrix],
    left: list[Matrix],
    right: list[Matrix],
    syzygy_degree: int,
    cosyzygy_degree: int,
) -> tuple[Matrix, list[Matrix]]:
    """Hom and tau dimensions for [Omega^r S_x, Sigma^s S_y].

    The positive Ext corrections are the shifted Betti matrices.  Starting
    from q_d=0 therefore determines q_(d-1),...,q_1 and then Hom=q_1-A_1+A_0.
    """

    d = len(betti) - 1
    terms = [
        multiply(
            multiply(right[cosyzygy_degree], betti[degree]),
            left[syzygy_degree],
        )
        for degree in range(d + 1)
    ]
    q = [ZERO for _ in range(d + 1)]
    q[0] = terms[0]
    q[d] = ZERO
    for degree in range(d, 1, -1):
        correction_degree = syzygy_degree + cosyzygy_degree + degree - 1
        correction = betti[correction_degree] if correction_degree <= d else ZERO
        q[degree - 1] = subtract(add(terms[degree], correction), q[degree])
    hom = add(subtract(q[1], terms[1]), terms[0])

    # Audit the forward CLMS recurrence, including the newly recovered H_0.
    forward = [terms[0]]
    for degree in range(1, d + 1):
        if degree == 1:
            correction = hom
        else:
            correction_degree = syzygy_degree + cosyzygy_degree + degree - 1
            correction = betti[correction_degree] if correction_degree <= d else ZERO
        forward.append(add(subtract(terms[degree], forward[-1]), correction))
    assert forward == q
    return hom, q


def mixed_hom_from_euler(
    cartan: Matrix,
    betti: list[Matrix],
    left: list[Matrix],
    right: list[Matrix],
    syzygy_degree: int,
    cosyzygy_degree: int,
) -> Matrix:
    """Euler-pairing computation of Hom(Omega^r S, Sigma^s S)."""

    d = len(betti) - 1
    hom = multiply(
        multiply(right[cosyzygy_degree], inverse_unimodular(cartan)),
        left[syzygy_degree],
    )
    for positive_ext_degree in range(1, d + 1):
        correction_degree = syzygy_degree + cosyzygy_degree + positive_ext_degree
        if correction_degree <= d:
            hom = add(
                hom,
                scale((-1) ** (positive_ext_degree + 1), betti[correction_degree]),
            )
    return hom


@dataclass(frozen=True)
class FormalTable:
    name: str
    cartan: Matrix
    betti: list[Matrix]


CLAIM_12 = FormalTable(
    "Claim 12 symmetric negative table",
    matrix([[2, 3], [3, 4]]),
    [
        IDENTITY,
        matrix([[0, 2], [2, 0]]),
        matrix([[5, 1], [1, 3]]),
        matrix([[6, 0], [0, 5]]),
        matrix([[0, 4], [4, 0]]),
        matrix([[4, 0], [0, 1]]),
    ],
)

SYMMETRIC_SURVIVOR = FormalTable(
    "symmetric negative survivor",
    matrix([[2, 3], [3, 4]]),
    [
        IDENTITY,
        matrix([[0, 3], [3, 0]]),
        matrix([[4, 3], [3, 6]]),
        matrix([[9, 0], [0, 9]]),
        matrix([[0, 3], [3, 0]]),
    ],
)

NONSYMMETRIC_SURVIVOR = FormalTable(
    "nonsymmetric negative survivor",
    matrix([[2, 3], [5, 7]]),
    [
        IDENTITY,
        matrix([[0, 3], [5, 0]]),
        matrix([[14, 2], [2, 1]]),
        matrix([[14, 0], [0, 4]]),
        matrix([[0, 4], [8, 0]]),
        matrix([[8, 0], [0, 0]]),
    ],
)

INDEPENDENCE_WITNESS = FormalTable(
    "old-constraints table violating a new Hom-syzygy inequality",
    matrix([[2, 3], [5, 7]]),
    [
        IDENTITY,
        matrix([[0, 3], [5, 0]]),
        matrix([[7, 0], [0, 8]]),
        matrix([[0, 2], [3, 9]]),
        matrix([[0, 8], [13, 0]]),
        matrix([[15, 0], [0, 2]]),
    ],
)


def check_old_constraints(table: FormalTable) -> tuple[list[Matrix], list[Matrix]]:
    c = table.cartan
    b = table.betti
    assert determinant(c) == -1
    assert b[0] == IDENTITY
    assert alternating_sum(b) == inverse_unimodular(c)
    assert b[1][0][0] == 0 and b[1][1][1] == 0

    left, right = derive_syzygies(c, b)
    assert left[-1] == ZERO and right[-1] == ZERO
    assert all(nonnegative(value) for value in left + right)
    for degree in range(1, len(b)):
        assert entrywise_le(b[degree], left[degree])
        assert entrywise_le(b[degree], right[degree])

    # The rank-two quadratic necklace inequality.
    assert trace(b[2]) >= b[1][0][1] * b[1][1][0]
    return left, right


def one_sided_interval_violations(
    table: FormalTable,
) -> list[tuple[str, int, int, str, int, int, int, int]]:
    """List failures of h_n <= Q_n <= A_n for both one-sided families."""

    left, right = check_old_constraints(table)
    d = len(table.betti) - 1
    failures: list[tuple[str, int, int, str, int, int, int, int]] = []
    for syzygy_degree in range(1, d + 1):
        left_q = q_left(table.betti, left, syzygy_degree)
        right_q = q_right(table.betti, right, syzygy_degree)
        assert all(nonnegative(value) for value in left_q)
        assert all(nonnegative(value) for value in right_q)
        assert left_q[d] == ZERO
        assert right_q[d] == ZERO
        for degree in range(d + 1):
            correction_degree = syzygy_degree + degree
            ordinary = (
                table.betti[correction_degree] if correction_degree <= d else ZERO
            )
            left_term = multiply(table.betti[degree], left[syzygy_degree])
            right_term = multiply(right[syzygy_degree], table.betti[degree])
            for i, j, q_entry, bound in violating_entries(left_q[degree], left_term):
                failures.append(
                    ("L", syzygy_degree, degree, "upper", i, j, q_entry, bound)
                )
            for i, j, q_entry, bound in violating_entries(right_q[degree], right_term):
                failures.append(
                    ("R", syzygy_degree, degree, "upper", i, j, q_entry, bound)
                )
            for i, j, ordinary_entry, q_entry in violating_entries(
                ordinary, left_q[degree]
            ):
                failures.append(
                    (
                        "L",
                        syzygy_degree,
                        degree,
                        "lower",
                        i,
                        j,
                        q_entry,
                        ordinary_entry,
                    )
                )
            for i, j, ordinary_entry, q_entry in violating_entries(
                ordinary, right_q[degree]
            ):
                failures.append(
                    (
                        "R",
                        syzygy_degree,
                        degree,
                        "lower",
                        i,
                        j,
                        q_entry,
                        ordinary_entry,
                    )
                )
    return failures


def check_complete_one_sided_intervals(table: FormalTable) -> None:
    left, right = check_old_constraints(table)
    d = len(table.betti) - 1
    assert not one_sided_interval_violations(table)

    # Degree-one is exactly the opposite one-sided syzygy recurrence.
    assert q_left(table.betti, left, 1)[1:] == right[2:]
    assert q_right(table.betti, right, 1)[1:] == left[2:]

    # Full injective A^e coefficients give X_(n+1) C, hence no new
    # inequalities beyond the left syzygy recurrence.
    injective_terms = [
        multiply(multiply(table.cartan, term), table.cartan) for term in table.betti
    ]
    injective_q = [injective_terms[0]]
    for degree in range(1, d + 1):
        correction = table.cartan if degree == 1 else ZERO
        injective_q.append(
            add(
                subtract(injective_terms[degree], injective_q[-1]),
                correction,
            )
        )
        assert injective_q[degree] == multiply(left[degree + 1], table.cartan)

    # DA and D(Omega^r_{A^e} A) give traces of nonnegative products.
    for bimodule_syzygy in range(d + 1):
        syzygy_dimension = multiply(left[bimodule_syzygy], table.cartan)
        coefficient_dimension = transpose(syzygy_dimension)
        cochain_terms = [frobenius(term, coefficient_dimension) for term in table.betti]
        scalar_q = [cochain_terms[0]]
        for degree in range(1, d + 1):
            correction = trace(left[bimodule_syzygy]) if degree == 1 else 0
            scalar_q.append(cochain_terms[degree] - scalar_q[-1] + correction)
            expected = trace(multiply(left[bimodule_syzygy], left[degree + 1]))
            assert scalar_q[degree] == expected
            assert expected >= 0


def mixed_interval_violations(
    table: FormalTable,
) -> list[tuple[int, int, int, str, int, int, int, int]]:
    left, right = check_old_constraints(table)
    d = len(table.betti) - 1
    failures: list[tuple[int, int, int, str, int, int, int, int]] = []
    for syzygy_degree in range(1, d + 1):
        for cosyzygy_degree in range(1, d + 1):
            hom, q = mixed_hom_and_q(
                table.betti,
                left,
                right,
                syzygy_degree,
                cosyzygy_degree,
            )
            assert hom == mixed_hom_from_euler(
                table.cartan,
                table.betti,
                left,
                right,
                syzygy_degree,
                cosyzygy_degree,
            )
            assert q[d] == ZERO
            terms = [
                multiply(
                    multiply(right[cosyzygy_degree], table.betti[degree]),
                    left[syzygy_degree],
                )
                for degree in range(d + 1)
            ]
            for i, j, zero, hom_entry in violating_entries(ZERO, hom):
                failures.append(
                    (
                        syzygy_degree,
                        cosyzygy_degree,
                        0,
                        "lower",
                        i,
                        j,
                        hom_entry,
                        zero,
                    )
                )
            for i, j, hom_entry, bound in violating_entries(hom, terms[0]):
                failures.append(
                    (
                        syzygy_degree,
                        cosyzygy_degree,
                        0,
                        "upper",
                        i,
                        j,
                        hom_entry,
                        bound,
                    )
                )
            for degree in range(1, d + 1):
                correction_degree = syzygy_degree + cosyzygy_degree + degree
                ordinary = (
                    table.betti[correction_degree] if correction_degree <= d else ZERO
                )
                for i, j, zero, q_entry in violating_entries(ZERO, q[degree]):
                    failures.append(
                        (
                            syzygy_degree,
                            cosyzygy_degree,
                            degree,
                            "nonnegative",
                            i,
                            j,
                            q_entry,
                            zero,
                        )
                    )
                for i, j, q_entry, bound in violating_entries(q[degree], terms[degree]):
                    failures.append(
                        (
                            syzygy_degree,
                            cosyzygy_degree,
                            degree,
                            "upper",
                            i,
                            j,
                            q_entry,
                            bound,
                        )
                    )
                for i, j, ordinary_entry, q_entry in violating_entries(
                    ordinary, q[degree]
                ):
                    failures.append(
                        (
                            syzygy_degree,
                            cosyzygy_degree,
                            degree,
                            "ordinary-lower",
                            i,
                            j,
                            q_entry,
                            ordinary_entry,
                        )
                    )
    return failures


def check_complete_mixed_intervals(table: FormalTable) -> None:
    assert not mixed_interval_violations(table)


def main() -> None:
    check_complete_one_sided_intervals(SYMMETRIC_SURVIVOR)
    check_complete_one_sided_intervals(NONSYMMETRIC_SURVIVOR)
    check_complete_mixed_intervals(SYMMETRIC_SURVIVOR)
    check_complete_mixed_intervals(NONSYMMETRIC_SURVIVOR)

    claim_one_sided_failures = one_sided_interval_violations(CLAIM_12)
    assert len(claim_one_sided_failures) == 12
    assert sum(row[3] == "upper" for row in claim_one_sided_failures) == 6
    assert sum(row[3] == "lower" for row in claim_one_sided_failures) == 6
    assert (
        "L",
        2,
        2,
        "upper",
        1,
        1,
        13,
        10,
    ) in claim_one_sided_failures

    claim_mixed_failures = mixed_interval_violations(CLAIM_12)
    assert len(claim_mixed_failures) == 10
    assert (
        2,
        2,
        0,
        "lower",
        1,
        1,
        -3,
        0,
    ) in claim_mixed_failures
    assert (
        1,
        2,
        2,
        "upper",
        1,
        0,
        40,
        38,
    ) in claim_mixed_failures

    # The two survivors occupy the two determinant-negative rank-two branches.
    assert SYMMETRIC_SURVIVOR.cartan[0][1] == SYMMETRIC_SURVIVOR.cartan[1][0]
    assert NONSYMMETRIC_SURVIVOR.cartan[0][1] != NONSYMMETRIC_SURVIVOR.cartan[1][0]
    asymmetry = NONSYMMETRIC_SURVIVOR.cartan[0][1] - NONSYMMETRIC_SURVIVOR.cartan[1][0]
    assert 2 + asymmetry * asymmetry == 6

    # The new family is not a disguised consequence of the old constraints.
    left, _ = check_old_constraints(INDEPENDENCE_WITNESS)
    bad = q_left(INDEPENDENCE_WITNESS.betti, left, 2)
    assert bad[2] == matrix([[15, -1], [203, 67]])
    assert bad[2][0][1] == -1

    # Mixed syzygy--cosyzygy coefficients strictly exclude Claim 12.
    claim_left, claim_right = check_old_constraints(CLAIM_12)
    hom_22, mixed_q_22 = mixed_hom_and_q(CLAIM_12.betti, claim_left, claim_right, 2, 2)
    hom_23, _ = mixed_hom_and_q(CLAIM_12.betti, claim_left, claim_right, 2, 3)
    hom_32, _ = mixed_hom_and_q(CLAIM_12.betti, claim_left, claim_right, 3, 2)
    assert hom_22 == matrix([[4, 10], [10, -3]])
    assert mixed_q_22[1] == matrix([[54, 30], [30, -1]])
    assert hom_23 == matrix([[30, -2], [10, 14]])
    assert hom_32 == matrix([[30, 10], [-2, 14]])
    assert hom_22 == mixed_hom_from_euler(
        CLAIM_12.cartan, CLAIM_12.betti, claim_left, claim_right, 2, 2
    )

    print("checked old two-sided, top, no-loop, and necklace constraints")
    print("checked complete one-sided syzygy/simple coefficient intervals:")
    print("  Claim 12: EXCLUDED by six independent coker-rank defects")
    print("  replacement symmetric determinant-negative table: PASS")
    print("  nonsymmetric determinant-negative table: PASS")
    print("checked complete mixed syzygy-cosyzygy coefficient intervals:")
    print("  Claim 12: EXCLUDED by lower and upper interval defects")
    print("  replacement symmetric determinant-negative table: PASS")
    print("  nonsymmetric determinant-negative table: PASS")
    print("checked independence witness:")
    print("  Q_left(r=2,n=2)[1,2] = -1")
    print("all exact general-coefficient checks passed")


if __name__ == "__main__":
    main()
