"""Verify singular return tables for the 560-dimensional trace coefficient.

Prints complete integral K0 and projective tables over Q. No module maps are
inferred from the signs of the projective table.
"""
import argparse
import json
import sympy as sp

VERTICES = [(layer, twist, color) for layer in range(3)
            for twist in range(2) for color in ("V", "L")]
COLOR_INDEX = {"V": 0, "L": 1}
WEIGHTS = (
    sp.Matrix([[1, 2], [0, 1]]),
    sp.Matrix([[4, 6], [2, 4]]),
    sp.Matrix([[9, 12], [6, 9]]),
)
HORIZONTAL = sp.Matrix([[2, -1], [1, 0]])


def coefficient_entry(target, source):
    j, h, c = target
    i, r, b = source
    width = j - i
    if width < 0:
        return 0
    return sum(max(0, width - k + r - h + 1)
               * WEIGHTS[k][COLOR_INDEX[c], COLOR_INDEX[b]]
               for k in range(width + 1))


def integral_rows(matrix):
    assert all(x.is_Integer for x in matrix)
    return [[int(a) for a in row] for row in matrix.tolist()]


def ideal_entry(target, source, layers):
    j, h, c = target
    i, r, b = source
    if b != "L" or (i, j) != layers:
        return 0
    if j - i == 1:
        return max(0, 1 + r - h)
    return max(0, 2 + r - h) + 2*max(0, 1 + r - h)


def row_requirements(row):
    balances = []
    for j in range(3):
        v0, l0, v1, l1 = row[4*j:4*j+4]
        balances.append((l0-l1) - (v0-v1))
    x, y = balances[1] - 3*balances[2], balances[2]
    negative = max(0, -x) + 3*max(0, -y)
    return {
        "middle_euler": x,
        "terminal_euler": y,
        "degree_zero_excess": max(0, x) + 3*max(0, y) - row[1],
        "degree_minus_one_excess": negative - row[3],
        "middle_generator_excess": -x - row[7],
        "terminal_generator_excess": -y - row[11],
        "ordinary_successor_excess": negative + 2 - row[3],
    }


def verify(weights, expected, cartan, both_twists=False):
    identity = sp.eye(12)
    euler = cartan.inv().T
    old = sp.diag(*([HORIZONTAL] * 6))
    root_classes = sp.Matrix.vstack(*([sp.eye(2)] * 6))

    equations = sp.kronecker_product(sp.Matrix(weights), sp.eye(4 if both_twists else 2))
    kernel = cartan.T * equations
    gram = equations.T * kernel
    projection = identity - kernel * gram.inv() * equations.T
    table = old * projection
    projective = table * cartan
    right_adjoint = euler.inv() * table.T * euler

    assert projection ** 2 == projection and old * projection == projection * old
    codimension = equations.cols
    assert table * kernel == sp.zeros(12, codimension)
    assert table.rank() == 12 - codimension
    assert table * root_classes == root_classes * HORIZONTAL
    assert table * (table * right_adjoint - identity) == sp.zeros(12)
    assert table.T * (euler - table.T * euler * table) == sp.zeros(12)
    assert ((right_adjoint * table - identity) * table).rank() == codimension
    twist_difference = sp.kronecker_product(sp.eye(3), sp.Matrix([[1, -1], [1, -1]]), sp.eye(2))
    commutator_rank = (table * twist_difference - twist_difference * table).rank()
    assert (commutator_rank == 0) == both_twists
    assert all(x.is_nonnegative for x in projective) and sum(projective) == expected
    if expected == 8672:
        assert min(projective) == 8
    requirements = [row_requirements(row) for row in integral_rows(projective)]
    ideal_images = {}
    for layers in [(0, 1), (1, 2), (0, 2)]:
        ideal = sp.Matrix([[ideal_entry(t, s, layers) for s in VERTICES] for t in VERTICES])
        ideal_images[str(layers)] = table * ideal
    socle_minima = [int(min(table[:, i])) for i in [4, 8]]
    return {
        "w": weights, "G": integral_rows(gram),
        "rank_J": table.rank(),
        "twist_commutator_rank": commutator_rank,
        "minimum_projective_multiplicity": int(min(projective)),
        "characteristic_polynomial_of_J": str(sp.factor(table.charpoly().as_expr())),
        "dimension_if_ordinary": int(sum(projective)),
        "kernel_generators": integral_rows(kernel),
        "J": integral_rows(table),
        "J_times_C": integral_rows(projective),
        "outgoing_Euler_comparison_rank": (table.T * (euler - table.T * euler * table)).rank(),
        "late_unit_discrepancy_rank": ((right_adjoint * table - identity) * table).rank(),
        "fibre_rows": requirements,
        "new_ideal_image_minima_if_right_pd_at_most_one": [int(min(image)) for image in ideal_images.values()],
        "socle_image_minima_if_right_pd_at_most_one": socle_minima,
        "negative_new_ideal_entries": {
            strip: [[i, j, int(image[i, j])] for i in range(12) for j in range(12)
                    if image[i, j] < 0] for strip, image in ideal_images.items()},
    }


