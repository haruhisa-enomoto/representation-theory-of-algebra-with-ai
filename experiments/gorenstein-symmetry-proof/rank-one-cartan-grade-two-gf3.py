"""The two primitive injective resolutions for the explicit rank-one Cartan."""

import json
from importlib.metadata import version
from itertools import product

import qpa


def example():
    vertices = ["B", "N"]
    outgoing = [("B", "N", f"a{i}") for i in (1, 2)]
    returning = [("N", "B", f"b{i}{j}") for i in (1, 2) for j in (1, 2, 3)]
    quiver = qpa.Quiver(vertices, outgoing + returning)
    paths = qpa.PathAlgebra(qpa.Field.prime(3), quiver)
    a = {i: paths.generator(f"a{i}") for i in (1, 2)}
    b = {(i, j): paths.generator(f"b{i}{j}") for i in (1, 2) for j in (1, 2, 3)}
    relations = []
    for j in (1, 2, 3):
        relations.extend(
            [a[1] * b[2, j], a[2] * b[1, j], a[1] * b[1, j] - a[2] * b[2, j]]
        )
    for i in (1, 2):
        relations.extend(
            [
                b[i, 3] * a[1] - b[i, 2] * a[2],
                b[i, 3] * a[2] - b[i, 1] * a[2] - b[i, 2] * a[1],
            ]
        )
    for left, middle, right in product(b.values(), a.values(), b.values()):
        relations.append(left * middle * right)
    algebra = paths.quotient(relations)
    assert int(algebra.dimension()) == 25
    return algebra


EXPECTED = {
    "right": {
        "B": [([4, 6], [3, 0]), ([8, 12], [8, 0]), ([24, 36], [0, 4])],
        "N": [([6, 9], [4, 0]), ([10, 15], [10, 0]), ([30, 45], [0, 5])],
    },
    "left": {
        "B": [([4, 6], [0, 4]), ([20, 30], [5, 0])],
        "N": [([6, 9], [0, 8]), ([42, 63], [10, 3]), ([16, 24], [4, 0])],
    },
}


def describe(algebra, side):
    rows = []
    injectives = algebra.indecomposable_injectives()
    for label, injective in zip(("B", "N"), injectives, strict=True):
        module = injective
        expected = EXPECTED[side][label]
        for degree, (expected_dim, expected_top) in enumerate(expected):
            dim = module.dimension_vector
            top = module.top().dimension_vector
            projective = module.is_projective
            rows.append(dict(side=side, vertex=label, degree=degree, dimensions=dim, top=top, projective=projective))
            assert (dim, top) == (expected_dim, expected_top)
            assert projective == (degree == len(expected) - 1)
            if not projective:
                module = module.first_syzygy()

    return rows


if __name__ == "__main__":
    algebra = example()
    projectives = [p.dimension_vector for p in algebra.indecomposable_projectives()]
    assert projectives == [[4, 6], [6, 9]]
    rows = describe(algebra, "right") + describe(algebra.opposite(), "left")
    print(json.dumps(dict(field="GF(3)", backend=version("qpa-rust"),
                          dimension=25, projectives=projectives, rows=rows), indent=2))
