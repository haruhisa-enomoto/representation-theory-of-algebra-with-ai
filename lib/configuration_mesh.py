"""Compile configuration u-equations in inverse-Hom torus coordinates.

Inputs are certified module Hom dimensions, g-vectors, and dimension vectors
for a complete list of indecomposables of a basic representation-finite
complex algebra. This module performs integer matrix and monomial arithmetic;
it does not enumerate modules or certify the input algebra.
"""

import sympy as sp


def configuration_mesh_equations(hom, g_vectors, dimension_vectors):
    """Return Laurent coordinate maps and denominator-cleared mesh equations.

    Module coordinates come first, followed by the shifted projectives.
    Each equation is a list of signed monomials with ``t`` and ``y`` exponents.
    Its t-coordinates must remain invertible after clearing denominators.
    """
    h = sp.Matrix(hom)
    g = sp.Matrix(g_vectors)
    d = sp.Matrix(dimension_vectors)
    count = h.rows
    rank = g.cols
    if not count or h.cols != count or g.rows != count or d.shape != g.shape:
        raise ValueError("Incompatible Hom, g-vector, or dimension matrices")
    if any(not x.is_Integer for matrix in (h, g, d) for x in matrix):
        raise ValueError("Input matrices must have integer entries")
    inverse = h.inv()
    if any(not x.is_Integer for x in inverse):
        raise ValueError("The Hom matrix must be unimodular")
    compatibility = (h + h.T - g * d.T - d * g.T).row_join(d)
    compatibility = compatibility.col_join(d.T.row_join(sp.zeros(rank)))
    if any(x < 0 for x in compatibility):
        raise ValueError("Negative compatibility degree; check input conventions")
    t_map = (-inverse).row_join(-inverse * g)
    y_map = sp.zeros(rank, count).row_join(sp.eye(rank))
    equations = []
    for i in range(count + rank):
        first = t_map[:, i]
        second = t_map * compatibility.row(i).T
        shift = [-min(first[j], second[j], 0) for j in range(count)]
        equations.append([
            {"coefficient": 1,
             "t": [int(first[j] + shift[j]) for j in range(count)],
             "y": list(map(int, y_map[:, i]))},
            {"coefficient": 1,
             "t": [int(second[j] + shift[j]) for j in range(count)],
             "y": list(map(int, y_map * compatibility.row(i).T))},
            {"coefficient": -1, "t": list(map(int, shift)), "y": [0] * rank},
        ])
    return {
        "inverse_hom": [[int(x) for x in inverse.row(i)] for i in range(count)],
        "u_t_exponents": [list(map(int, t_map[:, i])) for i in range(count + rank)],
        "u_y_exponents": [list(map(int, y_map[:, i])) for i in range(count + rank)],
        "equations": equations,
    }