def verify_initial_corner(cartan, example):
    full_table = sp.Matrix(example["J"])
    old_reflection = sp.diag(*([HORIZONTAL] * 6))
    correction = full_table - old_reflection
    assert correction[8:, :] == sp.zeros(4, 12)
    assert correction[:, 8:] == sp.zeros(12, 4)
    assert correction[:8, :4] == -correction[:8, 4:8]

    # Each multiplicity row gives copies of four dual exterior products.
    multiplicities = sp.Matrix([
        [12, 3, 6, 2], [9, 3, 4, 2], [6, 1, 6, 2], [5, 1, 4, 2],
        [10, 2, 4, 1], [8, 2, 3, 1], [6, 1, 4, 1], [5, 1, 3, 1],
    ])
    dimension_vectors = sp.Matrix([
        [1, 1, 1, 1], [0, 1, 0, 1], [0, 0, 1, 1], [0, 0, 0, 1],
    ])
    assert correction[:8, 4:8] * cartan[:4, :4] == multiplicities * dimension_vectors

    transfer = full_table[:8, :8]
    corner = cartan[:8, :8]
    assert (sum(corner), sum(transfer * corner), transfer.rank()) == (128, 1600, 4)
    assert sum(old_reflection * cartan) == 896 and sum(correction * cartan) == 1376
    assert list(transfer[:, 1] + transfer[:, 3]) == [3, 2, 3, 2] * 2
    euler = corner.inv().T
    adjoint = euler.inv() * transfer.T * euler
    initial_point = sp.Matrix([0, 1, 0, 1, 0, 0, 0, 0])
    assert list(transfer * adjoint * initial_point) == [2, 1] * 4


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--summary", action="store_true", help="print only the row witnesses")
    args = parser.parse_args()
    cartan = sp.Matrix([[coefficient_entry(target, source) for source in VERTICES]
                        for target in VERTICES])
    assert sum(cartan) == 560 and cartan.det() == 1
    examples = [
        verify((3, 0, -2, -3, 0, 2), 1256, cartan),
        verify((1, 0, -2, -1, 0, 2), 1544, cartan),
        verify((1, -1, 0), 2272, cartan, both_twists=True),
        verify((0, 1, -1), 6016, cartan, both_twists=True),
        verify((1, -1, 0, -1, -2, 3), 5504, cartan),
        verify((4, 0, -4, -3, 1, 2), 8672, cartan),
    ]
    verify_initial_corner(cartan, examples[2])
    test_sets = [
        ["degree_zero_excess"], ["degree_minus_one_excess"],
        ["middle_generator_excess", "terminal_generator_excess"], ["ordinary_successor_excess"],
    ]
    expected = {
        1256: ([[6,7],[7],[],[7]], [0,-3,-12], [-44,0]),
        1544: ([[2,3,6,7],[],[],[]], [0,-8,-32], [-44,0]),
        2272: ([[],[],[],[]], [0,0,0], [0,0]),
        6016: ([[],[],[],[]], [-6,0,0], [-10,2]),
        5504: ([[6],[],[],[]], [-8,-16,-40], [0,4]),
        8672: ([[],[],[],[]], [0,-16,-60], [-176,8]),
    }
    if args.summary:
        print("dim rank  zero minus-one generators successor  new-ideal minima  socle minima")
    for ex in examples:
        bad = [[i for i, r in enumerate(ex["fibre_rows"]) if any(r[k] > 0 for k in keys)]
               for keys in test_sets]
        minima = ex["new_ideal_image_minima_if_right_pd_at_most_one"]
        socle = ex["socle_image_minima_if_right_pd_at_most_one"]
        assert (bad, minima, socle) == expected[ex["dimension_if_ordinary"]]
        if args.summary:
            print(ex["dimension_if_ordinary"], ex["rank_J"],
                  *bad, minima, socle)
    if args.summary:
        return
    print(json.dumps({"order": VERTICES, "examples": examples}, indent=2))


if __name__ == "__main__":
    main()
