"""Verify return-graded Cartan identities for adding or replacing one punctual sheaf.

The host has sixteen Beilinson disks, four quadric ruling lines, k, K and k[2].
The replacement calculation removes the universal second-extension fibre K.
Every interpolation is certified by multiplying through the input matrices.
"""

import argparse
import json
from math import comb
from pathlib import Path

import flint
from flint import fmpq, fmpq_mat


BEILINSON = fmpq_mat(
    [[comb(3 + j - i, 3) if j >= i else 0 for j in range(4)] for i in range(4)]
)
RULINGS = [(-1, -1), (-1, 0), (0, -1), (0, 0)]
DISKS_TO_MARKS = fmpq_mat(
    [[(a - i + 1) * (b - i + 1) for a, b in RULINGS] + [1, 2, 1] for i in range(-3, 1)]
)
MARKS_TO_DISKS = (BEILINSON.inv() * DISKS_TO_MARKS).transpose() * BEILINSON
# Partial alternating Ext cutoffs for the four lines, k, and K into all seven
# proper labels. The k[2] row, which uses the prior incidence on D, depends on z.
PROPER_ROWS = [
    [1, 2, 2, 4, 1, 3, 0],
    [0, 1, 0, 2, 1, 3, 0],
    [0, 0, 1, 2, 1, 3, 0],
    [0, 0, 0, 1, 1, 3, 0],
    [0, 0, 0, 0, 1, 2, 1],
    [0, 0, 0, 0, 3, 7, 2],
]
ADDITION_POINTS = list(range(2, 9))
REPLACEMENT_POINTS = list(range(2, 11))
BORDER_POWERS = (-1, 0, 1)
FIBRE_LABEL = 21
FIBRE_SLOT = 3


def insert_block(matrix, row, col, block):
    for i in range(block.nrows()):
        for j in range(block.ncols()):
            matrix[row + i, col + j] = block[i, j]


def old_cartan(z):
    matrix = fmpq_mat(23, 23)
    for layer in range(4):
        row = 4 * layer
        previous = 4 * ((layer - 1) % 4)
        insert_block(matrix, row, row, BEILINSON)
        insert_block(matrix, row, previous, BEILINSON * (z if layer == 0 else 1))
    insert_block(matrix, 0, 16, DISKS_TO_MARKS)
    insert_block(matrix, 16, 12, MARKS_TO_DISKS * z)
    insert_block(matrix, 16, 16, fmpq_mat([*PROPER_ROWS, [z, z, z, z, 0, 0, 1]]))
    return matrix


def border_bases(z):
    # The five coefficients specify the virtual point class, the common
    # surface cutoff and the three cutoffs against k, K and k[2].
    X = fmpq_mat(23, 5)
    Y = fmpq_mat(5, 23)
    for i in range(4):
        X[i, 0] = 1
        Y[0, 12 + i] = -z
        X[16 + i, 1] = 1
        Y[1, 16 + i] = 1
    for i in range(3):
        X[20 + i, 2 + i] = 1
        Y[2 + i, 20 + i] = 1
    return X, Y


def linear_combination(matrices, coefficients):
    result = fmpq_mat(matrices[0].nrows(), matrices[0].ncols())
    for matrix, coefficient in zip(matrices, coefficients, strict=True):
        result += matrix * coefficient
    return result


def evaluate(coefficients, basis, z):
    return linear_combination(coefficients, [monomial(z) for monomial in basis])


def reconstruct(basis, matrix_function):
    points = [fmpq(i + 2) for i in range(len(basis))]
    inverse = fmpq_mat([[monomial(z) for monomial in basis] for z in points]).inv()
    values = [matrix_function(z) for z in points]
    return [
        linear_combination(values, [inverse[i, j] for j in range(len(points))])
        for i in range(len(basis))
    ]


def submatrix(matrix, rows, cols):
    return fmpq_mat([[matrix[i, j] for j in cols] for i in rows])


def rational_rows(matrix):
    return [
        [str(matrix[i, j]) for j in range(matrix.ncols())]
        for i in range(matrix.nrows())
    ]


