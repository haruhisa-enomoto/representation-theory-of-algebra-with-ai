"""Exact dimension and Euler identities for the repaired cube mirrors.

These are integer/rational matrix calculations on theoretically supplied
dimension vectors, not algebra or module computations. Actual selforthogonality,
finite global dimension, Q^2 != 0 and Q^3 = 0 belong to the constructing note.
"""

import argparse
import json
import platform
from datetime import datetime
from itertools import product
from pathlib import Path

import sympy as s
from sympy.matrices.normalforms import hermite_normal_form


def inputs(full_kernel=False, coupled=False, f3_extension=False, f_replacement=False):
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
    words = [pre + ('P',) + post for pos in range(4)
             for pre in product(('S', 'I'), repeat=pos)
             for post in product(('P', 'J', 'U'), repeat=3-pos)]
    assert len(words) == len(set(words)) == 65
    if full_kernel:
        words += [w for w in product(('J', 'U'), repeat=4) if w != ('J',)*4]
    g = [[0]*(3+3*len(words)) for _ in range(243)]
    ca_rows = ca.tolist()
    layers = [(ca*term).tolist() for term in terms]
    for iv, v in enumerate(product(range(3), repeat=4)):
        bits = tuple(int(x == 2) for x in v)
        for i in range(5):
            if bits == (1,)*i + (0,)*(4-i):
                for row in range(3):
                    g[3*iv+row][:3] = layers[i][row]
        for iw, word in enumerate(words):
            scalar = s.prod(vectors[letter][v[k]] for k, letter in enumerate(word))
            for row in range(3):
                g[3*iv+row][3+3*iw:6+3*iw] = [scalar*x for x in ca_rows[row]]
    if coupled:
        assert full_kernel
        for iv, grid in enumerate(product(range(3), repeat=4)):
            for row in range(3):
                original = g[3*iv+row][:3]
                disk_sum = [0, 0, 0]
                for i in range(4):
                    disk = ('S',)*i + ('P',) + ('J',)*(3-i)
                    scalar = s.prod(vectors[letter][grid[k]] for k, letter in enumerate(disk))
                    for col in range(3):
                        disk_sum[col] += scalar*layers[i+1][row][col]
                g[3*iv+row][:3] = [disk_sum[col]-original[col] for col in range(3)]
        assert sum(row[2] for row in g) == 320
        for row in g:
            for iw in range(65, 80):
                for j, mult in enumerate((1, 2, 4)):
                    row[3+3*iw+j] += mult*row[2]
    if f3_extension:
        assert coupled
        f3 = [0]*243
        for iv, grid in enumerate(product(range(3), repeat=4)):
            bits = tuple(int(x == 2) for x in grid)
            if bits == (0, 0, 0, 0):
                f3[3*iv:3*iv+3] = [0, 3, 12]
            elif bits == (1, 0, 0, 0):
                f3[3*iv:3*iv+3] = [1, 4, 13]
        assert sum(f3) == 384
        g = [row[:198]+[f]+[x+f for x in row[198:]] for row, f in zip(g, f3)]
    if f_replacement:
        assert full_kernel and not coupled and not f3_extension
        u_layers = [[0, 15, 72], [5, 30, 115], [3, 12, 39]]
        for iv, grid in enumerate(product(range(3), repeat=4)):
            bits = tuple(int(x == 2) for x in grid)
            u, v, g4 = [0]*3, [0]*3, [0]*3
            for i, layer in enumerate(u_layers):
                if bits == (1,)*i+(0,)*(4-i):
                    u = layer
            if bits == (0, 0, 0, 0):
                v, g4 = [0, 3, 12], [1, 2, 4]
            elif bits == (1, 0, 0, 0):
                v = [1, 4, 13]
            for row in range(3):
                g[3*iv+row][:3] = [u[row], v[row], g4[row]]
                for col in range(198, 243):
                    g[3*iv+row][col] += v[row]
        assert [sum(row[i] for row in g) for i in range(3)] == [2808, 384, 112]
    return c, s.Matrix(g), [''.join(w) for w in words]


def ordinary_hom(d, full, f3_extension, f_replacement):
    e = s.Matrix(d)
    if f_replacement:
        e[198:, 0] = s.zeros(45, 1)
        e[0, 2] += 35
        e[1, 2] += 7
        e[198:, 2] += s.ones(45, 1)*7
    elif full:
        e[198:, :3] = s.zeros(e.rows-198, 3)
    if f3_extension:
        e[198, 199:] = s.ones(1, 45)
        e[199:, 199:] -= s.ones(45, 1)*s.Matrix([[7, 14, 28]*15])
    return e


def integers(matrix):
    assert all(x.q == 1 for x in matrix)
    return [[int(x) for x in row] for row in matrix.tolist()]


