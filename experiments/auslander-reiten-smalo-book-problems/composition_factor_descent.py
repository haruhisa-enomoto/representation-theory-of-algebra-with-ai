"""Check finite examples for Galois descent of indecomposable modules.

QPA performs module decomposition, isomorphism, and endomorphism calculations.
The block matrices below are explicit presentations over F_2 of the twelve
stated F_4 Kronecker modules in the basis (1, omega), omega^2=omega+1.
They are not a general implementation of restriction of scalars.
"""

from datetime import datetime
from importlib.metadata import version
from itertools import combinations, product
import json
from pathlib import Path

import qpa
import sympy as sp


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def kronecker(field):
    return qpa.PathAlgebra(field, qpa.Quiver(
        ["s", "t"], [("s", "t", "a"), ("s", "t", "b")]))


def run():
    field = qpa.Field.prime(2)
    algebra = kronecker(field)
    x = sp.Symbol("x")
    polynomial_rows = []
    pair_checks = 0
    for degree in range(1, 7):
        modules = []
        for coefficients in product(range(2), repeat=degree):
            polynomial = sp.Poly(x**degree + sum(
                a*x**i for i, a in enumerate(coefficients)), x, modulus=2)
            if not polynomial.is_irreducible:
                continue
            companion = [[0]*degree for _ in range(degree)]
            for i in range(degree-1):
                companion[i][i+1] = 1
            companion[-1] = list(coefficients)
            module = algebra.module_from_integer_matrices(
                [degree, degree], [("a", identity(degree)), ("b", companion)])
            assert module.is_indecomposable is True
            end = module.endomorphism_algebra()
            assert end.dimension == degree
            assert not end.radical_basis_matrices
            modules.append(module)
            polynomial_rows.append({
                "polynomial": str(polynomial.as_expr()),
                "coefficients_low_first": list(coefficients) + [1],
                "composition_vector": module.dimension_vector,
                "endomorphism_dimension": end.dimension,
                "indecomposable": True,
            })
        expected = sum(int(sp.mobius(d))*2**(degree//d)
                       for d in sp.divisors(degree)) // degree
        assert len(modules) == expected
        for left, right in combinations(modules, 2):
            assert not left.isomorphic_to(right)
            pair_checks += 1

    field4 = qpa.Field.extension(2, 2)
    omega = field4.primitive_element()
    parameters = [field4.element(0), field4.element(1), omega, field4.frobenius(omega, 1)]
    scalar_blocks = [[[0, 0], [0, 0]], [[1, 0], [0, 1]],
                     [[0, 1], [1, 1]], [[1, 1], [1, 0]]]
    algebra4 = qpa.QuiverAlgebra.from_path_algebra(kronecker(field4))
    descent_rows = []
    for length in range(1, 4):
        originals, restrictions = [], []
        for parameter_index, (parameter, block) in enumerate(zip(parameters, scalar_blocks)):
            jordan = [[parameter if i == j else field4.element(int(j == i+1))
                       for j in range(length)] for i in range(length)]
            original = algebra4.right_module_over_path_algebra_with_dimensions(
                [length, length], [("a", [[field4.element(v) for v in row]
                                         for row in identity(length)]), ("b", jordan)])
            assert original is not None and original.is_indecomposable is True
            expanded = [[0]*(2*length) for _ in range(2*length)]
            for i in range(length):
                for a in range(2):
                    for b in range(2):
                        expanded[2*i+a][2*i+b] = block[a][b]
                    if i+1 < length:
                        expanded[2*i+a][2*(i+1)+a] = 1
            restricted = algebra.module_from_integer_matrices(
                [2*length, 2*length], [("a", identity(2*length)), ("b", expanded)])
            decomposition = restricted.decompose_with_multiplicities()
            assert decomposition is not None
            assert len(decomposition.basic_summands) == 1
            multiplicity = decomposition.multiplicities[0]
            assert multiplicity == (2 if parameter_index < 2 else 1)
            summand = decomposition.basic_summands[0]
            end = summand.endomorphism_algebra()
            residue_degree = 1 if parameter_index < 2 else 2
            assert end.dimension == residue_degree*length
            assert len(end.radical_basis_matrices) == residue_degree*(length-1)
            assert [multiplicity*d for d in summand.dimension_vector] == [2*length]*2
            originals.append(original)
            restrictions.append(restricted)
            descent_rows.append({
                "jordan_length": length,
                "parameter_coefficients": parameter.coefficients,
                "restricted_dimension_vector": restricted.dimension_vector,
                "basic_summand_dimension_vector": summand.dimension_vector,
                "multiplicity": multiplicity,
                "endomorphism_dimension": end.dimension,
                "radical_dimension": len(end.radical_basis_matrices),
            })
        for i, j in combinations(range(4), 2):
            assert not originals[i].isomorphic_to(originals[j])
            assert restrictions[i].isomorphic_to(restrictions[j]) == ({i, j} == {2, 3})

    cycle = qpa.QuotientAlgebra.truncated(field, qpa.Quiver(
        ["u", "v"], [("u", "v", "a"), ("v", "u", "b")]), 2)
    p, q = cycle.indecomposable_projectives()
    assert p.is_indecomposable and q.is_indecomposable
    assert p.dimension_vector == q.dimension_vector == [1, 1]
    assert not p.isomorphic_to(q)
    return {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": "QPA Rust Python bindings", "engine_version": version("qpa-rust"),
        "sympy_version": sp.__version__,
        "command": "uv run python experiments/auslander-reiten-smalo-book-problems/composition_factor_descent.py",
        "conventions": "Right modules; row action; paths in traversal order. Fields F_2 and F_4 with Conway generator omega.",
        "scope": "23 irreducible-polynomial Kronecker modules in degrees 1 through 6; 12 F_4 Jordan modules and their displayed F_2 restrictions; two radical-square-zero cycle projectives.",
        "irreducible_polynomial_modules": polynomial_rows,
        "polynomial_pair_isomorphism_checks": pair_checks,
        "galois_restriction_checks": descent_rows,
        "galois_original_pair_checks": 18,
        "galois_restricted_pair_checks": 18,
        "finite_type_converse_counterexample": {
            "algebra": "F_2 oriented two-cycle modulo all length-two paths",
            "dimension": int(cycle.dimension()), "composition_vector": [1, 1],
            "projectives_nonisomorphic": True,
        },
        "all_checks_passed": True,
    }


if __name__ == "__main__":
    result = run()
    path = Path("data/auslander-reiten-smalo-book-problems/composition-factor-descent.json")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"output": str(path), "all_checks_passed": True,
                      "polynomial_modules": len(result["irreducible_polynomial_modules"]),
                      "descent_examples": len(result["galois_restriction_checks"])}))
