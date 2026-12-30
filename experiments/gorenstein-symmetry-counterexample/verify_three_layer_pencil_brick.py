"""Verify a coupled three-layer rational module and the selective plane and edge."""

import argparse
import importlib.metadata
import json
from pathlib import Path

import qpa
from sympy import Matrix, Rational, eye, zeros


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
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    field = qpa.Field.rational()
    arrows = [("1", "2", f"a{i}") for i in range(1, 5)] + [
        ("2", "3", f"b{j}") for j in range(1, 6)
    ]
    paths = qpa.PathAlgebra(field, qpa.Quiver(["1", "2", "3"], arrows))
    equations = []
    pencil = []
    for terms in RELATIONS:
        matrix = zeros(5, 4)
        summands = []
        for num, j, i in terms:
            matrix[j - 1, i - 1] = num
            summands.append(
                (paths.generator(f"a{i}") * paths.generator(f"b{j}")).scale_left(
                    field.element(num)
                )
            )
        pencil.append(matrix)
        equations.append(sum(summands[1:], summands[0]))
    algebra = paths.quotient(equations)

    def module(dims, aa, bb):
        actions = []
        # Vertexwise change of basis by factors 1,16,32 clears all denominators.
        for prefix, maps, factor in [("a", aa, 16), ("b", bb, 2)]:
            for index, matrix in enumerate(maps, 1):
                if matrix.rows and matrix.cols:
                    scaled = factor * matrix.T
                    assert all(x.is_integer for x in scaled)
                    actions.append(
                        (
                            f"{prefix}{index}",
                            [[int(x) for x in row] for row in scaled.tolist()],
                        )
                    )
        return algebra.module_from_integer_matrices(dims, actions)

    def thin(a, b):
        return module([1, 1, 1], [Matrix([[i]]) for i in a], [Matrix([[j]]) for j in b])

    def plane(h):
        return module([3, 1, 0], [h.row(i) for i in range(4)], [])

    def edge(b):
        return module([0, 1, 1], [], [Matrix([[i]]) for i in b])

    a_l = [1, -1, 0, 0]
    e = eye(5)
    b_l = e[:, 4]
    l = thin(a_l, b_l)
    x0 = thin([1, 1, 0, 0], [1, 1, 0, 0, 0])
    x1 = thin([1, 1, 1, 0], [1, 1, 0, 0, 0])
    h = Matrix([[2, 0, 1], [1, 0, 0], [0, 1, 0], [0, 0, 1]])
    h_sel = Matrix([[1, 1, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]])
    b_sel = Matrix([-2, -2, 1, -1, 1])
    c_sel = Matrix([0, 0, 1, -1, 0])
    f_sel = Matrix([[1, 0, -3], [-1, 0, 0], [-2, -1, 3], [0, 0, 0]])
    b1 = Matrix([1, 0, 4, -2, -28])
    b2 = Matrix([1, 1, -1, Rational(1, 2), Rational(-7, 2)])
    c1 = Matrix([0, 1, -2, 1, 14])
    c2 = Matrix([0, 1, 1, Rational(-1, 2), Rational(7, 2)])
    f1 = Matrix([[16, 0, 12], [8, 0, -4], [0, 8, 1], [0, 0, 8]]) / 16
    f2 = Matrix([[2, 0, -1], [1, 0, 2], [0, 1, 1], [0, 0, 1]])
    for r in pencil:
        for b, c, f, g in [
            (b1, c1, f1, h),
            (b2, c2, f2, h),
            (b_sel, c_sel, f_sel, h_sel),
        ]:
            assert b.T * r * f + c.T * r * g == zeros(1, 3)
        assert 8 * e[:, 1].T * r * f1 + e[:, 1].T * r * f2 - 5 * e[
            :, 1
        ].T * r * h == zeros(1, 3)

    aa = []
    for i in range(4):
        mat = zeros(4, 4)
        mat[0, 0] = a_l[i]
        mat[1, 1:], mat[2, 1:], mat[3, 1:] = f1[i, :], f2[i, :], h[i, :]
        aa.append(mat)
    bb = [
        Matrix(
            [
                [b_l[j], 8 * e[j, 1], e[j, 1], -5 * e[j, 1]],
                [0, b1[j], 0, c1[j]],
                [0, 0, b2[j], c2[j]],
            ]
        )
        for j in range(5)
    ]
    m = module([4, 4, 3], aa, bb)
    # Add the selective edge above the three-layer object, with b1 mapping into L.
    nn_a = [value.col_join(zeros(1, 4)) for value in aa]
    nn_b = []
    for j, row in enumerate(bb):
        col = zeros(3, 1)
        col[0] = int(j == 0)
        nn_b.append(
            row.row_join(col).col_join(zeros(1, 4).row_join(Matrix([[b_sel[j]]])))
        )
    n = module([4, 5, 4], nn_a, nn_b)
    euler = Matrix([[1, -4, 7], [0, 1, -5], [0, 0, 1]])
    modules = dict(
        L=l,
        X0=x0,
        X1=x1,
        Y=plane(h),
        Z1=edge(b1),
        Z2=edge(b2),
        Ysel=plane(h_sel),
        Zsel=edge(b_sel),
        M=m,
        N=n,
    )

    def ext(source, target):
        a, b = modules[source], modules[target]
        hom = len(a.hom_basis_to(b) or [])
        ext1 = int(a.ext1(b).dimension)
        chi = int(
            (Matrix(a.dimension_vector).T * euler * Matrix(b.dimension_vector))[0]
        )
        return [hom, ext1, chi - hom + ext1]

    table = {
        key: {
            target: ext(key, target)
            for target in ["Y", "Z1", "Z2", "Ysel", "Zsel", "M"]
        }
        for key in ["X0", "X1", "L"]
    }
    selective = {a: ext(a, "N") for a in ["X0", "X1", "L", "N"]}
    local = {
        a + "->" + b: ext(a, b)
        for a, b in [
            ("Y", "Z1"),
            ("Y", "Z2"),
            ("Z1", "L"),
            ("Z2", "L"),
            ("Y", "L"),
            ("Ysel", "Zsel"),
            ("Zsel", "L"),
            ("Ysel", "L"),
            ("M", "M"),
            ("Zsel", "M"),
            ("M", "Zsel"),
        ]
    }
    assert table["X1"] == dict(
        Y=[0, 0, 0],
        Z1=[0, 0, 0],
        Z2=[0, 0, 0],
        Ysel=[0, 0, 0],
        Zsel=[0, 0, 0],
        M=[0, 0, 1],
    )
    assert table["L"] == dict(
        Y=[0, 0, 0],
        Z1=[0, 0, 0],
        Z2=[0, 0, 0],
        Ysel=[0, 0, 0],
        Zsel=[0, 0, 0],
        M=[1, 0, 0],
    )
    assert table["X0"]["Ysel"] == [1, 1, 0] and local["M->M"][0] == 1

    assert (
        selective["N"][0] == 1
        and selective["X1"] == [0, 0, 1]
        and selective["L"] == [1, 0, 0]
    )

    def products(g, pairs):
        # Mod out the complete seven-relation boundary for Y -> L before multiplying.
        def v(vect, target):
            return Matrix.vstack(*[vect.T * r * target for r in pencil]).reshape(21, 1)

        boundary = Matrix.hstack(
            *[
                v(b_l, eye(4)[:, i] * eye(3)[:, j].T)
                for i in range(4)
                for j in range(3)
            ],
            *[v(e[:, j], g) for j in range(5)],
        )
        cols = [Matrix.hstack(*[v(e[:, j], f) for j in range(5)]) for f in pairs]
        return [
            boundary.row_join(piece).rank() - boundary.rank()
            for piece in cols + [Matrix.hstack(*cols)]
        ]

    ranks = {
        "two_edges": products(h, [f1, f2]),
        "selective_edge": products(h_sel, [f_sel]),
    }
    assert ranks == {"two_edges": [3, 3, 3], "selective_edge": [3, 3]}
    out = dict(
        field="Q",
        qpa_rust=importlib.metadata.version("qpa-rust"),
        thin_rows=table,
        local_Ext_0_1_2=local,
        selective_brick_targets=selective,
        Yoneda_ranks=ranks,
    )
    content = json.dumps(out, indent=2) + "\n"
    if args.output:
        args.output.write_text(content)
    print(content, end="")


if __name__ == "__main__":
    main()
