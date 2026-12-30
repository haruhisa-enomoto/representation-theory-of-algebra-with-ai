"""Exact restriction form and excluded null ray for the generic 15-dimensional row.

The proof supplies the complete restriction lists and the B-module types of
Hom_R(C,N). QPA verifies their corner Hom tables over QQ; exact real linear
algebra verifies the form and its null direction. No parameter sampling is used.
"""
from datetime import datetime
import importlib.metadata
import json
from pathlib import Path
import platform

import qpa
import sympy as sp


def partial_permutation(matrix):
    return (all(x in (0, 1) for row in matrix for x in row)
            and all(sum(row) <= 1 for row in matrix)
            and all(sum(col) <= 1 for col in zip(*matrix)))


def main():
    field = qpa.Field.rational()
    path = qpa.PathAlgebra(field, qpa.Quiver(['v'], [('v', 'v', 'x'), ('v', 'v', 'z')]))
    x, z = path.generator('x'), path.generator('z')
    r = path.quotient([x*x, x*z, z*x, z*z])
    assert int(r.dimension()) == 3

    def old_module(n, xe, ze):
        actions = []
        for name, edges in [('x', xe), ('z', ze)]:
            matrix = [[0]*n for _ in range(n)]
            for i, j in edges:
                matrix[i][j] = 1
            assert partial_permutation(matrix)
            actions.append((name, matrix))
        return r.module_from_integer_matrices([n], actions)

    old = [old_module(1, [], []), old_module(2, [(0, 1)], []),
           old_module(4, [(0, 2), (1, 3)], [(0, 3)]),
           old_module(3, [(0, 2)], [(1, 2)])]
    h = sp.Matrix([[a.hom_dimension_to(b) for b in old] for a in old])
    assert h.tolist() == [[1,1,2,1], [1,2,3,2], [2,3,6,4], [2,2,4,3]]

    p = qpa.PathAlgebra(field, qpa.Quiver(['v'], [('v', 'v', 'y')]))
    y = p.generator('y')
    b = p.quotient([y*y*y*y*y])
    assert int(b.dimension()) == 5
    chains = []
    for n in range(1, 6):
        matrix = [[int(j == i+1) for j in range(n)] for i in range(n)]
        assert partial_permutation(matrix)
        chains.append(b.module_from_integer_matrices([n], [('y', matrix)]))
    restrictions = [chains[2], qpa.MatrixModule.direct_sum([chains[3], chains[0]]),
                    qpa.MatrixModule.direct_sum([chains[4], chains[2], chains[1]]),
                    qpa.MatrixModule.direct_sum([chains[4], chains[1]])]
    hs = sp.Matrix([[a.hom_dimension_to(b) for b in chains] for a in chains])
    f = sp.Matrix([[a.hom_dimension_to(n) for n in restrictions] for a in chains])
    assert hs == sp.Matrix(5, 5, lambda i, j: min(i+1, j+1))
    assert f.tolist() == [[1,2,3,2], [2,3,6,4], [3,4,8,5], [3,5,9,6], [3,5,10,7]]
    assert [hs[:i, :i].det() for i in range(1, 6)] == [1]*5
    schur = (h+h.T)/2 - f.T*hs.inv()*f/4
    assert schur == sp.Matrix([[sp.Rational(1,4),0,0,sp.Rational(1,4)],
                              [0,sp.Rational(1,4),0,0], [0,0,0,0],
                              [sp.Rational(1,4),0,0,sp.Rational(1,4)]])
    null_old = sp.Matrix([0,0,1,0])
    null_source = hs.inv()*f*null_old/2
    assert list(null_source) == [0,sp.Rational(1,2),sp.Rational(1,2),0,sp.Rational(1,2)]
    source_dimension = sum((i+1)*null_source[i] for i in range(5))
    old_dimension = 4
    source_top = sum(null_source)
    defect = source_dimension - old_dimension - source_top
    assert (source_dimension, defect) == (5, -sp.Rational(1,2))
    output = Path('data/brick-semibrick-bicompact/square-zero-old15-form.json')
    result = {
        'date': datetime.now().astimezone().isoformat(),
        'engine': 'qpa-rust', 'version': importlib.metadata.version('qpa-rust'),
        'python': platform.python_version(), 'sympy': sp.__version__, 'field': 'QQ',
        'conventions': 'right row-action modules over commutative corner algebras',
        'scope': 'restriction Hom tables, PSD Schur complement, and excluded nonnegative null ray',
        'old_names': ['S', 'E', 'M', 'DR'], 'old_hom_table': [[int(x) for x in row] for row in h.tolist()],
        'source_lengths': [1,2,3,4,5],
        'framing_dimensions': [[int(x) for x in row] for row in f.tolist()],
        'schur_complement': [[str(x) for x in row] for row in schur.tolist()],
        'null_source': [str(x) for x in null_source], 'null_old': list(map(int, null_old)),
        'null_dimension_pair': [5,4], 'generation_defect': str(defect),
        'all_checks_passed': True,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'output': str(output), 'all_checks_passed': True,
                      'schur_complement': result['schur_complement'], 'generation_defect': str(defect)}, indent=2))


if __name__ == '__main__':
    main()
