"""Rational special fibre, using QPA for algebra and Ext operations."""

import argparse
from fractions import Fraction
from itertools import combinations
from math import lcm

import qpa
import sympy as sp


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument(
    "--brick-action",
    action="store_true",
    help="also check four determinants for the three-layer brick action",
)
parser.add_argument(
    "--selector-checks",
    action="store_true",
    help="check the coupled arrow matrices and the smaller unpadded coefficient",
)
args = parser.parse_args()


# (coefficient, b, a) in the fixed singular-pencil presentation.
RELATIONS = [
    [(-1, 1, 1), (2, 1, 2), (1, 2, 1), (-2, 2, 2), (2, 3, 3), (2, 4, 3)],
    [(2, 1, 2), (1, 2, 1), (-3, 2, 2), (-2, 3, 3)],
    [(1, 5, 4)],
    [(-2, 1, 4), (-2, 3, 1), (1, 3, 2), (1, 4, 2), (-2, 5, 3)],
    [(1, 1, 4), (-1, 2, 4), (-2, 3, 1), (1, 3, 2), (-2, 5, 3)],
    [(1, 1, 4), (-2, 3, 1), (-2, 4, 1), (1, 4, 2)],
    [(2, 3, 4), (-1, 4, 4), (1, 5, 1), (1, 5, 2)],
]
EULER = sp.Matrix([[1, -4, 7], [0, 1, -5], [0, 0, 1]])


def pencil():
    field = qpa.Field.rational()
    arrows = [("1", "2", f"a{i}") for i in range(1, 5)]
    arrows += [("2", "3", f"b{j}") for j in range(1, 6)]
    path = qpa.PathAlgebra(field, qpa.Quiver(["1", "2", "3"], arrows))
    shape = []
    paths = []
    for relation in RELATIONS:
        rr = sp.zeros(5, 4)
        terms = []
        for c, j, i in relation:
            rr[j - 1, i - 1] = c
            terms.append(
                (path.generator(f"a{i}") * path.generator(f"b{j}")).scale_left(
                    field.element(c)
                )
            )
        paths.append(sum(terms[1:], terms[0]))
        shape.append(rr)
    return path.quotient(paths), shape


def syzygies(shape, b):
    row_images = sp.Matrix.vstack(*(b.T * r for r in shape))
    return [
        sum((coef * r for coef, r in zip(v, shape)), sp.zeros(5, 4))
        for v in row_images.T.nullspace()
    ]


def minor_certificate(syzygy):
    v = sp.symbols("v:4")
    beta = sp.Matrix([*v, 0])
    m = sp.Matrix.vstack(*(beta.T * r for r in syzygy))
    quads = [
        sp.Poly(m.extract(i, j).det(), v)
        for i in combinations(range(m.rows), 2)
        for j in combinations(range(4), 2)
    ]
    monomials = [v[i] * v[j] for i in range(4) for j in range(i, 4)]
    coefficient = sp.Matrix([[q.coeff_monomial(t) for t in monomials] for q in quads])
    pivot = coefficient.T.rref()[1]
    return tuple(pivot), coefficient.extract(pivot, range(10)).det()


def module(algebra, dim, a, b):
    maps = [
        (f"{label}{i + 1}", [[int(n) for n in row] for row in matrix.T.tolist()])
        for label, arr in [("a", a), ("b", b)]
        for i, matrix in enumerate(arr)
    ]
    return algebra.module_from_integer_matrices(dim, maps)


def ext(source, target):
    h = len(source.hom_basis_to(target) or [])
    e = int(source.ext1(target).dimension)
    chi = (
        sp.Matrix(source.dimension_vector).T
        * EULER
        * sp.Matrix(target.dimension_vector)
    )[0]
    return h, e, int(chi - h + e)


alg, shape = pencil()
ell = sp.Matrix([0, 0, 0, 0, 1])
b = sp.ones(5, 1)
for name, bvec in [("L", ell), ("Z", b)]:
    print("minor_certificate", name, minor_certificate(syzygies(shape, bvec)))

