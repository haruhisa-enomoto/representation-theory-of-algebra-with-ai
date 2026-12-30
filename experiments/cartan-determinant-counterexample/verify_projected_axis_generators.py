"""Exact scalar Hom-complex replay for the two generating arrow cones."""

import json
import platform
from importlib.metadata import version
import subprocess
import sys
from collections import defaultdict
from functools import cache
from itertools import product
from pathlib import Path

import qpa
from sympy import Matrix, eye, kronecker_product, zeros
from sympy.polys.matrices import DomainMatrix


REPO = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").exists())
seed_path = (
    REPO
    / "experiments/cartan-determinant-counterexample/verify_negative_definite_perpendicular.py"
)
seed = json.loads(subprocess.check_output([sys.executable, seed_path], text=True))
relations = Matrix(seed["relations"])
long_coordinates = Matrix.hstack(*relations.nullspace())
arrows = [2, 1, -1]
assert Matrix(
    1, 9, [x * y for x in arrows for y in arrows]
) * long_coordinates == zeros(1, 5)


def rank(matrix):
    return DomainMatrix.from_Matrix(matrix).rank()


# Terms are individual projective copies as (cochain degree, vertex label).
terms = {
    "X": [(0, 1), (1, 2)],
    "Y": [(0, 2), (1, 3)],
    "Z": [(0, 1)] * 2 + [(1, 2)] * 3 + [(2, 3)] * 2,
}
first = list(map(Matrix, seed["first_differential"]))
diff = {
    "X": {(0, 1, i): x for i, x in enumerate(arrows)},
    "Y": {(0, 1, i): y for i, y in enumerate(arrows)},
    "Z": {},
}
for m, a in enumerate(first):
    for i, j in product(range(2), range(3)):
        if a[j, i]:
            diff["Z"][i, 2 + j, m] = a[j, i]
            diff["Z"][2 + j, 5 + i, m] = a[j, i]


@cache
def basis(source, target, degree):
    result = []
    for i, (d, p) in enumerate(terms[source]):
        for j, (e, q) in enumerate(terms[target]):
            if e - d == degree and q >= p:
                result.extend((i, j, u) for u in range([1, 3, 5][q - p]))
    return result


def compose(source, middle, target, first_map, second_map):
    result = defaultdict(int)
    for (i, j, a), x in first_map.items():
        for (jj, k, b), y in second_map.items():
            if j != jj:
                continue
            p, q, r = terms[source][i][1], terms[middle][j][1], terms[target][k][1]
            if p == q or q == r:
                result[i, k, a if q == r else b] += x * y
            else:
                for t, coefficient in enumerate(long_coordinates.row(3 * a + b)):
                    result[i, k, t] += coefficient * x * y
    return result


@cache
def differential(s, t, n):
    domain, codomain = basis(s, t, n), basis(s, t, n + 1)
    mat = zeros(len(codomain), len(domain))
    for c, element in enumerate(domain):
        left = compose(s, t, t, {element: 1}, diff[t])
        right = compose(s, s, t, diff[s], {element: 1})
        sign = 1 if n % 2 else -1
        for r, pos in enumerate(codomain):
            mat[r, c] = left[pos] + sign * right[pos]
    return mat


@cache
def representatives(s, t, n):
    d, previous = differential(s, t, n), differential(s, t, n - 1)
    assert not any(d * previous)
    cycles = d.nullspace()
    if not cycles:
        return []
    together = previous.row_join(Matrix.hstack(*cycles))
    return [
        {pos: val for pos, val in zip(basis(s, t, n), cycles[i - previous.cols]) if val}
        for i in together.rref()[1]
        if i >= previous.cols
    ]


def cohomology(s, t):
    return {
        n: len(representatives(s, t, n))
        for n in range(-3, 4)
        if representatives(s, t, n)
    }


