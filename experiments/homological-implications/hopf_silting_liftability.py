"""Check the finite graded certificate for the Hopf liftability counterexample.

Quotient arithmetic, module relations and the explicit module isomorphism
are checked by Rust QPA.  The Calabi--Yau and categorical conclusions are
proved in the accompanying note; this program does not compute dg categories.
"""

import argparse
from datetime import datetime
import importlib.metadata
import json
from pathlib import Path

import qpa


CERT = Path('data/homological-implications/hopf-silting-liftability.json')
OUT = Path('data/homological-implications/hopf-silting-liftability-verification.json')


def matrix_units(*positions):
    row = [0] * 9
    for i, j in positions:
        row[3 * i + j] = 1
    return row


def certificate():
    return {
        'field': 'F2',
        'side': 'right',
        'matrix_convention': 'row action',
        'basis_words': ['', 'x', 'y', 'xy', 'yx', 'xyx', 'yxy', 'xyxy'],
        'basis_degrees': [0, 2, 2, 4, 4, 6, 6, 8],
        'module_degrees': [0, 2, 4],
        'module_matrices': {
            'x': [[0, 1, 0], [0, 0, 0], [0, 0, 0]],
            'y': [[0, 0, 0], [0, 0, 1], [0, 0, 0]],
        },
        'tensor_isomorphism_rows': [
            matrix_units((0, 0), (1, 1), (2, 2)),
            matrix_units((2, 0)),
            matrix_units((2, 1)),
            matrix_units((1, 0)),
            matrix_units((2, 2), (1, 1)),
            matrix_units((1, 1), (0, 0)),
            matrix_units((0, 1)),
            matrix_units((1, 2)),
            matrix_units((0, 2)),
        ],
        'frobenius_partner_indices': [7, 6, 5, 3, 4, 2, 1, 0],
        'cobar_generator_degrees': {
            'a': -1, 'b': -1, 'c': -3, 'e': -3, 'u': -5, 'v': -5, 't': -7,
        },
        'cobar_differential': {
            'a': [], 'b': [], 'c': ['ab'], 'e': ['ba'],
            'u': ['ae', 'ca'], 'v': ['bc', 'eb'],
            't': ['av', 'bu', 'cc', 'ee', 'ub', 'va'],
        },
    }


def adjoint_action(matrix):
    """Form the input matrix for F -> matrix*F + F*matrix over F2."""
    result = []
    for i in range(3):
        for j in range(3):
            row = [0] * 9
            for a in range(3):
                row[3 * a + j] ^= matrix[a][i]
            for b in range(3):
                row[3 * i + b] ^= matrix[j][b]
            result.append(row)
    return result


def word_element(algebra, word):
    result = algebra.generator('point')
    for name in word:
        result = result * algebra.generator(name)
    return result


