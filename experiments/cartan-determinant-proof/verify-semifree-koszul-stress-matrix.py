"""Exact bounded matrix checks for the durable semifree Koszul stress model."""

from __future__ import annotations

Matrix = tuple[tuple[int, ...], ...]


def identity(size: int) -> Matrix:
    return tuple(
        tuple(int(row == column) for column in range(size)) for row in range(size)
    )


def transpose(matrix: Matrix) -> Matrix:
    return tuple(tuple(row[column] for row in matrix) for column in range(len(matrix)))


def add(left: Matrix, right: Matrix) -> Matrix:
    return tuple(
        tuple(a + b for a, b in zip(left_row, right_row, strict=True))
        for left_row, right_row in zip(left, right, strict=True)
    )


def multiply(left: Matrix, right: Matrix) -> Matrix:
    right_transpose = transpose(right)
    return tuple(
        tuple(
            sum(a * b for a, b in zip(left_row, right_column, strict=True))
            for right_column in right_transpose
        )
        for left_row in left
    )


def determinant_two(matrix: Matrix) -> int:
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def power(matrix: Matrix, exponent: int) -> Matrix:
    result = identity(len(matrix))
    for _ in range(exponent):
        result = multiply(result, matrix)
    return result


def main() -> None:
    radical_matrix: Matrix = ((1, 3), (3, 3))
    cell_matrix = add(identity(2), transpose(radical_matrix))

    assert cell_matrix == ((2, 3), (3, 4))
    assert determinant_two(cell_matrix) == -1

    # Tensor-length decomposition V tensor_S E^q = E^(q+1).
    for degree in range(8):
        assert multiply(radical_matrix, power(radical_matrix, degree)) == power(
            radical_matrix, degree + 1
        )

    # A loop supplies a nonzero word in every tensor length, so E is not proper.
    for degree in range(9):
        assert power(radical_matrix, degree)[0][0] > 0

    print("semifree tensor-algebra countermodel checks: OK")


if __name__ == "__main__":
    main()
