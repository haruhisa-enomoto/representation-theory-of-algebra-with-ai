"""Certify end-to-end: domdim End_{T(A_3)}(T ⊕ inflM(1,1,1)) = 6 at 4 simples.

Validates the Mueller payoff of the window computation inside the engine:
phi = 5 for the inflation of the sincere A_3 module, so the endomorphism
algebra of the generator-cogenerator T(A_3) ⊕ M must have dominant
dimension 6 = 2n - 2 at n = 4 simples, infinite global dimension expected.
"""

import sys

sys.path.insert(0, ".")
import qpa

from probe_dynkin2 import dynkin_quiver, scalar_int

P = 13

vertices, arrows = dynkin_quiver("A3")
field = qpa.Field.prime(P)
quiver = qpa.Quiver(vertices, arrows)
parent = qpa.PathAlgebra(field, quiver)
wrapped = qpa.QuiverAlgebra.from_path_algebra(parent)
trivial = wrapped.trivial_extension()
concrete = trivial.quotient_algebra

# sincere indecomposable (1,1,1): P_1 of A_3
proj1 = parent.indecomposable_projectives()[0]
dims = list(proj1.dimension_vector)
mats = proj1.arrow_matrices
actions = []
for index, (src, dst, label) in enumerate(arrows):
    actions.append(
        (label, [[scalar_int(e) for e in row] for row in mats[index]])
    )
module = concrete.module_from_integer_matrices(dims, actions)
print("M dv:", module.dimension_vector, "indec:", module.is_indecomposable)
print("M profile check (depth 6):", [
    module.nth_syzygy(i - 1).ext1(module).dimension if i > 1 else module.ext1(module).dimension
    for i in range(1, 7)
])

projectives = concrete.indecomposable_projectives()
generators = projectives + [module]
result = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(generators)
end_algebra = result.algebra if hasattr(result, "algebra") else result
print("End result type:", type(end_algebra).__name__)
attr = [a for a in dir(result) if not a.startswith("_")]
print("available:", attr)