def verify_addition():
    reciprocal_powers = list(range(-2, 3))
    reciprocal = [lambda z, i=i: z**i for i in reciprocal_powers]
    border = [lambda z, i=i: (z - 1) ** i for i in BORDER_POWERS]
    E = reconstruct(
        reciprocal, lambda z: old_cartan(z).inv() * old_cartan(1 / z).transpose()
    )
    F = reconstruct(
        reciprocal, lambda z: old_cartan(1 / z).transpose() * old_cartan(z).inv()
    )
    alpha = reconstruct(border, lambda z: old_cartan(z).inv() * border_bases(z)[0])
    beta = reconstruct(border, lambda z: border_bases(z)[1] * old_cartan(z).inv())
    pair = fmpq_mat(
        [
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [0, 0, 7, -2, -3],
            [0, 0, -3, 1, 1],
            [0, 0, 0, 0, 1],
        ]
    )

    # B is linear and B* is linear in z^-1. After clearing z^2 the comparison
    # identities have degree <= 5. After clearing z-1 the others have degree <= 3.
    for integer in ADDITION_POINTS:
        z = fmpq(integer)
        B, dual = old_cartan(z), old_cartan(1 / z).transpose()
        X, Y = border_bases(z)
        resolved_column = evaluate(alpha, border, z)
        assert B * evaluate(E, reciprocal, z) == dual
        assert evaluate(F, reciprocal, z) * B == dual
        assert B * resolved_column == X
        assert evaluate(beta, border, z) * B == Y
        assert Y * resolved_column == pair

    one = fmpq(1)
    X, Y = border_bases(one)
    slots = range(5)
    indices = [16, 20, 21, 22]
    alpha_residue = submatrix(alpha[0], [0], slots)
    beta_residue = submatrix(beta[0], slots, [0]).transpose()
    YE = submatrix(Y * evaluate(E, reciprocal, one), slots, indices).transpose()
    FX = submatrix(evaluate(F, reciprocal, one) * X, indices, slots)
    assert alpha_residue == fmpq_mat([[1, -1, -3, 1, 0]])
    assert beta_residue == fmpq_mat([[-1, 1, 3, -1, 0]])
    assert YE == fmpq_mat(
        [[0, 1, 4, -1, -1], [0, 0, 0, 0, 1], [0, 0, 1, 0, 2], [0, 0, -3, 1, 1]]
    )
    assert FX == fmpq_mat(
        [[0, 1, 2, -1, 1], [0, 0, -2, 1, 0], [0, 0, -7, 3, 1], [0, 0, 1, 0, 0]]
    )

    return {
        "old_matrix_size": 23,
        "coefficient_slots": ["virtual_point_class", "divisor", "k", "K", "k[2]"],
        "evaluation_points": ADDITION_POINTS,
        "reciprocal_basis": {"monomial": "z^i", "powers": reciprocal_powers},
        "border_basis": {"monomial": "(z-1)^i", "powers": list(BORDER_POWERS)},
        "cleared_degree_bounds": {
            "reciprocal_times_z_squared": 5,
            "border_and_pair_times_z_minus_one": 3,
        },
        "schur_pairing_Y_B_inverse_X": rational_rows(pair),
        "residue_B_inverse_X_row_0": rational_rows(alpha_residue)[0],
        "residue_Y_B_inverse_col_0": rational_rows(beta_residue)[0],
        "selected_indices_at_one": indices,
        "rows_are_selected_columns_of_Y_E": rational_rows(YE),
        "selected_rows_of_F_X": rational_rows(FX),
    }


