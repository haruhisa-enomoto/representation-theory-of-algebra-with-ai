"""Exact necessary graded Euler conditions for finite self-injective dimension.

The input C(z)[i,j] is the graded dimension of e_i A e_j for a split
basic positive grading with A_0=k^r. GSC claim 67 proves that finite left
self-injective dimension requires C(z)^T C(z^-1)^-1 to be integral
Laurent-polynomial; the right condition is the same test for C^T.
Passing either test is only a necessary condition.
"""

from functools import lru_cache

import sympy as sp


def _fraction_record(value, z):
    numerator, denominator = sp.fraction(sp.cancel(value))
    num = sp.Poly(numerator, z, domain=sp.QQ)
    den = sp.Poly(denominator, z, domain=sp.QQ)
    monomial = len(den.terms()) == 1
    integral = monomial and all(
        (coefficient / den.LC()).q == 1 for coefficient in num.all_coeffs()
    )
    return {
        "numerator": [str(x) for x in reversed(num.all_coeffs())],
        "denominator": [str(x) for x in reversed(den.all_coeffs())],
        "integral_laurent": bool(integral),
    }


@lru_cache(maxsize=None)
def graded_euler_obstruction(layers):
    """Return exact fraction certificates from an immutable tuple of layers.

Layer d is the square nonnegative integer matrix dim(e_i A_d e_j).
Its realization by a homogeneous bound quiver is the caller's obligation.
No algebra or module operation is implemented by this polynomial routine.
"""
    if not layers or not layers[0]:
        raise ValueError("a nonempty constant layer is required")
    size = len(layers[0])
    for layer in layers:
        if len(layer) != size or any(len(row) != size for row in layer):
            raise ValueError("all layers must be square of the same size")
        if any(type(x) is not int or x < 0 for row in layer for x in row):
            raise ValueError("graded dimensions must be nonnegative integers")
    if layers[0] != tuple(
        tuple(int(i == j) for j in range(size)) for i in range(size)
    ):
        raise ValueError("the constant layer must be the identity")
    z = sp.Symbol("z")
    cartan = sum(
        (sp.Matrix(layer) * z**degree for degree, layer in enumerate(layers)),
        sp.zeros(size),
    )
    reversed_cartan = cartan.subs(z, 1 / z)
    determinant = sp.Poly(sp.expand(cartan.det()), z)
    left = cartan.T * reversed_cartan.inv()
    right = cartan * reversed_cartan.T.inv()
    left_records = [[_fraction_record(left[i, j], z) for j in range(size)] for i in range(size)]
    right_records = [[_fraction_record(right[i, j], z) for j in range(size)] for i in range(size)]
    return {
        "determinant_coefficients": [int(x) for x in reversed(determinant.all_coeffs())],
        "left_euler": left_records,
        "right_euler": right_records,
        "left_finite_not_obstructed": all(x["integral_laurent"] for row in left_records for x in row),
        "right_finite_not_obstructed": all(x["integral_laurent"] for row in right_records for x in row),
    }
