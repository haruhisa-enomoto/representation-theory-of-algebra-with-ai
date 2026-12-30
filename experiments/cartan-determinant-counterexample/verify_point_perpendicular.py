"""One marked relation plane witnessing the general normal Hochschild ranks."""

import json
from importlib.metadata import version
from fractions import Fraction
from itertools import product

import qpa
from sympy import Matrix, eye, zeros


# Path order x_i y_j, i first; x0,y0 evaluate to 1 at the marked point.
# K is the span of the first two relations, L the span of the second two.
coeff = [[1, -1, 2, 0], [0, 2, 1, 1], [2, 1, 0, -1], [-1, 1, 3, 2]]
rel = zeros(4, 9)
for k, row in enumerate(coeff):
    rel[k, [1, 2, 3, 6][k]] = 1
    for column, value in zip((4, 5, 7, 8), row):
        rel[k, column] = value
paths = Matrix.hstack(*rel.nullspace())
# Column convention. C_T at vertex 2 is the cokernel of V* -> K*⊗X.
d2 = zeros(6, 2)
for a, i, j in product(range(2), range(3), range(2)):
    d2[3 * a + i, j] = rel[a, 3 * i + 1 + j]
# C_T at vertex 3 is the cokernel of V*⊗Y -> K*⊗(X⊗Y/W).
d3 = zeros(10, 6)
for a, i, j, l in product(range(2), range(3), range(2), range(3)):
    d3[5 * a : 5 * a + 5, 3 * j + l] += d2[3 * a + i, j] * paths.row(3 * i + l).T
q2, q3 = [Matrix.hstack(*m.T.nullspace()).T for m in [d2, d3]]
assert q2.rows == 4 and q3.rows == 5
pivots = q2.rref()[1]
section = eye(6)[:, list(pivots)] * q2[:, list(pivots)].inv()
X = [q2[:, [i, 3 + i]] for i in range(3)]
Y = []
for j in range(3):
    raw = zeros(10, 6)
    for a, i in product(range(2), range(3)):
        raw[5 * a : 5 * a + 5, 3 * a + i] = paths.row(3 * i + j).T
    matrix = q3 * raw * section
    assert matrix * q2 == q3 * raw
    Y.append(matrix)
field = qpa.Field.rational()
quiver = qpa.Quiver(
    ["1", "2", "3"],
    [("1", "2", f"x{i}") for i in range(3)] + [("2", "3", f"y{i}") for i in range(3)],
)
free = qpa.PathAlgebra(field, quiver)
products = [
    free.generator(f"x{i}") * free.generator(f"y{j}")
    for i, j in product(range(3), repeat=2)
]
zero = products[0] - products[0]
alg = free.quotient(
    [
        sum(
            (p.scale_left(field.element(int(m))) for p, m in zip(products, row) if m),
            zero,
        )
        for row in rel.tolist()
    ]
)
point_dual = alg.module_from_integer_matrices([1, 1, 1], [("x0", [[1]]), ("y0", [[1]])])
C = alg.module_from_matrices(
    [2, 4, 5],
    [
        (f"{name}{i}", [[Fraction(c) for c in row] for row in m.T.tolist()])
        for name, mats in (("x", X), ("y", Y))
        for i, m in enumerate(mats)
    ],
)
ranks = [
    point_dual.hom_dimension_to(C),
    point_dual.ext1_dimension(C),
    point_dual.first_syzygy().ext1_dimension(C),
]
assert ranks == [0, 1, 5]
print(
    json.dumps(
        dict(
            field="Q",
            qpa=version("qpa-rust"),
            sympy=version("sympy"),
            relations=rel.tolist(),
            ext_N_T=ranks,
        ),
        default=int,
        indent=2,
    )
)
