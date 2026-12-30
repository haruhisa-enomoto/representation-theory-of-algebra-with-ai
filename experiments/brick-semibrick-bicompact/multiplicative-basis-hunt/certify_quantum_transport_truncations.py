"""Sharp radical truncation for XP=PZ, ZQ=r QX over the complex numbers."""

from fractions import Fraction
from math import gcd, lcm, prod
from random import Random

import flint
import numpy as np

import certify
import engine
from certify_endpoint_overlap_parameter import regular_pencil_determinant
from certify_intertwined_crossings import difference
from certify_pure_crossing_actions import endpoint
from certify_residual_endpoint_tables import emit
from certify_small_leaf_blocks import a, b, c, d, x, z, p, q, zero, build


def paths_of_length(n):
    paths = [a,b,c,d]
    for _ in range(n-1):
        paths = [w+g for w in paths for g in (a,b,c,d) if endpoint(w)[1] == endpoint(g)[0]]
    return paths


def normal(word):
    if word[0] == "e":
        return word, 0
    power = 0
    while True:
        for i in range(len(word)-3):
            part = word[i:i+4]
            if part == x+p:
                word = word[:i] + p+z + word[i+4:]
                break
            if part == z+q:
                word = word[:i] + q+x + word[i+4:]
                power += 1
                break
        else:
            return word, power


def family(depth):
    base = [zero(w) for w in paths_of_length(depth)] + [difference(x+p,p+z)]
    anchor = build(base+[difference(z+q,q+x)])
    negative = build(base+[[(1,z+q),(1,q+x)]])
    assert negative.basis == anchor.basis
    bases = {k:[normal(w)[0] for w in ws] for k,ws in anchor.basis.items()}
    signs = {k:np.array([(-1)**normal(w)[1] for w in ws],dtype=np.int64)
             for k,ws in anchor.basis.items()}
    assert all(len(ws) == len(set(ws)) for ws in bases.values())
    coefficients = []
    for _ in range(3):
        coefficients.append(engine.Algebra(3,anchor.cartan(),{}))
    for (i,j,k), matrix in anchor.M.items():
        for l,w in enumerate(bases[i,j]):
            for h,v in enumerate(bases[j,k]):
                if w[0] == "e":
                    term, degree = v, 0
                elif v[0] == "e":
                    term, degree = w, 0
                elif len(v)+len(w) >= depth:
                    continue
                else:
                    term, degree = normal(v+w)
                assert degree <= 2
                coefficients[degree].M[i,j,k][l,h,bases[i,k].index(term)] = 1

    def fiber(parameter):
        result = engine.Algebra(3,anchor.cartan(),{})
        for key in result.M:
            result.M[key] = sum(parameter**j * a.M[key] for j,a in enumerate(coefficients)) % engine.PR
        return result

    positive, minus = fiber(1), fiber(-1)
    for (i,j,k), matrix in anchor.M.items():
        assert np.array_equal(positive.M[i,j,k],matrix)
        change = signs[i,j][:,None,None] * signs[j,k][None,:,None] * signs[i,k][None,None,:]
        assert np.array_equal((change * minus.M[i,j,k]) % engine.PR,negative.M[i,j,k])
    return fiber


def quadratic_determinant(matrix, linear, quadratic):
    if not np.any(quadratic):
        return regular_pencil_determinant(matrix+linear,matrix-linear)
    changed = np.abs(linear)+np.abs(quadratic)
    if np.count_nonzero(np.any(changed,axis=0)) < np.count_nonzero(np.any(changed,axis=1)):
        matrix, linear, quadratic, changed = matrix.T, linear.T, quadratic.T, changed.T
    active = np.flatnonzero(np.any(changed,axis=1))
    n = len(active)
    base = flint.fmpz_mat(matrix.tolist())
    determinant = base.det()
    assert determinant
    inclusion = np.zeros((len(matrix),n),dtype=np.int64)
    inclusion[active,np.arange(n)] = 1
    columns = flint.fmpq_mat(base).solve(flint.fmpq_mat(inclusion.tolist()))
    first, second = [flint.fmpq_mat(m[active].tolist())*columns for m in (linear,quadratic)]
    block = flint.fmpq_mat(2*n,2*n)
    for i in range(n):
        block[n+i,i] = -1
        for j in range(n):
            block[i,j], block[i,j+n] = first[i,j], second[i,j]
    characteristic = block.charpoly()
    values = [determinant*(-1)**i*characteristic[2*n-i] for i in range(2*n+1)]
    assert all(v.denominator == 1 for v in values)
    return list(map(int,values))


