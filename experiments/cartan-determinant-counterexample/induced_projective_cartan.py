"""Exact scalar borders for the current identity-domain construction.

Module Hom spaces and basicness are constructing-agent inputs. This program
only performs integer/polynomial arithmetic; it does not compute modules.
"""

import json
import platform
from itertools import combinations
from math import isqrt
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/cartan-determinant-counterexample/2026-10-25-induced-projective-cartan.json"
m = sp.symbols("m", integer=True)
d, s, b = map(sp.Integer, (318351, 297, 519))
D = sp.Matrix([s, s, s + 1])
K = sp.Matrix([d, d + 2, d + 5])
CR = sp.Matrix([[d + 1, d, d - 1],
                [d + 2, d + 1, d],
                [d + 4, d + 3, d + 1]])
CQ = sp.Matrix([[1, 0, b - 1], [1, 1, b], [3, 3, b]])
CB = CR + K * D.T
soc = (m + 1) * d + s - m + 1
U = sp.Matrix([(m + 1) * d - m + s,
               (m + 1) * d + s + 2,
               (m + 1) * d + s + 7])
end_e = (m + 4) * soc + 3 * m + 2
v = sp.Matrix([[(m + 4) * d + 3 * m + 1,
                (m + 4) * d + 2 * m + 1, (m + 4) * d]])
G = CR.row_join(sp.Matrix([0, 1, 1])).row_join(U).row_join(sp.Matrix([0, 0, 1]))
G = G.col_join(sp.Matrix([[1, 1, 1, 1, m + 1, 0]]))
G = G.col_join(v.row_join(sp.Matrix([[m + 4, end_e, m + 4]])))
G = G.col_join(sp.Matrix([[d, d, d, 1, soc, 1]]))
incoming_e = sp.Matrix([[(m + 4) * d + m,
                         (m + 4) * d, (m + 4) * (d - b + 1)]])
incoming_e += ((m + 4) * d + 4 * m + 5) * D.T
incoming_s = sp.Matrix([[d, d, d - b + 1]]) + (d + 1) * D.T
incoming = (CB - CQ).col_join(sp.ones(1, 3) + D.T)
incoming = incoming.col_join(incoming_e).col_join(incoming_s)
outgoing = CR.row_join(sp.Matrix([0, 1, 1]))
outgoing = outgoing.row_join(U + D).row_join(sp.Matrix([0, 0, 1]))
full = G.row_join(incoming).col_join(outgoing.row_join(CB))

# These integral row operations do not require G to be invertible.
ell = sp.Matrix([[1, -1, 0, 1, 0, 0]])
e_e = sp.Matrix([[0, 0, 0, 0, 1, 0]])
assert (ell * G + e_e).applyfunc(sp.expand).is_zero_matrix
assert (outgoing - G[:3, :] - D * e_e).is_zero_matrix
assert CB - incoming[:3, :] == CQ
a = (ell * incoming).applyfunc(sp.expand)
assert a == sp.Matrix([[-s, 1 - s, -s]])
T = CQ + D * a
old_det = d - m - 2
assert sp.factor(G.det()) == old_det

subsets = [I for size in (1, 2, 3) for I in combinations(range(3), size)]
adjunctions = []
exchanges = []
for I in subsets:
    factor = T.extract(I, I).det()
    assert abs(factor) > 1
    indices = list(range(6)) + [6 + i for i in I]
    determinant = sp.factor(full.extract(indices, indices).det())
    assert sp.expand(determinant - old_det * factor) == 0
    adjunctions.append({"subset": I, "factor": int(factor),
                        "determinant": str(determinant)})

    indices = [6 + i if i in I else i for i in range(3)] + [3, 4, 5]
    polynomial = sp.Poly(full.extract(indices, indices).det(), m)
    content = abs(int(polynomial.content()))
    shifted = sp.Poly(polynomial.as_expr().subs(m, m + 1), m)
    if content > 1:
        certificate = {"kind": "divisible", "divisor": content}
    elif all(c > 0 for c in shifted.all_coeffs()):
        assert shifted.TC() > 1
        certificate = {"kind": "positive_shifted_coefficients",
                       "coefficients_of_p_m_plus_1": list(map(int, shifted.all_coeffs()))}
    elif I == (2,):
        leading, linear, constant = map(int, polynomial.all_coeffs())
        certificates = []
        for unit in (-1, 1):
            discriminant = linear * linear - 4 * leading * (constant - unit)
            root = isqrt(discriminant)
            assert root * root < discriminant < (root + 1) * (root + 1)
            certificates.append({"unit": unit, "discriminant": discriminant,
                                 "floor_sqrt": root,
                                 "above_lower_square": discriminant - root * root,
                                 "below_upper_square": (root + 1) ** 2 - discriminant})
        certificate = {"kind": "nonsquare_discriminants", "certificates": certificates}
    else:
        raise AssertionError(f"No all-positive-m exclusion for {I}")
    exchanges.append({"subset": I, "determinant": str(sp.factor(polynomial.as_expr())),
                      "value_at_m_1": int(polynomial.eval(1)),
                      "value_at_m_d_minus_1": int(polynomial.eval(d - 1)),
                      "nonunit_certificate": certificate})


