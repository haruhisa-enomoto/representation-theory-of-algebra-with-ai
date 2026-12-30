"""Rational certificate for the six points and their twenty exceptional modules."""

import json
from collections import Counter
from fractions import Fraction
from math import lcm
from importlib.metadata import version
from itertools import combinations, product

import qpa
from sympy import Matrix, diag, eye, kronecker_product, ones, zeros


indices = tuple(range(6))
triples = list(combinations(indices, 3))
frame = Matrix([[1, 1, 1], [1, 2, 3], [1, 4, 9]])
xi = eye(3).row_join(frame)
eta = (-frame.T).row_join(eye(3))
assert xi * eta.T == zeros(3)
assert all(xi[:, j].det() and eta[:, j].det() for j in triples)
evaluations = Matrix.vstack(
    *(kronecker_product(xi[:, i], eta[:, i]).T for i in indices)
)
relations = Matrix.hstack(*evaluations.nullspace()).T
assert relations.shape == (4, 9)
quotient_coordinates = Matrix.hstack(*relations.nullspace())
for i in indices:
    first = kronecker_product(eye(3), eta[:, i])
    second = kronecker_product(xi[:, i], eye(3))
    assert (relations * first.row_join(second)).rank() == 4

# In each Gale frame construct A and B and check the four entries of BA.
lines = Matrix([[1, 0], [0, 1], [-1, -1]])
for j in triples:
    i = tuple(z for z in indices if z not in j)
    xlocal = xi[:, i].inv() * xi
    ylocal = eta[:, j].inv() * eta
    change = xlocal[:, j]
    assert ylocal[:, i] == -change.T
    reciprocal = change.T.applyfunc(lambda entry: 1 / entry)
    assert reciprocal.det()
    a = [diag(*xi[:, i].inv()[:, r]) * lines for r in range(3)]
    b = [lines.T * diag(*eta[:, j].inv()[:, r]) * reciprocal for r in range(3)]
    entries = Matrix.hstack(*[(v * u).reshape(4, 1) for u, v in product(a, b)])
    assert entries.rank() == 4 and not any(evaluations * entries.T)
    # Evaluate P1^2 -> P2^3 -> P3^2 at each old projective.
    first_at_one = Matrix.vstack(*a)
    second_at_two = Matrix.vstack(*b)
    second_at_one = zeros(10, 9)
    for r, s, w, z in product(range(3), range(3), range(2), range(3)):
        second_at_one[5 * w : 5 * w + 5, 3 * r + z] += (
            b[s][w, z] * quotient_coordinates.row(3 * r + s).T
        )
    assert first_at_one.rank() == 2 and second_at_two.rank() == 3
    assert second_at_one.rank() == 7 and not any(second_at_one * first_at_one)

# Right row representations on the opposite quiver. Traversal is y then x.
field = qpa.Field.rational()
vertices = ["1", "2", "3"]
arrows = [("2", "1", f"x{r}") for r in range(3)] + [
    ("3", "2", f"y{r}") for r in range(3)
]
paths = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
words = [
    paths.generator(f"y{s}") * paths.generator(f"x{r}")
    for r, s in product(range(3), repeat=2)
]
zero = words[0] - words[0]
integral_relations = [
    lcm(*(int(c.q) for c in row)) * Matrix(row) for row in relations.tolist()
]
algebra = paths.quotient(
    [
        sum(
            (
                word.scale_left(field.element(int(c)))
                for word, c in zip(words, row)
                if c
            ),
            zero,
        )
        for row in integral_relations
    ]
)
assert int(algebra.dimension()) == 14


def point_sum(s, truncate_source=False, truncate_target=False):
    n = len(s)
    inclusion = eye(n - 1).col_join(-ones(1, n - 1)) if truncate_source else eye(n)
    quotient = eye(n - 1).row_join(-ones(n - 1, 1)) if truncate_target else eye(n)
    matrices = {}
    for r in range(3):
        matrices[f"x{r}"] = quotient * diag(*(xi[r, k] for k in s))
        matrices[f"y{r}"] = diag(*(eta[r, k] for k in s)) * inclusion
    rows = [
        (name, [[Fraction(c) for c in row] for row in m.T.tolist()])
        for name, m in matrices.items()
    ]
    return algebra.module_from_matrices([quotient.rows, n, inclusion.cols], rows)


points = [point_sum((i,)) for i in indices]
kernels = {j: point_sum(j, truncate_source=True) for j in triples}
cokernels = {i: point_sum(i, truncate_target=True) for i in triples}
table = Counter()


def check(source, target, syzygy, expected):
    actual = (
        source.hom_dimension_to(target),
        source.ext1_dimension(target),
        syzygy.ext1_dimension(target),
    )
    assert actual == expected, (actual, expected)
    return actual


for i, point in enumerate(points):
    syzygy = point.first_syzygy()
    for j, other in enumerate(points):
        check(point, other, syzygy, (1, 0, 0) if i == j else (0, 0, 1))
for j, source in kernels.items():
    syzygy = source.first_syzygy()
    for l, point in enumerate(points):
        check(source, point, syzygy, (1, 0, 0) if l in j else (0, 0, 1))
    for k, target in kernels.items():
        overlap = len(set(j) & set(k))
        result = check(
            source,
            target,
            syzygy,
            (int(overlap == 3), max(0, 2 - overlap), 3 - overlap),
        )
        table[(overlap, result)] += 1
    complement = tuple(l for l in indices if l not in j)
    dual = cokernels[complement]
    assert dual.hom_dimension_to(source) == 0
print(
    json.dumps(
        dict(
            field="Q",
            qpa=version("qpa-rust"),
            sympy=version("sympy"),
            xi=xi.tolist(),
            eta=eta.tolist(),
            algebra_dimension=14,
            transverse_points=6,
            verified_resolutions=20,
            point_point_pairs=36,
            triple_point_pairs=120,
            kernel_pairs=[
                dict(overlap=a, ext=b, count=n) for (a, b), n in sorted(table.items())
            ],
        ),
        default=int,
        indent=2,
    )
)
