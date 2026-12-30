"""Check the determinantal quartic and the rational triangular examples over it."""

import hashlib
import json
import platform
import subprocess
from fractions import Fraction
from importlib.metadata import version
from pathlib import Path

import qpa
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/gorenstein-symmetry-counterexample/quartic-transfer.json"
PENCIL = [
    [[0, -1, 1, -1], [0, 0, -1, 0], [0, 0, 0, 1], [0, 0, -1, -1]],
    [[0, 0, 0, 0], [0, 0, -1, 0], [0, 0, 1, -1], [1, 0, 0, 0]],
    [[0, 1, 0, -1], [1, -1, 0, 0], [-1, -1, 0, -1], [1, 1, 0, -1]],
]


def quartic_geometry():
    assert (sp.Matrix(PENCIL[1]) + sp.Matrix(PENCIL[2])).det() == -8
    variables = sp.symbols("x y z")
    matrices = list(map(sp.Matrix, PENCIL))
    pencil = sum((w * m for w, m in zip(variables, matrices)), sp.zeros(4))
    equation = sp.Poly(pencil.det(method="domain-ge"), *variables)
    assert equation.total_degree() == 4
    for coordinate in variables:
        others = [v for v in variables if v != coordinate]
        partials = [equation.as_expr().diff(v).subs(coordinate, 1) for v in variables]
        assert sp.groebner(partials, *others, domain=sp.QQ).contains(sp.S.One)

    first_column = sp.Matrix.vstack(*(m[:, 0].T for m in matrices))
    s, t = sp.symbols("s t")
    u, v = first_column.nullspace()
    relation = s * u + t * v
    restricted = sp.Matrix.hstack(*((relation.T * m).T for m in matrices))
    binary = restricted[1:, :].det()
    assert sp.expand(binary + t * (s - t) * (s - 2 * t)) == 0
    return str(equation.as_expr()), str(sp.factor(binary))


def quartic_algebra():
    field = qpa.Field.rational()
    arrows = [("1", "2", f"a{j}") for j in range(4)] + [("2", "3", f"b{j}") for j in range(3)]
    path = qpa.PathAlgebra(field, qpa.Quiver(["1", "2", "3"], arrows))
    relations = []
    for i in range(4):
        terms = []
        for b, matrix in enumerate(PENCIL):
            for a, coefficient in enumerate(matrix[i]):
                if coefficient:
                    product = path.generator(f"a{a}") * path.generator(f"b{b}")
                    terms.append(product.scale_left(field.element(coefficient)))
        relations.append(sum(terms[1:], terms[0]))
    return path.quotient(relations)


def thin(algebra, first, second):
    matrices = [(f"a{j}", [[a]]) for j, a in enumerate(first) if a]
    matrices.extend((f"b{j}", [[b]]) for j, b in enumerate(second) if b)
    return algebra.module_from_matrices([1, 1, 1], matrices)


def ext(source, target):
    return [source.hom_dimension_to(target), source.ext1_dimension(target),
            source.nth_syzygy(1).ext1_dimension(target)]


def shifted_serre_module(point):
    resolution = point.projective_resolution()
    assert resolution.object(3).is_zero
    first = resolution.differential(1).nakayama()
    second = resolution.differential(2).nakayama()
    assert second.compose(first).is_zero and first.cokernel().is_zero
    assert second.image_module().dimension_vector == first.kernel().dimension_vector
    return second.kernel()


def quartic_section(algebra):
    resolution = algebra.simple_modules()[0].projective_resolution()
    first, second = resolution.differential(1), resolution.differential(2)
    e0, e1, e2, e3 = second.source.basis_elements()
    hyperplane = second.source.subrepresentation_inclusion(
        [e1, e2, e3.subtract(e0.scale_left(algebra.field.element(2)))])
    left = hyperplane.compose(second).nakayama()
    right = first.nakayama()
    assert left.compose(right).is_zero and right.cokernel().is_zero
    assert left.image_module().dimension_vector == right.kernel().dimension_vector
    result = left.kernel()
    assert result.dimension_vector == [9, 5, 3]
    return result