def entries(matrix):
    return [[str(value) for value in row] for row in matrix.tolist()]


image_h = sp.Integer(222)
cyclic_ann = sp.Matrix([[d, d - s, d - image_h - 1],
                        [d + 1, d - s, d - image_h],
                        [d + 3, d - s + 1, d - image_h]])
cyclic_in = cyclic_ann + K * sp.ones(1, 3)
cyclic_in = cyclic_in.col_join(sp.Matrix([[2, 2, 2]]))
cyclic_in = cyclic_in.col_join(sp.Matrix([[
    2 * (m + 4) * d + 6 * m + 6,
    (m + 4) * (d - s + 1) + (m + 4) * d + 4 * m + 5,
    2 * (m + 4) * d - (m + 4) * image_h + 4 * m + 5,
]]))
cyclic_in = cyclic_in.col_join(sp.Matrix([[2 * d + 1, 2 * d - s + 2,
                                          2 * d - image_h + 1]]))
cyclic_vertices = [0, 2, 2]
cyclic_out = G.extract(cyclic_vertices, range(6)) + sp.ones(3, 1) * e_e
cyclic_mutual = cyclic_in.extract(cyclic_vertices, range(3)) + sp.eye(3)
cyclic = G.row_join(cyclic_in).col_join(cyclic_out.row_join(cyclic_mutual))
cyclic_schur = sp.eye(3) + sp.ones(3, 1) * sp.Matrix([[-1, 0, -1]])
assert ell * cyclic_in == sp.Matrix([[-1, 0, -1]])
assert sp.factor(cyclic.det()) == m + 2 - d
assert cyclic_schur.det() == -1
dimension = (m * m + 21 * m + 110) * d - (m + 11) * image_h - m * m + 20 * m + 179
assert sp.expand(sum(cyclic) - dimension) == 0
actual_cyclic = cyclic.subs(m, d - 3)
assert all(x >= 0 for x in actual_cyclic)
assert actual_cyclic.det() == -1
assert actual_cyclic.rank() == 9

output = {
    "date": "2026-10-25", "agent": "/root", "field": "Q", "module_side": "right",
    "matrix_convention": "source-row Hom matrix; determinant equals basic Cartan determinant",
    "scope": "Exact polynomial matrices for seven induced-projective adjunctions, seven exchanges, and the specified three-cyclic-domain adjunction, for all integers m>=1 in the fixed construction. No module computations or global-dimension certificate.",
    "python_version": platform.python_version(), "sympy_version": sp.__version__,
    "parameters": {"d": int(d), "s": int(s), "b": int(b)},
    "object_order": ["P0", "P1", "P2", "Z", "E", "S2", "F0", "F1", "F2"],
    "full_Hom_matrix": entries(full), "quotient_Cartan": entries(CQ),
    "adjunction_Schur_matrix": entries(T), "old_determinant": str(old_det),
    "adjunctions": adjunctions, "exchanges": exchanges,
    "cyclic_triple": {
        "object_order": ["P0", "P1", "P2", "Z", "E", "S2", "N_f0", "N_c", "N_d"],
        "full_Hom_matrix": entries(cyclic), "Schur_matrix": entries(cyclic_schur),
        "determinant_formula": str(m + 2 - d), "dimension_formula": str(sp.expand(dimension)),
        "selected_m": int(d - 3), "actual_Hom_matrix": entries(actual_cyclic),
        "actual_determinant": int(actual_cyclic.det()), "rank": 9,
        "algebra_dimension": int(sum(actual_cyclic)),
        "homological_status": "Not certified by this scalar computation; see constructing notes.",
    },
}
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps({"adjunction_factors": [x["factor"] for x in adjunctions],
                  "exchanges": len(exchanges), "nonunit_for_all_m_ge_1": True,
                  "cyclic_triple_determinant": int(actual_cyclic.det()),
                  "cyclic_triple_dimension": int(sum(actual_cyclic)),
                  "python": platform.python_version(), "sympy": sp.__version__}))