def projection(s, t):
    domains, images, cokernels = {}, {}, {}
    answer = {}
    for n in range(-6, 7):
        products = []
        coords = basis(s, t, n)
        for i in range(-3, 4):
            for f, g in product(
                representatives(s, "Z", i), representatives("Z", t, n - i)
            ):
                value = compose(s, "Z", t, f, g)
                products.append(
                    Matrix(len(coords), 1, [value.get(c, 0) for c in coords])
                )
        domains[n] = len(products)
        old = differential(s, t, n - 1)
        total = old.row_join(Matrix.hstack(*products)) if products else old
        images[n] = rank(total) - rank(old)
        cokernels[n] = len(representatives(s, t, n)) - images[n]
    for n in range(-5, 5):
        dim = cokernels[n] + domains[n + 1] - images[n + 1]
        if dim:
            answer[n] = dim
    return dict(
        product_source={d: v for d, v in domains.items() if v},
        product_ranks={d: v for d, v in images.items() if v},
        projected=answer,
    )


ordinary = {s + t: cohomology(s, t) for s, t in product("XYZ", repeat=2)}
projected = {s + t: projection(s, t) for s, t in product("XY", repeat=2)}
assert (
    projected["XX"]["projected"] == projected["YY"]["projected"] == {0: 1, 1: 5, 2: 3}
)
assert projected["XY"]["projected"] == {0: 9, 1: 18, 2: 9}
assert projected["YX"]["projected"] == {1: 1, 2: 1}
assert {
    key: value["product_ranks"]
    for key, value in projected.items()
    if value["product_ranks"]
} == {"XY": {1: 1}}


def free_group_witness(blocks):
    """Verify the ordinary module at G=H=1 using QPA right rows."""
    x = [Matrix([[0, 0], [1, 0]]), Matrix([[0, 0], [0, 1]])]
    x.append(2 * x[0] + x[1] - eye(2))
    y = [zeros(2, 1), Matrix([0, 1]), Matrix([0, 1])]

    field = qpa.Field.rational()
    quiver = qpa.Quiver(
        ["1", "2", "3"],
        [("2", "1", f"x{i}") for i in range(3)]
        + [("3", "2", f"y{j}") for j in range(3)],
    )
    free = qpa.PathAlgebra(field, quiver)
    one_path = free.generator("y0") * free.generator("x0")
    zero_path = one_path - one_path
    ideal = []
    for p, q in product(range(2), repeat=2):
        rel = zero_path
        for i, j in product(range(3), repeat=2):
            c = (blocks[j].T * blocks[i])[p, q]
            if c:
                path = free.generator(f"y{j}") * free.generator(f"x{i}")
                rel += path.scale_left(field.element(int(c)))
        ideal.append(rel)
    algebra = free.quotient(ideal)
    assert int(algebra.dimension()) == 14
    backend = qpa.QuiverAlgebra.from_quotient_algebra(algebra)

    def right_rows(m):
        return [[field.element(int(c)) for c in row] for row in m.T.tolist()]

    actions = [(f"x{i}", right_rows(m)) for i, m in enumerate(x)]
    actions.extend((f"y{j}", right_rows(m)) for j, m in enumerate(y))
    module = backend.right_module_over_path_algebra_with_dimensions([2, 2, 1], actions)
    assert module is not None
    dy = sum((kronecker_product(a, b) for a, b in zip(blocks, y)), zeros(6, 2))
    dx = sum((kronecker_product(a.T, b) for a, b in zip(blocks, x)), zeros(4, 6))
    assert dy.rank() == 2 and dx.rank() == 4 and dx * dy == zeros(4, 2)
    assert 2 * x[0] + x[1] - x[2] == eye(2) and 2 * y[0] + y[1] - y[2] == zeros(2, 1)
    return dict(dimensions=[2, 2, 1], evaluation_ranks=[int(dy.rank()), int(dx.rank())])


print(
    json.dumps(
        dict(
            field="Q",
            qpa=seed["qpa"],
            python=platform.python_version(),
            sympy=version("sympy"),
            ordinary=ordinary,
            free_group_witness=free_group_witness(first),
            pairs=projected,
        ),
        indent=2,
    )
)
