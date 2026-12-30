"""Shared helpers for the orbit-cover stratum (scratch).

Build Z_r smash-product covers of quantum complete intersections
Lambda = k<x,y>/(x^s, y^t, y*x - q x*y) for a grading deg x = d1,
deg y = d2 in Z_r, lift cyclic modules Lambda/wLambda at vertex 0,
and compute self-Ext profiles over the cover.

Conventions: right modules; path products read left to right
(p * q = traverse p first); the base relation is y*x = q x*y.
"""

from __future__ import annotations

from dataclasses import dataclass

import qpa


def build_cover(
    p: int, s: int, t: int, q_val: int, r: int, d1: int, d2: int
) -> qpa.QuotientAlgebra:
    """Z_r-cover of k<x,y>/(x^s, y^t, y*x - q x*y), deg x = d1, deg y = d2."""

    field = qpa.Field.prime(p)
    vertices = [f"v{i}" for i in range(r)]
    arrows = []
    for i in range(r):
        arrows.append((f"v{i}", f"v{(i + d1) % r}", f"x{i}"))
    for i in range(r):
        arrows.append((f"v{i}", f"v{(i + d2) % r}", f"y{i}"))
    quiver = qpa.Quiver(vertices, arrows)
    parent = qpa.PathAlgebra(field, quiver)
    x = [parent.generator(f"x{i}") for i in range(r)]
    y = [parent.generator(f"y{i}") for i in range(r)]

    def xpath(start: int, length: int):
        elt = None
        pos = start
        for _ in range(length):
            elt = x[pos] if elt is None else elt * x[pos]
            pos = (pos + d1) % r
        return elt, pos

    def ypath(start: int, length: int):
        elt = None
        pos = start
        for _ in range(length):
            elt = y[pos] if elt is None else elt * y[pos]
            pos = (pos + d2) % r
        return elt, pos

    q_scalar = field.element(q_val)
    relations = []
    for i in range(r):
        xs, _ = xpath(i, s)
        relations.append(xs)
        yt, _ = ypath(i, t)
        relations.append(yt)
        # y*x - q x*y starting at vertex i
        yx = y[i] * x[(i + d2) % r]
        xy = x[i] * y[(i + d1) % r]
        relations.append(yx - xy.scale_left(q_scalar))
    return parent.quotient(relations)


def monomial_lift(quotient: qpa.QuotientAlgebra, r: int, d1: int, d2: int, u: int, v: int):
    """Lift of x^u y^v as a quotient element starting at vertex 0."""

    elt = None
    pos = 0
    for _ in range(u):
        gen = quotient.generator(f"x{pos}")
        elt = gen if elt is None else elt * gen
        pos = (pos + d1) % r
    for _ in range(v):
        gen = quotient.generator(f"y{pos}")
        elt = gen if elt is None else elt * gen
        pos = (pos + d2) % r
    return elt, pos


@dataclass
class CyclicLift:
    module: "qpa.MatrixModule"
    submodule_dimension: int


def cyclic_module(quotient: qpa.QuotientAlgebra, w) -> CyclicLift | None:
    """P_0 / w B for a quotient element w supported at vertex 0."""

    projectives = quotient.indecomposable_projectives()
    p0 = projectives[0]
    generator = p0.minimal_generating_set()[0]
    image = generator.act_by_quotient_element(w)
    if image.is_zero:
        return None
    inclusion = p0.subrepresentation_inclusion([image])
    sub_dim = inclusion.source.dimension
    return CyclicLift(module=inclusion.cokernel(), submodule_dimension=sub_dim)


def ext_profile(module: "qpa.MatrixModule", depth: int) -> list[int]:
    """[dim Ext^1(M,M), ..., dim Ext^depth(M,M)] via Ext^i = Ext^1(Omega^{i-1}M, M)."""

    dims = []
    syzygy = module
    for i in range(depth):
        if i > 0:
            syzygy = syzygy.first_syzygy()
            if syzygy.is_zero:
                dims.extend([0] * (depth - i))
                break
        ext = syzygy.ext1(module)
        dims.append(ext.dimension)
    return dims


def algebra_is_selfinjective(quotient: qpa.QuotientAlgebra) -> bool:
    return all(m.is_injective for m in quotient.indecomposable_projectives())


def phi_from_profile(profile: list[int]) -> int | None:
    for index, value in enumerate(profile, start=1):
        if value != 0:
            return index
    return None
