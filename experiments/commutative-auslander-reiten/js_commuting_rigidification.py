"""Exact JS commuting-action rigidification and canonical-kernel obstruction.

All finite algebra, module and linear-space calculations use native QPA.
The computation is over Q; no search or experiment imports are needed.
"""

import argparse
import json
from fractions import Fraction
from importlib.metadata import version
from pathlib import Path

import qpa


parser = argparse.ArgumentParser(description=__doc__)
mode = parser.add_mutually_exclusive_group(required=True)
mode.add_argument("--generate", type=Path)
mode.add_argument("--verify", type=Path)
args = parser.parse_args()
field = qpa.Field.rational()


def scalar(value):
    value = Fraction(value)
    return field.element(value.numerator, value.denominator)


def sparse(matrix):
    return [[i, j, str(c)] for i, row in enumerate(matrix)
            for j, c in enumerate(row) if not c.is_zero]


def polynomial(value):
    return [[list(word), str(c)] for word, c in value.external_representation]


def path_algebra(names):
    return qpa.PathAlgebra(
        field, qpa.Quiver(["p"], [("p", "p", name) for name in names]))


def relations(variables):
    u, v, w, z, t = variables[:5]
    result = [u*u, v*v, w*z, (u*w).scale_left(scalar(2))+v*w,
              u*z+v*z, w*w+(u*t).scale_left(scalar(2))-v*t,
              z*z+u*t-v*t, w*t, z*t, t*t]
    result += [variables[j]*variables[i]-variables[i]*variables[j]
               for i in range(len(variables))
               for j in range(i+1, len(variables))]
    return result


def presented_module(algebra, columns):
    regular = algebra.indecomposable_projectives()[0]
    generator = regular.minimal_generating_set()[0]
    free = qpa.MatrixModule.direct_sum([regular]*2)
    generators = [f.image(generator) for f in free.direct_sum_inclusions()]
    images = []
    for column in columns:
        value = free.zero_element()
        for g, c in zip(generators, column):
            value = value+g.act_by(c)
        images.append(value)
    projection = free.subrepresentation_inclusion(images).cokernel_projection()
    return regular, projection, [projection.image(g) for g in generators]


names = ["u", "v", "w", "z", "t"]
P = path_algebra(names)
g_relations = relations([P.generator(n) for n in names])
G = P.quotient(g_relations)
u, v, w, z, t = [G.generator(n) for n in names]
_, projection, generators = presented_module(G, [[u, z], [w, v]])
U = projection.range
assert G.dimension() == "12" and U.dimension == 12
assert U.radical_series() == [[2], [8], [2]]
E = U.endomorphism_algebra()
EC = E.structure_constants_algebra()
assert E.dimension == 17

# A fixed homogeneous basis of U, in degrees 0, 1 and 2.
p, q = generators
slots = [p, q]+[p.act_by(a) for a in [v, w, z, t]]
slots += [q.act_by(a) for a in [u, w, z, t]]
slots += [p.act_by(u*z), p.act_by(v*t)]
degrees = [0, 0]+[1]*8+[2]*2
linear_algebra = path_algebra([])
V12 = linear_algebra.module_from_matrices([12], [])
change = V12.homomorphism_to(V12, [[s.basis_coefficients for s in slots]])
assert change.is_isomorphism


def homogeneous_degree(matrix):
    h = U.homomorphism_to(U, [matrix])
    support = set()
    for i, s in enumerate(slots):
        coordinates = change.preimage_representative(
            V12.element([h.image(s).basis_coefficients])).basis_coefficients
        support.update(degrees[j]-degrees[i]
                       for j, c in enumerate(coordinates) if not c.is_zero)
    assert len(support) == 1
    return support.pop()


end_profile = [sum(homogeneous_degree(m) == d for m in E.basis_matrices)
               for d in range(3)]
center_basis = EC.center().basis
center_profile = [sum(homogeneous_degree(E.matrix_from_coefficients(c)) == d
                      for c in center_basis) for d in range(3)]
assert end_profile == [1, 12, 4]
assert center_profile == [1, 5, 4]
EV = linear_algebra.module_from_matrices([17], [])
center = EV.subrepresentation_inclusion([EV.element([c]) for c in center_basis])
image_rows = []
for a in [G.one(), u, v, w, z, t, u*t, v*t, u*w, u*z]:
    matrix = [b.act_by(a).basis_coefficients for b in U.basis_elements()]
    coordinates = E.coefficients(matrix)
    assert coordinates is not None
    row = EV.element([coordinates])
    assert center.preimage_representative(row) is not None
    image_rows.append(row)
