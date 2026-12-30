"""QPA replay for the normal Hochschild term in the negative perpendicular."""

import json
import subprocess
import sys
from fractions import Fraction
from itertools import product
from pathlib import Path

import qpa
from sympy import Matrix, eye, kronecker_product, zeros


repo = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").exists())
canonical = (
    repo
    / "experiments/cartan-determinant-counterexample/verify_negative_definite_perpendicular.py"
)
seed = json.loads(subprocess.check_output([sys.executable, canonical], text=True))
A = list(map(Matrix, seed["first_differential"]))
B = [a.T for a in A]
relations = Matrix(seed["relations"])
long_paths = Matrix.hstack(*relations.nullspace())

# Evaluate P2^3 -> P3^2 at each old vertex and quotient the image.
b2 = Matrix.vstack(*B)
b1 = zeros(10, 9)
for i, j, w, k in product(range(3), range(3), range(2), range(3)):
    b1[5 * w : 5 * w + 5, 3 * i + k] += B[j][w, k] * long_paths.row(3 * i + j).T
q1, q2 = (Matrix.hstack(*m.T.nullspace()).T for m in (b1, b2))
cols = q2.rref()[1]
section = eye(6)[:, list(cols)] * q2[:, list(cols)].inv()
assert q2 * section == eye(3)
Y = [q2[:, 2 * j : 2 * j + 2] for j in range(3)]
X = []
for i in range(3):
    raw = zeros(10, 6)
    for w, j in product(range(2), range(3)):
        raw[5 * w : 5 * w + 5, 2 * j + w] = long_paths.row(3 * i + j).T
    x = q1 * raw * section
    assert x * q2 == q1 * raw
    X.append(x)

# Paper modules are contravariant on projectives. Use the opposite quiver
# and transpose each column matrix for the QPA right-row convention.
field = qpa.Field.rational()
quiver = qpa.Quiver(
    ["v1", "v2", "v3"],
    [("v2", "v1", f"x{i}") for i in range(3)]
    + [("v3", "v2", f"y{i}") for i in range(3)],
)
paths = qpa.PathAlgebra(field, quiver)
quadratic = [
    paths.generator(f"y{j}") * paths.generator(f"x{i}")
    for i, j in product(range(3), repeat=2)
]
zero = quadratic[0] - quadratic[0]
algebra = paths.quotient(
    [
        sum(
            (
                path.scale_left(field.element(int(c)))
                for path, c in zip(quadratic, row)
                if c
            ),
            zero,
        )
        for row in relations.tolist()
    ]
)


def module(dimensions, xs, ys):
    data = []
    for label, mats in (("x", xs), ("y", ys)):
        for i, m in enumerate(mats):
            data.append(
                (f"{label}{i}", [[Fraction(c) for c in row] for row in m.T.tolist()])
            )
    return algebra.module_from_matrices(dimensions, data)


M = module([3, 3, 2], X, Y)
N = module([2, 3, 3], [y.T for y in Y], [x.T for x in X])
ext = [N.hom_dimension_to(M), N.ext1_dimension(M), N.first_syzygy().ext1_dimension(M)]
assert ext == [0, 6, 9]
assert X[2] == eye(3) and not any(X[0] * Y[2]) and Y[0].rank() == 2

# Infinitesimal action on the four-dimensional relation plane modulo itself.
columns = []
for side, a, b in product(range(2), range(3), range(3)):
    entry = zeros(3)
    entry[a, b] = 1
    change = (
        kronecker_product(entry, eye(3))
        if side == 0
        else kronecker_product(eye(3), entry)
    )
    columns.append((relations * change * long_paths).reshape(20, 1))
der = Matrix.hstack(*columns)
assert der.rank() == 16
print(
    json.dumps(
        dict(
            field="Q",
            qpa=seed["qpa"],
            dims_M=list(M.dimension_vector),
            dims_N=list(N.dimension_vector),
            ext_N_M=ext,
            X=[m.tolist() for m in X],
            Y=[m.tolist() for m in Y],
            relation_deformation_rank=der.rank(),
            HH_R=[1, 0, 4],
            HH_perpendicular=[1, 0, 10, 9],
        ),
        indent=2,
        default=str,
    )
)
