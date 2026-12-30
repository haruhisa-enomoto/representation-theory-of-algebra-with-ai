"""Exact checks accompanying the three-corner and open-neighborhood notes."""
from itertools import product

import sympy as sp


def check_algebra(diagonal_length, off_diagonal_length, q):
    """Basis entries are (target, source, power of t), with b or c implicit."""
    r, m = diagonal_length, off_diagonal_length
    lengths = {(1, 1): r, (2, 2): r, (2, 1): m, (1, 2): 1}
    basis = [(i, j, t) for (i, j), size in lengths.items() for t in range(size)]
    zero = (0, None)

    def multiply(x, y):
        a, left = x
        b, right = y
        if not a or not b:
            return zero
        i, j, u = left
        h, k, v = right
        if j != h:
            return zero
        power = u + v
        scalar = a * b
        if i == k and i != j:
            power += r - 1
            if i == 2:
                scalar *= q
        if power >= lengths[i, k]:
            return zero
        return scalar, (i, k, power)

    for x, y, z in product([(1, v) for v in basis], repeat=3):
        assert multiply(multiply(x, y), z) == multiply(x, multiply(y, z))
    if r == m:
        for i in [1, 2]:
            p = [x for x in basis if x[:2] == (i, 1)]
            dual = [y for y in basis if y[:2] == (2, i)]
            matrix = sp.Matrix([[int(multiply((1, y), (1, x)) ==
                                     (1, (2, 1, m-1))) for x in p] for y in dual])
            assert abs(matrix.det()) == 1
    return len(basis)**3


def check_parameters():
    s, f, *leaves = sp.symbols("s f x:4")
    euler = s*s + f*f + sum(x*x for x in leaves) - (s+f)*sum(leaves) + 2*s*f
    assert sp.expand(euler - sum((x-(s+f)/2)**2 for x in leaves)) == 0
    for n in range(1, 6):
        for q, lam in [(2, sp.Rational(1, 2)), (3, 5)]:
            jordan = sp.eye(n)*lam
            for j in range(n-1):
                jordan[j, j+1] = 1
            assert n-(q*jordan-sp.eye(n)).rank() == int(q*lam == 1)


def check_bands():
    for k in range(3, 18):
        seen = set()
        for i in range(1, k):
            word = "1"*i + "2" + "1"*(k-i) + "2"*(k-1)
            rotations = {word[j:] + word[:j] for j in range(len(word))}
            assert len(rotations) == len(word)
            assert not (rotations & seen)
            seen.update(rotations)


def check_cube():
    """Construct two successive quotient steps with an actual zero coefficient."""
    # B[j][i] are maps to the bottom, A[i][k] maps from the top.
    A = [[sp.zeros(1, 0) for k in range(2)] for i in range(2)]
    B = [[sp.Matrix([[v]]) for v in row] for row in [[1, 1], [1, 2]]]
    coeff = [[[1, 1], [-1, -1]], [[0, 1], [1, -1]]]
    for step in range(3):
        qmaps = []
        for k in range(2):
            col = A[0][k].col_join(A[1][k])
            annihilator = col.T.nullspace()
            qmaps.append(sp.Matrix.hstack(*annihilator).T)
        size = A[0][0].rows
        newA = [[qmaps[k][:, i*size:(i+1)*size] for i in range(2)]
                for k in range(2)]
        newB = [[], []]
        for j, k in product(range(2), repeat=2):
            form = (coeff[j][0][k]*B[j][0]).row_join(coeff[j][1][k]*B[j][1])
            qmap = qmaps[k]
            pivot = list(qmap.rref()[1])
            descended = form[:, pivot]*qmap[:, pivot].inv()
            assert descended*qmap == form
            newB[j].append(descended)
        coeff = [[[coeff[j][i][1] for i in range(2)],
                  [-coeff[j][i][0] for i in range(2)]] for j in range(2)]
        A, B = newA, newB
        for j, k in product(range(2), repeat=2):
            expr = sum((coeff[j][i][k]*B[j][i]*A[i][k] for i in range(2)),
                       sp.zeros(B[j][0].rows, A[0][k].cols))
            assert expr.is_zero_matrix
        for k in range(2):
            assert A[k][0].row_join(A[k][1]).rank() == A[k][0].rows
            assert all(B[j][k].rank() == B[j][k].rows for j in range(2))


if __name__ == "__main__":
    q = sp.Symbol("q", nonzero=True)
    triples = check_algebra(3, 2, q)
    triples += check_algebra(3, 3, 1)
    check_parameters()
    check_bands()
    check_cube()
    print(f"OK: {triples} basis triples, socle pairings, Euler identity, Jordan tests, band rotations and three quotient transformations")
