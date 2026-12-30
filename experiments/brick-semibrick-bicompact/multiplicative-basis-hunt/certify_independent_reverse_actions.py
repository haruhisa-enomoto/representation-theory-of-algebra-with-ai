"""All complex quotients with two independent products on a three-dimensional crossing."""

from functools import lru_cache
from math import comb
from random import Random

import flint
import numpy as np
import sympy as sp

import certify
import engine
from certify_intertwined_crossings import difference, socle, support_cut
from certify_pure_crossing_actions import inversion
from certify_residual_endpoint_tables import emit
from certify_small_leaf_blocks import a, b, c, d, x, z, u, v, p, q, zero, build, classify
from certify_two_by_two_crossings import factors, lower_relations

P, T = sp.symbols("p t")


def socle_family(algebra, source, targets):
    block = (1, 0)
    lines = socle(algebra)[block]
    assert all(zero(w) in lines for w in (source,) + targets)
    paths = algebra.basis[block]
    removed = paths.index(source)
    destinations = [paths.index(w) for w in targets]
    keep = {k: [i for i in range(len(words)) if k != block or i != removed]
            for k, words in algebra.basis.items()}
    dimensions = [[len(keep[i,j]) for j in range(3)] for i in range(3)]

    def fiber(coefficients):
        assert len(coefficients) == len(targets)
        result = engine.Algebra(3, dimensions, {})
        for (i, j, k), table in algebra.M.items():
            data = table[keep[i,j], :, :][:, keep[j,k], :].copy()
            if (i,k) == block:
                for position, coefficient in zip(destinations, coefficients):
                    data[:, :, position] += coefficient * data[:, :, removed]
            result.M[i,j,k] = data[:, :, keep[i,k]] % engine.PR
        return result
    return fiber


@lru_cache(None)
def newton(i, j, center):
    expr = sp.prod(P-r for r in range(i)) * sp.prod(T-center-r for r in range(j))
    return sp.Poly(expr, P, T, domain=sp.QQ).mul_ground(1/(sp.factorial(i)*sp.factorial(j)))


def determinant_polynomial(matrix, directions, center):
    changed = sum(np.abs(d) for d in directions)
    if np.count_nonzero(np.any(changed, axis=0)) < np.count_nonzero(np.any(changed, axis=1)):
        matrix, changed = matrix.T, changed.T
        directions = [d.T for d in directions]
    active = np.flatnonzero(np.any(changed, axis=1))
    degree = len(active)
    base = flint.fmpz_mat(matrix.tolist())
    determinant = base.det()
    assert determinant
    if not degree:
        return sp.Poly(int(determinant), P, T, domain=sp.QQ)
    inclusion = np.zeros((len(matrix), degree), dtype=np.int64)
    inclusion[active, np.arange(degree)] = 1
    columns = flint.fmpq_mat(base).solve(flint.fmpq_mat(inclusion.tolist()))
    first, second = [flint.fmpq_mat(d[active].tolist()) * columns for d in directions]
    identity = flint.fmpq_mat(degree, degree)
    for i in range(degree):
        identity[i,i] = 1
    values = {}
    for i in range(degree + 1):
        for j in range(degree - i + 1):
            value = determinant * (identity + i*first + j*second).det()
            assert value.denominator == 1
            values[i,j] = int(value)
    result = sp.Poly(0, P, T, domain=sp.QQ)
    for i, j in values:
        delta = sum((-1)**(i-h+j-l) * comb(i,h) * comb(j,l) * values[h,l]
                    for h in range(i+1) for l in range(j+1))
        if delta:
            result += newton(i, j, center).mul_ground(delta)
    assert all(v.q == 1 for v in result.coeffs())
    return result