def seven():
    fiber = family(7)
    low, base, high = map(fiber,(1,2,3))
    assert base.total_dim() == 57
    fan = engine.close_fan(base,max_ch=200)
    assert fan["closed"]
    rays = sorted(fan["rays"])
    cones = sorted(tuple(sorted(rays.index(g) for g in ch)) for ch in fan["chamber_list"])
    certify.check_cover(rays,cones)
    pairs = certify.pairs_for(cones)
    witnesses = []
    for index,(i,j) in enumerate(pairs):
        g,h = rays[i],rays[j]
        rng = Random(83100+index)
        greatest, records = None, []
        for _ in range(40):
            points = [[rng.randint(-2,2) for _ in range(certify.layout(base,r)[1])]
                      for r in ([g] if g == h else [g,h])]
            center, width = certify.tangent_matrix(base,g,h,points)
            if width == 0:
                break
            left = certify.tangent_matrix(low,g,h,points)[0]
            right = certify.tangent_matrix(high,g,h,points)[0]
            assert np.all((right-left)%2 == 0)
            linear, quadratic = (right-left)//2, (right+left)//2-center
            order = np.argsort(np.count_nonzero(linear,axis=1)+np.count_nonzero(quadratic,axis=1),
                               kind="stable")
            rows = order[certify.independent_rows(center[order],101)]
            if len(rows) < width:
                continue
            poly = flint.fmpz_poly(quadratic_determinant(center[rows],linear[rows],quadratic[rows]))
            new = poly if greatest is None else greatest.gcd(poly)
            for value in (-2,-1):
                while new.degree() and new(value) == 0:
                    new = new // flint.fmpz_poly([-value,1])
            if greatest is None or new.degree() < greatest.degree():
                records.append({"point":points,"rows":list(map(int,rows)),"determinant":list(map(int,poly))})
            greatest = new
            if greatest.degree() == 0:
                break
        else:
            raise AssertionError((g,h))
        witnesses.append(records)
    return {"label":"seventh radical truncation","dimension":57,"center":2,"excluded":[0,1],
            "rays":rays,"cones":cones,"pairs":pairs,"minors":witnesses}


def pivot_columns(matrix):
    reduced, rank = flint.nmod_mat(*matrix.shape,(matrix % 101).ravel().tolist(),101).rref()
    columns = []
    j = 0
    for i in range(rank):
        while not reduced[i,j]:
            j += 1
        columns.append(j)
        j += 1
    return columns


