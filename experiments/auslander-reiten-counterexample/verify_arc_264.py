"""Rational skew-Kronecker multiplication, flag, tip, bridge, and orbit counts."""
from argparse import ArgumentParser
from itertools import product
from pathlib import Path
import json
import qpa


def quantum_kronecker():
    field = qpa.Field.rational()
    # QPA concatenates paths left to right. Opposite arrows give the left-projective row convention.
    p = qpa.PathAlgebra(field, qpa.Quiver(['t', 's'], [('s', 't', 'x'), ('s', 't', 'y'), ('t', 't', 'u'), ('s', 's', 'v')]))
    x, y, u, v = (p.generator(letter) for letter in 'xyuv')
    alg = p.quotient([u*u, v*v, v*x-(x*u).scale_left(field.element(2)), v*y-y*u])
    canonical = alg.canonical_basis_object()
    labels = [tuple(z.name for z in b.representative.terms[0][0].walk_or_vertex()) for b in canonical.basis_vectors]
    paths = dict(zip(labels, canonical.basis_vectors))
    t, s = paths[('t',)], paths[('s',)]
    assert len(paths) == 8
    x, y, u, v = [paths[(letter,)] for letter in 'xyuv']
    assert v*x == (x*u).scale_left(field.element(2)) and v*y == y*u
    assert not (v*x).is_zero and not (v*y).is_zero
    vertices = [t, s]
    H = [t, s, u, v, x, x*u]
    Y = [y, y*u]
    assert len({tuple(str(z) for z in canonical.coefficients(b)) for b in H+Y}) == 8
    for b in H+Y:
        assert sum(not z.is_zero for z in canonical.coefficients(b)) == 1
    for left, right in product(H, repeat=2):
        b = left*right
        assert b.is_zero or any(b == e or b == e.scale_left(field.element(2)) for e in H)
    assert y*t == y and y*u == Y[1] and (y*u)*u == alg.zero()
    def cartan(basis):
        return [[sum(not (left*b*right).is_zero for b in basis) for right in vertices] for left in vertices]
    return labels, cartan(H+Y), cartan(H)


def product_matrix(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def calculate():
    labels, k, h = quantum_kronecker()
    m = [[1,0], [1,1]]
    dual_m = [list(row) for row in zip(*m)]
    f = product_matrix(m, h)
    g = product_matrix(h, dual_m)
    i = product_matrix(f, dual_m)
    assert k == [[2,0],[4,2]] and h == [[2,0],[2,2]] and f == k
    surviving = [sum(map(sum, i)), sum(row[1] for row in f), sum(g[1]), h[1][1]]
    assert surviving == [14,2,6,2]
    rows = 2 * (sum(map(sum, i)) + sum(row[1] for row in k))
    assert rows == 32
    main = (8+2+1)*8*4
    whole = main+2*(sum(surviving)+2*rows)
    assert main == 352 and whole == 528
    return {'field':'Q', 'scope':'Finite path, flag, block and free-orbit calculations. All-degree self, cross, and regular comparisons are in the proof.', 'quantum_kronecker_basis':labels, 'K_cartan':k,'H_cartan':h,'right_restriction':m,'ordinary_old_I_cartan':i,'pruned_tip_I_F_G_C':surviving,'one_arm_two_layers':2*rows,'one_tip':sum(surviving),'main':main,'glued_dimension':whole,'basic_dimension':whole//2,'basic_simple_count':(3*2*2+2*3)//2}


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = json.dumps(calculate(), indent=2)+'\n'
    if args.output:
        args.output.write_text(result)
    else:
        print(result, end='')