def affine_cover(fiber, center, punctured):
    base = fiber(0, center)
    shifts = (fiber(1, center), fiber(0, center+1))
    fan = engine.close_fan(base, max_ch=190)
    assert fan["closed"]
    rays = sorted(fan["rays"])
    cones = sorted(tuple(sorted(rays.index(g) for g in tri)) for tri in fan["chamber_list"])
    certify.check_cover(rays, cones)
    pairs = certify.pairs_for(cones)
    witnesses = []
    t = sp.Poly(T, P, T, domain=sp.QQ)
    for index, (i, j) in enumerate(pairs):
        g, h = rays[i], rays[j]
        rng = Random(7001 + index)
        basis, records = [], []
        for _ in range(40):
            points = [[rng.randint(-2,2) for _ in range(certify.layout(base, r)[1])]
                      for r in ([g] if g == h else [g,h])]
            matrix, width = certify.tangent_matrix(base, g, h, points)
            if width == 0:
                break
            directions = [certify.tangent_matrix(m, g, h, points)[0] - matrix for m in shifts]
            order = np.argsort(sum(np.count_nonzero(d,axis=1) for d in directions),kind="stable")
            rows = order[certify.independent_rows(matrix[order],101)]
            if len(rows) < width:
                continue
            poly = determinant_polynomial(matrix[rows], [d[rows] for d in directions], center)
            assert not poly.is_zero
            reduced = poly.primitive()[1]
            if punctured:
                while reduced.rem(t).is_zero:
                    reduced = reduced.exquo(t)
            updated = sp.groebner(basis + [reduced.as_expr()], P, T, order="grevlex", domain=sp.QQ)
            entries = [v.as_expr() for v in updated.polys]
            if entries != basis:
                records.append({"points": points, "rows": list(map(int,rows)),
                                "determinant": [[m, int(c)] for m,c in poly.terms()]})
                basis = entries
            if any(v.total_degree() == 0 or
                   (punctured and len(v.monoms()) == 1 and v.monoms()[0][0] == 0)
                   for v in updated.polys):
                break
        else:
            raise AssertionError((g,h,basis))
        witnesses.append(records)
    return {"rays": rays, "cones": cones, "pairs": pairs, "minors": witnesses,
            "center": [0,center], "requires_nonzero_t": punctured}


def run():
    defining = [zero(w) for w in (x+p,p+z,p+q+p,q+p+q,z+q+x,z*2+q,q+x*2,x*3,z*3,u*3,v*3)]
    original = build(defining)
    top = defining + support_cut(original, {0}, {1,2})
    model = build(top)
    assert model.total_dim() == 45
    assert set(model.basis[1,0]) == {b,u+b,v+b,u*2+b,u+v+b,v+u+b,v*2+b,u+v+u+b}
    assert set(model.basis[2,0]) == {c,u+c,v+c,v+u+c,v*2+c,v*2+u+c}
    for maxima in [(v+u+b,v+u+c,v+c),(v+u+b,v*2+b)]:
        language = factors(maxima)
        assert all(w not in language for line in top for _, w in line)
        yield classify(["lower",maxima],lower_relations(maxima),"missing")

    left_cut = top + [zero(a+v+u)]
    right_cut = top + [zero(d+v+u)]
    both = left_cut + [zero(d+v+u)]
    assert inversion(v+u+b) != inversion(u+v+b)
    yield classify("one pure coefficient absent",left_cut+[zero(v+u+b)],"finite")
    yield classify("zero c-side coefficient",right_cut+[zero(v+u+c),zero(v*2+b)],"finite")

    family = socle_family(build(both), v+u+b, (u*2+b,u+v+b,v*2+b))
    yield {"label": "VUb = U²b + p UVb + t V²b", "dimension": 36,
           **affine_cover(lambda p,t: family((1,p,t)), 1, True)}
    equal_c = difference(v+u+c,v*2+c)
    family = socle_family(build(both+[equal_c]), v*2+b, (u*2+b,u+v+b))
    yield {"label": "V²b = p U²b + t UVb", "dimension": 35,
           **affine_cover(lambda p,t: family((p,t)), 0, False)}
    family = socle_family(build(right_cut+[equal_c]), v*2+b, (u*2+b,))
    yield {"label": "V²b = p U²b", "dimension": 39,
           **affine_cover(lambda p,t: family((p,)), 0, False)}


if __name__ == "__main__":
    emit("doubled-line-independent-reverse-actions", list(run()))