def polynomial_kernel(parts, rows, columns, free):
    # Interpolate a degree-three vector and then multiply it by the original polynomial matrix.
    degree = 3
    nodes, values = [], []
    candidate = 2
    while len(nodes) < degree+3:
        t = candidate
        candidate += 1
        matrix = parts[0] + t*parts[1] + t*t*parts[2]
        square = flint.fmpz_mat(matrix[rows][:,columns].tolist())
        rhs = flint.fmpz_mat((-matrix[rows][:,[free]]).tolist())
        try:
            solution = square.solve(rhs)
        except (ZeroDivisionError,ValueError):
            continue
        nodes.append(t)
        values.append([Fraction(int(v.numerator),int(v.denominator)) for v in solution.entries()])

    first = nodes[:degree+1]
    equations = []
    for h in range(degree+1,len(nodes)):
        weights = [prod(Fraction(nodes[h]-v,t-v) for v in first if v != t) for t in first]
        for k in range(len(columns)):
            row = [values[h][k]*nodes[h]**j - sum(weights[i]*values[i][k]*t**j
                                                  for i,t in enumerate(first)) for j in range(degree+1)]
            if any(row):
                scale = lcm(*(v.denominator for v in row))
                equations.append([int(scale*v) for v in row])
    kernel, nullity = flint.fmpz_mat(equations).nullspace()
    assert nullity == 1
    denominator = flint.fmpz_poly([int(kernel[j,0]) for j in range(degree+1)])
    lagrange = []
    for t in first:
        assert denominator(t) != 0
        pol = flint.fmpq_poly([int(denominator(t))])
        for v in first:
            if v != t:
                pol = pol*flint.fmpq_poly([-v,1])/(t-v)
        lagrange.append(pol)
    polys = [None]*parts[0].shape[1]
    polys[free] = flint.fmpq_poly(denominator)
    for k,position in enumerate(columns):
        polys[position] = sum((lagrange[i]*flint.fmpq(values[i][k].numerator,values[i][k].denominator)
                               for i in range(degree+1)),flint.fmpq_poly())
    scale = lcm(*(int(pol.denom()) for pol in polys))
    vectors = [[int((pol*scale)[i]) for pol in polys] for i in range(degree+1)]
    content = gcd(*(v for row in vectors for v in row))
    vectors = [[v//content for v in row] for row in vectors]
    matrices = [flint.fmpz_mat(m.tolist()) for m in parts]
    compressed = [flint.fmpz_mat(len(row),1,row) for row in vectors]
    for h in range(degree+3):
        coefficient = sum((matrices[j]*compressed[h-j] for j in range(3) if 0 <= h-j <= degree),
                          flint.fmpz_mat(parts[0].shape[0],1))
        assert not any(coefficient.entries())
    assert any(row[free] for row in vectors)
    return vectors


def eight():
    fiber = family(8)
    algebras = [fiber(t) for t in (0,1,-1,2)]
    assert algebras[-1].total_dim() == 73
    g = (-4,3,3)
    width = certify.layout(algebras[-1],g)[1]
    assert width == 240
    point = list(map(int,np.random.default_rng(732).integers(1,certify.ENTRY+1,size=width)))

    def tangent(algebra, coordinates):
        mat = certify.matrix_at(algebra,g,certify.point_of(algebra,g,coordinates))[0]
        return np.asarray(certify.lift(mat),dtype=np.int64)

    zero_value, plus, minus, at_two = [tangent(alg,point) for alg in algebras]
    assert np.all((plus-minus)%2 == 0)
    linear, quadratic = (plus-minus)//2, (plus+minus)//2-zero_value
    assert np.array_equal(zero_value+2*linear+4*quadratic,at_two)
    columns = pivot_columns(at_two)
    free, = set(range(width))-set(columns)
    rows = pivot_columns(at_two[:,columns].T)
    assert len(rows) == len(columns) == width-1
    unit = [int(i==free) for i in range(width)]
    directions = [tangent(alg,unit) for alg in algebras]
    assert all(np.array_equal(m,directions[0]) for m in directions)
    extent = flint.fmpz_mat(directions[0].tolist()).rank()
    assert extent == 6
    vectors = [polynomial_kernel([zero_value+s*directions[0],linear,quadratic], rows,columns,free)
               for s in range(extent+1)]
    return {"label":"eighth radical truncation","dimension":73,"weight":g,"width":width,"point":point,
            "free_column":free,"pivot_columns":columns,"pivot_rows":rows,"minor_prime":101,
            "direction_rank":extent,"kernel_coefficients":vectors}


if __name__ == "__main__":
    emit("doubled-line-quantum-transport-truncations",[seven(),eight()])
