"""Compute the Hom table for the three correction labels and the terminal simple."""
import argparse
import json
from importlib.metadata import version
from random import Random

import qpa

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--prime", type=int, help="also allows a check over a prime field")
options = parser.parse_args()
field = qpa.Field.prime(options.prime) if options.prime else qpa.Field.rational()
seed = 1202
random = Random(seed)
vertices = ["L1", "H1", "L2", "H2"]
arrows = [
    ("L1", "H1", "a"), ("L1", "H1", "b"), ("H1", "L2", "r"),
    ("H1", "L2", "s"), ("L2", "H2", "c"), ("L2", "H2", "d"),
]
algebra = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))


def matrix(rows, columns):
    return [[random.choice([-1, 0, 1]) for _ in range(columns)] for _ in range(rows)]


def label(dimensions):
    l1, h1, l2, h2 = dimensions
    a = [[int(j == i) for j in range(h1)] for i in range(l1)]
    b = [[int(j == i + l1) for j in range(h1)] for i in range(l1)]
    c = matrix(l2, h2)
    d = [[int(i == j) for j in range(h2)] for i in range(l2)]
    r = matrix(h1, l2)
    s = matrix(h1, l2)
    for i in range(l1):
        s[i] = [0] * l2
        for j in range(h2):
            s[l1 + i][j] = r[i][j] - sum(r[l1 + i][k] * c[k][j] for k in range(l2))
    actions = [("a", a), ("b", b), ("r", r), ("s", s)]
    if h2:
        actions += [("c", c), ("d", d)]
    return algebra.module_from_integer_matrices(dimensions, actions)


dimensions = [[1, 7, 11, 5], [2, 5, 5, 0], [1, 9, 13, 2], [0, 0, 0, 1]]
modules = [label(vector) for vector in dimensions[:3]]
modules.append(algebra.module_from_integer_matrices(dimensions[3], []))
hom = [[source.hom_dimension_to(target) for target in modules] for source in modules]
expected = [[1, 17, 1, 0], [0, 1, 0, 0], [0, 17, 1, 0], [5, 0, 2, 1]]
assert hom == expected
print(json.dumps({
    "engine": f"qpa-rust {version('qpa-rust')}", "field": f"GF({options.prime})" if options.prime else "Q",
    "seed": seed, "vertices": vertices, "dimension_vectors": dimensions, "hom_dimensions": hom,
}))
