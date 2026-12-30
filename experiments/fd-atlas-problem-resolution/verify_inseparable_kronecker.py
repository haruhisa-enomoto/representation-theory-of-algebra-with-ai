"""Check the displayed matrices of the FDA23-010 witness over rational functions."""

import argparse
import json
import platform
from pathlib import Path

from sage.all import GF, PolynomialRing, identity_matrix, matrix, zero_matrix
from sage.version import version as sage_version


def rational_function_field(name):
    ring = PolynomialRing(GF(2), name)
    field = ring.fraction_field()
    return field, field(ring.gen())


def certify():
    k0, t = rational_function_field("t")
    ident = identity_matrix(k0, 2)
    unit = matrix(k0, [[0, t], [1, 0]])
    assert unit**2 == t * ident

    # The five 4-by-4 templates realize the triangular algebra faithfully.
    # Each scalar entry expands to a 2-by-2 block on the basis (1,u).
    e = matrix(k0, 4, 4, {(0, 0): 1})
    f = identity_matrix(k0, 4) - e
    arrows = [matrix(k0, 4, 4, {(0, i): 1}) for i in range(1, 4)]
    templates = [e, f, *arrows]
    basis = [b.tensor_product(z) for b in templates for z in [ident, unit]]
    basis_rank = matrix(k0, [b.list() for b in basis]).rank()
    assert basis_rank == 10
    central = identity_matrix(k0, 4).tensor_product(unit)
    assert central**2 == t * identity_matrix(k0, 8)
    assert all(central * b == b * central for b in basis)

    # Check all 100 products against e^2=e, f^2=f, e a_i=a_i=a_i f.
    for i in range(5):
        for j in range(5):
            if i == j and i < 2:
                target = i
            elif i == 0 and j >= 2:
                target = j
            elif i >= 2 and j == 1:
                target = i
            else:
                target = None
            for a in range(2):
                for b in range(2):
                    expected = zero_matrix(k0, 8)
                    if target is not None:
                        expected = t**((a + b) // 2) * basis[2*target + (a+b) % 2]
                    assert basis[2*i+a] * basis[2*j+b] == expected

    # Base change t -> u^2. The inseparable companion acquires a Jordan
    # block, so a larger residue field need not split an indecomposable.
    l0, u = rational_function_field("u")
    companion = matrix(l0, [[0, u**2], [1, 0]])
    nilpotent = companion - u * identity_matrix(l0, 2)
    assert nilpotent.rank() == 1 and nilpotent**2 == zero_matrix(l0, 2)
    return {
        "target": "FDA23-010",
        "sage": sage_version,
        "python": platform.python_version(),
        "matrix_base": "F_2(t)",
        "coefficient_extension": "F_2(u), t maps to u^2",
        "theorem_base": "separable closure of F_2(t)",
        "faithful_matrix_size": 8,
        "basis_rank": int(basis_rank),
        "basis_products_checked": len(basis)**2,
        "central_square": "t times the identity",
        "radical_template_count_over_L": 3,
        "companion_minus_u_identity_rank": int(nilpotent.rank()),
        "companion_minus_u_identity_square_zero": True,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    certificate = certify()
    args.output.write_text(json.dumps(certificate, indent=2) + "\n")
    print(json.dumps(certificate))