rsyz = syzygies(shape, b)
beta = sp.zeros(5, 3)
beta[1:4, :] = sp.eye(3)
n = sp.Matrix.vstack(
    *(sp.Matrix.hstack(*[(beta.T * r[:, j]).T for j in range(4)]) for r in rsyz)
)
basis = n.nullspace()
h = sp.Matrix.hstack(*(col * lcm(*(v.q for v in col)) for col in basis))
assert h.shape == (12, 9) and n * h == sp.zeros(3, 9)
a = [h[3 * i : 3 * i + 3, :] for i in range(4)]
f = module(alg, [9, 3, 0], a, [])
z = module(alg, [0, 1, 1], [], [sp.Matrix([[1]]) for j in range(5)])
y = module(
    alg,
    [3, 1, 0],
    [sp.Matrix([row]) for row in [[1, -1, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]]],
    [],
)
tests = {}
for key, aa, bb in [
    ("X0", (1, 1, 0, 0), (1, 1, 0, 0, 0)),
    ("X1", (1, 1, 1, 0), (1, 1, 0, 0, 0)),
    ("L", (1, -1, 0, 0), (0, 0, 0, 0, 1)),
]:
    tests[key] = module(
        alg, [1, 1, 1], [sp.Matrix([[j]]) for j in aa], [sp.Matrix([[j]]) for j in bb]
    )
    collapse = sp.Matrix.vstack(*(sp.eye(3) * u for u in aa))
    print("incidence_det", key, (n * collapse).det())

# Build E with F as quotient and Z as submodule. The upper off-diagonal
# term at a_i is alpha_i; at b_j it is beta_j.
br = sp.Matrix.vstack(*(b.T * r for r in shape))
mixed = sp.Matrix.vstack(
    *(
        sum(
            (beta[j, :] * a[i] * r[j, i] for j in range(5) for i in range(4)),
            sp.zeros(1, 9),
        )
        for r in shape
    )
)
alpha = br.gauss_jordan_solve(-mixed)[0]
assert not alpha.free_symbols
ea = [sp.Matrix.vstack(alpha[i, :], a[i]) for i in range(4)]
eb = [sp.Matrix.hstack(sp.ones(1, 1), beta[j, :]) for j in range(5)]
# Clear denominators globally by a change of initial-vertex basis.
denom = lcm(*(u.q for mat in ea for u in mat))
extmod = module(alg, [9, 4, 1], [v * denom for v in ea], eb)
tests.update({"Y": y, "Z": z, "F": f, "E": extmod})
for s, t in [
    ("X0", "F"),
    ("X1", "F"),
    ("L", "F"),
    ("F", "Z"),
    ("Z", "F"),
    ("F", "F"),
    ("F", "Y"),
    ("Y", "F"),
    ("X0", "E"),
    ("X1", "E"),
    ("L", "E"),
    ("E", "E"),
]:
    print("ext", s, t, ext(tests[s], tests[t]))

if args.brick_action:
    # The special three-layer N only enters the new tests through its four
    # horizontal arrows. Use its basis before the optional QPA vertex rescaling.
    pencil_h = sp.Matrix([[2, 0, 1], [1, 0, 0], [0, 1, 0], [0, 0, 1]])
    pencil_f1 = sp.Matrix([[16, 0, 12], [8, 0, -4], [0, 8, 1], [0, 0, 8]]) / 16
    pencil_f2 = sp.Matrix([[2, 0, -1], [1, 0, 2], [0, 1, 1], [0, 0, 1]])
    arrows_n = []
    for i, ell_arrow in enumerate([1, -1, 0, 0]):
        matrix = sp.zeros(5, 4)
        matrix[0, 0] = ell_arrow
        for k, source in enumerate([pencil_f1, pencil_f2, pencil_h], 1):
            matrix[k, 1:] = source[i, :]
        arrows_n.append(matrix)

    # The following path and Hom equations are written
    # in the same non-transposed representation matrices as E and F above.
    sink_row = sp.Matrix([1, 0, 0, 0, -1])
    path_columns = [r.reshape(20, 1) for r in shape] + [
        (sink_row * sp.eye(4)[i, :]).reshape(20, 1) for i in range(4)
    ]
    path_matrix = sp.Matrix.hstack(*path_columns)
    path_minor = path_matrix[[0, 1, 2, 3, 4, 5, 7, 8, 9, 11, 19], :].det()
    plane_matrix = ea[0] - 2 * ea[1] - ea[3]
    plane_minor = plane_matrix[:, [0, 1, 2, 4]].det()

    def horizontal_minor(arrows_source, rows, columns):
        middle_dim, initial_dim = arrows_source[0].shape
        cochain_columns = []
        for u in range(3):
            for v in range(middle_dim):
                unknown = sp.eye(3)[:, u] * sp.eye(middle_dim)[v, :]
                equation = sum(
                    (n[:, 3 * i : 3 * i + 3] * unknown * arrows_source[i] for i in range(4)),
                    sp.zeros(3, initial_dim),
                )
                cochain_columns.append(equation.reshape(3 * initial_dim, 1))
        return sp.Matrix.hstack(*cochain_columns)[rows, columns].det()

    ef_minor = horizontal_minor(
        ea, [0, 1, 2, 3, 4, 5, 6, 7, 9, 10, 11], list(range(11))
    )
    nf_minor = horizontal_minor(
        arrows_n, [0, 1, 2, 3, 4, 5, 7, 8, 11], [0, 1, 2, 5, 6, 7, 8, 10, 11]
    )
    assert (path_minor, plane_minor, ef_minor, nf_minor) == (
        -4, 432, 357437214720, -sp.Rational(315, 2)
    )
    print("brick_action_minors", path_minor, plane_minor, ef_minor, nf_minor)


