"""Certify a complete convex g-fan using only its module witnesses.

No complete indecomposable-module catalog is assumed. QPA establishes that
each supplied maximal cone is an actual g-cone; the g-fan intersection
theorem and exact orthant volumes then establish completeness.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import prod

from sympy import Matrix

from lib.g_fan_geometry import check_geometry


def _module_witnesses(algebra, rays, witnesses, required):
    rank = len(algebra.simple_modules())
    negative = {tuple(-int(i == j) for j in range(rank)): i for i in range(rank)}
    projective_rays = {j: negative[ray] for j, ray in enumerate(rays) if ray in negative}
    assert set(witnesses) == set(required) - projective_rays.keys()
    modules, translates = {}, {}
    for ray, row in witnesses.items():
        module = algebra.module_from_integer_matrices(
            row["dimension_vector"], [(name, matrix) for name, matrix in row["arrow_matrices"]])
        assert module.is_indecomposable is True
        vector = tuple(a - b for a, b in zip(module.top().dimension_vector,
                                           module.first_syzygy().top().dimension_vector))
        assert vector == rays[ray]
        tau = module.d_tr()
        assert not module.hom_basis_to(tau)
        modules[ray], translates[ray] = module, tau
    return modules, translates, projective_rays


def _compatible(i, j, modules, translates, projective_rays):
    if i in modules and j in modules:
        assert not modules[i].hom_basis_to(translates[j])
        assert not modules[j].hom_basis_to(translates[i])
    elif i in modules:
        assert modules[i].dimension_vector[projective_rays[j]] == 0
    elif j in modules:
        assert modules[j].dimension_vector[projective_rays[i]] == 0


def verify_convex_fan_realization(algebra, fan, witnesses):
    """Verify an elementary bound-quiver algebra's full convex fan.

    ``witnesses`` maps every ray index other than a negative projective ray
    to a record with ``dimension_vector`` and named ``arrow_matrices``.
    QPA's checked constructor enforces the algebra's defining relations.
    """
    rays, cones = fan
    rank = len(algebra.simple_modules())
    assert rays and cones and all(len(ray) == rank for ray in rays)
    assert len(set(rays)) == len(rays) and len(set(cones)) == len(cones)
    negative = {tuple(-int(i == j) for j in range(rank)): i for i in range(rank)}
    assert set(negative) <= set(rays)
    modules, translates, projective_rays = _module_witnesses(algebra, rays, witnesses, range(len(rays)))
    checked_pairs = set()
    volumes = defaultdict(Fraction)
    active = set()
    for cone in cones:
        assert len(cone) == len(set(cone)) == rank
        assert set(cone) <= set(range(len(rays)))
        active.update(cone)
        for i, j in combinations(cone, 2):
            pair = tuple(sorted((i, j)))
            if pair in checked_pairs:
                continue
            checked_pairs.add(pair)
            _compatible(i, j, modules, translates, projective_rays)
        # The compatible rank-many indecomposable summands give a genuine
        # two-term silting cone. Distinct such cones have disjoint interiors.
        basis = Matrix.hstack(*(Matrix(rays[i]) for i in cone))
        assert abs(basis.det()) == 1
        orthant = []
        for j in range(rank):
            signs = {1 if rays[i][j] > 0 else -1 for i in cone if rays[i][j]}
            assert len(signs) == 1
            orthant.append(signs.pop())
        volumes[tuple(orthant)] += Fraction(1, prod(sum(abs(x) for x in rays[i]) for i in cone))
    assert active == set(range(len(rays)))
    assert set(volumes) == set(product((-1, 1), repeat=rank))
    assert set(volumes.values()) == {Fraction(1)}
    coefficients = check_geometry(fan)
    return {"verified_module_witnesses": len(modules), "verified_maximal_cones": len(cones),
            "checked_compatibility_pairs": len(checked_pairs), "orthants": len(volumes),
            "mutation_coefficients": coefficients,
            "completeness_basis": "Actual g-cones have disjoint interiors; exact orthant volumes cover the entire space"}


def verify_nonconvexity_witness(algebra, fan, obstruction, witnesses):
    """Certify one actual maximal g-simplex and a ray beyond its height-one plane.

    This proves nonconvexity without certifying the other saved cones or
    requiring any complete AR catalog.
    """
    rays, cones = fan
    cone = tuple(obstruction["cone"])
    vertex = obstruction["violating_ray"]
    rank = len(algebra.simple_modules())
    assert cone in cones and len(cone) == len(set(cone)) == rank
    required = set(cone) | {vertex}
    modules, translates, projective_rays = _module_witnesses(algebra, rays, witnesses, required)
    for i, j in combinations(cone, 2):
        _compatible(i, j, modules, translates, projective_rays)
    assert abs(Matrix.hstack(*(Matrix(rays[i]) for i in cone)).det()) == 1
    normal = obstruction["normal"]
    assert len(normal) == rank
    assert all(sum(x*y for x, y in zip(normal, rays[i])) == 1 for i in cone)
    assert sum(x*y for x, y in zip(normal, rays[vertex])) == obstruction["value"] > 1
    return {"verified_module_witnesses": len(modules), "cone": cone, "violating_ray": vertex}
