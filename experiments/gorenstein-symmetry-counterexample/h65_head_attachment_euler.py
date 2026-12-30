"""Exact return and compulsory seed certificates for two H65 head quotients.

Only integer/rational matrix operations are used. The constructing notes supply
the modules, their actual right actions, and ordinary attachment eligibility.
"""

import argparse
from datetime import datetime
from itertools import product
import json
from pathlib import Path
import platform

import sympy as s
from sympy.polys.matrices import DomainMatrix


def inputs():
    ca = s.Matrix([[1, 0, 0], [4, 1, 0], [13, 5, 1]])
    ch = s.Matrix([[1, 0, 0], [1, 1, 0], [1, 1, 1]])
    c = s.Matrix(s.kronecker_product(ch, ch, ch, ch, ca))
    terms = [s.Matrix(x) for x in [
        [[0, 0, 0], [0, 0, 0], [35, 7, 1]],
        [[0, 0, 0], [70, 14, 2], [15, 3, 0]],
        [[35, 7, 1], [15, 3, 0], [12, 0, 0]],
        [[5, 1, 0], [10, 0, 0], [0, 0, 0]],
        [[3, 0, 0], [0, 0, 0], [0, 0, 0]],
    ]]
    vectors = {'S': (0, 0, 1), 'I': (0, 1, 1), 'P': (1, 1, 1),
               'J': (1, 1, 0), 'U': (0, 1, 0)}
    heads = {'S': 2, 'I': 1, 'P': 0, 'J': 0, 'U': 1}
    words = [pre+('P',)+post for pos in range(4)
             for pre in product(('S', 'I'), repeat=pos)
             for post in product(('P', 'J', 'U'), repeat=3-pos)]
    assert len(words) == len(set(words)) == 65
    grids = list(product(range(3), repeat=4))
    g, t = s.zeros(243, 198), s.zeros(243, 198)
    for iv, grid in enumerate(grids):
        bits = tuple(int(x == 2) for x in grid)
        for i, term in enumerate(terms):
            if bits == (1,)*i+(0,)*(4-i):
                g[3*iv:3*iv+3, :3] = ca*term
            if grid == (2,)*i+(0,)*(4-i):
                t[3*iv:3*iv+3, :3] = term
        for iw, word in enumerate(words):
            scalar = s.prod(vectors[letter][grid[k]] for k, letter in enumerate(word))
            g[3*iv:3*iv+3, 3+3*iw:6+3*iw] = scalar*ca
            if grid == tuple(heads[letter] for letter in word):
                t[3*iv:3*iv+3, 3+3*iw:6+3*iw] = s.eye(3)
    assert sum(g) == 39301 and sum(t) == 434
    assert all(x >= 0 for x in g-t)
    ci = c.inv(method='DM')
    e = g.T*ci.T*g
    assert sum(e) == 40950 and all(x >= 0 for x in e)
    return c, ci, g, t, e


def integers(matrix):
    assert all(x.q == 1 for x in matrix)
    return [[int(x) for x in row] for row in matrix.tolist()]


def process(record=None):
    c, ci, g, t, e = inputs()
    checking = record is not None
    if checking:
        for key, value in [('C', c), ('G', g), ('T', t), ('E', e)]:
            assert record[key] == integers(value), key
        ei = s.Matrix(record['E_inverse'])
    else:
        ei = e.inv(method='DM')
        record = {'date': datetime.now().astimezone().isoformat(), 'field': 'Q',
                  'python': platform.python_version(), 'sympy': s.__version__,
                  'scope': 'Two complete dual-quotient seed exclusions for H65 attachments',
                  'C': integers(c), 'G': integers(g), 'T': integers(t),
                  'E': integers(e), 'E_inverse': integers(ei), 'cases': []}
    assert e*ei == s.eye(198)
    selected = s.zeros(243, 198)
    selected[240, :] = t[240, :]
    for i, (label, tt) in enumerate([('radical', t), ('terminal_trace', selected)]):
        k = (g.T*ci*(g-tt))*ei
        seed = tt.T
        assert any(seed)
        det = int(DomainMatrix.from_Matrix(k).det())
        assert det == -5
        dimension = int(sum(tt))
        assert dimension == [434, 3][i]
        value = {'name': label, 'quotient_dimension': dimension,
                 'K': integers(k), 'seed': integers(seed), 'determinant': det,
                 'first_nonzero_seed': next([r, col, int(seed[r, col])]
                                           for r in range(198) for col in range(243)
                                           if seed[r, col])}
        if checking:
            assert record['cases'][i] == value, label
        else:
            record['cases'].append(value)
    assert len(record['cases']) == 2
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--output', type=Path)
    group.add_argument('--verify', type=Path)
    args = parser.parse_args()
    if args.verify:
        record = process(json.loads(args.verify.read_text()))
    else:
        record = process()
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(record, separators=(',', ':'))+'\n')
    print(json.dumps([{k: case[k] for k in ('name', 'quotient_dimension',
                       'determinant', 'first_nonzero_seed')} for case in record['cases']]))


if __name__ == '__main__':
    main()
