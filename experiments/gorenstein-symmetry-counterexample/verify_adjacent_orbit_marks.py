"""Integral graded dimension-vector tests for the two adjacent ARC marks."""
import json
from functools import reduce
from itertools import combinations
from math import gcd
from pathlib import Path

import sympy as sp


def minor_polynomial(matrix, parameter):
    return sp.Poly(matrix.to_DM().det().as_expr(), parameter, domain=sp.ZZ)


def span_test(name, original, marks, parameter, expected_power, expected_gcd):
    first_minor = minor_polynomial(original, parameter)
    minors = [first_minor]
    resultant_gcd = 0
    for count in (1, 2):
        for positions in combinations(range(original.cols), count):
            for replacement in combinations(marks, count):
                submatrix = original.copy()
                for column, vector in zip(positions, replacement):
                    submatrix[:, column] = vector
                minor = minor_polynomial(submatrix, parameter)
                minors.append(minor)
                resultant_gcd = gcd(resultant_gcd, int(first_minor.resultant(minor)))

    mod_two = [sp.Poly(g.as_expr(), parameter, modulus=2) for g in minors]
    polynomial_gcd = reduce(sp.gcd, mod_two).as_expr()
    assert resultant_gcd == 2**expected_power
    assert polynomial_gcd == expected_gcd
    print(name, 'minors', len(minors), 'integer resultant gcd', resultant_gcd,
          'mod 2 minor gcd', polynomial_gcd)


def main():
    root = Path(__file__).resolve().parents[2]
    input_path = root / 'data/gorenstein-symmetry-counterexample/schurian-hosts.json'
    input_data = json.loads(input_path.read_text())['constructions']['7708']
    cover = sp.Matrix(input_data['cartan'])
    assert cover.shape == (41, 41)
    cartan = sp.Matrix(8, 8, lambda i, j: sum(cover[5*i, 5*j+k] for k in range(5)))
    old_to_mark = sp.Matrix([sum(cover[5*i+k, 40] for k in range(5)) for i in range(8)])
    mark_to_old = sp.Matrix([sum(cover[40, 5*i+k] for k in range(5)) for i in range(8)])
    assert sum(cartan) == 7708

    parameter = sp.Symbol('t')
    identity = sp.eye(8)
    symmetric_matrix = cartan + parameter * cartan.T
    projectives = symmetric_matrix - parameter * identity
    injectives = symmetric_matrix - identity
    annihilators = sp.Matrix([
        [101, 93, 27, 32, 86, 77, 87, 0],
        [46, 98, 67, 80, 85, 14, 0, 87],
    ])
    products = annihilators * projectives.subs(parameter, 77)
    assert all(value % 107 == 0 for value in products)
    assert annihilators[:, 6:].det() % 107 != 0
    print('first side annihilators at 77 modulo 107', annihilators.tolist())

    first = identity[:, 3] + identity[:, 7]
    second = identity[:, 3] + identity[:, 6]
    third = identity[:, 2] + identity[:, 5] + identity[:, 6]
    induced = old_to_mark + parameter * mark_to_old
    second_syzygy = induced + symmetric_matrix * (second - first)
    span_test('left', projectives, [induced, first], parameter, 121, parameter**7)
    span_test('right', injectives, [second_syzygy, third], parameter, 92, 1)


if __name__ == '__main__':
    main()