def verify_replacement():
    labels = [i for i in range(23) if i != FIBRE_LABEL]
    slots = [i for i in range(5) if i != FIBRE_SLOT]

    def reduced_cartan(z):
        return submatrix(old_cartan(z), labels, labels)

    def reduced_bases(z):
        X, Y = border_bases(z)
        return submatrix(X, labels, slots), submatrix(Y, slots, labels)

    reciprocal_powers = list(range(-1, 6))
    reciprocal = [lambda z, i=i: (z - 1) ** i / z**2 for i in reciprocal_powers]
    border = [lambda z, i=i: (z - 1) ** i for i in BORDER_POWERS]
    E = reconstruct(
        reciprocal,
        lambda z: reduced_cartan(z).inv() * reduced_cartan(1 / z).transpose(),
    )
    alpha = reconstruct(border, lambda z: reduced_cartan(z).inv() * reduced_bases(z)[0])
    pair = fmpq_mat([[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 1, -1], [0, 0, 0, 1]])

    # The reciprocal identity has degree <= 7 after clearing z^2(z-1).
    for integer in REPLACEMENT_POINTS:
        z = fmpq(integer)
        B, dual = reduced_cartan(z), reduced_cartan(1 / z).transpose()
        X, Y = reduced_bases(z)
        resolved_column = evaluate(alpha, border, z)
        assert B * evaluate(E, reciprocal, z) == dual
        assert B * resolved_column == X
        assert Y * resolved_column == pair

    indices = [16, 21]
    reciprocal_residue = submatrix(E[0], [0], indices)
    alpha_residue = submatrix(alpha[0], [0], range(4))
    assert reciprocal_residue == fmpq_mat([[1, -1]])
    assert alpha_residue == fmpq_mat([[1, -1, 0, -1]])
    _, Y1 = reduced_bases(fmpq(1))
    _, Y2 = reduced_bases(fmpq(2))
    assert Y1 * E[0] == fmpq_mat(4, 22)
    # Y is linear in z and Y(1) kills the residue of E. This is the constant
    # term of Y(z) E(z), including the change in Y multiplying that residue.
    YE_at_one = Y1 * E[1] + (Y2 - Y1) * E[0]
    YE = submatrix(YE_at_one, range(4), indices).transpose()
    assert YE == fmpq_mat([[0, 1, 2, -1], [0, 0, -1, 1]])

    return {
        "old_matrix_size": 22,
        "deleted_zero_based_label": FIBRE_LABEL,
        "coefficient_slots": ["virtual_point_class", "divisor", "k", "k[2]"],
        "evaluation_points": REPLACEMENT_POINTS,
        "reciprocal_basis": {"monomial": "(z-1)^i/z^2", "powers": reciprocal_powers},
        "border_basis": {"monomial": "(z-1)^i", "powers": list(BORDER_POWERS)},
        "cleared_degree_bounds": {
            "reciprocal_times_z_squared_times_z_minus_one": 7,
            "border_and_pair_times_z_minus_one": 3,
        },
        "schur_pairing_Y_B_inverse_X": rational_rows(pair),
        "selected_reduced_indices": indices,
        "residue_E_row_0_at_selected_columns": rational_rows(reciprocal_residue)[0],
        "residue_B_inverse_X_row_0": rational_rows(alpha_residue)[0],
        "Y_at_one_kills_residue_of_E": True,
        "rows_are_selected_columns_of_Y_E_at_one": rational_rows(YE),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path, help="write the verified coefficient arrays as JSON"
    )
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError(
            "Run with Python assertions enabled to verify the identities."
        )
    certificate = {
        "scope": "Universal off-diagonal border identities over Q(z) for an arbitrary punctual sheaf.",
        "backend": {
            "name": "python-flint",
            "version": flint.__version__,
            "arithmetic": "exact fmpq and fmpq_mat",
        },
        "provenance": {
            "host": "Four-periodic Beilinson host on P^3 with the four ruling lines of a split quadric and p, sigma^-1(p) on the quadric.",
            "normalization": "experiments/gorenstein-symmetry-counterexample/verify_single_quadric_shifts.py",
            "old_punctual_labels": ["k", "K", "k[2]"],
            "indexing": "Zero-based. The 16 disk labels precede the four ruling lines in lexicographic order, followed by the punctual labels.",
            "dual": "B*(z) = B(1/z)^T, E = B^-1 B*, F = B* B^-1.",
        },
        "addition": verify_addition(),
        "replacement": verify_replacement(),
    }
    if args.output:
        args.output.write_text(
            json.dumps(certificate, indent=2) + "\n", encoding="utf-8"
        )
    print("Verified all border and residue identities for addition and replacement.")


if __name__ == "__main__":
    main()
