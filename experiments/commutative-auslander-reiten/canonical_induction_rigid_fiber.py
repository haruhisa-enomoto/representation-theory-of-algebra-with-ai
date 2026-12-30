"""Canonical induction of the rigid JS fiber, over the rationals.

All algebra, module, kernel, Hom and Ext computations use native QPA.
This is a closed computation, with no search or experiment imports.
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


names = ["u", "v", "w", "z", "t", "h"]
P = qpa.PathAlgebra(
    field, qpa.Quiver(["p"], [("p", "p", name) for name in names]))
u, v, w, z, t, h = variables = [P.generator(name) for name in names]
relations = [
    u*u, v*v, w*z, (u*w).scale_left(scalar(2))+v*w, u*z+v*z,
    w*w+(u*t).scale_left(scalar(2))-v*t, z*z+u*t-v*t, w*t, z*t, t*t,
    u*v, u*h, v*h+u*z+u*w, w*h-(v*t).scale_left(scalar(Fraction(1, 2))),
    z*h-v*t, t*h-u*z, h*h-v*t+(u*t).scale_left(scalar(Fraction(1, 2)))]
relations += [variables[j]*variables[i]-variables[i]*variables[j]
              for i in range(6) for j in range(i+1, 6)]
A = P.quotient(relations)


def presented_module(algebra):
    u, v, w, z, t, h = [algebra.generator(name) for name in names]
    columns = [[u, z], [w, v], [h-z, t-u],
               [t.scale_left(scalar(Fraction(1, 2))), h]]
    regular = algebra.indecomposable_projectives()[0]
    generator = regular.minimal_generating_set()[0]
    free = qpa.MatrixModule.direct_sum([regular]*2)
    p, q = [f.image(generator) for f in free.direct_sum_inclusions()]
    relation_images = [p.act_by(c[0])+q.act_by(c[1]) for c in columns]
    projection = free.subrepresentation_inclusion(relation_images).cokernel_projection()
    return regular, projection.range, columns


regular, U, columns = presented_module(A)
dual_basis = U.hom_basis_to(regular)
target = qpa.MatrixModule.direct_sum([regular]*len(dual_basis))
evaluation = U.homomorphism_to(target, [[
    [c for f in dual_basis for c in f.underlying_linear_matrix()[i]]
    for i in range(U.dimension)]])
kernel = evaluation.kernel_inclusion()
source_ext = U.ext1_dimensions([U, regular])
assert (regular.dimension, U.dimension, len(dual_basis)) == (11, 12, 12)
assert (kernel.source.dimension, kernel.source.socle().dimension) == (2, 2)
assert source_ext == [0, 8]
assert regular.socle().dimension == 4
print("Source: rigid; regular-target Ext1=8; evaluation kernel=2", flush=True)

# Using exactly the old relation columns over T realizes ordinary tensor
# induction. No flatness or derived-induction assertion is used here.
T = A.as_quiver_algebra().trivial_extension()
regular_T, X, _ = presented_module(T)
assert regular_T.dimension == 22 and regular_T.socle().dimension == 1
assert X.dimension == 24 and X.radical_series() == [[2], [16], [6]]
assert X.hom_dimension_to(X) == 29
syzygy = X
ext_dimensions, betti, syzygy_dimensions = [], [], []
for degree in range(1, 4):
    betti.append(syzygy.top().dimension)
    syzygy_dimensions.append(syzygy.dimension)
    ext_dimensions.append(syzygy.ext1_dimensions([X, regular_T]))
    print("Degree", degree, "self and regular Ext", ext_dimensions[-1], flush=True)
    if degree < 3:
        syzygy = syzygy.first_syzygy()
assert betti == [2, 4, 26]
assert syzygy_dimensions == [24, 20, 68]
assert ext_dimensions == [[16, 0], [155, 0], [1420, 0]]

payload = {
    "schema": "canonical-induction-rigid-fiber-v1", "field": "Q",
    "engine": version("qpa-rust"),
    "conventions": "commutative quotients; right row modules; columns are relations",
    "A": {
        "arrows": names, "relations": [polynomial(r) for r in relations],
        "dimension": 11, "type": 4,
        "U_columns": [[polynomial(a) for a in col] for col in columns],
        "U_dimension": 12, "U_actions": [sparse(m) for m in U.arrow_matrices],
        "U_dual_dimension": 12,
        "U_dual_maps": [sparse(f.underlying_linear_matrix()) for f in dual_basis],
        "evaluation_kernel": sparse(kernel.underlying_linear_matrix()),
        "evaluation_kernel_dimension": 2, "evaluation_kernel_socle_dimension": 2,
        "Ext1_self_and_regular": source_ext},
    "T": {
        "arrows": [a[2] for a in T.quiver.arrows],
        "relations": [polynomial(r) for r in T.quotient_algebra.relations],
        "dimension": 22, "type": 1,
        "X_dimension": 24, "X_layers": [2, 16, 6],
        "X_actions": [sparse(m) for m in X.arrow_matrices],
        "End_dimension": 29, "Betti_0_to_2": betti,
        "syzygy_dimensions_0_to_2": syzygy_dimensions,
        "Ext_1_to_3_self_and_regular": ext_dimensions}}

if args.verify:
    expected = json.loads(args.verify.read_text())
    assert expected.keys() == payload.keys()
    for key in payload:
        if key != "engine":
            assert expected[key] == payload[key], key
    print("Verified", args.verify)
else:
    args.generate.parent.mkdir(parents=True, exist_ok=True)
    args.generate.write_text(json.dumps(payload, separators=(",", ":"))+"\n")
    print("Saved", args.generate)