def verify(record):
    full = record.get('full_kernel', False)
    coupled = record.get('coupled', False)
    f3_extension = record.get('f3_extension', False)
    f_replacement = record.get('f_replacement', False)
    c, g, words = inputs(full, coupled, f3_extension, f_replacement)
    assert record['words'] == words
    assert record['C'] == integers(c) and record['G'] == integers(g)
    ci = c.inv(method='DM')
    d = g.T * ci.T * g
    e = ordinary_hom(d, full, f3_extension, f_replacement)
    ei, q = s.Matrix(record['E_inverse']), s.Matrix(record['Q'])
    assert record['E'] == integers(e)
    assert e * ei == s.eye(g.cols)
    assert q == c.T * ci - g * ei * g.T * ci
    if full:
        u, v, n = (s.Matrix(record[key]) for key in ('U', 'V', 'N'))
        assert q == u*v and n == v*u
        expected = ([[168, 31], [-637, -117]] if f3_extension else
                    ([[-10, 8], [-87, 62]] if coupled else
                     [[76, -61, 13], [31, -24, 5], [7, -5, 1]]))
        assert n.det() != 0
        if f_replacement:
            assert n == s.Matrix([[-117, -637], [31, 168]])
        else:
            assert n == s.Matrix(expected)
        w = q*g + g*ei*e.T
        z = -(c*ci.T)*g*ei.T*e-g*ei.T*(e-d)*ei.T*e
        qr = c.T*q.T*ci.T
        assert record['Q2W0'] == integers((q*q*w)[:, 0])
        assert record['QR2Z0'] == integers((qr*qr*z)[:, 0])
        if f_replacement:
            assert record['Q2W0'][120][0] == -27436
            assert record['QR2Z0'][0][0] == 736577361
        else:
            assert record['Q2W0'][120][0] == (-299359 if f3_extension else (-329383 if coupled else 466221))
            assert record['QR2Z0'][0][0] == (-153632830 if f3_extension else (-261953140 if coupled else -4119177))
        assert any(record['Q2W0'][i][0] for i in range(243))
        assert any(record['QR2Z0'][i][0] for i in range(243))
        assert record['Q_rank'] == n.rows and record['Q_square_zero'] is False
    else:
        assert q * q == s.zeros(243) and q.rank() == 45
        assert record['Q_rank'] == 45 and record['Q_square_zero'] is True
    assert record['dimensions'] == {'H': int(sum(g)), 'E': int(sum(e)),
                                   'R': int(64800 + 2*sum(g) + sum(e)),
                                   'simples': 243+g.cols}
    assert record['hom_block_sums'] == [[int(sum(e[:3, :3])), int(sum(e[:3, 3:]))],
                                       [int(sum(e[3:, :3])), int(sum(e[3:, 3:]))]]
    if f_replacement:
        assert record['dimensions'] == {'H': 52584, 'E': 66465, 'R': 236433, 'simples': 486}
    elif f3_extension:
        assert record['dimensions'] == {'H': 99052, 'E': 201527, 'R': 464431, 'simples': 487}
    elif coupled:
        assert record['dimensions'] == {'H': 81388, 'E': 153411, 'R': 380987, 'simples': 486}
    elif full:
        assert record['dimensions'] == {'H': 40926, 'E': 44575, 'R': 191227, 'simples': 486}
    else:
        assert record['dimensions'] == {'H': 39301, 'E': 40950, 'R': 184352, 'simples': 441}
        assert record['hom_block_sums'] == [[9752, 2292], [12406, 16500]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--output', type=Path)
    group.add_argument('--verify', type=Path)
    parser.add_argument('--full-kernel', action='store_true',
                        help='Add the final15 words, retaining their ordinary Hom correction')
    parser.add_argument('--coupled-kernel', action='store_true',
                        help='Use the first cosyzygy and the45 coupled universal extensions')
    parser.add_argument('--f3-extension', action='store_true',
                        help='Add F3 and extend each coupled module once more')
    parser.add_argument('--f-replacement', action='store_true',
                        help='Replace the E/F block and extend the45 original kernel modules')
    args = parser.parse_args()
    args.coupled_kernel = args.coupled_kernel or args.f3_extension
    args.full_kernel = args.full_kernel or args.coupled_kernel or args.f_replacement
    if args.verify:
        record = json.loads(args.verify.read_text())
        verify(record)
    else:
        c, g, words = inputs(args.full_kernel, args.coupled_kernel, args.f3_extension, args.f_replacement)
        ci = c.inv(method='DM')
        d = g.T * ci.T * g
        e = ordinary_hom(d, args.full_kernel, args.f3_extension, args.f_replacement)
        ei = e.inv(method='DM')
        q = c.T * ci - g * ei * g.T * ci
        record = {
            'scope': 'Exact Euler matrices and dimensions; no categorical vanishing inferred',
            'field': 'Q', 'date': datetime.now().astimezone().isoformat(),
            'full_kernel': args.full_kernel,
            'coupled': args.coupled_kernel,
            'f3_extension': args.f3_extension,
            'f_replacement': args.f_replacement,
            'python': platform.python_version(), 'sympy': s.__version__,
            'words': words, 'C': integers(c), 'G': integers(g), 'E': integers(e),
            'E_inverse': integers(ei), 'Q': integers(q),
            'dimensions': {'H': int(sum(g)), 'E': int(sum(e)),
                           'R': int(64800 + 2*sum(g) + sum(e)), 'simples': 243+g.cols},
            'hom_block_sums': [[int(sum(e[:3, :3])), int(sum(e[:3, 3:]))],
                               [int(sum(e[3:, :3])), int(sum(e[3:, 3:]))]],
            'Q_rank': 2 if args.coupled_kernel else (3 if args.full_kernel else 45),
            'Q_square_zero': not args.full_kernel,
        }
        if args.full_kernel:
            _, cols = q.rref()
            u = hermite_normal_form(q) if args.coupled_kernel or args.f_replacement else q[:, list(cols)]
            _, rows = u.T.rref()
            v = u[list(rows), :].inv()*q[list(rows), :]
            w = q*g + g*ei*e.T
            z = -(c*ci.T)*g*ei.T*e-g*ei.T*(e-d)*ei.T*e
            qr = c.T*q.T*ci.T
            record.update({'U': integers(u), 'V': integers(v), 'N': integers(v*u),
                           'Q_rank': u.cols,
                           'Q2W0': integers((q*q*w)[:, 0]),
                           'QR2Z0': integers((qr*qr*z)[:, 0])})
        verify(record)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(record, separators=(',', ':')) + '\n')
    print(json.dumps({key: record[key] for key in
                      ('dimensions', 'hom_block_sums', 'Q_rank', 'Q_square_zero')}))


if __name__ == '__main__':
    main()
