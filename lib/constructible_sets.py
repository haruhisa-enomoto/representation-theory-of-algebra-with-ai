"""Exact constructible sets over an algebraic closure of QQ.

A basic clause is equations=0 and nonzero!=0. Projection removes one
coordinate using univariate ideal membership, with a uniform coefficient
bound; it does not replace an image by its Zariski closure. Dimension uses
localization and a Gröbner initial ideal. These routines are finite but may
be expensive. No resource cap silently truncates their output.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations

import sympy as sp


@dataclass(frozen=True)
class BasicSet:
    equations: tuple = ()
    nonzero: sp.Expr = sp.Integer(1)


def normalize(clause, variables):
    equations = [sp.expand(f) for f in clause.equations if f != 0]
    nonzero = sp.expand(clause.nonzero)
    if not variables:
        return None if any(equations) or nonzero == 0 else BasicSet()
    if equations:
        basis = sp.groebner(equations, *variables, order="grevlex", domain=sp.QQ)
        if basis.contains(sp.Integer(1)):
            return None
        nonzero = sp.expand(basis.reduce(nonzero)[1])
        equations = [p.as_expr() for p in basis.polys]
    if nonzero == 0:
        return None
    if equations and nonzero.free_symbols:
        inverse = sp.Dummy("nonempty_inverse")
        localized = sp.groebner(equations + [inverse * nonzero - 1],
                               *variables, inverse, order="grevlex", domain=sp.QQ)
        if localized.contains(sp.Integer(1)):
            return None
    if not nonzero.free_symbols:
        nonzero = sp.Integer(1)
    else:
        # Multiplicity and nonzero rational factors do not affect an open set.
        nonzero = sp.Poly(nonzero, *variables, domain=sp.QQ).sqf_part().monic().as_expr()
    return BasicSet(tuple(equations), nonzero)


def simplify(clauses, variables):
    result = set()
    for clause in clauses:
        reduced = normalize(clause, variables)
        if reduced == BasicSet():
            return [BasicSet()]
        if reduced is not None:
            result.add(reduced)
    return sorted(result, key=str)


def intersect(left, right, variables):
    return simplify([BasicSet(a.equations + b.equations, a.nonzero * b.nonzero)
                     for a in left for b in right], variables)


def complement(clauses, variables):
    result = [BasicSet()]
    for clause in simplify(clauses, variables):
        opposite = [BasicSet((), f) for f in clause.equations]
        opposite.append(BasicSet((clause.nonzero,), sp.Integer(1)))
        result = intersect(result, opposite, variables)
    return result


def nonzero_minors(matrix, size, *, last_column=False):
    if size == 0:
        return [sp.Integer(1)]
    if size > min(matrix.rows, matrix.cols):
        return []
    values = set()
    columns = (combinations(range(matrix.cols - 1), size - 1) if last_column
               else combinations(range(matrix.cols), size))
    for chosen in columns:
        chosen = tuple(chosen) + ((matrix.cols - 1,) if last_column else ())
        for rows in combinations(range(matrix.rows), size):
            value = sp.expand(matrix.extract(rows, chosen).det())
            if value == 0:
                continue
            if not value.free_symbols:
                return [sp.Integer(1)]
            values.add(value)
    return sorted(values, key=str)


def rank_increases(matrix, column, variables):
    """The locus on which adjoining one column increases matrix rank."""
    assert column.shape == (matrix.rows, 1)
    combined = matrix.row_join(column)
    clauses = []
    for rank in range(min(matrix.rows, matrix.cols) + 1):
        equations = tuple(nonzero_minors(matrix, rank + 1))
        for minor in nonzero_minors(combined, rank + 1, last_column=True):
            clauses.append(BasicSet(equations, minor))
    return simplify(clauses, variables)


def _constant_pivot_reduction(matrix, target):
    """Preserve target membership in the image by invertible operations."""
    matrix, target = matrix.copy(), target.copy()
    while True:
        pivot = next(((i, j) for i in range(matrix.rows) for j in range(matrix.cols)
                      if matrix[i, j] != 0 and not matrix[i, j].free_symbols), None)
        if pivot is None:
            break
        i, j = pivot
        matrix.row_swap(0, i)
        target.row_swap(0, i)
        matrix.col_swap(0, j)
        scalar = matrix[0, 0]
        target = (target[1:, :] - matrix[1:, :1] * target[0, 0] / scalar).applyfunc(sp.expand)
        matrix = (matrix[1:, 1:] - matrix[1:, :1] * matrix[:1, 1:] / scalar).applyfunc(sp.expand)
    columns = [j for j in range(matrix.cols) if any(matrix[:, j])]
    return matrix.extract(range(matrix.rows), columns), target


def project_one(clauses, variables, eliminated):
    """Exact existential projection along one affine-line coordinate.