if args.selector_checks:
    # Each relation is flattened in the fixed arrow order b_j a_i.
    normal = sp.Matrix([[1, -1, -1, 0]])
    relation_columns = [relation.reshape(20, 1) for relation in shape]
    labels = [
        ([1, 0, 0, 0, 2], (-4, 4)),
        ([0, 1, 0, 0, 2], (24, -24)),
        ([2, -1, 0, 0, 2], (-96, 96)),
        ([2, -1, 1, 1, 2], (-96, 112)),
    ]
    for coefficients, expected in labels:
        label = sp.Matrix(coefficients)
        columns = relation_columns + [
            (label * sp.eye(4)[j, :]).reshape(20, 1) for j in range(4)
        ]
        leading = next(j for j, coefficient in enumerate(coefficients) if coefficient)
        normal_columns = [
            (sp.eye(5)[:, j] * normal).reshape(20, 1)
            for j in range(5)
            if j != leading
        ]
        for column_set, expected_minor in zip([columns, columns + normal_columns], expected):
            equations = sp.Matrix.hstack(*column_set)
            pivots = list(equations.T.rref()[1])
            assert len(pivots) == equations.cols
            determinant = equations[pivots, :].det()
            assert determinant == expected_minor
            print("selector_minor", coefficients, pivots, determinant)

    parameter = sp.Symbol("t")
    weights = [2, -1, 0, -parameter, parameter, 3 * parameter, 0]
    relation = sum((c * r for c, r in zip(weights, shape)), sp.zeros(5, 4))
    assert relation[4, :] == sp.zeros(1, 4)
    assert relation * sp.Matrix([1, 1, parameter, 0]) == sp.zeros(5, 1)
    assert relation[2, 2] == 6
    print("selector_yoneda_pairing", relation[2, 2])

    # Present Q from two source projectives by the three arrow columns.
    projectives = alg.indecomposable_projectives()
    source = qpa.MatrixModule.direct_sum([projectives[1]] * 3)
    target = qpa.MatrixModule.direct_sum([projectives[0]] * 2)
    middle = sp.Matrix([
        [0, 0, 0, 0, 0, 0, 0, 1],
        [1, -1, 0, 0, 1, 0, 0, 0],
        [0, 1, -1, 0, 0, 1, 0, 0],
    ])

    def exact_matrix(matrix):
        return sp.Matrix([[sp.Rational(str(value)) for value in row] for row in matrix])

    source_paths = sp.Matrix.vstack(*(exact_matrix(m) for m in source.arrow_matrices[4:]))
    target_paths = sp.Matrix.vstack(
        *(middle * exact_matrix(m) for m in target.arrow_matrices[4:])
    )
    terminal = source_paths.inv() * target_paths
    terminal_map = [
        [Fraction(int(value.p), int(value.q)) for value in row]
        for row in terminal.tolist()
    ]
    middle_map = [[int(value) for value in row] for row in middle.tolist()]
    presentation = source.homomorphism_to(target, [[[0, 0]], middle_map, terminal_map])
    quotient = presentation.cokernel()
    maps = quotient.hom_basis_to(tests["X1"])
    assert len(maps) == 1
    kernel = maps[0].kernel()
    dimensions = tuple(
        tuple(m.dimension_vector) for m in
        [presentation.kernel(), quotient, maps[0].image_module(), kernel]
    )
    assert dimensions == ((0, 0, 1), (2, 5, 12), (1, 1, 1), (1, 4, 11))
    equalities = (
        len(quotient.hom_basis_to(quotient)), len(kernel.hom_basis_to(kernel)),
        len(quotient.hom_basis_to(tests["L"])), quotient.ext1(tests["L"]).dimension,
    )
    assert equalities == (1, 1, 0, 0)
    print("selector_projective_presentation", dimensions, equalities)
