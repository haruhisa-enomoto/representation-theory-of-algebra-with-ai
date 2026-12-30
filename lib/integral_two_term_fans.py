"""Integer tangent matrices for two-term presentations of a normalized Schurian algebra."""

from itertools import product
from random import Random

from sympy import ZZ
from sympy.polys.matrices import DomainMatrix


def copies(vector, sign):
    return [(vertex, j) for vertex, x in enumerate(vector) for j in range(max(0, sign * x))]


def tangent_form(source, target, products):
    """Return the coefficient matrix of (a,b) -> d_target a - b d_source."""
    def slots(domain, codomain):
        return [(i, j) for i in codomain for j in domain if (i[0], i[0], j[0]) in products]

    sm, sp = copies(source, -1), copies(source, 1)
    tm, tp = copies(target, -1), copies(target, 1)
    left, right = slots(sm, tm), slots(sp, tp)
    first = {slot: k for k, slot in enumerate(slots(sm, sp))}
    offset = 0 if source == target else len(first)
    second = {slot: k + offset for k, slot in enumerate(slots(tm, tp))}
    size = max([*first.values(), *second.values()], default=-1) + 1
    rows = slots(sm, tp)
    terms = []
    for row, (i, j) in enumerate(rows):
        for h in tm:
            if (i[0], h[0], j[0]) in products:
                terms.append((row, left.index((h, j)), second[i, h], 1))
        for h in sp:
            if (i[0], h[0], j[0]) in products:
                terms.append((row, len(left) + right.index((i, h)), first[h, j], -1))
    return len(rows), len(left) + len(right), size, terms


def evaluate(form, coefficients):
    nrows, ncols, nvars, terms = form
    if len(coefficients) != nvars:
        raise ValueError("Wrong number of differential coefficients")
    matrix = [[0] * ncols for _ in range(nrows)]
    for i, j, k, sign in terms:
        matrix[i][j] += sign * coefficients[k]
    return matrix


def independent_columns_mod_two(matrix):
    basis = {}
    columns = []
    for j, col in enumerate(zip(*matrix)):
        value = sum((x % 2) << i for i, x in enumerate(col))
        while value:
            pivot = (value & -value).bit_length() - 1
            if pivot in basis:
                value ^= basis[pivot]
            else:
                basis[pivot] = value
                columns.append(j)
                break
        if len(columns) == len(matrix):
            break
    return columns


def choose_differential(ray, products, rng):
    form = tangent_form(ray, ray, products)
    for trial in range(50000):
        density = (0.5, 0.7, 0.85)[trial % 3]
        values = [int(rng.random() < density) for _ in range(form[2])]
        matrix = evaluate(form, values)
        if len(independent_columns_mod_two(matrix)) == len(matrix):
            return values
    raise ValueError(f"No binary differential found at {ray}")


def certify_compatible_pairs(rays, cones, products, seed):
    """Choose integral differentials and full-row unit minors on all listed cones.

    Return None if a chosen full minor is nonunimodular. This only rejects the
    selected differentials and pivots, and makes no claim about the algebra.
    """
    pairs = sorted({pair for cone in cones for pair in product(cone, repeat=2)})
    rng = Random(seed)
    differentials = [choose_differential(ray, products, rng) for ray in rays]
    minors = []
    for a, b in pairs:
        form = tangent_form(rays[a], rays[b], products)
        values = differentials[a] if a == b else differentials[a] + differentials[b]
        matrix = evaluate(form, values)
        columns = independent_columns_mod_two(matrix)
        if len(columns) != len(matrix):
            raise ValueError(f"Deficient tangent matrix at {a}, {b}")
        determinant = 1
        if matrix:
            minor = [[row[j] for j in columns] for row in matrix]
            determinant = int(DomainMatrix.from_list(minor, ZZ).det())
        if abs(determinant) != 1:
            return None
        minors.append([a, b, columns, determinant])
    return differentials, minors