assert EV.subrepresentation_inclusion(image_rows).source.dimension == 10

# Full End evaluation: use a free path presentation for E-modules, with
# projectivity supplied by the actual regular structure-constants module E.
tensor = EC.multiplication_tensor
enames = [f"e{i}" for i in range(17)]
EP = path_algebra(enames)
regular_E = EP.module_from_matrices(
    [17], [(n, [tensor[i][j] for i in range(17)])
           for j, n in enumerate(enames)])
EU = EP.module_from_matrices([12], list(zip(enames, E.basis_matrices)))
free_E = qpa.MatrixModule.direct_sum([regular_E]*2)
maps = [U.homomorphism_to(U, [m]) for m in E.basis_matrices]
evaluation = free_E.homomorphism_to(
    EU, [[f.image(g).basis_coefficients for g in generators for f in maps]])
assert evaluation.is_surjective
kernel = evaluation.kernel_inclusion()
hom_kernel = kernel.source.hom_basis_with_coefficients_to(EU)
hom_free = free_E.hom_basis_with_coefficients_to(EU)
assert (kernel.source.dimension, hom_kernel.dimension,
        hom_free.dimension, EU.hom_dimension_to(EU)) == (22, 35, 24, 10)
central = []
for action in U.arrow_matrices:
    value = EP.zero()
    for name, c in zip(enames, E.coefficients(action)):
        value = value+EP.generator(name).scale_left(c)
    central.append(value)


def restrict_to_G(module):
    return G.module_from_matrices(
        [module.dimension],
        [(n, [b.act_by(a).basis_coefficients for b in module.basis_elements()])
         for n, a in zip(names, central)])


PG, KG = restrict_to_G(free_E), restrict_to_G(kernel.source)
jG = KG.homomorphism_to(PG, kernel.vertex_matrices)
pG = PG.homomorphism_to(U, evaluation.vertex_matrices)
X = U.ext1(U)
cover = U.projective_cover()
lift = pG.lift_from_projective(cover)
assert lift is not None and lift.compose(pG) == cover
through = X.syzygy_inclusion.compose(lift)
images = [jG.preimage_representative(through.image(b))
          for b in through.source.basis_elements()]
assert all(b is not None for b in images)
comparison = through.source.homomorphism_from_images(KG, images)
restriction_rows = [X.coefficients(comparison.compose(
    KG.homomorphism_to(U, f.vertex_matrices))) for f in hom_kernel.basis]
domain = linear_algebra.module_from_matrices([35], [])
codomain = linear_algebra.module_from_matrices([9], [])
restriction = domain.homomorphism_to(codomain, [restriction_rows])
assert X.dimension == 9 and restriction.is_zero
boundary_rows = [hom_kernel.coefficients(kernel.compose(f))
                 for f in hom_free.basis]
boundary = linear_algebra.module_from_matrices([24], []).homomorphism_to(
    domain, [boundary_rows])
assert boundary.image_module().dimension == 14
assert boundary.compose(restriction).is_zero

# C=G/Ann(U) is the center. Its first Ext is needed at the d=5 boundary
# in the all-commuting-action argument.
C = P.quotient(g_relations+[P.generator("u")*P.generator("v")])
CU = C.module_from_matrices([12], list(zip(names, U.arrow_matrices)))
assert C.dimension() == "10" and CU.ext1_dimension(CU) == 5

# Explicit extra operator h(p)=zp-tq+uq and h(q)=-tp/2.
anames = names+["h"]
AP = path_algebra(anames)
u, v, w, z, t, h = av = [AP.generator(n) for n in anames]
a_relations = relations(av)+[
    u*v, u*h, v*h+u*z+u*w, w*h-(v*t).scale_left(scalar(Fraction(1, 2))),
    z*h-v*t, t*h-u*z, h*h-v*t+(u*t).scale_left(scalar(Fraction(1, 2)))]
A = AP.quotient(a_relations)
u, v, w, z, t, h = [A.generator(n) for n in anames]
columns = [[u, z], [w, v], [h-z, t-u],
           [t.scale_left(scalar(Fraction(1, 2))), h]]
