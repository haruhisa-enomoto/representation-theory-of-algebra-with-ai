"""Verify the integral adjoint matrices of three directed source algebras."""

import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/gorenstein-symmetry-counterexample/quartic-source-algebras.json"
FIRST = [
    [1, 0, 0, 0, 0, 0, 0, 0], [1, -1, 1, -1, 2, 0, 4, -1],
    [4, 0, 1, 0, 0, 0, 0, 0], [4, 2, 2, 0, 2, 0, 4, -2],
    [8, 0, 3, 0, 1, 0, 0, 0], [8, 6, 4, 2, 3, 1, 3, -3],
    [8, 2, 2, 1, -1, 0, -3, 3], [-4, 0, -2, 0, -1, 0, -1, -1],
]
SECOND = [
    [-40, -22, -13, 55, 30, 23, 1], [-37, -21, -13, 57, 30, 24, 1],
    [543, 276, 157, -1810, -969, -824, -19], [-77, -38, -21, 322, 174, 144, 4],
    [-59, -30, -17, 161, 87, 72, 2], [-20, -7, -2, 61, 37, 22, 2],
    [-5, -3, -2, 20, 10, 10, 0],
]

THIRD = [
    [-2656393650, -1451492738, -877714287, 2122437, 114449723, -14307975],
    [-1496106979, -817486821, -494326255, 1194675, 64423164, -8053937],
    [-884065670, -483062101, -292103185, 705978, 38069955, -4759357],
    [66081594, 36100030, 21823634, -52114, -2811980, 351591],
    [133724317, 73053105, 44163118, -105477, -5691305, 711601],
    [66864413, 36527791, 22082313, -52741, -2845785, 355817],
]


def source_cartan(weights):
    n = weights.rows
    net = weights - 2 * sp.eye(n)
    cartan = sp.eye(3*n)
    for i in range(n):
        cartan[n+i, i] = 1
        for j in range(n):
            cartan[2*n+j, i] = max(0, -net[i, j])
            cartan[2*n+j, n+i] = max(0, net[i, j])
    return cartan


def check_example(product, point, columns, weights, expected_ranks, dimension):
    new = source_cartan(weights)
    n = new.rows
    bimodule = columns.row_join(sp.zeros(9, columns.cols)).row_join(columns)
    assert bimodule * new.T.inv() * bimodule.T == columns * weights * columns.T
    bimodule = bimodule.col_join(sp.zeros(1, n))
    previous = product.row_join(sp.zeros(9, 1)).col_join((2*point.T).row_join(sp.ones(1, 1)))
    base = previous.row_join(bimodule).col_join(sp.zeros(n, 10).row_join(new))
    kernel = sp.eye(base.rows)[:, 9]
    quotient = point.col_join(sp.ones(1, 1)).col_join(sp.zeros(n, 1))
    source = 2 * quotient - kernel
    projectives = base[:, 10:]
    generator = projectives * sp.ones(n, 1)
    kernel_image = projectives * new.T.inv() * new * sp.ones(n, 1)
    euler = base.T.inv()
    projection = projectives * new.T.inv() * sp.eye(base.rows)[10:, :]
    adjoint = base*euler - projection - (quotient*source.T + kernel_image*kernel.T)*euler
    assert adjoint[:, 10:] == sp.zeros(base.rows, n)
    power = sp.eye(base.rows)
    for rank in expected_ranks:
        power *= adjoint
        assert power.to_DM().rank() == rank, (rank, power.to_DM().rank())
    assert power.is_zero_matrix
    # The original coefficient uses a 3-by-3 matrix algebra and three copies of K.
    assert dimension == 2 * (sum(base) + 9 + 3*sum(quotient) + sum(new) + sum(generator))
    return {"dimension": dimension, "new_cartan_dimension": int(sum(new)),
            "bimodule_dimension": int(sum(bimodule)), "corner_generator_dimension": int(sum(generator)),
            "weights": weights.tolist(), "column_classes": columns.T.tolist(), "adjoint_ranks": expected_ranks}


def main():
    quartic = sp.Matrix([[1, 0, 0], [4, 1, 0], [8, 3, 1]])
    affine = sp.Matrix([[1, 0, 0], [1, 1, 0], [2, 1, 1]])
    serre_c = quartic.T * quartic.inv()
    product = sp.kronecker_product(quartic, affine)
    euler = product.T.inv()
    serre = product.T * product.inv()
    delta = sp.ones(3, 1)
    t = sp.Matrix([3, 1, 0])
    simple = sp.eye(3)
    s1, s2, s3 = (simple[:, j] for j in range(3))
    tensor = sp.kronecker_product
    point = tensor(delta, s2)
    first = [tensor(simple[:, i], d) for i in range(3) for d in (s1, s2+s3)]
    first += [tensor(c, s3) for c in (delta, t)]
    second = [tensor(simple[:, i], delta) for i in range(3)]
    second += [tensor(c, s3) for c in (delta, t)]
    second += [tensor(serre_c*c, s1) for c in (delta, t)]
    first, second = sp.Matrix.hstack(*first), sp.Matrix.hstack(*second)
    assert point.T * euler * first == sp.zeros(1, 8)
    assert point.row_join(serre*point).T * euler * second == sp.zeros(2, 7)
    assert ((serre_c**2*delta).T * quartic.T.inv() * delta)[0] == 10
    examples = [check_example(product, point, first, sp.Matrix(FIRST), [10, 3, 2, 1, 0], 1300),
                check_example(product, point, second, sp.Matrix(SECOND), [10, 5, 4, 3, 2, 1, 0], 39364)]
    receiver = sp.Matrix([49, 29, 19])
    third = sp.Matrix.hstack(*(tensor(simple[:, i], delta) for i in range(3)), tensor(receiver, s3),
                             tensor(serre_c*delta, s1), tensor(serre_c*t, s1))
    assert sp.Matrix.vstack(*[(serre**j*point).T*euler for j in range(3)])*third == sp.zeros(3, 6)
    assert ((serre**4*point-point).applyfunc(lambda value: value % 3)).is_zero_matrix
    assert ((product - 2*point*point.T)*euler).det() == 1
    lifted = check_example(product, point, third, sp.Matrix(THIRD), [10, 7, 6, 5, 4, 3, 2, 1, 0], 61285427554)
    certificate = {"field": "Q", "python": platform.python_version(), "sympy": sp.__version__,
                   "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                   "examples": examples, "lifted_example_over_Q31": lifted}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(certificate, indent=2, default=int) + "\n")
    print(OUTPUT)


if __name__ == "__main__":
    main()
