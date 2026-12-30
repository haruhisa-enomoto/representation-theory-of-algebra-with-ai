"""Check finite inputs and Cartan identities for the below-5000 investigation.

This reconstructs four saved right E-modules with Python QPA and checks their
socles. SymPy checks scalar linear identities, not algebra/module operations.
No final ARC algebra is materialized, and no all-degree Ext claim is computed.
"""

import argparse
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import platform
import re

import qpa
import sympy as sp


G = sp.Matrix([[32, 16, 16, 8], [16, 16, 8, 8],
               [16, 8, 16, 8], [8, 8, 8, 8]])
H_V = sp.Matrix([[2, 2, 2, 2], [16, 14, 16, 14],
                 [16, 16, 14, 14], [48, 32, 32, 18]])
EXPECTED_SOCLES = [[0, 0, 0, 1], [0, 0, 1, 2],
                    [0, 1, 0, 2], [1, 2, 2, 0]]


def make_core(field, record):
    paths = qpa.PathAlgebra(field, qpa.Quiver(
        record["vertices"], [tuple(a) for a in record["arrows"]]))
    relations = []
    for expression in record["relations"]:
        terms = re.findall(r"\((-?\d+)\)\*([A-Za-z0-9_*^]+)", expression)
        assert "+".join(f"({c})*{w}" for c, w in terms) == expression
        value = paths.zero()
        for coefficient, word in terms:
            term = None
            for factor in word.split("*"):
                name, _, exponent = factor.partition("^")
                for _ in range(int(exponent or "1")):
                    generator = paths.generator(name)
                    term = generator if term is None else term * generator
            value += term.scale_left(field.element(int(coefficient)))
        relations.append(value)
    return paths.quotient(relations)


def load_module(algebra, field, core, row):
    dimensions = row["dimension_vector"]
    actions = []
    for (source, target, name), entries in zip(
            core["arrows"], row["arrow_actions"], strict=True):
        nr = dimensions[core["vertices"].index(source)]
        nc = dimensions[core["vertices"].index(target)]
        matrix = [[field.element(0) for _ in range(max(1, nc))]
                  for _ in range(max(1, nr))]
        for i, j, value in entries:
            fraction = Fraction(value)
            matrix[i][j] = field.element(fraction.numerator, fraction.denominator)
        actions.append((name, matrix))
    wrapper = qpa.QuiverAlgebra.from_quotient_algebra(algebra)
    module = wrapper.right_module_over_path_algebra_with_dimensions(dimensions, actions)
    assert module is not None
    return module


def integer_matrix(matrix):
    assert all(v.is_Integer for v in matrix)
    return [[int(v) for v in row] for row in matrix.tolist()]


