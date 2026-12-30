"""Verify the finite local resolution used in the cluster reconstruction test."""

import argparse
import importlib.metadata
import json
import platform
from datetime import datetime
from pathlib import Path

import qpa
import sympy as sp


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    field = qpa.Field.rational()
    quiver = qpa.Quiver(['v'], [('v', 'v', 'a'), ('v', 'v', 'b')])
    path_algebra = qpa.PathAlgebra(field, quiver)
    a, b = (path_algebra.generator(x) for x in ['a', 'b'])
    algebra = path_algebra.quotient([a*b+b*a, a*a+a*a*b-b.pow(3)])
    a, b = (algebra.generator(x) for x in ['a', 'b'])
    assert algebra.dimension() == '9'
    basis_object = algebra.canonical_basis_object()
    basis = basis_object.basis_vectors
    assert basis is not None
    coefficients = basis_object.coefficients
    actions = [(name, [[int(str(c)) for c in coefficients(u*x)] for u in basis])
               for name, x in [('a', a), ('b', b)]]
    regular = algebra.module_from_integer_matrices([9], actions)
    twice = qpa.MatrixModule.direct_sum([regular, regular])
    assert twice is not None

    def hom(matrix, source, target):
        # A usual target-by-source matrix acts by left multiplication on
        # columns of elements of free right modules. QPA uses row coordinates.
        rows = [[c for row in matrix for c in coefficients(row[i]*u)]
                for i in range(len(matrix[0])) for u in basis]
        return source.homomorphism_to(target, [rows]), rows

    f = b.pow(2)-b.pow(3)+b.pow(4)-b.pow(5)
    d1, rows1 = hom([[a, b]], twice, regular)
    d2, rows2 = hom([[b, a], [a, -f]], twice, twice)
    d3, rows3 = hom([[a], [b]], regular, twice)
    assert d2.compose(d1).is_zero and d3.compose(d2).is_zero
    ranks = [d.image_module().dimension for d in [d1, d2, d3]]
    kernels = [d.kernel().dimension for d in [d1, d2, d3]]
    assert ranks == [8, 10, 8] and kernels == [10, 8, 1]
    assert d1.cokernel().is_simple
    assert a.pow(3).is_zero and (a*b.pow(3)).is_zero and b.pow(6).is_zero
    assert (b.pow(5)-a.pow(2)*b.pow(2)).is_zero
    assert not b.pow(5).is_zero
    radical_dimensions = []
    term = regular
    while not term.is_zero:
        radical_dimensions.append(term.dimension)
        term = term.radical()
    radical_dimensions.append(0)
    assert radical_dimensions == [9, 8, 6, 4, 2, 1, 0]
    # Independent linear-algebra certificates for the load-bearing ranks.
    # All algebra products and module maps above are supplied/checked by QPA.
    rank_minors = []
    for rows, rank in zip([rows1, rows2, rows3], ranks):
        matrix = sp.Matrix([[sp.Rational(str(c)) for c in row] for row in rows])
        columns = list(matrix.rref()[1])
        row_indices = list(matrix[:, columns].T.rref()[1])
        assert len(columns) == len(row_indices) == rank
        determinant = matrix.extract(row_indices, columns).det()
        assert determinant != 0
        rank_minors.append({'rows': row_indices, 'columns': columns,
                            'determinant': str(determinant)})
    output = {
        'date': datetime.now().astimezone().isoformat(), 'agent': '/root',
        'engine': 'qpa-rust', 'version': importlib.metadata.version('qpa-rust'),
        'python': platform.python_version(), 'field': 'Q',
        'sympy_version': sp.__version__,
        'module_side': 'right', 'path_multiplication': 'traversal order',
        'relations': ['ab+ba', 'a^2+a^2b-b^3'],
        'dimension': 9, 'radical_dimensions': radical_dimensions,
        'basis': [str(x.representative) for x in basis],
        'map_ranks': ranks, 'kernel_dimensions': kernels,
        'maps_compose_to_zero': True,
        'nonzero_rank_minors': rank_minors,
        'map_coordinate_matrices': [[[str(c) for c in row] for row in rows]
                                    for rows in [rows1, rows2, rows3]],
        'scope': 'Local minimal resolution through P3; no categorical inequivalence assertion.',
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2)+'\n')
    print('Verified local resolution ranks 8,10,8 and radical dimensions 9,8,6,4,2,1,0.')


if __name__ == '__main__':
    main()
