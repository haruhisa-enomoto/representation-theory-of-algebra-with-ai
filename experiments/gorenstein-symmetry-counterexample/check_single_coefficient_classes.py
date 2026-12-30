"""Solve the two integral rank-one corrections of the rational 628-dimensional example."""

import argparse
import hashlib
import json
import platform
import subprocess
from math import gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/gorenstein-symmetry-counterexample/single-coefficient-classes.json"


def thue_solutions(polynomial):
    right_sides = [-8, -4, -2, -1, 1, 2, 4, 8]
    commands = [f"T = thueinit({polynomial}, 1);", "print(version());"]
    commands.extend(f"print(thue(T, {rhs}));" for rhs in right_sides)
    result = subprocess.run(["gp", "-fq"], input="\n".join(commands) + "\n", text=True,
                            capture_output=True, check=True)
    assert not result.stderr.strip(), result.stderr
    parsed = [json.loads(line) for line in result.stdout.splitlines()]
    solutions = dict(zip(right_sides, parsed[1:], strict=True))
    return parsed[0], solutions


def solve_slices(g, euler, use_quotient):
    m, h, x = sp.symbols("m h x")
    line = sp.Matrix([m - h, m, m + h])
    factors = [sp.eye(3), g - 6 * sp.eye(3), g**2 - 6 * g + 27 * sp.eye(3)]
    if use_quotient:
        equations = sp.Matrix.hstack(*(factor * line for factor in factors)).T
    else:
        equations = sp.Matrix.vstack(*(line.T * euler * factor for factor in factors))
    rhs = sp.Matrix([6, -27, -2])
    determinant = sp.expand(equations.det())
    numerators = (equations.adjugate() * rhs).applyfunc(sp.expand)
    coefficients = sp.Matrix([[v.coeff(h, 2), v.coeff(h).coeff(m), v.coeff(m, 2)] for v in numerators])
    assert abs(coefficients.det()) == 8
    monic = sp.Poly(-determinant.subs({h: 1, m: x}), x)
    assert monic.is_irreducible and monic.LC() == 1
    gp_version, solutions = thue_solutions(str(monic.as_expr()).replace("**", "^"))
    directions = sorted({(a, b) for pairs in solutions.values() for a, b in pairs
                         if a > 0 and a >= abs(b) and gcd(a, b) == 1})
    expected = [(1, 0), (3, -1)] if use_quotient else [(1, 0), (6, 1)]
    assert directions == expected
    outputs = []
    for a, b in directions:
        answer = equations.subs({m: a, h: b}).inv() * rhs
        assert all(v.is_Integer for v in answer)
        outputs.append([int(v) for v in answer])
    assert outputs == ([[107, -235, 134], [5, -2, -4]] if use_quotient
                       else [[-64, -49, -28], [7, 5, 4]])
    return {"pari_gp": gp_version, "determinant": str(determinant), "numerators": list(map(str, numerators)),
            "coefficient_determinant": int(coefficients.det()), "thue_solutions": solutions,
            "primitive_directions": directions, "answers_at_primitive_scale": outputs}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    g = sp.Matrix([[-63, 141, -82], [-48, 107, -62], [-28, 64, -38]])
    euler = sp.Matrix([[1, -3, 3], [0, 1, -3], [0, 0, 1]])
    assert g.charpoly().all_coeffs() == [1, -6, 27, 2]
    assert g * sp.ones(3, 1) == sp.Matrix([-4, -3, -2])
    assert g * sp.Matrix([42, 38, 33]) + sp.ones(3, 1) == sp.Matrix([7, 5, 3])
    certificate = {"field": "Q", "python": platform.python_version(), "sympy": sp.__version__,
                   "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                   "source_of_rank_zero": solve_slices(g, euler, False),
                   "quotient_of_rank_zero": solve_slices(g, euler, True)}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(certificate, indent=2) + "\n")
    print(args.output)


if __name__ == "__main__":
    main()
