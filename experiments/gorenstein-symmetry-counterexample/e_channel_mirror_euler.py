"""Exact complete seed certificates for four ordinary E-channel mirrors.

Only integer/rational matrix operations are performed. The constructing note
supplies the actual modules, higher-Ext corrections and finite global dimension.
"""

import argparse
from datetime import datetime
from itertools import product
import json
from pathlib import Path
import platform

import sympy as s
from sympy.matrices.normalforms import hermite_normal_form

EXPECTED = [
    ([], [141200, 259091, 606291, 484], [[72, -35], [44, -20]]),
    ([1], [141248, 259530, 606826, 485], [[40, 13], [25, 11]]),
    ([2], [141312, 259750, 607174, 485], [[868, 260], [-2728, -817]]),
    ([1, 2], [141360, 260189, 607709, 486], [[2100, 1337], [-3220, -2050]]),
]


def inputs():
    ca = s.Matrix([[1, 0, 0], [4, 1, 0], [13, 5, 1]])
    ch = s.Matrix([[1, 0, 0], [1, 1, 0], [1, 1, 1]])
    c = s.Matrix(s.kronecker_product(ch, ch, ch, ch, ca))
    vectors = {'S': (0, 0, 1), 'I': (0, 1, 1), 'P': (1, 1, 1),
               'J': (1, 1, 0), 'U': (0, 1, 0)}
    words = [pre+('P',)+post for pos in range(4)
             for pre in product(('S', 'I'), repeat=pos)
             for post in product(('P', 'J', 'U'), repeat=3-pos)]
    words += [w for w in product(('J', 'U'), repeat=4) if w != ('J',)*4]
    assert len(words) == len(set(words)) == 80
    g = s.zeros(243)
    for iv, grid in enumerate(product(range(3), repeat=4)):
        bits = tuple(int(x == 2) for x in grid)
        if bits == (0, 0, 0, 0):
            g[3*iv:3*iv+3, :3] = s.Matrix([[0, 1, 1], [10, 1, 2], [38, 1, 4]])
        elif bits == (1, 0, 0, 0):
            g[3*iv:3*iv+3, 0] = s.Matrix([3, 12, 39])
        for iw, word in enumerate(words):
            scalar = s.prod(vectors[letter][grid[k]] for k, letter in enumerate(word))
            g[3*iv:3*iv+3, 3+3*iw:6+3*iw] = scalar*ca
        for col in range(198, 243):
            g[3*iv:3*iv+3, col] += g[3*iv:3*iv+3, 0]*[3, 2, 1][(col-198) % 3]
    assert [sum(g[:, i]) for i in range(3)] == [1200, 48, 112]
    ci = c.inv(method='DM')
    d = g.T*ci.T*g
    e = s.Matrix(d)
    e[0, 1] += 5
    e[0, 2] += 31
    e[1, 2] = 0
    for row in range(198, 243):
        mult = [3, 2, 1][(row-198) % 3]
        e[row, 1] += 5*mult
        e[row, 2] += 31*mult
    assert all(x >= 0 for x in e)
    return c, ci, g, d, e, [''.join(w) for w in words]


def integers(matrix):
    assert all(x.q == 1 for x in matrix)
    return [[int(x) for x in row] for row in matrix.tolist()]


def process(record=None):
    c, ci, g, d, e, words = inputs()
    checking = record is not None
    if checking:
        assert record['words'] == words
        for key, matrix in [('C', c), ('G', g), ('E', e)]:
            assert record[key] == integers(matrix)
        assert len(record['cases']) == len(EXPECTED)
    else:
        record = {'scope': 'Four exact ordinary E-channel seed calculations over Q',
                  'date': datetime.now().astimezone().isoformat(), 'field': 'Q',
                  'python': platform.python_version(), 'sympy': s.__version__,
                  'words': words, 'C': integers(c), 'G': integers(g), 'E': integers(e),
                  'cases': []}
    for case_index, (subset, dimensions, expected_n) in enumerate(EXPECTED):
        inds = [0]+subset+list(range(3, 243))
        gg, ee, dd = g[:, inds], e.extract(inds, inds), d.extract(inds, inds)
        case = record['cases'][case_index] if checking else {}
        ei = s.Matrix(case['E_inverse']) if checking else ee.inv(method='DM')
        assert ee*ei == s.eye(len(inds))
        q = c.T*ci-gg*ei*gg.T*ci
        if checking:
            u, v = s.Matrix(case['U']), s.Matrix(case['V'])
        else:
            u = hermite_normal_form(q)
            _, rows = u.T.rref()
            v = u[list(rows), :].inv()*q[list(rows), :]
        assert q == u*v
        n = v*u
        assert n == s.Matrix(expected_n) and n.det() != 0
        w = q*gg+gg*ei*ee.T
        z = -(c*ci.T)*gg*ei.T*ee-gg*ei.T*(ee-dd)*ei.T*ee
        qr = c.T*q.T*ci.T
        qw, qrz = (q*q*w)[:, 0], (qr*qr*z)[:, 0]
        assert any(qw) and any(qrz)
        actual = [int(sum(gg)), int(sum(ee)), int(64800+2*sum(gg)+sum(ee)), 243+gg.cols]
        assert actual == dimensions
        fields = {'subset': subset, 'dimensions': dimensions, 'E_inverse': integers(ei),
                  'U': integers(u), 'V': integers(v), 'N': integers(n),
                  'Q2W0': integers(qw), 'QR2Z0': integers(qrz), 'rank': 2,
                  'seed_coordinates': [int(qw[120]), int(qrz[0])],
                  'determinant': int(n.det()), 'trace': int(s.trace(n))}
        if checking:
            for key, value in fields.items():
                assert case[key] == value, (case_index, key)
        else:
            record['cases'].append(fields)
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
    print(json.dumps([{k: case[k] for k in ('subset', 'dimensions', 'rank',
                      'determinant', 'trace', 'seed_coordinates')} for case in record['cases']]))


if __name__ == '__main__':
    main()
