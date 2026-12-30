"""Exact operations on integral g-fan data.

A fan is represented as sorted primitive ray tuples and sorted maximal cones
of zero-based ray indices. Geometry checks verify local mutation and supporting
hyperplane conditions; they do not certify completeness for arbitrary input.
"""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, permutations
from math import gcd

from sympy import Matrix

def normalize(rays, cones):
    ordered = tuple(sorted(tuple(v) for v in rays))
    if len(set(ordered)) != len(ordered):
        raise ValueError("Duplicate rays")
    index = {v: i for i, v in enumerate(ordered)}
    return ordered, tuple(sorted(tuple(sorted(index[tuple(v)] for v in cone)) for cone in cones))


def transform(fan, permutation, sign=1):
    """Apply a coordinate permutation and one simultaneous sign."""
    rays, cones = fan
    n = len(rays[0])
    if sorted(permutation) != list(range(n)) or sign not in (-1,1):
        raise ValueError("Invalid projective-coordinate symmetry")
    transformed = [tuple(sign*v[i] for i in permutation) for v in rays]
    return normalize(transformed, [[transformed[i] for i in cone] for cone in cones])


def canonical(fan):
    rays, cones = fan
    n = len(rays[0])
    images = []
    for p in permutations(range(n)):
        for sign in (1, -1):
            images.append(transform(fan,p,sign))
    return min(images)


def direct_product(left, right):
    lr, lc = left
    rr, rc = right
    a, b = len(lr[0]), len(rr[0])
    rays = [v + (0,) * b for v in lr] + [(0,) * a + v for v in rr]
    cones = [
        [rays[i] for i in c] + [rays[len(lr) + i] for i in d]
        for c in lc for d in rc
    ]
    return normalize(rays, cones)


def coordinate_subfan(fan, keep):
    """Restrict a complete sign-coherent fan to a coordinate subspace.

    The ordered sequence ``keep`` also specifies the output coordinate order.
    Completeness ensures every lower-dimensional intersection is a face of
    one of the maximal intersections collected here.
    """
    rays, cones = fan
    n = len(rays[0])
    keep = tuple(keep)
    if not keep or len(set(keep)) != len(keep) or any(i < 0 or i >= n for i in keep):
        raise ValueError("Invalid coordinate subset")
    omitted = set(range(n)) - set(keep)
    included = {i for i, ray in enumerate(rays) if all(ray[j] == 0 for j in omitted)}
    faces = {tuple(i for i in c if i in included) for c in cones}
    faces = [c for c in faces if len(c) == len(keep)]
    if not faces:
        raise ValueError("No full-dimensional coordinate section")
    project = lambda v: tuple(v[j] for j in keep)
    return normalize([project(rays[i]) for i in included],
                     [[project(rays[i]) for i in c] for c in faces])


@lru_cache(maxsize=None)
def facet_normals(fan):
    """Return the distinct outer normals of a convex unimodular g-polytope."""
    rays,cones=fan
    n=len(rays[0])
    normals=set()
    for c in cones:
        normal=Matrix([rays[i] for i in c]).inv()*Matrix.ones(n,1)
        if any(not x.is_Integer for x in normal):
            raise ValueError("Nonintegral simplex normal")
        normals.add(tuple(map(int,normal)))
    return tuple(sorted(normals))


def check_geometry(fan):
    """Exact local and supporting-hyperplane checks, not a generic fan certificate."""
    rays, cones = fan
    n = len(rays[0])
    walls = defaultdict(list)
    for cone in cones:
        if len(cone) != n:
            raise AssertionError("Wrong cone dimension")
        vectors = [rays[i] for i in cone]
        if any(gcd(*v) != 1 for v in vectors):
            raise AssertionError("Nonprimitive ray")
        if any(min(v[j] for v in vectors) < 0 < max(v[j] for v in vectors) for j in range(n)):
            raise AssertionError("Cone crosses orthants")
        basis = Matrix.hstack(*(Matrix(v) for v in vectors))
        if abs(basis.det()) != 1:
            raise AssertionError("Non-unimodular cone")
        normal = basis.T.inv() * Matrix.ones(n, 1)
        if any((normal.T * Matrix(v))[0] > 1 for v in rays):
            raise AssertionError("Non-supporting maximal simplex")
        for wall in combinations(cone, n - 1):
            walls[wall].append(cone)
    coefficients = Counter()
    for wall, adjacent in walls.items():
        if len(adjacent) != 2:
            raise AssertionError("Wall incidence is not two")
        x = next(i for i in adjacent[0] if i not in wall)
        y = next(i for i in adjacent[1] if i not in wall)
        basis = Matrix.hstack(*(Matrix(rays[i]) for i in (*wall, x)))
        c = basis.inv() * (Matrix(rays[x]) + Matrix(rays[y]))
        if c[-1] != 0 or any(v < 0 or not v.is_Integer for v in c) or sum(c) > 2:
            raise AssertionError("Invalid convex mutation relation")
        coefficients[tuple(sorted(int(v) for v in c[:-1]))] += 1
    return {str(k): v for k, v in sorted(coefficients.items())}


def block_sizes(fan):
    rays, _ = fan
    labels = list(range(len(rays[0])))
    for ray in rays:
        support = [i for i, v in enumerate(ray) if v]
        for i in support[1:]:
            a, b = labels[support[0]], labels[i]
            labels = [a if v == b else v for v in labels]
    return tuple(sorted(Counter(labels).values(), reverse=True))
