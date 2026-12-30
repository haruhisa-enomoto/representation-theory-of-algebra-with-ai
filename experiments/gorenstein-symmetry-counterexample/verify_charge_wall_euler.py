"""Check both ordinary Euler forms for the four-level charge pencil over Q."""
import json
from sys import version_info

import sympy as sp


VERTICES = [(0, 0), (1, 0), (0, 1), (1, 1)]


def path_rank(spatial, vertical):
    if min(spatial + vertical, vertical) < 0:
        return 0
    return (spatial + vertical + 1) * (vertical + 1)


def path_degree(spatial, vertical):
    return sum(path_rank(spatial, lower) for lower in range(vertical))


def path_table(horizontal_shift, vertical_shift, entry):
    return sp.Matrix([
        [entry(s - r + horizontal_shift, j - i + vertical_shift) for r, i in VERTICES]
        for s, j in VERTICES
    ])


def blocks(upper_left, upper_right, lower_left, lower_right):
    return upper_left.row_join(upper_right).col_join(lower_left.row_join(lower_right))


def main():
    ranks = path_table(0, 0, path_rank)
    degrees = path_table(0, 0, path_degree)
    shifted_ranks = path_table(1, 1, path_rank)
    shifted_degrees = path_table(1, 1, path_degree)
    source_ranks = path_table(0, 1, path_rank)
    vertical = sp.diag(*[j for _, j in VERTICES])
    zero = sp.zeros(4)
    source = blocks(ranks, zero, degrees, ranks)
    projective_euler = blocks(ranks + degrees, ranks, -ranks, zero)
    euler = source.inv().T * projective_euler * source.inv()

    output_degrees = shifted_degrees + vertical * shifted_ranks + 2 * source_ranks
    output = blocks(shifted_ranks, zero, output_degrees, shifted_ranks)
    uncorrected_defect = output.T * euler * output - projective_euler
    point_rows = (3 * sp.eye(4) - vertical) * shifted_ranks - 2 * source_ranks
    corrected = blocks(shifted_ranks, zero, output_degrees + point_rows, shifted_ranks)
    assert min(point_rows) >= 0
    assert output.det() == source.det() == corrected.det() == 1
    assert uncorrected_defect[0, 0] == -16 and uncorrected_defect.rank() == 2
    assert corrected.T * euler * corrected == projective_euler
    matrices = {
        "projective_ranks": ranks, "projective_degrees": degrees,
        "translated_ranks": shifted_ranks, "translated_degrees": shifted_degrees,
        "source_row_ranks": source_ranks, "point_correction": point_rows,
        "uncorrected_euler_defect": uncorrected_defect,
        "corrected_transfer": corrected * source.inv(),
    }
    print(json.dumps({
        "python": ".".join(str(x) for x in version_info[:3]),
        "sympy": sp.__version__, "field": "Q", "vertices": VERTICES,
        **{name: matrix.applyfunc(int).tolist() for name, matrix in matrices.items()},
    }, default=int, indent=2))


if __name__ == "__main__":
    main()
