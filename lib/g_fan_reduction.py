"""Integral ray reductions and unmarked comparisons with lower-rank fans.

Unmarked comparison is appropriate for reductions because the Bongartz
projective cone is not supplied. It does not change the classification's
distinguished-cone equivalence convention for the original rank-four fans.
"""

from itertools import permutations

from sympy import Matrix
from lib.g_fan_geometry import normalize, transform


def rebase(fan, basis):
    rays, cones = fan
    matrix = Matrix.hstack(*(Matrix(rays[i]) for i in basis))
    if abs(matrix.det()) != 1:
        raise ValueError("The chosen cone does not give an integral lattice basis")
    inverse = matrix.inv().tolist()
    changed = [tuple(int(sum(a*x for a, x in zip(line, v))) for line in inverse) for v in rays]
    return normalize(changed, [[changed[i] for i in c] for c in cones])


def ray_reduction(fan, ray, basis=None):
    """Project the star of a ray to its quotient lattice using an incident cone."""
    rays, cones = fan
    star = [c for c in cones if ray in c]
    if not star:
        raise ValueError("The selected ray has no incident maximal cone")
    if basis is None:
        basis = (ray, *(i for i in star[0] if i != ray))
    if basis[0] != ray or set(basis) not in [set(c) for c in star]:
        raise ValueError("The reduction basis must start with the ray and be an incident cone")
    matrix = Matrix.hstack(*(Matrix(rays[i]) for i in basis))
    if abs(matrix.det()) != 1:
        raise ValueError("Non-unimodular reduction basis")
    inverse = matrix.inv().tolist()[1:]
    neighbours = set().union(*map(set, star)) - {ray}
    projected = {i: tuple(int(sum(a*x for a, x in zip(line, rays[i]))) for line in inverse) for i in neighbours}
    result = normalize(projected.values(), [[projected[i] for i in c if i != ray] for c in star])
    return result, tuple(basis)


def source_basis_images(source_rows):
    """All source fan images in ordered maximal-cone bases, with witnesses.

    Any integral fan isomorphism sends a chosen ordered unimodular cone to
    an ordered unimodular cone. This finite set tests unmarked GL equivalence.
    """
    result = {}
    for row in source_rows:
        fan = tuple(map(tuple, row["rays"])), tuple(map(tuple, row["maximal_cones"]))
        for basis in fan[1]:
            based = rebase(fan, basis)
            for p in permutations(range(len(basis))):
                image = transform(based, p)
                result.setdefault(image, {"source_table_number": row["source_table_number"],
                                          "basis": basis, "permutation": p})
    return result
