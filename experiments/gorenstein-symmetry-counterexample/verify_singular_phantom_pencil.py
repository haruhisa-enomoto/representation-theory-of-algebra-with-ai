"""Check the two cones and the Euler action at the singular rational fibre."""

import importlib.metadata
import json

import qpa
from sympy import Matrix


# A triple (c, j, i) represents c b_j a_i in the left-module convention.
RELATIONS = [
    [(-1, 1, 1), (2, 1, 2), (1, 2, 1), (-2, 2, 2), (2, 3, 3), (2, 4, 3)],
    [(2, 1, 2), (1, 2, 1), (-3, 2, 2), (-2, 3, 3)],
    [(1, 5, 4)],
    [(-2, 1, 4), (-2, 3, 1), (1, 3, 2), (1, 4, 2), (-2, 5, 3)],
    [(1, 1, 4), (-1, 2, 4), (-2, 3, 1), (1, 3, 2), (-2, 5, 3)],
    [(1, 1, 4), (-2, 3, 1), (-2, 4, 1), (1, 4, 2)],
    [(2, 3, 4), (-1, 4, 4), (1, 5, 1), (1, 5, 2)],
]


def main():
    field = qpa.Field.rational()
    arrows = [("1", "2", f"a{i}") for i in range(1, 5)]
    arrows += [("2", "3", f"b{j}") for j in range(1, 6)]
    paths = qpa.PathAlgebra(field, qpa.Quiver(["1", "2", "3"], arrows))
    relations = []
    for terms in RELATIONS:
        summands = [
            (paths.generator(f"a{i}") * paths.generator(f"b{j}")).scale_left(
                field.element(c)
            )
            for c, j, i in terms
        ]
        relations.append(sum(summands[1:], summands[0]))
    algebra = paths.quotient(relations)
    assert int(algebra.dimension()) == 25
    assert [s.projective_dimension(3) for s in algebra.simple_modules()] == [2, 1, 0]

    def thin(a, b):
        maps = [
            (f"{prefix}{i}", [[v]])
            for prefix, values in [("a", a), ("b", b)]
            for i, v in enumerate(values, 1)
        ]
        return algebra.module_from_integer_matrices([1, 1, 1], maps)

    line = thin([1, -1, 0, 0], [0, 0, 0, 0, 1])
    x0 = thin([1, 1, 0, 0], [1, 1, 0, 0, 0])
    x1 = thin([1, 1, 1, 0], [1, 1, 0, 0, 0])
    plane_rows = [[1, -1, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]]
    plane = algebra.module_from_integer_matrices(
        [3, 1, 0],
        [(f"a{i}", [[v] for v in row]) for i, row in enumerate(plane_rows, 1)],
    )
    edge = algebra.module_from_integer_matrices(
        [0, 1, 1], [(f"b{i}", [[1]]) for i in range(1, 6)]
    )
    projectives = [s.projective_cover().source for s in algebra.simple_modules()]
    cartan = Matrix.hstack(*(Matrix(p.dimension_vector) for p in projectives))
    euler = cartan.inv().T
    table = {}
    for key, source in [("L", line), ("X0", x0), ("X1", x1), ("Y", plane), ("Z", edge)]:
        table[key] = []
        for target in [line, plane, edge]:
            hom = len(source.hom_basis_to(target) or [])
            ext1 = int(source.ext1(target).dimension)
            chi = (
                Matrix(source.dimension_vector).T
                * euler
                * Matrix(target.dimension_vector)
            )[0]
            table[key].append([hom, ext1, int(chi) - hom + ext1])
    assert table == {
        "L": [[1, 0, 0], [0, 0, 0], [0, 0, 0]],
        "X0": [[0, 0, 1], [1, 1, 0], [0, 0, 0]],
        "X1": [[0, 0, 1], [0, 0, 0], [0, 0, 0]],
        "Y": [[0, 0, 8], [1, 3, 0], [0, 0, 5]],
        "Z": [[0, 3, 0], [1, 0, 0], [1, 4, 0]],
    }
    right_rows = (
        Matrix.hstack(*(Matrix(y.dimension_vector) for y in [line, plane, edge])).T
        * euler.T
    )
    serre = cartan.T * cartan.inv()
    multiplicities = serre.inv() * right_rows.inv()
    assert multiplicities == Matrix([[4, 24, 3], [12, 77, 11], [33, 221, 34]])
    action = multiplicities * right_rows
    assert action.T * euler * action == euler and action.det() == 1
    assert (right_rows * multiplicities)[1, 1] == 53
    size = (Matrix([[1, 1, 1]]) * multiplicities * Matrix([3, 4, 2]))[0]
    assert size == 1531
    # A different hyperplane and edge admit a nonsplit ordinary extension.
    new_plane_rows = [[1, 1, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]]
    beta = [-2, -2, 1, -1, 1]
    lift = [[1, 0, -3], [-1, 0, 0], [-2, -1, 3], [0, 0, 0]]
    cross = [0, 0, 1, -1, 0]
    new_plane = algebra.module_from_integer_matrices(
        [3, 1, 0],
        [(f"a{i}", [[v] for v in row]) for i, row in enumerate(new_plane_rows, 1)],
    )
    new_edge = algebra.module_from_integer_matrices(
        [0, 1, 1], [(f"b{i}", [[v]]) for i, v in enumerate(beta, 1)]
    )
    extension_maps = [
        (f"a{i}", [list(row) for row in zip(f, h)])
        for i, (f, h) in enumerate(zip(lift, new_plane_rows), 1)
    ]
    extension_maps += [
        (f"b{i}", [[b], [c]]) for i, (b, c) in enumerate(zip(beta, cross), 1)
    ]
    brick = algebra.module_from_integer_matrices([3, 2, 1], extension_maps)
    mixed = {}
    for name, source in [
        ("L", line),
        ("X0", x0),
        ("X1", x1),
        ("Y", new_plane),
        ("Z", new_edge),
        ("E", brick),
    ]:
        mixed[name] = [
            [len(source.hom_basis_to(target) or []), int(source.ext1(target).dimension)]
            for target in [line, new_plane, new_edge, brick]
        ]
    assert mixed == {
        "L": [[1, 0], [0, 0], [0, 0], [0, 0]],
        "X0": [[0, 0], [1, 1], [0, 1], [0, 0]],
        "X1": [[0, 0], [0, 0], [0, 0], [0, 0]],
        "Y": [[0, 0], [1, 3], [0, 1], [0, 0]],
        "Z": [[0, 3], [1, 0], [1, 4], [1, 3]],
        "E": [[0, 0], [1, 2], [0, 0], [1, 1]],
    }
    # The inverse Serre image of U is ordinary after shifting by two.
    maps = [(f"b{i + 1}", [[int(i == j) for j in range(4)]]) for i in range(5)]
    u = algebra.module_from_integer_matrices([0, 1, 4], maps)
    assert len(u.hom_basis_to(u)) == 1
    resolution = u.injective_resolution()
    assert resolution.object(-4).is_zero
    d0, d1 = [resolution.differential(i).opposite_nakayama() for i in (-1, -2)]
    assert d0.kernel().is_zero
    assert d0.source.dimension_vector == d1.kernel().dimension_vector
    assert d1.cokernel().dimension_vector == [24, 77, 221]
    serremodel = {
        "middle_kernel": d1.kernel().dimension_vector,
        "initial_term": d0.source.dimension_vector,
        "last_cokernel": d1.cokernel().dimension_vector,
    }

    def integer_rows(m):
        return [[int(v) for v in row] for row in m.tolist()]

    print(
        json.dumps(
            {
                "field": "Q",
                "qpa-rust": importlib.metadata.version("qpa-rust"),
                "cartan": integer_rows(cartan),
                "Ext_0_1_2_targets_L_plane_edge": table,
                "right_rows": integer_rows(right_rows),
                "left_columns": integer_rows(multiplicities),
                "action": integer_rows(action),
                "coefficient_dimension": int(size),
                "inverse_Serre_U": serremodel,
                "new_Hom_Ext1_to_L_Y_Z_E": mixed,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
