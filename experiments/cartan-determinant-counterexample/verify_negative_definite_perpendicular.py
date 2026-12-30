"""A rational exceptional complex with negative-definite right perpendicular."""

import json
from importlib.metadata import version
from itertools import product

import qpa
from sympy import Matrix, eye, zeros
from sympy.polys.matrices import DomainMatrix

# Coefficients of x_0,x_1,x_2 in the differential P_1^2 -> P_2^3.
first = [
    Matrix([[0, 0], [-1, 0], [1, 0]]),
    Matrix([[0, 0], [0, 0], [1, -1]]),
    Matrix([[1, -1], [0, -1], [-1, 1]]),
]
second = [a.T for a in first]


def rank(matrix):
    return DomainMatrix.from_Matrix(matrix).rank()


def units(rows, cols):
    for i, j in product(range(rows), range(cols)):
        entry = zeros(rows, cols)
        entry[i, j] = 1
        yield entry


def flat(matrices):
    return Matrix.vstack(*[m.reshape(len(m), 1) for m in matrices])


def product_coefficients(left, right):
    """One column per path x_i y_j, with composite entries in row order."""
    return Matrix.hstack(
        *[(y * x).reshape(y.rows * x.cols, 1) for x in left for y in right]
    )


relations = product_coefficients(first, second)
assert rank(relations) == 4
# The five columns give a dual basis of the length-two quotient.
quotient = Matrix.hstack(*relations.nullspace())


def quotient_coordinates(coefficients):
    return flat([coefficients * quotient])


def ordinary_algebra():
    vertices = ["v1", "v2", "v3"]
    arrows = [("v1", "v2", f"x{i}") for i in range(3)] + [
        ("v2", "v3", f"y{i}") for i in range(3)
    ]
    field = qpa.Field.rational()
    parent = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    paths = [
        parent.generator(f"x{i}") * parent.generator(f"y{j}")
        for i, j in product(range(3), repeat=2)
    ]
    zero = paths[0] - paths[0]
    ideal = [
        sum(
            (
                path.scale_left(field.element(int(c)))
                for path, c in zip(paths, row)
                if c
            ),
            zero,
        )
        for row in relations.tolist()
    ]
    algebra = parent.quotient(ideal)
    cartan = Matrix(algebra.cartan_matrix())
    expected = Matrix([[1, 3, 5], [0, 1, 3], [0, 0, 1]])
    assert int(algebra.dimension()) == 14
    assert cartan == expected or cartan == expected.T
    return expected


def endomorphism_differentials():
    change_basis = []
    for site, size in enumerate((2, 3, 2)):
        for e in units(size, size):
            p, q, r = [e if site == j else zeros(n) for j, n in enumerate((2, 3, 2))]
            change_basis.append(
                flat([q * x - x * p for x in first] + [r * y - y * q for y in second])
            )
    vary_maps = []
    for index, shape in enumerate([(3, 2)] * 3 + [(2, 3)] * 3):
        for e in units(*shape):
            x = [e if i == index else zeros(3, 2) for i in range(3)]
            y = [e if i + 3 == index else zeros(2, 3) for i in range(3)]
            derivative = product_coefficients(x, second) + product_coefficients(
                first, y
            )
            vary_maps.append(quotient_coordinates(derivative))
    return Matrix.hstack(*change_basis), Matrix.hstack(*vary_maps)


def primitive_object():
    """Z to U=(P2 --y1--> P3), including the two boundary faces."""
    b = [Matrix([[int(i == 1)]]) for i in range(3)]
    minus, zero = [], []
    for index, shape in enumerate(((1, 3), (1, 2))):
        for e in units(*shape):
            s, t = (e, zeros(1, 2)) if index == 0 else (zeros(1, 3), e)
            minus.append(
                flat(
                    [s * x for x in first]
                    + [beta * s + t * y for beta, y in zip(b, second)]
                )
            )
    for index, shape in enumerate([(1, 2)] * 3 + [(1, 3)] * 3):
        for e in units(*shape):
            s = [e if i == index else zeros(1, 2) for i in range(3)]
            t = [e if i + 3 == index else zeros(1, 3) for i in range(3)]
            zero.append(
                quotient_coordinates(
                    product_coefficients(s, b) - product_coefficients(first, t)
                )
            )
    return Matrix.hstack(*minus), Matrix.hstack(*zero)


def ranks_of_complex(differentials, expected):
    old, new = differentials
    assert not any(new * old)
    ranks = [rank(old), rank(new)]
    assert ranks == expected
    return dict(dimensions=[old.cols, old.rows, new.rows], ranks=ranks)


def module_ranks():
    # Evaluate the three terms at P1 and P2. The two-step paths are expressed
    # using the same five quotient coordinates as the exceptional-complex test.
    at_one_first = Matrix.vstack(*first)
    columns = []
    for i, k in product(range(3), repeat=2):
        terms = zeros(2, 9)
        for j, coefficient in enumerate(second):
            terms[:, 3 * i + j] = coefficient[:, k]
        columns.append(quotient_coordinates(terms))
    at_one_second = Matrix.hstack(*columns)
    assert not any(at_one_second * at_one_first)
    result = [rank(at_one_first), rank(at_one_second), rank(Matrix.vstack(*second))]
    assert result == [2, 7, 3]
    return result


if __name__ == "__main__":
    cartan = ordinary_algebra()
    z = Matrix([2, -3, 2])
    t, u = Matrix([0, 1, -1]), Matrix([1, -1, 0])
    v = u + z
    basis = Matrix.hstack(t, v, z)
    gram = basis.T * cartan * basis
    assert abs(basis.det()) == 1 and gram == Matrix([[-1, 0, 1], [0, -1, 1], [0, 0, 1]])
    reverse = eye(3)[::-1, :]
    duality = (eye(3) - z * z.T * cartan) * reverse
    assert duality * t == -v and duality * v == -t
    # For generic first and second arrows the mixed comparison is transverse.
    surviving = [0, 2]
    restriction = relations[:, [3 * i + j for i, j in product(surviving, repeat=2)]]
    assert restriction.det() == -24
    output = dict(
        qpa=version("qpa-rust"),
        field="Q",
        first_differential=[m.tolist() for m in first],
        relations=relations.tolist(),
        cartan=cartan.tolist(),
        exceptional=ranks_of_complex(endomorphism_differentials(), [16, 20]),
        primitive=ranks_of_complex(primitive_object(), [5, 10]),
        basis=basis.tolist(),
        gram=gram.tolist(),
        duality_on_perpendicular=[[0, -1], [-1, 0]],
        incidence_minor=int(restriction.det()),
        projective_resolution_evaluation_ranks=module_ranks(),
    )
    print(json.dumps(output, indent=2, default=int))
