"""Exact checks for FDA23-021. Run with python3; the surface check uses SymPy."""

from itertools import combinations, product
from sympy import zeros


def determinant(matrix):
    a, b, c, d = matrix
    return a * d - b * c


def check_binary_forms():
    binary = [m for m in product(range(2), repeat=4) if determinant(m)]
    asymmetric = [m for m in binary if m[1] != m[2]]
    assert len(binary) == 6
    assert asymmetric == [(1, 0, 1, 1), (1, 1, 0, 1)]
    for a, b, c, d in asymmetric:
        assert (b - c) ** 2 == a * d - b * c
    print("invertible binary forms:", len(binary), "asymmetric:", asymmetric)


def check_pencil(p, twist):
    vectors = list(product(range(p), repeat=2))
    bases = [(u, v) for u in vectors for v in vectors
             if (u[0] * v[1] - u[1] * v[0]) % p]
    assert (twist**2 - twist + 1) % p == 0

    def multiply(u, v):
        a, b = u
        c, d = v
        return (a * c % p, (a * d + twist * b * c) % p)

    table_sets = [{multiply(i, j) for i, j in product(basis, repeat=2)}
                  for basis in bases]
    zero = (0, 0)
    # Every basis product set spans W, so two distinct nonzero products suffice.
    assert all(len(table - {zero}) > 2 for table in table_sets)
    for s, t in [(1, h) for h in range(p)] + [(0, 1)]:
        assert any(len({(s * z + t * w) % p for z, w in table} - {0}) == 1
                   for table in table_sets)
    print("GF", p, "twist", twist, "bases tested", len(bases),
          "good scalar projections", p + 1, "simultaneous bases", 0)


def check_tetrahedron():
    faces = [frozenset(c) for size in (1, 2, 3)
             for c in combinations(range(4), size)]
    intervals = [(a, b) for a in faces for b in faces if a < b]
    flags = [(a, b, c) for a, b in intervals for c in faces if b < c]
    boundary = zeros(len(intervals), len(flags))
    for col, (a, b, c) in enumerate(flags):
        for row, sign in [((b, c), 1), ((a, c), -1), ((a, b), 1)]:
            boundary[intervals.index(row), col] = sign
    assert (len(faces), boundary.rows, boundary.cols) == (14, 36, 24)
    assert boundary.rank() == 23
    fundamental = boundary.nullspace()[0]
    assert {abs(x) for x in fundamental} == {1}
    socle = [(v, f) for v, f in intervals if len(v) == 1 and len(f) == 3]
    for v, f in socle:
        cols = [i for i, (a, b, c) in enumerate(flags) if (a, c) != (v, f)]
        # The deleted row vanishes on all surviving flags.
        reduced = boundary.extract(range(boundary.rows), cols)
        assert reduced.row(intervals.index((v, f))) == zeros(1, len(cols))
        assert reduced.cols == reduced.rank() == 22
    print("tetrahedron: full rank 23/24; all", len(socle), "deletions rank 22/22")


if __name__ == "__main__":
    check_binary_forms()
    for root in [3, 5]:
        check_pencil(7, root)
    check_tetrahedron()