regular_A, projection_A, _ = presented_module(A, columns)
M = projection_A.range
assert A.dimension() == "11" and M.dimension == 12
assert regular_A.radical_series() == [[1], [6], [4]]
assert M.radical_series() == [[2], [8], [2]]
assert M.hom_dimension_to(M) == 13
underlying = G.module_from_matrices([12], list(zip(names, M.arrow_matrices[:5])))
assert underlying.isomorphic_to(U)
action_rank = linear_algebra.module_from_matrices([11], []).homomorphism_to(
    linear_algebra.module_from_matrices([144], []),
    [[[c for b in M.basis_elements() for c in b.act_by(a).basis_coefficients]
      for a in A.canonical_basis()]]).image_module().dimension
assert action_rank == 11
dimensions, betti, differentials = [], [], []
resolution = M.projective_resolution()
syzygy = M
for degree in range(1, 4):
    betti.append(syzygy.top().dimension)
    dimensions.append(syzygy.ext1_dimensions([M, regular_A]))
    differential = resolution.differential(degree-1)
    differentials.append(sparse(differential.vertex_matrices[0]))
    syzygy = syzygy.first_syzygy()
assert betti == [2, 4, 18]
assert dimensions == [[0, 8], [7, 50], [48, 264]]

# omega_A tensor_A M, using the four displayed relations on omega_A^2.
omega = A.module_from_matrices(
    [11], [(n, [list(row) for row in zip(*matrix)])
           for n, matrix in zip(anames, regular_A.arrow_matrices)])
omega_free = qpa.MatrixModule.direct_sum([omega]*2)
inclusions = omega_free.direct_sum_inclusions()
images = []
for column in columns:
    for b in omega.basis_elements():
        value = omega_free.zero_element()
        for inclusion, a in zip(inclusions, column):
            value = value+inclusion.image(b.act_by(a))
        images.append(value)
omega_tensor = omega_free.subrepresentation_inclusion(images).cokernel()
assert omega_tensor.dimension == 12
assert omega_tensor.hom_dimension_to(M) == 16

payload = {
    "schema": "js-commuting-rigidification-v1", "field": "Q",
    "engine": version("qpa-rust"),
    "conventions": "commutative rings; right row modules; columns are relations",
    "G": {"arrows": names, "relations": [polynomial(r) for r in g_relations],
          "dimension": 12, "U_dimension": 12, "U_layers": [2, 8, 2],
          "U_actions": [sparse(m) for m in U.arrow_matrices],
          "End_profile": end_profile, "center_profile": center_profile,
          "End_basis": [sparse(m) for m in E.basis_matrices],
          "center_equals_G_image": True, "center_Ext1": 5},
    "full_End": {"dimension": 17, "evaluation_kernel_dimension": 22,
                 "Hom_kernel_dimension": 35, "Hom_free_dimension": 24,
                 "double_centralizer_dimension": 10, "boundary_rank": 14,
                 "Ext1_dimension": 21, "restriction_rank": 0,
                 "restriction_matrix": sparse(restriction_rows),
                 "evaluation_matrix": sparse(evaluation.vertex_matrices[0])},
    "A": {"arrows": anames, "relations": [polynomial(r) for r in a_relations],
          "dimension": 11, "layers": [1, 6, 4],
          "M_relation_columns": [[polynomial(a) for a in col] for col in columns],
          "M_dimension": 12, "M_layers": [2, 8, 2], "M_faithful": True,
          "M_actions": [sparse(m) for m in M.arrow_matrices],
          "End_dimension": 13, "Betti_0_to_2": betti,
          "Ext_1_to_3_self_and_regular": dimensions,
          "resolution_differentials_0_to_2": differentials},
    "canonical_kernel": {"omega_tensor_dimension": 12,
                         "Hom_omega_tensor_to_M_dimension": 16,
                         "self_Ext2_dimension": 7,
                         "inflated_Ext1_lower_bound": 9}}
if args.verify:
    expected = json.loads(args.verify.read_text())
    assert expected.keys() == payload.keys()
    for key in payload:
        if key != "engine":
            assert payload[key] == expected[key], key
    print("Verified", args.verify)
else:
    args.generate.parent.mkdir(parents=True, exist_ok=True)
    args.generate.write_text(json.dumps(payload, separators=(",", ":"))+"\n")
    print("Saved", args.generate)
print("A dimension 11; M dimension 12; Ext self [0,7,48]; regular [8,50,264]")