def check_cartan_identities():
    variables = sp.symbols("k:12")
    fixed = [48, 32, 32, 18]
    k = sp.Matrix(4, 4, lambda i, j: variables[3*i+j] if j < 3 else fixed[i])
    h = G.inv() * k * G
    dimension = sum(k * G)
    coefficients = sp.Matrix([[60, 36, 36], [96, 72, 72],
                              [96, 72, 72], [24, 0, 0]])
    one_side = 4256 + 12*h[3, 3] + sum(
        coefficients[i, j]*k[i, j] for i in range(4) for j in range(3))
    assert sp.expand(dimension - one_side) == 0
    positive = (9*h[1, 0] + 18*h[1, 1] + 18*h[1, 2]
                + 9*h[2, 0] + 18*h[2, 1] + 18*h[2, 2]
                + 162*k[0, 0] + 108*k[0, 1] + 108*k[0, 2])
    correction = (sp.Rational(21, 2)*(h[3, 0]-48)
                  + 21*(h[3, 1]-32) + 21*(h[3, 2]-32))
    assert sp.expand(dimension - 5348 - positive - correction) == 0
    # Under the two-sided equalities, dim V is 5348 modulo 9 and is a
    # multiple of gcd(72,48,48,32)=8. The first possible value is 5384.
    assert 5384 % 8 == 0 and (5384-5348) % 9 == 0
    assert all(v % 8 or (v-5348) % 9 for v in range(5348, 5384))
    return {"single_evaluation_V_lower_bound": 4256,
            "single_evaluation_triangular_lower_bound": 5056,
            "both_evaluations_linear_V_lower_bound": 5348,
            "both_evaluations_integer_V_lower_bound": 5384,
            "both_evaluations_triangular_lower_bound": 6184,
            "single_evaluation_nonnegative_coefficients": integer_matrix(coefficients),
            "identities_checked_in_free_variables": 12}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--core", type=Path,
                        default=Path("data/auslander-reiten-counterexample/tensor-first-core.json"))
    parser.add_argument("--modules", type=Path,
                        default=Path("data/auslander-reiten-counterexample/periodic-quotient-arc.json"))
    parser.add_argument("--output", type=Path,
                        default=Path("data/auslander-reiten-counterexample/arc-5000-obstructions.json"))
    args = parser.parse_args()
    core = json.loads(args.core.read_text())
    saved = json.loads(args.modules.read_text())
    assert saved["verification_status"] == "passed"
    assert saved["core_sha256"] == sha256(args.core.read_bytes()).hexdigest()
    field = qpa.Field.rational()
    algebra = make_core(field, core)
    assert algebra.dimension() == "200"
    assert sp.Matrix([p.dimension_vector for p in algebra.indecomposable_projectives()]) == G
    rows = []
    for i, row in enumerate(saved["rows"]):
        module = load_module(algebra, field, core, row)
        assert module.dimension_vector == list(H_V.row(i))
        socle = module.socle().dimension_vector
        assert socle == EXPECTED_SOCLES[i] and socle[i] == 0
        rows.append({"vertex": i, "dimension_vector": module.dimension_vector,
                     "socle": socle, "same_vertex_socle_zero": True})
        print(f"row {i}: dimension {module.dimension}, socle {socle}", flush=True)
    h_f = H_V + 2*sp.eye(4)
    d_f = G*h_f
    k_f = d_f*G.inv()
    assert sum(d_f) == 10896 and min(h_f) > 0 and min(k_f) > 0
    s = sp.Matrix([[1, 1, 1, 1], [0, -1, 0, 0],
                   [0, 0, -1, 0], [0, 0, 0, -1]])
    apparent = 2*sum(s.T*G*s) + sum(s.T*d_f*s)
    assert apparent == 3456
    corner_g = sp.Matrix([[20, 12, 16, 6], [12, 20, 16, 2],
                          [16, 16, 24, 8], [6, 2, 8, 6]])
    corner_f = sp.Matrix([[496, 528, 832, 320], [528, 496, 832, 352],
                          [832, 832, 1344, 528], [320, 352, 528, 188]])
    corner_left = corner_g.inv()*corner_f
    assert sum(corner_g) == 190 and sum(corner_f) == 9308
    assert corner_g.det() == 4096 and corner_left[0, 0] == -sp.Rational(17, 2)
    output = {"date": datetime.now().astimezone().isoformat(), "agent": "/root",
              "backend": "Python QPA", "qpa_version": version("qpa-rust"),
              "python_version": platform.python_version(), "sympy_version": sp.__version__,
              "field": "Q", "conventions": "QPA right modules; traversal-order paths; ee,ef,fe,ff",
              "core_sha256": sha256(args.core.read_bytes()).hexdigest(),
              "modules_sha256": sha256(args.modules.read_bytes()).hexdigest(),
              "scope": "Four saved-module socles, formal Cartan identities, and multiplicity arithmetic. No final ARC pair or all-degree Ext computation.",
              "rows": rows, "cartan_bounds": check_cartan_identities(),
              "F_corner_dimensions": integer_matrix(d_f),
              "F_left_multiplicities": integer_matrix(h_f),
              "F_right_multiplicities": integer_matrix(k_f),
              "apparent_mutation_Euler_dimension": int(apparent),
              "apparent_mutation_is_counterexample": False,
              "corner_cartan_determinant": int(corner_g.det()),
              "corner_formal_left_multiplicities": [[str(v) for v in row]
                                                      for row in corner_left.tolist()],
              "corner_connecting_bimodule_projective_on_either_side": False,
              "verification_status": "passed"}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print("Exact Cartan identities and positivity checks passed.", flush=True)


if __name__ == "__main__":
    main()