def verify(saved):
    # Fix the exact witness. A modified certificate must not silently verify
    # a different presentation or grading.
    assert saved == certificate(), 'certificate differs from the stated witness'
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(['point'], [('point', 'point', 'x'), ('point', 'point', 'y')])
    path_algebra = qpa.PathAlgebra(field, quiver)
    x, y = path_algebra.generator('x'), path_algebra.generator('y')
    algebra = path_algebra.quotient([x*x, y*y, x*y*x*y + y*x*y*x])
    assert int(algebra.dimension()) == 8
    basis = [word_element(algebra, word) for word in saved['basis_words']]
    assert basis == algebra.canonical_basis(), 'unexpected regular-module basis'
    degrees = saved['basis_degrees']

    multiplication = []
    for i, left in enumerate(basis):
        row = []
        for j, right in enumerate(basis):
            product = left * right
            if product.is_zero:
                row.append(None)
            else:
                indices = [a for a, b in enumerate(basis) if product == b]
                assert len(indices) == 1
                index = indices[0]
                assert degrees[index] == degrees[i] + degrees[j]
                row.append(index)
        multiplication.append(row)
    partners = saved['frobenius_partner_indices']
    assert sorted(partners) == list(range(8))
    for i in range(8):
        for j in range(8):
            assert (multiplication[i][j] == 7) == (partners[i] == j)
            assert (multiplication[i][j] == 7) == (multiplication[j][i] == 7)
        assert degrees[i] + degrees[partners[i]] == 8

    matrices = saved['module_matrices']
    module = algebra.module_from_integer_matrices([3], list(matrices.items()))
    md = saved['module_degrees']
    for matrix in matrices.values():
        for i in range(3):
            for j in range(3):
                if matrix[i][j]:
                    assert md[j] == md[i] + 2
    end_degrees = [md[j] - md[i] for i in range(3) for j in range(3)]
    adjoints = {name: adjoint_action(matrix) for name, matrix in matrices.items()}
    end_module = algebra.module_from_integer_matrices([9], list(adjoints.items()))
    for matrix in adjoints.values():
        for i in range(9):
            for j in range(9):
                if matrix[i][j]:
                    assert end_degrees[j] == end_degrees[i] + 2

    regular = algebra.indecomposable_projectives()[0]
    simple = algebra.simple_modules()[0]
    source = qpa.MatrixModule.direct_sum([simple, regular])
    rows = saved['tensor_isomorphism_rows']
    morphism = source.homomorphism_to(
        end_module, [[[field.element(value) for value in row] for row in rows]])
    assert morphism.is_isomorphism, 'explicit k + E -> End(M) map is not an isomorphism'
    source_degrees = [0] + [degree - 4 for degree in degrees]
    for i, row in enumerate(rows):
        for j, value in enumerate(row):
            if value:
                assert source_degrees[i] == end_degrees[j], 'map is not homogeneous'
        assert sum(row[j] for j in [0, 4, 8]) % 2 == (1 if i == 0 else 0)

    dg_degrees = saved['cobar_generator_degrees']
    differential = saved['cobar_differential']
    names = list(dg_degrees)
    dg_quiver = qpa.Quiver(['point'], [('point', 'point', name) for name in names])
    free = qpa.PathAlgebra(field, dg_quiver)
    zero = free.generator('point') - free.generator('point')
    # Check this differential is exactly dual to the reduced multiplication.
    for k, name in enumerate(names, start=1):
        terms = sorted(names[i-1] + names[j-1]
                       for i in range(1, 8) for j in range(1, 8)
                       if multiplication[i][j] == k)
        assert terms == sorted(differential[name])
        assert dg_degrees[name] == 1 - degrees[k]
        for term in terms:
            assert sum(dg_degrees[a] for a in term) == dg_degrees[name] + 1
        second = zero
        for word in terms:
            for position, letter in enumerate(word):
                for replacement in differential[letter]:
                    second = second + word_element(
                        free, word[:position] + replacement + word[position+1:])
        assert second.is_zero, f'cobar differential does not square to zero on {name}'

    result = {
        'verified': True,
        'date': datetime.now().astimezone().isoformat(),
        'agent': '/root',
        'engine': 'Rust QPA Python binding',
        'version': importlib.metadata.version('qpa-rust'),
        'field': 'F2', 'module_side': 'right', 'matrices': 'row action',
        'path_order': 'traversal', 'grading': 'cohomological',
        'algebra_dimension': 8,
        'module_dimension': module.dimension,
        'ungraded_module_end_dimension': module.endomorphism_algebra().dimension,
        'graded_tensor_identity': 'D(M) tensor M = k direct_sum E[4]',
        'frobenius_degree': 8,
        'multiplication_table_basis_indices': multiplication,
        'cobar_differential_square_zero': True,
        'integer_euler_characteristics': {'E': 8, 'M': 3, 'k': 1},
        'scope': 'One explicit algebra, graded module, tensor isomorphism and cobar differential over F2. Categorical conclusions require the separate proof.',
    }
    OUT.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: value for key, value in result.items()
                      if key != 'multiplication_table_basis_indices'}, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-certificate', action='store_true')
    args = parser.parse_args()
    if args.write_certificate:
        CERT.parent.mkdir(parents=True, exist_ok=True)
        CERT.write_text(json.dumps(certificate(), indent=2) + '\n')
    verify(json.loads(CERT.read_text()))