def containing_brick(algebra, y):
    # The source is three copies of Q^10 followed by Q^4. Rows act on the right.
    def projection(block):
        return [[int(row == 10 * block + col) for col in range(10)] for row in range(34)]

    first = sp.diag(*range(1, 11))
    second = sp.eye(10)
    for i in range(4):
        second[6 + i, i] = 1
    third = sp.zeros(10)
    third[0, 1] = 1
    for j in range(2, 6):
        third[j, j - 1] = 1
    remaining = sp.Matrix.vstack(first, second, third, sp.eye(10)[6:, :])
    module = algebra.module_from_matrices([34, 10, 0], [
        (f"a{arrow}", projection(block)) for block, arrow in enumerate((0, 1, 3))
    ] + [("a2", [list(map(int, row)) for row in remaining.tolist()])])
    inclusion = y.homomorphism_to(module, [
        [[int(col == 10 * (row // 2) + row % 2) for col in range(34)] for row in range(6)],
        [[int(col == row) for col in range(10)] for row in range(2)], [[0]]])
    assert inclusion.is_injective and module.hom_dimension_to(module) == 1


def smaller_inclusion(algebra, y, point):
    matrices = []
    projections = (0, 1, 3)
    for arrow in range(4):
        rows = [[0] * 5 for _ in range(10)]
        if arrow in projections:
            block = projections.index(arrow)
            for j in range(2):
                rows[2 * block + j][j] = 1
        else:
            for j, row in enumerate(((1, 0), (0, 2), (1, 0), (0, 1), (0, 1), (0, 0))):
                rows[j][:2] = row
        if arrow in (0, 1):
            for j in range(3):
                rows[6 + arrow + j][2 + j] = 1
        if arrow == 3:
            rows[9][0] = 1
        matrices.append((f"a{arrow}", rows))
    module = algebra.module_from_matrices([10, 5, 0], matrices)
    injection = y.homomorphism_to(module, [
        [[int(i == j) for j in range(10)] for i in range(6)],
        [[int(i == j) for j in range(5)] for i in range(2)], [[0]]])
    assert injection.is_injective and module.hom_dimension_to(module) == 1
    assert ext(point, module) == [1, 6, 0] and module.hom_dimension_to(point) == 0
    extension = point.ext1(module)
    syzygy = extension.syzygy_inclusion
    projections = qpa.MatrixModule.direct_sum([syzygy.source] * 2).direct_sum_projections()
    inclusions = qpa.MatrixModule.direct_sum([syzygy.range] * 2).direct_sum_inclusions()
    left, right = (p.compose(syzygy).compose(i) for p, i in zip(projections, inclusions))
    first, second = (p.compose(f) for p, f in zip(projections, extension.basis[:2]))
    embedding, _ = left.add(right).push_out_with(first.add(second))
    assert embedding.is_injective and embedding.range.dimension_vector == [12, 7, 2]
    assert embedding.cokernel().isomorphic_to(qpa.MatrixModule.direct_sum([point, point]))
    assert embedding.range.hom_dimension_to(embedding.range) == 3


def check_quartic_modules(algebra):
    assert int(algebra.dimension()) == 18
    assert all(x.projective_resolution().object(3).is_zero for x in algebra.simple_modules())
    points = {
        "F": thin(algebra, [1, 0, 0, 0], [1, 0, 0]),
        "V": thin(algebra, [0, 1, 0, 0], [0, 1, 0]),
        "M": thin(algebra, [0, 0, 1, 0], [0, 0, 1]),
        "B": thin(algebra, [0, 0, 0, 1], [-1, -2, 1]),
        "Bprime": thin(algebra, [0, 1, Fraction(1, 3), 1], [0, -3, 1]),
        "P": thin(algebra, [1, 0, -1, 0], [0, 1, -1]),
    }
    extension = points["F"].ext1(points["V"])
    assert extension.dimension == 1
    pushout = extension.syzygy_inclusion.push_out_with(extension.basis[0])
    points["Q"] = pushout[0].range
    assert points["Q"].dimension_vector == [2, 2, 2]
    pairs = {
        ("F", "F"): [1, 1, 0], ("V", "V"): [1, 1, 0],
        ("F", "V"): [0, 1, 1], ("V", "F"): [0, 0, 0],
        ("F", "Q"): [0, 0, 0], ("Q", "V"): [0, 0, 0],
        ("F", "M"): [0, 0, 0], ("M", "F"): [0, 0, 0],
        ("V", "M"): [0, 0, 0], ("M", "V"): [0, 0, 0],
        ("F", "B"): [0, 1, 1], ("F", "Bprime"): [0, 1, 1],
    }
    groups = {}
    for (source, target), expected in pairs.items():
        groups[source + "," + target] = ext(points[source], points[target])
        assert groups[source + "," + target] == expected
    for i, (projective, multiplicity) in enumerate(zip(algebra.indecomposable_projectives(), (5, 3, 2)), 1):
        for name in ("F", "V"):
            groups[f"{name},P{i}"] = ext(points[name], projective)
            assert groups[f"{name},P{i}"] == [0, 0, multiplicity]
    for name in ("F", "V", "M"):
        shifted = shifted_serre_module(points[name])
        assert shifted.dimension_vector == [5, 3, 2]
        if name == "V":
            assert [shifted.hom_dimension_to(simple) for simple in algebra.simple_modules()] == [5, 0, 0]
        for target in ("F", "V", "M"):
            groups["N_" + name + "," + target] = ext(shifted, points[target])
            assert groups["N_" + name + "," + target] == [0, 0, 1]
        if name in ("F", "V"):
            projectives = algebra.indecomposable_projectives()
            for i, (projective, multiplicity) in enumerate(zip(projectives, (41, 22, 13)), 1):
                groups[f"N_{name},P{i}"] = ext(shifted, projective)
                assert groups[f"N_{name},P{i}"] == [0, 0, multiplicity]
    # The three projection arrows of Y and the two matrices in its fourth
    # arrow are written in right-row convention.
    y = algebra.module_from_matrices([6, 2, 0], [
        (f"a{arrow}", [[int(i == 2 * block + j) for j in range(2)] for i in range(6)])
        for block, arrow in enumerate((0, 1, 3))
    ] + [("a2", [[1, 0], [0, 2], [1, 0], [0, 1], [0, 1], [0, 0]])])
    for name in ("M", "V"):
        for target, module in (("Y", y), ("Bprime", points["Bprime"])):
            groups[name + "," + target] = ext(points[name], module)
            assert groups[name + "," + target] == [0, 0, 0]
    groups["Y,Y"] = ext(y, y)
    assert groups["Y,Y"] == [1, 9, 0]
    groups["Y,Bprime"] = ext(y, points["Bprime"])
    groups["Bprime,Y"] = ext(points["Bprime"], y)
    groups["Bprime,Bprime"] = ext(points["Bprime"], points["Bprime"])
    assert groups["Y,Bprime"] == [0, 0, 2] and groups["Bprime,Y"] == [0, 0, 0]
    assert groups["Bprime,Bprime"] == [1, 1, 0]
    small = algebra.module_from_matrices([3, 1, 0], [
        (f"a{j}", [[int(i == block)] for i in range(3)])
        for j, block in enumerate((0, 1, 1, 2))])
    groups["M,Y1"] = ext(points["M"], small)
    assert groups["M,Y1"] == [0, 0, 0]
    section = quartic_section(algebra)
    injective = algebra.indecomposable_injectives()[1]
    for name in ("F", "V", "M", "Bprime", "I2"):
        module = injective if name == "I2" else points[name]
        groups[name + ",Wprime"] = ext(module, section)
        groups["Wprime," + name] = ext(section, module)
        assert groups[name + ",Wprime"] == [0, 0, 0]
        assert groups["Wprime," + name] == ([5, 0, 0] if name == "I2" else [0, 0, 2])
    groups["Wprime,Wprime"] = ext(section, section)
    assert groups["Wprime,Wprime"] == [1, 3, 0]
    groups["Y,Wprime"] = ext(y, section)
    groups["Wprime,Y"] = ext(section, y)
    assert groups["Y,Wprime"] == [0, 2, 0] and groups["Wprime,Y"] == [0, 8, 0]
    for name in ("F", "M"):
        groups[name + ",I2"] = ext(points[name], injective)
        assert groups[name + ",I2"] == [1, 0, 0]
    for source in ("F", "V", "Bprime"):
        for target in ("F", "V", "Bprime"):
            assert points[source].hom_dimension_to(points[target]) == int(source == target)
    new_quotient = shifted_serre_module(points["P"])
    assert new_quotient.dimension_vector == [5, 3, 2]
    for name in ("F", "V", "M"):
        for key, source, target in ((name + ",P", points[name], points["P"]),
                                    ("P," + name, points["P"], points[name]),
                                    ("N_" + name + ",N_P", shifted_serre_module(points[name]), new_quotient)):
            groups[key] = ext(source, target)
            assert groups[key] == [0, 0, 0]
    groups["N_P,N_P"] = ext(new_quotient, new_quotient)
    assert groups["N_P,N_P"] == [1, 1, 0]
    affine_rows = [(f"a{i}", [[int(j == coordinate)] for j in range(3)])
                   for i, coordinate in enumerate((0, 0, 1, 2))]
    receiver = algebra.module_from_matrices([3, 1, 0], affine_rows)
    for name in ("F", "V"):
        groups[name + ",receiver_310"] = ext(points[name], receiver)
        assert groups[name + ",receiver_310"] == [0, 0, 0]
        twice = shifted_serre_module(shifted_serre_module(points[name]))
        assert twice.dimension_vector == [41, 22, 13]
        groups["N2_" + name + ",M"] = ext(twice, points["M"])
        groups["N2_" + name + ",receiver_310"] = ext(twice, receiver)
        assert groups["N2_" + name + ",M"] == [0, 0, 10]
        assert groups["N2_" + name + ",receiver_310"] == [0, 19, 0]
    assert shifted_serre_module(receiver).dimension_vector == [31, 16, 9]
    groups["serre_shifted_receiver_310"] = [31, 16, 9]
    containing_brick(algebra, y)
    smaller_inclusion(algebra, y, points["F"])
    return groups


def affine_factor():
    arrows = [("1", "2", "a"), ("2", "3", "b"), ("1", "3", "c")]
    path = qpa.PathAlgebra(qpa.Field.rational(), qpa.Quiver(["1", "2", "3"], arrows))
    algebra = path.quotient([])
    assert int(algebra.dimension()) == 7
    simple1, e, _ = algebra.simple_modules()
    eprime = algebra.module_from_matrices([1, 0, 1], [("c", [[1]])])
    regular = algebra.module_from_matrices([1, 1, 1], [(arrow, [[1]]) for arrow in "abc"])
    for source, target in ((e, eprime), (eprime, e), (regular, regular)):
        resolution = source.projective_resolution()
        assert resolution.object(2).is_zero
        differential = resolution.differential(1).nakayama()
        assert differential.cokernel().is_zero and differential.kernel().isomorphic_to(target)
    for source in (e, eprime):
        assert ext(source, regular) == ext(regular, source) == [0, 0, 0]
    assert ext(e, e) == [1, 0, 0] and ext(regular, regular) == [1, 1, 0]
    projective1, projective2, projective3 = algebra.indecomposable_projectives()
    identified = algebra.module_from_matrices([1, 2, 2], [
        ("a", [[1, 0]]), ("b", [[1, 0], [0, 1]]), ("c", [[0, 1]])])
    tilting_pairs = [(projective1, projective3), (identified, projective2)]
    for pair, perpendicular in zip(tilting_pairs, (e, eprime)):
        assert [[ext(source, target) for target in pair] for source in pair] == [
            [[1, 0, 0], [0, 0, 0]], [[2, 0, 0], [1, 0, 0]]]
        for source in pair:
            assert ext(source, regular) == [1, 0, 0] and ext(source, perpendicular) == [0, 0, 0]
    assert ext(projective1, e) == [0, 0, 0]
    assert ext(e, simple1) == [0, 0, 0] and ext(e, projective1) == [0, 1, 0]
    assert ext(e, projective3) == [0, 1, 0]
    from_source = projective1.hom_basis_to(eprime)[0]
    from_sink = projective3.hom_basis_to(eprime)[0]
    assert from_source.is_surjective and from_source.kernel().isomorphic_to(projective2)
    assert from_sink.is_injective and from_sink.cokernel().isomorphic_to(simple1)
    assert ext(simple1, regular) == [0, 1, 0] and ext(projective3, regular) == [1, 0, 0]
    assert ext(e, projective2) == [0, 0, 0] and ext(eprime, projective2) == [0, 1, 0]
    assert ext(eprime, simple1) == [1, 0, 0]
    nonsplit = algebra.module_from_matrices([1, 1, 1], [(arrow, [[1]]) for arrow in ("a", "c")])
    projection = nonsplit.hom_basis_to(eprime)[0]
    assert projection.is_surjective and projection.kernel().isomorphic_to(e)
    assert eprime.hom_dimension_to(nonsplit) == 0 and ext(nonsplit, regular) == [0, 0, 0]
    assert ext(projective1, simple1) == ext(simple1, simple1) == [1, 0, 0]
    i1, _, i3 = algebra.indecomposable_injectives()
    assert ext(i1, e) == ext(i3, e) == [0, 1, 0]
    translates = []
    receiver = i1
    for _ in range(5):
        differential = receiver.projective_resolution().differential(1).nakayama()
        assert differential.cokernel().is_zero
        receiver = differential.kernel()
        translates.append(receiver.dimension_vector)
    assert translates == [[2, 2, 1], [4, 3, 3], [5, 5, 4], [7, 6, 6], [8, 8, 7]]
    assert ext(regular, receiver) == [1, 0, 0] and ext(receiver, receiver) == [1, 0, 0]
    assert ext(i1, receiver) == [0, 7, 0] and ext(i3, receiver) == [0, 6, 0]
    assert ext(i3, i1) == [2, 0, 0] and ext(i1, i3) == [0, 0, 0]
    extension = i1.ext1(receiver)
    inclusion, _ = extension.syzygy_inclusion.push_out_with(extension.basis[0])
    assert inclusion.is_injective and inclusion.source == receiver
    from_third = i3.ext1(receiver)
    pushed = i3.ext1(inclusion.range)
    coordinates = pushed.coefficients(from_third.basis[1].compose(inclusion))
    assert coordinates is not None and any(not scalar.is_zero for scalar in coordinates)
    other = i3
    for _ in range(3):
        differential = other.projective_resolution().differential(1).nakayama()
        assert differential.cokernel().is_zero
        other = differential.kernel()
    assert other.dimension_vector == [6, 6, 5] and ext(regular, other) == [1, 0, 0]
    assert ext(i1, other) == [0, 5, 0] and ext(i3, other) == [0, 4, 0]
    assert ext(receiver, other) == [3, 0, 0] and ext(other, receiver) == [0, 1, 0]
    assert ext(other, other) == [1, 0, 0]
    return sp.Matrix(algebra.cartan_matrix()).T, {
        "tau_iterates_of_I1": translates, "ext1_from_I1_I3": [7, 6],
        "ext_from_I1_I3_to_E": [ext(i1, e), ext(i3, e)],
        "tau_cubed_I3": other.dimension_vector, "ext1_from_I1_I3_to_tau_cubed_I3": [5, 4],
        "eta1_eta3_basis_indices_zero_based": [0, 1],
        "eta3_coordinates_after_pushout": [str(value) for value in coordinates]}


def cyclic_polynomial(matrix, vector, variable):
    columns = [vector]
    basis = vector
    while True:
        following = matrix * columns[-1]
        enlarged = basis.row_join(following)
        if enlarged.rank() == len(columns):
            coordinates, _ = basis.gauss_jordan_solve(following)
            return sp.Poly(variable ** len(columns) - sum(c * variable ** j
                           for j, c in enumerate(coordinates)), variable)
        columns.append(following)
        basis = enlarged


def integral_kernel(matrix):
    domain = DomainMatrix.from_Matrix(matrix).convert_to(sp.ZZ)
    _, _, right = smith_normal_decomp(domain)
    return right.to_Matrix()[:, matrix.rank():]


def cubic_units():
    # Certify the BNF and check our two specified units in PARI's own basis.
    commands = """f=x^3-10*x^2+12*x-1; b=bnfinit(f,1);
u=bnfisunit(b,Mod(x,f)); v=bnfisunit(b,Mod(-8*x^2+105*x-122,f));
print([version(),polisirreducible(f),b.index,b.tu[1],bnfcertify(b),abs(u[1]*v[2]-u[2]*v[1])])
"""
    result = subprocess.run(["gp", "-fq"], input=commands, text=True, capture_output=True, check=True)
    gp_version, *checks = json.loads(result.stdout)
    assert checks == [1, 1, 2, 1, 1], (checks, result.stderr)
    residues = sorted({(sign * 5**exponent) % 24 for sign in (1, -1) for exponent in (0, 1)})
    values = sorted({(-11 * unit) % 24 for unit in residues})
    assert not {1, 23}.intersection(values)
    return {"pari_gp": gp_version, "bnfcertify": 1, "unit_residues": residues, "gluing_residues": values}


def one_coefficient_lattice(action, serre_inverse):
    tensor = sp.kronecker_product
    pi = tensor(sp.eye(3), sp.Matrix([[-1, 0, 1]])).row_join(sp.zeros(3, 2))
    g = -serre_inverse
    assert pi * action == g * pi
    middle, delta = sp.eye(3)[:, 1], sp.ones(3, 1)
    h, l = sp.eye(11)[:, 9], sp.eye(11)[:, 10]
    w = tensor(delta, middle).col_join(sp.zeros(2, 1))
    initial = sp.Matrix.hstack(*(action**i * vec for vec in (h, l, w) for i in range(11)))
    assert initial.rank() == 8 and (pi * initial).is_zero_matrix
    smith = {}
    cases = {"line": g + sp.eye(3), "plane": g**2 + 9 * g + sp.eye(3), "full": sp.zeros(3)}
    for case, test in cases.items():
        basis = integral_kernel(test * pi)
        restricted, _ = basis.gauss_jordan_solve(action * basis)
        diagonal = smith_normal_form(restricted + sp.eye(basis.cols), domain=sp.ZZ).diagonal()
        smith[case] = list(map(int, diagonal))
    assert [v[-2:] for v in smith.values()] == [[287, 0], [7, 0], [287, 0]]

    old_basis = sp.Matrix.hstack(*(tensor(x, y) for y in (delta, middle) for x in sp.eye(3).columnspace()))
    balanced, _ = old_basis.gauss_jordan_solve(action[:9, :9] * old_basis)
    b, d = balanced[:3, :3], balanced[3:, 3:]
    assert b == balanced[:3, 3:] == g and balanced[3:, :3] == sp.zeros(3)
    full_kernel = integral_kernel(pi)
    kernel_action, _ = full_kernel.gauss_jordan_solve(action * full_kernel)
    assert kernel_action.trace() == 0 and g.charpoly().all_coeffs() == [1, 10, 10, 1]
    assert d.charpoly().all_coeffs() == [1, -10, 12, -1] and balanced.det() in (1, -1)
    assert sp.Matrix.hstack(delta, d * delta, d**2 * delta).det() == 1
    functional = sp.Matrix([[-3, 8, -4]])
    gluing = sp.Matrix([[29, -78, 38]])
    assert functional * b == -functional
    polynomial = balanced**3 - 10 * balanced**2 + 12 * balanced - sp.eye(6)
    assert functional * polynomial[:3, :] == (-24 * functional).row_join(gluing)
    assert all(v % 24 == 0 for v in gluing * (d + sp.eye(3)))
    assert (gluing * delta)[0] == -11
    return {"smith_diagonals": smith, "balanced_cubic_block": d.tolist(),
            "trace_on_kernel_of_defect": int(kernel_action.trace()),
            "characteristic_on_quotient_descending": list(map(int, g.charpoly().all_coeffs())),
            **cubic_units()}


def simultaneous_sources(base, k1, k2, cartan_c, cartan_d):
    tensor = sp.kronecker_product
    cartan = tensor(cartan_c, cartan_d)
    euler = cartan.inv().T
    point = sp.ones(3, 1)
    small = sp.Matrix([3, 1, 0])
    first, _, last = sp.eye(3).columnspace()
    k = k2[:9, :]
    orbit = sp.Matrix.hstack(*(base**j * k for j in range(9)))
    assert orbit.det(method="domain-ge") % 2 == 1 and all(v % 2 == 0 for v in k1)
    unique = orbit.inv()[-1, :] * base**9
    assert all(sp.denom(x) % 2 == 1 for x in unique)
    parity = (unique * cartan.T).applyfunc(lambda x: sp.numer(x) % 2)
    assert parity.T == tensor(sp.eye(3)[:, 1], cartan_d[:, 1])

    # Coinduction from each of these old injectives adds one dimension at l.
    # The remaining ordinary summands supply the specified effective parity.
    injectives = [(0, 0), (0, 1), (2, 0)]
    effective = sum((tensor(cartan_c.T[:, i], cartan_d.T[:, j]) - tensor(point, point)
                     for i, j in injectives), sp.zeros(9, 1))
    effective += tensor(first, first + last) + tensor(point + small, cartan_d[:, 1])
    assert all(v % 2 == 0 for v in effective - parity.T)

    extra1 = tensor(4 * point + small, cartan_d[:, 1])
    extra2 = tensor(sp.Matrix([36, 27, 21]), first + last) + tensor(30 * point + 18 * small, cartan_d[:, 1])
    changed = base - (k1[:9, :] * extra1.T + k2[:9, :] * extra2.T) * euler
    polynomial = list(map(int, changed.charpoly().all_coeffs()))
    assert polynomial == [1, 0, 0, -1535, 3192, 3147, -1172, -2014, 0, 0]
    cyclic = cyclic_polynomial(changed, tensor(point, point), sp.Symbol("t"))
    assert list(cyclic.all_coeffs()) == polynomial[:-1]
    size1, size2 = 24 + int(sum(extra1)), 1 + int(sum(extra2))
    dimension = 332 + 2 * (size1 * (size1 + 8) + size2 * (size2 + 17))
    assert dimension == 510360 and changed.rank() == 8 and (changed**2).rank() == 7
    return {"effective_source_difference_parity": list(map(int, parity)),
            "odd_source_example_injective_pairs_one_based": [[i + 1, j + 1] for i, j in injectives],
            "dimension_510360": {"old_characteristic_descending": polynomial,
            "old_cyclic_polynomial_of_radical_descending": list(map(int, cyclic.all_coeffs())),
            "old_rank_and_square_rank": [8, 7], "kernel_sizes": [size1, size2]}}


def two_coefficient_examples(action, euler, cartan_c, cartan_d):
    tensor = sp.kronecker_product
    p = sp.ones(3, 1)
    first, _, last = sp.eye(3).columnspace()
    old = action[:9, :9]
    old_cartan = tensor(cartan_c, cartan_d)
    quotients = sp.Matrix.hstack(tensor(p, first), tensor(p, last))
    successive = [old**(-j) * quotients for j in range(1, 6)]
    basis = sp.Matrix.hstack(*successive[:4], successive[4] * sp.Matrix([-1, -4]))
    assert basis.det(method="domain-ge") == 1
    functionals = basis.inv()[:2, :]
    effective = functionals * old_cartan.T

    modified = action
    source_sizes = []
    total_dimension = 332
    for i in range(2):
        quotient = quotients[:, i]
        terminal_size = max(0, *list(quotient - effective[i, :].T))
        old_source = effective[i, :].T + terminal_size * sp.ones(9, 1)
        assert all(v >= 0 for v in old_source - quotient)
        source = old_source.col_join(sp.Matrix([0, terminal_size]))
        kernel_size = int(sum(source) - sum(quotient))
        modified -= quotient.col_join(sp.zeros(2, 1)) * source.T * euler
        source_sizes.append([int(terminal_size), kernel_size])
        total_dimension += 2 * kernel_size * (kernel_size + int(sum(quotient)))
    assert modified[:9, :9] == old - quotients * functionals
    powers = [int((modified**j).rank()) for j in range(1, 8)]
    assert powers[-1] == 0 and powers[3] > 0
    assert max((functionals * quotients).diagonal()) > 1

    # Use Y and W=Y plus three copies of the third rational Ext-neighbor.
    y = sp.Matrix([6, 2, 0])
    w = y + 3 * p
    k1 = tensor(y, first).col_join(sp.zeros(2, 1))
    k2 = tensor(w, last).col_join(sp.zeros(2, 1))
    z1 = tensor(y, cartan_d[:, 0]).col_join(sp.zeros(2, 1))
    z2 = k2 + sp.eye(11)[:, 9]
    assert ((z1.T * euler * k1)[0], (z2.T * euler * k2)[0]) == (-8, -2)
    compatible = action - (k1 * z1.T + k2 * z2.T) * euler
    generators = sp.Matrix.hstack(k1[:9, :], k2[:9, :])
    orbit = sp.Matrix.hstack(*(old**j * generators for j in range(9)))
    assert list(smith_normal_form(orbit, domain=sp.ZZ).diagonal()) == [1] * 9
    eight_steps = list(smith_normal_form(orbit[:, :16], domain=sp.ZZ).diagonal())
    assert eight_steps == [1] * 8 + [2]
    assert compatible.trace() == 0 and compatible[:9, :9].det() == -13
    forced = []
    for variable, fixed, source in ((k1, k2, z2), (k2, k1, z1)):
        partly_corrected = (action - fixed * source.T * euler)[:9, :9]
        k = variable[:9, :]
        orbit_one = sp.Matrix.hstack(*(partly_corrected**j * k for j in range(9)))
        row = orbit_one.inv()[-1, :] * partly_corrected**9
        assert not row[0].is_Integer and (partly_corrected - k * row)**9 == sp.zeros(9)
        forced.append(str(row[0]))
    size = 332 + 2 * (24 * (24 + 8) + 1 * (1 + 17))
    assert size == 1904
    return {"nilpotent_extension": {"dimension": total_dimension, "source_l_and_kernel": source_sizes,
            "effective_sources": effective.tolist(), "ranks": powers,
            "self_euler_pairings": list((functionals * quotients).diagonal())},
            "dimension_1904": {"full_old_lattice_index": 1, "trace": 0, "old_determinant": -13,
            "index_through_first_eight_pairs": 2, "first_entries_changing_one_source": forced},
            **simultaneous_sources(compatible[:9, :9], k1, k2, cartan_c, cartan_d)}


def two_quotients_at_one(action, cartan_c, cartan_d):
    tensor = sp.kronecker_product
    old = action[:9, :9]
    cartan = tensor(cartan_c, cartan_d)
    euler = cartan.inv().T
    point = sp.ones(3, 1)
    e1, e2, e3 = sp.eye(3).columnspace()
    y = sp.Matrix([6, 2, 0])
    k1 = tensor(y, e1)
    k2 = tensor(y + 3 * point, e1)
    i2 = cartan_c.T[:, 1]
    radical = tensor(point, point)
    terminal_test = cartan.T * cartan.inv() * radical

    def residue(matrix, modulus):
        return matrix.applyfunc(lambda v: v % modulus)

    # At each prime only one quotient direction remains. Its orbit is cyclic.
    modular = {}
    for prime, quotient in ((2, k2), (3, k1)):
        orbit = sp.Matrix.hstack(*(old**j * quotient for j in range(9)))
        row = residue(orbit.inv_mod(prime)[-1, :] * old**9, prime)
        assert residue((old - quotient * row)**9, prime).is_zero_matrix
        effective = residue(cartan * row.T, prime)
        modular[str(prime)] = {"row": list(map(int, row)), "effective": list(map(int, effective)),
                               "source_dimension": int((row * terminal_test)[0] % prime)}
    assert modular["2"]["effective"] == list(map(int, residue(k2 + tensor(e2, e3), 2)))
    assert modular["3"]["effective"] == [0, 2, 0, 1, 0, 0, 2, 0, 2]
    assert [modular[p]["source_dimension"] for p in ("2", "3")] == [1, 0]
    replacement = tensor(sp.Matrix([5, 3, 2]), e1)
    orbit = sp.Matrix.hstack(*(old**j * replacement for j in range(9)))
    row = residue(orbit.inv_mod(5)[-1, :] * old**9, 5)
    assert residue((old - replacement * row)**9, 5).is_zero_matrix
    assert (row * terminal_test)[0] % 5 == 1

    cases = (
        (1, [8, 8, 7], [3, 1, 1], [34, 10, 0], sp.zeros(3, 1), 43684,
         [1, 0, 352, 6082, 24916, 1780, -72418, -44442, -186, 0]),
        (3, [22, 22, 19], [5, 1, 1], [12, 7, 2], point, 243236,
         [1, 0, 36, 2544, -4206, 11364, -18624, 62220, 36156, 2454]),
    )
    examples = {}
    for n, receiver, top, middle, end, dimension, expected in cases:
        second_kernel = tensor(i2, sp.Matrix(receiver)) + tensor(point, sp.Matrix(top))
        z2 = k2 + second_kernel - n * radical
        z1 = k1 + tensor(sp.Matrix(middle), e2) + tensor(end, e3)
        h1, h2 = int(sum(z1 - k1)), int(sum(second_kernel) + n)
        assert dimension == 332 + 2 * (h1 * (h1 + 8) + h2 * (h2 + 17))
        assert [(z.T * euler * terminal_test)[0] for z in (z1, z2)] == [0, n]
        partial = old - k2 * z2.T * euler
        modified = partial - k1 * z1.T * euler
        coefficients = list(map(int, modified.charpoly().all_coeffs()))
        assert coefficients == expected
        cyclic = cyclic_polynomial(modified, radical - n * k2, sp.Symbol("t"))
        assert list(cyclic.all_coeffs()) == (expected[:-1] if n == 1 else expected)
        modulus = 2 if n == 1 else 6
        assert residue(modified**9, modulus).is_zero_matrix
        orbit = sp.Matrix.hstack(*(partial**j * k1 for j in range(9)))
        forced = orbit.inv()[-1, :] * partial**9
        assert not forced[0].is_Integer and (partial - k1 * forced)**9 == sp.zeros(9)
        examples[str(dimension)] = {"source_dimension_at_l": n, "kernel_sizes": [h1, h2],
            "old_characteristic_descending": coefficients,
            "cyclic_polynomial_of_first_adjoint_descending": list(map(int, cyclic.all_coeffs())),
            "modulus_dividing_ninth_power": modulus, "forced_first_functional_entry": str(forced[0])}
    return {"single_direction_residues": modular, "examples": examples,
            "serre_point_with_first_vector_15_5_0": {"single_direction_row_mod_5": list(map(int, row)),
                                                     "terminal_dimension_mod_5": 1}}


def coupled_arrow_examples(action, cartan, cartan_c, radical, sink, terminal):
    euler = cartan.inv().T
    middle = sp.eye(3)[:, 1]
    zero = sp.zeros(11, 1)
    old_radical = radical.col_join(sp.zeros(2, 1))
    cases = [
        (438, [8], False, False), (1824, [8], False, True),
        (436, [8], True, False), (1800, [8], True, True),
        (410, [2, 6], True, False), (982, [2, 6], True, True),
    ]
    examples = {}
    expected = {
        438: (9, -2), 1824: (10, -2), 436: (10, -36),
        1800: (10, -57), 410: (9, -864), 982: (9, -1441),
    }
    for dimension, vertices, truncated, nonsplit in cases:
        revised = action
        size = 332
        for vertex in vertices:
            quotient_a = cartan.T[:, vertex] - (terminal if truncated else zero)
            quotient_c = cartan[:, vertex]
            kernel_a = (sp.kronecker_product(cartan_c.T[:, vertex // 3], middle)
                        .col_join(sp.zeros(2, 1)) if nonsplit else sink)
            source_a, source_c = quotient_a + kernel_a, quotient_c + kernel_a + sink
            revised = revised - (quotient_a * (source_a - source_c).T
                                 + quotient_c * source_c.T) * euler
            a = int(sum(kernel_a))
            size += 2 * (a*a + a + 1 + a*sum(quotient_a) + sum(quotient_c))
        assert size == dimension
        assert all(revised * cartan.T[:, i] == zero for i in vertices)
        if truncated:
            assert revised * terminal == old_radical
            assert all(revised * (cartan.T[:, i] - terminal) == -old_radical for i in vertices)
        polynomial = cyclic_polynomial(revised, terminal, sp.Symbol("t"))
        coefficients = list(map(int, polynomial.all_coeffs()))
        assert (polynomial.degree(), next(x for x in reversed(coefficients) if x)) == expected[dimension]
        examples[str(dimension)] = {"vertices_zero_based": vertices,
            "truncated": truncated, "nonsplit_source": nonsplit,
            "cyclic_polynomial_of_terminal_descending": coefficients}

    old = action[:9, :9]
    assert old.det() == 1 and action[9:, :9].is_zero_matrix
    w = sp.kronecker_product(sp.ones(3, 1), middle)
    orders = {}
    vertices = [0, 2, 3, 5, 6, 8]
    for chosen in [(i,) for i in vertices] + [(2, 6)]:
        generators = [matrix[:9, i] for i in chosen for matrix in (cartan.T, cartan)]
        columns = sp.Matrix.hstack(*(old**j * v for v in generators for j in range(9)))
        basis = hermite_normal_form(columns)
        assert basis.shape == (9, 9)
        order = int(sp.ilcm(*(sp.denom(x) for x in basis.inv() * w)))
        orders[",".join(map(str, chosen))] = order
        if chosen == (2, 6):
            assert basis == sp.eye(9)
    assert list(orders.values()) == [211332, 211332, 210532, 210532, 1404892, 1404892, 1]
    endpoint = sp.kronecker_product(cartan_c[:, 2], sp.Matrix([1, 0, 1])).col_join(sp.zeros(2, 1))
    projective = cartan[:, 8]
    repaired = {}
    assert 332 + 2 * (3 + sum(endpoint + projective)) == 344
    ordinary_kernel = sp.kronecker_product(cartan_c[:, 2], middle).col_join(sp.zeros(2, 1))
    for name, kernel, low in (("split", sink, 8), ("nonsplit", ordinary_kernel, -2)):
        source1, source2 = endpoint + kernel, projective + kernel + sink
        changed = action - (endpoint * (source1 - source2).T + projective * source2.T) * euler
        assert changed * cartan.T[:, 8] == zero and changed * terminal == old_radical
        coefficients = list(map(int, cyclic_polynomial(changed, terminal, sp.Symbol("t")).all_coeffs()))
        assert len(coefficients) == 11 and coefficients[-2:] == [low, 0]
        repaired[name] = coefficients
    return {"examples": examples, "order_of_original_coefficient_class": orders,
            "dimension_344_cyclic_polynomials_of_terminal": repaired}


def endomorphism_coefficients(cartan, cartan_c, cartan_d, sink, terminal, old_action):
    # Undo the old split row, which the endomorphism coefficient replaces.
    euler = cartan.inv().T
    original = old_action + terminal * (terminal + sink).T * euler
    pairs = ((cartan_d[:, 0], cartan_d[:, 2]), (sp.Matrix([1, 2, 2]), cartan_d[:, 1]))
    radical = cartan[:, 10] - terminal
    examples = {}
    for prefix, dimension in enumerate((686, 738, 754, 758)):
        columns = [sp.kronecker_product(cartan_c[:, i], d).col_join(sp.zeros(2, 1))
                   for i in range(3) for d in pairs[int(i < prefix)]]
        generators = sp.Matrix.hstack(*columns, cartan[:, 10])
        new_cartan = generators.T * euler * generators
        assert new_cartan.det() == 1 and sum(new_cartan) == 79
        correction = generators * new_cartan.T.inv() * generators.T * euler
        generator = generators * sp.ones(7, 1)
        # Dualizing the kernel H ⊗ DΓ gives Γ on the coefficient side.
        # Applying RHom_Γ(DU, −) to Γ gives ι ν_Γ⁻¹Γ.
        kernel_image = generators * new_cartan.T.inv() * new_cartan * sp.ones(7, 1)
        changed = original - correction - kernel_image * sink.T * euler
        assert 328 + 2 * (sum(new_cartan) + sum(generator)) == dimension
        assert (changed * terminal).is_zero_matrix and (changed * radical).is_zero_matrix
        assert changed.charpoly().all_coeffs() == [1, -10, 12, -1] + [0] * 8
        ranks = [(changed**power).rank() for power in (1, 2, 3, 11)]
        assert ranks == ([4, 3, 3, 3] if prefix in (0, 3) else [5, 4, 3, 3])
        quotient_image_rank = (changed**11 * generators).rank()
        assert quotient_image_rank == 3
        examples[str(dimension)] = {"prefix_with_b_invertible": prefix,
            "dimension_of_generator": int(sum(generator)), "endomorphism_algebra_dimension": 79,
            "scalar_kernel_image_class": list(map(int, kernel_image)),
            "ranks_of_powers_1_2_3_11": ranks,
            "rank_of_quotient_classes_after_power_11": quotient_image_rank,
            "adjoint_characteristic_descending": list(map(int, changed.charpoly().all_coeffs()))}
    serre_c = cartan_c.T * cartan_c.inv()
    serre_d = cartan_d.T * cartan_d.inv()
    assert all(any((serre_c**2)[i, j] for i in range(3) if i != j) for j in range(3))
    delta = sp.ones(3, 1)
    assert serre_d**-2 == sp.eye(3) + 3 * delta * sp.Matrix([[-1, 0, 1]])
    return {"examples": examples, "quartic_serre_square": (serre_c**2).tolist(),
            "affine_inverse_serre_square": (serre_d**-2).tolist()}


def product_action(cartan_c, cartan_d):
    tensor = sp.kronecker_product
    point = sp.ones(3, 1)
    first, middle, _ = sp.eye(3).columnspace()
    delta = sp.ones(3, 1)
    sink_module = 2 * tensor(point, middle)
    radical = tensor(point, delta)
    cartan = sp.eye(11)
    cartan[:9, :9] = tensor(cartan_c, cartan_d)
    cartan[9, :9] = sink_module.T
    cartan[:9, 10] = radical
    euler = cartan.inv().T
    sink, terminal = sp.eye(11)[:, 9], sp.eye(11)[:, 10]

    def old(vector):
        return vector.col_join(sp.zeros(2, 1))

    action = (cartan - terminal * (terminal + sink).T
              - (old(sink_module / 2) + sink) * (old(sink_module) + sink).T) * euler
    variable = sp.Symbol("t")
    original = cyclic_polynomial(action, terminal, variable)
    assert original.as_expr().factor() == variable * (variable + 1) * (variable**2 + 9 * variable + 1)
    serre_inverse = cartan_c * cartan_c.inv().T
    for basis_vector in sp.eye(3).columnspace():
        assert action * old(tensor(basis_vector, delta)) == old(tensor(-serre_inverse * basis_vector, delta))
    quotient = old(tensor(point, first))
    source = old(tensor(point, cartan_d[:, 0]))
    revised = action - quotient * source.T * euler
    assert revised**2 * terminal == action**2 * terminal
    assert revised**3 * terminal == action**3 * terminal + quotient
    correction = cyclic_polynomial(revised, terminal, variable)
    assert correction.all_coeffs() == [1, 10, -67, -769, -391, 1310, 817, 93, -4, -1, 0]
    return {"cyclic_polynomial_of_terminal_descending": {"332": list(map(int, original.all_coeffs())),
            "548": list(map(int, correction.all_coeffs()))},
            "single_coefficient": one_coefficient_lattice(action, serre_inverse),
            "coupled_arrows": coupled_arrow_examples(action, cartan, cartan_c, radical, sink, terminal),
            "endomorphism_coefficients": endomorphism_coefficients(cartan, cartan_c, cartan_d,
                                                                   sink, terminal, action),
            "two_quotients_at_D1": two_quotients_at_one(action, cartan_c, cartan_d),
            **two_coefficient_examples(action, euler, cartan_c, cartan_d)}


def main():
    equation, cubic = quartic_geometry()
    algebra = quartic_algebra()
    groups = check_quartic_modules(algebra)
    cartan = sp.Matrix(algebra.cartan_matrix()).T
    affine, preinjectives = affine_factor()
    serre = cartan.T * cartan.inv()
    point = sp.ones(3, 1)
    assert serre * point == sp.Matrix([5, 3, 2])
    assert sp.Matrix.hstack(point, serre * point, serre**2 * point).det() == -1
    products = product_action(cartan, affine)
    outer = 1 + 3**2 + 1 + 3 * 4
    small = 2 * (18 + 7 + 4 + outer)
    product = 2 * (18 * 7 + 7 + 10 + outer)
    enlarged = product + 2 * 9 * (9 + 3)
    assert [small, product, enlarged] == [104, 332, 548]
    certificate = {
        "field": "Q", "convention": "QPA right rows over the opposite of the left-column algebra",
        "qpa_rust": version("qpa-rust"), "sympy": sp.__version__, "python": platform.python_version(),
        "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "pencil": PENCIL, "smooth_quartic": equation, "binary_cubic_at_F": cubic,
        "ext_dimensions_in_degrees_0_1_2": groups, "cartan_columns": cartan.tolist(),
        "affine_cartan_columns": affine.tolist(), "affine_preinjectives": preinjectives,
        "serre_of_each_coordinate_point": [5, 3, 2],
        "rational_algebra_dimensions": [small, product, 344, 410, 436, 438, enlarged, 686, 738, 754,
                                        758, 982, 1800, 1824,
                                        1904, 43684, 243236, 510360,
                                        products["nilpotent_extension"]["dimension"]],
        **products,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(certificate, indent=2, default=int) + "\n")
    print(OUTPUT)


if __name__ == "__main__":
    main()
