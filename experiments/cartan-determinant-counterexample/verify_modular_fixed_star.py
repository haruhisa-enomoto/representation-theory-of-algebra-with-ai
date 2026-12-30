"""Cartan matrices and modular invariant dimensions of a three-vertex star."""

import json
from importlib.metadata import version
from itertools import product
from pathlib import Path
import sys

import qpa
from sympy import GF, Matrix, diag, eye, kronecker_product

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.bounded_global_dimension_qpa import bounded_right_global_dimension


def jordan(size):
    value = eye(size)
    for row in range(size - 1):
        value[row, row + 1] = 1
    return value


def fixed_dimension(operator, prime):
    difference = (operator - eye(operator.rows)).to_DM().convert_to(GF(prime))
    return operator.rows - difference.rank()


def quotient(prime, incoming, outgoing, extra):
    vertices = ["c", "1", "2"]
    arrows = []
    for i in range(2):
        vertex = vertices[i + 1]
        arrows.extend((vertex, "c", f"a{i}_{r}") for r in range(incoming[i]))
        arrows.extend(("c", vertex, f"b{i}_{r}") for r in range(outgoing[i]))
        for j in range(2):
            arrows.extend(
                (vertex, vertices[j + 1], f"t{i}_{j}_{r}") for r in range(extra[i, j])
            )
    paths = qpa.PathAlgebra(qpa.Field.prime(prime), qpa.Quiver(vertices, arrows))
    relations = [
        paths.generator(left) * paths.generator(right)
        for start, middle, left in arrows
        for middle2, end, right in arrows
        if middle == middle2
        and (start == "c" or left.startswith("t") or right.startswith("t"))
    ]
    return paths.quotient(relations)


def path_matrix(incoming, outgoing, extra):
    # Rows are starting vertices and columns are ending vertices.
    expected = eye(3)
    for i in range(2):
        expected[i + 1, 0] = incoming[i]
        expected[0, i + 1] = outgoing[i]
        for j in range(2):
            expected[i + 1, j + 1] += incoming[i] * outgoing[j] + extra[i, j]
    return expected


def verify(prime):
    incoming = [diag(jordan(2), jordan(2)), jordan(3)]
    outgoing = [jordan(3), diag(*(jordan(2) for _ in range(4)))]
    order = 4 if prime == 2 else 3
    for op in incoming + outgoing:
        assert all(int(x) % prime == 0 for x in op**order - eye(op.rows))
    u = [fixed_dimension(a, prime) for a in incoming]
    v = [fixed_dimension(b, prime) for b in outgoing]
    tensor_dimensions = Matrix(
        2,
        2,
        lambda i, j: fixed_dimension(
            kronecker_product(incoming[i], outgoing[j]), prime
        ),
    )
    defect = tensor_dimensions - Matrix(u) * Matrix(v).T
    assert defect == Matrix([[2, 8], [2, 4]])
    empty = Matrix.zeros(2)
    whole_u = [a.rows for a in incoming]
    whole_v = [b.rows for b in outgoing]
    host = quotient(prime, whole_u, whole_v, empty)
    fixed = quotient(prime, u, v, defect)
    results = {}
    for name, algebra, expected in [
        ("host", host, path_matrix(whole_u, whole_v, empty)),
        ("fixed", fixed, path_matrix(u, v, defect)),
    ]:
        raw = Matrix(algebra.cartan_matrix())
        assert raw == expected or raw == expected.T
        assert int(algebra.dimension()) == sum(expected)
        results[name] = dict(
            dimension=int(algebra.dimension()),
            path_matrix=expected.tolist(),
            determinant=int(expected.det()),
        )
    assert results["host"]["determinant"] == 1 and results["fixed"]["determinant"] == -1
    bounded = bounded_right_global_dimension(host, bound=2).to_dict()
    assert bounded["status"] == "finite_within_bound"
    dimensions = [
        r["projective_dimension"]
        for r in sorted(bounded["finite_resolutions"], key=lambda r: r["simple_index"])
    ]
    assert max(dimensions) == 2
    results["host"]["right_simple_projective_dimensions"] = dimensions
    return dict(
        characteristic=prime,
        order=order,
        tensor_fixed=tensor_dimensions.tolist(),
        defect=defect.tolist(),
        **results,
    )


print(
    json.dumps(
        dict(
            qpa=version("qpa-rust"),
            sympy=version("sympy"),
            examples=[verify(2), verify(3)],
        ),
        default=int,
        indent=2,
    )
)
