"""Reproduce the small exact identities for the FDA23-021 structural reductions."""

from itertools import product
from fractions import Fraction
import sympy as sp


def check_stretched_family():
    traces = set()
    for a, b, c, d in product((-1, 0, 1), repeat=4):
        det = a*d - b*c
        if det:
            traces.add(2 - Fraction((b-c)**2, det))
    assert all(t.denominator == 1 for t in traces)
    assert Fraction(5, 2) not in traces
    for ell in range(3, 12):
        y, z = ell+1, ell+2
        indices = range(ell+3)

        def term(i, j):
            if i == 0 or j == 0:
                return 1, i+j
            if (i, j) == (y, z):
                return 1, ell
            if (i, j) == (z, y):
                return 2, ell
            if max(i, j) <= ell and i+j <= ell:
                return 1, i+j
            return 0, 0

        def multiply(left, right):
            a, i = left
            b, j = right
            c, k = term(i, j)
            return (a*b*c, k) if a*b*c else (0, 0)

        for i, j, k in product(indices, repeat=3):
            assert multiply(term(i, j), (1, k)) == multiply((1, i), term(j, k))
        rows = []
        for h in (1, y, z):
            for side in (False, True):
                matrix = sp.zeros(ell+3)
                for i in indices:
                    c, k = term(i, h) if side else term(h, i)
                    matrix[k, i] = c
                rows.append(matrix)
        socle = sp.Matrix.vstack(*rows).nullspace()
        assert len(socle) == 1 and socle[0] == sp.eye(ell+3)[:, ell]
    print("signed cosquare traces:", sorted(int(t) for t in traces),
          "; associativity and exact socle, ell=3,...,11")


def check_web_identities():
    a, b, c, h, l, u, v = sp.symbols("a b c h l u v")
    matrix = sp.Matrix([[h, u, v, l], [u, a, b, 0], [v, b, c, 0], [l, 0, 0, 0]])
    assert sp.expand(matrix.det() + l**2*(a*c-b*b)) == 0
    g = matrix[:3, :3].det()
    s, t = sp.symbols("s t")
    assert sp.expand(g.subs({a:s*s, b:s*t, c:t*t}) + (s*v-t*u)**2) == 0

    # Rank-two tensor in the universal mixed-product example, X=span(s,t).
    m, n, p, q = sp.symbols("m n p q")
    aug = sp.Matrix([[s, 0, m, sp.Symbol("a11")], [0, s, n, sp.Symbol("a12")],
                     [t, 0, p, sp.Symbol("a21")], [0, t, q, sp.Symbol("a22")]])
    a11, a12, a21, a22 = sp.symbols("a11 a12 a21 a22")
    expected = (s*p-t*m)*(s*a22-t*a12) - (s*q-t*n)*(s*a21-t*a11)
    assert sp.expand(aug.det() - expected) == 0
    print("fixed-kernel determinant, conic restriction and four-point elimination: exact")


if __name__ == "__main__":
    check_stretched_family()
    check_web_identities()
