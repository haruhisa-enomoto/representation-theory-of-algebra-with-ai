"""Exact scalar effects of deleting inflated projectives from the cyclic triple.

The input matrix comes from induced_projective_cartan.py's durable output.
This program performs no algebra/module computation or resolution search.
"""

import hashlib
import json
import platform
from itertools import combinations
from math import isqrt
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "data/cartan-determinant-counterexample/2026-10-25-induced-projective-cartan.json"
OUTPUT = ROOT / "data/cartan-determinant-counterexample/2026-10-25-cyclic-projective-deletion-cartan.json"
source = json.loads(INPUT.read_text())
m = sp.symbols("m", integer=True)
matrix = sp.Matrix([[sp.sympify(x, locals={"m": m}) for x in row]
                    for row in source["cyclic_triple"]["full_Hom_matrix"]])
assert matrix.shape == (9, 9)
assert sp.factor(matrix.det()) == m - 318349

cases = []
for size in (1, 2, 3):
    for deleted in combinations(range(3), size):
        indices = [j for j in range(9) if j not in deleted]
        minor = matrix.extract(indices, indices)
        polynomial = sp.Poly(minor.det(), m)
        record = {"deleted": deleted, "determinant": str(sp.factor(polynomial.as_expr()))}
        divisor = abs(int(polynomial.content()))
        if deleted == (0,):
            assert polynomial.as_expr() == m - 318349
            actual = minor.subs(m, 318348)
            assert actual.det() == -1
            assert actual.rank() == 8
            assert all(x >= 0 for x in actual)
            record.update({
                "negative_unit_m": 318348, "positive_unit_m": 318350,
                "symbolic_matrix": [[str(x) for x in row] for row in minor.tolist()],
                "actual_matrix": [[int(x) for x in row] for row in actual.tolist()],
                "actual_dimension": int(sum(actual)), "actual_rank": 8,
                "dimension_polynomial": str(sp.expand(sum(minor))),
                "global_dimension": "Not decided by scalar computation; consult map proofs.",
            })
        elif divisor > 1:
            record["nonunit_certificate"] = {"kind": "divisible", "divisor": divisor}
        else:
            assert deleted in ((2,), (0, 2))
            assert polynomial.as_expr() == m * m - 1273099 * m + 318054
            certificates = []
            for unit in (-1, 1):
                discriminant = 1273099 ** 2 - 4 * (318054 - unit)
                floor = isqrt(discriminant)
                assert floor ** 2 < discriminant < (floor + 1) ** 2
                certificates.append({"unit": unit, "discriminant": discriminant,
                                     "floor_sqrt": floor})
            record["nonunit_certificate"] = {"kind": "nonsquare_discriminants",
                                              "certificates": certificates}
        cases.append(record)

output = {
    "date": "2026-10-25", "agent": "/root", "field": "Q", "module_side": "right",
    "matrix_convention": "source-row Hom dimensions for the proved split-basic list",
    "scope": "Seven polynomial principal minors deleting a nonempty subset of inflated P0,P1,P2 while retaining all three cyclic modules, Z,E,S2. All positive integer m; no module operations or global-dimension certificate.",
    "input_path": str(INPUT.relative_to(ROOT)),
    "input_sha256": hashlib.sha256(INPUT.read_bytes()).hexdigest(),
    "python_version": platform.python_version(), "sympy_version": sp.__version__,
    "cases": cases,
}
OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps({"only_unit_compatible_deletion": [0],
                  "negative_unit_m": 318348,
                  "eight_object_dimension": cases[0]["actual_dimension"],
                  "determinant": -1}))
