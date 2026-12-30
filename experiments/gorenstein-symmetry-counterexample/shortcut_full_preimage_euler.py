"""Dimension and zero-Euler certificate for the ordinary shortcut placement.

The ordinary construction and its infinite regular dimensions require the
separate constructing proof. This program only verifies exact matrix data.
"""

import argparse
from datetime import datetime
import json
from pathlib import Path
import platform

import sympy as s


def inputs():
    ca = s.Matrix([[1, 0, 0], [4, 1, 0], [13, 5, 1]])
    cb = s.eye(6)
    for src, dst in [(0, 1), (1, 2), (2, 3), (3, 4), (0, 5), (5, 4)]:
        cb[dst, src] = 1
    c = s.Matrix(s.kronecker_product(cb, ca))
    terms = [s.Matrix(x) for x in [
        [[0, 0, 0], [0, 0, 0], [35, 7, 1]],
        [[0, 0, 0], [70, 14, 2], [15, 3, 0]],
        [[35, 7, 1], [15, 3, 0], [12, 0, 0]],
        [[5, 1, 0], [10, 0, 0], [0, 0, 0]],
        [[3, 0, 0], [0, 0, 0], [0, 0, 0]],
    ]]
    g = s.zeros(18)
    for i, term in enumerate(terms):
        g[3*i:3*i+3, :3] = ca*term
    g[15:18, :3] = ca*terms[0]
    for i in range(4):
        g[:, 3+3*i:6+3*i] = c[:, 3*i:3*i+3]
    for i in [3, 4, 5]:
        g[3*i:3*i+3, 15:18] = ca
    for j, mult in enumerate([3, 2, 1]):
        g[:, 15+j] += mult*g[:, 0]
    return c, g


def integers(matrix):
    assert all(x.q == 1 for x in matrix)
    return [[int(x) for x in row] for row in matrix.tolist()]


def process(record=None):
    c, g = inputs()
    ci = c.inv()
    e = g.T*ci.T*g
    checking = record is not None
    ei = s.Matrix(record['E_inverse']) if checking else e.inv()
    assert e*ei == s.eye(18)
    q = c.T*ci-g*ei*g.T*ci
    assert q == s.zeros(18)
    assert all(x >= 0 for x in e)
    dimensions = [int(sum(c)), int(sum(g)), int(sum(e)),
                  int(2*sum(c)+2*sum(g)+sum(e))]
    assert dimensions == [300, 10682, 403450, 425414]
    assert g.det() == -1 and e.det() == 1
    fields = {'C': integers(c), 'G': integers(g), 'E': integers(e),
              'E_inverse': integers(ei), 'Q': integers(q),
              'dimensions': dimensions, 'ambient_simples': 18,
              'generator_columns': 18, 'det_G': -1, 'det_E': 1,
              'M_dimensions': [int(sum(g[:, i])) for i in range(3)],
              'Y_dimensions': [int(sum(g[:, i])) for i in range(15, 18)]}
    if checking:
        for key, value in fields.items():
            assert record[key] == value, key
    else:
        record = {'date': datetime.now().astimezone().isoformat(), 'field': 'Q',
                  'python': platform.python_version(), 'sympy': s.__version__,
                  'scope': 'Ordinary shortcut placement dimensions and zero Euler return',
                  **fields}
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
    print(json.dumps({key: record[key] for key in
                      ('dimensions', 'det_G', 'det_E', 'M_dimensions', 'Y_dimensions')}))


if __name__ == '__main__':
    main()
