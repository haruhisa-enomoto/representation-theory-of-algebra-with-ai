import sys, time
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from meshcoker import *  # noqa
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form


def dense(rows, cols, entries):
    M = [[0] * len(cols) for _ in rows]
    for (r, c), x in entries.items():
        M[r][c] = x
    return Matrix(M)


def sympy_divisors(rows, cols, entries):
    if not rows or not cols:
        return []
    S = smith_normal_form(dense(rows, cols, entries), domain=ZZ)
    d = [abs(S[i, i]) for i in range(min(S.shape))]
    return sorted(x for x in d if x != 0)


checks = [
    (rooted_quotient(tree_E(6), 1, "refl", True), [3, 5], True),
    (rooted_quotient(tree_E(6), 1, "id", True), [3, 5], True),
    (rooted_quotient(tree_D(5), 2, "swap12", True), [5], True),
    (rooted_quotient(tree_D(6), 3, "id", False), [7], False),
    (rooted_quotient(tree_E(7), 1, "id", True), [3, 5, 7, 15], False),
    (rooted_quotient(tree_E(8), 1, "id", False), [3, 5, 7, 9, 15, 17, 27], False),
    (rooted_quotient(tree_E(6), 4, "refl", False), [9], False),
    (even_A_quotient(3, 3, True), [4], True),
]
for Q, ms, brute in checks:
    C = MeshCategory(Q, Ring(None))
    for m in ms:
        rows, cols, entries = C.derivative(m)
        mine = elementary_divisors_to_invariants(smith_diagonal(rows, cols, entries))
        symp = sympy_divisors(rows, cols, entries)
        line = "%-22s m=%2d rows=%3d cols=%3d  mine=%s sympy=%s %s" % (
            Q.name, m, len(rows), len(cols), [d for d in mine if d > 1], [d for d in symp if d > 1],
            "OK" if mine == symp else "!!MISMATCH")
        if brute:
            t0 = time.time()
            bf = brute_force_coker(Q, m, maxpaths=100000)
            line += "  brute=%s (%.1fs)" % (None if bf is None else (bf["dimQ"], bf["dimF2"], bf["torsion"]), time.time() - t0)
        print(line, flush=True)

print()
print("=== representatives of the F_2 class in retained cases (brick hypothesis holds) ===")
retained = [
    ("D5 s=2 swap12", rooted_quotient(tree_D(5), 2, "swap12", True), 5),
    ("D6 s=3 id", rooted_quotient(tree_D(6), 3, "id", True), 7),
    ("D7 s=3 id", rooted_quotient(tree_D(7), 3, "id", True), 7),
    ("D7 s=4 swap12", rooted_quotient(tree_D(7), 4, "swap12", True), 9),
    ("E6 s=4 refl", rooted_quotient(tree_E(6), 4, "refl", True), 9),
    ("E7 s=7 id", rooted_quotient(tree_E(7), 7, "id", True), 15),
    ("E8 s=13 id", rooted_quotient(tree_E(8), 13, "id", True), 27),
]
for label, Q, m in retained:
    C2 = MeshCategory(Q, Ring(2))
    rows, cols, entries = C2.derivative(m)
    ech = Echelon(Ring(2))
    bycol = defaultdict(dict)
    for (r, c), x in entries.items():
        bycol[c][r] = x % 2
    for c in range(len(cols)):
        if bycol.get(c):
            ech.add(bycol[c])
    outside = []
    for r, (x, i) in enumerate(rows):
        if ech.reduce({r: 1}):
            outside.append((x, i))
    xs = sorted(set(x for x, i in outside))
    # a representative path at the first such row
    x, i = outside[0]
    p = C2.mod[Q.tau[x]].basis[m + 1][x][i]
    path = [Q.arrows[a][2] for a in p]
    verts = [Q.arrows[p[0]][0]] + [Q.arrows[a][1] for a in p]
    print("%-14s d=%d: coker_F2 dim=%d; row basis paths not in image at %d of %d rows; e.g. row x=%s, tau x=%s" % (
        label, m + 1, len(rows) - ech.rank(), len(xs), len(set(r[0] for r in rows)), x, Q.tau[x]))
    print("      path vertices (tree vertex, sheet):", verts)

print()
print("=== residual sets of the brick test (over F_2) for some failing cases ===")
for label, Q in [
    ("E7 s=3 id", rooted_quotient(tree_E(7), 3, "id", True)),
    ("E8 s=7 id", rooted_quotient(tree_E(8), 7, "id", True)),
    ("E6 s=3 id", rooted_quotient(tree_E(6), 3, "id", True)),
    ("D6 s=4 id", rooted_quotient(tree_D(6), 4, "id", True)),
    ("D5 s=2 id", rooted_quotient(tree_D(5), 2, "id", True)),
    ("A5 s=2 refl", rooted_quotient(tree_A(5, 2), 2, "refl", True)),
]:
    C2 = MeshCategory(Q, Ring(2))
    ok, T = C2.brick_hypothesis()
    # smallest degree of a radical endomorphism at each residual vertex not through complement
    print("%-12s brick=%s residual T (%d of %d objects) = %s" % (label, ok, len(T), len(Q.verts), T[:12], ))