For f_i(y)=0 and g(y)!=0, let D>=max(1,deg f_i), E=deg g.
There is a permissible root over an algebraically closed field iff
g**D is not in (f_i). Membership, when true, has multipliers of degrees
at most max(D*E,D-1). The coefficient matrix therefore gives rank tests
uniformly even where leading coefficients vanish.
"""
    variables = tuple(variables)
    if eliminated not in variables:
        raise ValueError("The eliminated coordinate must be in variables")
    remaining = tuple(v for v in variables if v != eliminated)
    output = []
    for clause in simplify(clauses, variables):
        expressions = clause.equations + (clause.nonzero,)
        if not any(eliminated in expression.free_symbols for expression in expressions):
            output.append(clause)
            continue
        polynomials = [sp.Poly(f, eliminated) for f in clause.equations]
        d = max([1] + [int(f.degree()) for f in polynomials])
        g = sp.Poly(clause.nonzero, eliminated)
        e = int(g.degree())
        bound = max(d * e, d - 1)
        degree = bound + d
        matrix = sp.zeros(degree + 1, len(polynomials) * (bound + 1))
        for i, polynomial in enumerate(polynomials):
            for shift in range(bound + 1):
                for exponent in range(int(polynomial.degree()) + 1):
                    matrix[exponent + shift, i * (bound + 1) + shift] = polynomial.nth(exponent)
        power = sp.Poly(g.as_expr() ** d, eliminated)
        target = sp.Matrix([power.nth(j) for j in range(degree + 1)])
        matrix, target = _constant_pivot_reduction(matrix, target)
        output.extend(rank_increases(matrix, target, remaining))
    return simplify(output, remaining)


def project(clauses, variables, eliminated):
    remaining = tuple(variables)
    result = list(clauses)
    for variable in eliminated:
        result = project_one(result, remaining, variable)
        remaining = tuple(v for v in remaining if v != variable)
    return result


def dimension(clauses, variables):
    """Dimension of a constructible set; -1 denotes the empty set."""
    answer = -1
    variables = tuple(variables)
    for clause in simplify(clauses, variables):
        if not variables:
            answer = max(answer, 0)
            continue
        equations = list(clause.equations)
        ambient = variables
        if clause.nonzero != 1:
            inverse = sp.Dummy("localization_inverse")
            ambient += (inverse,)
            equations.append(inverse * clause.nonzero - 1)
        if not equations:
            answer = max(answer, len(ambient))
            continue
        basis = sp.groebner(equations, *ambient, order="grevlex", domain=sp.QQ)
        if basis.contains(sp.Integer(1)):
            continue
        supports = [{i for i, exponent in enumerate(p.LM(order=basis.order).exponents) if exponent}
                    for p in basis.polys]
        for height in range(len(ambient) + 1):
            if any(all(set(chosen) & support for support in supports)
                   for chosen in combinations(range(len(ambient)), height)):
                answer = max(answer, len(ambient) - height)
                break
    return answer
