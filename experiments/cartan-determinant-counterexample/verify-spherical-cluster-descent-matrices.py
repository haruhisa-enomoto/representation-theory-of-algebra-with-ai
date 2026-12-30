#!/usr/bin/env python3
"""Check only the integer matrices derived in the spherical cluster-tilting descent note; no module operations."""
import json
from sympy import Matrix, eye, zeros

C = Matrix([
    [2, 2, 1, 1, 1, 1], [2, 2, 1, 1, 1, 1],
    [1, 1, 2, 1, 1, 0], [1, 1, 1, 2, 0, 1],
    [1, 1, 1, 0, 2, 1], [1, 1, 0, 1, 1, 2],
])
U = Matrix([
    [1, 1, 1, 1], [1, 1, 1, 1],
    [0, 0, 0, 1], [0, 0, 1, 0],
    [0, 1, 0, 0], [1, 0, 0, 0],
])
S = eye(6)[:, :2]
top = [0, 1, 1, 0]
H = zeros(12)
H[:6, :6] = C
H[:6, 6:8] = S
H[6:8, :6] = S.T
H[:6, 8:] = U
H[8:, :6] = U.T
H[6:8, 6:8] = eye(2)
for i in range(2):
    for j in range(4):
        H[6+i, 8+j] = int(i != top[j])  # target socle
        H[8+j, 6+i] = int(i == top[j])  # source top
for i in range(4):
    for j in range(4):
        H[8+i, 8+j] = int(i == j or top[i] != top[j])
rep = [0, 2, 4, 6, 8, 10]
partner = [1, 3, 5, 7, 9, 11]
q = [i ^ 1 for i in range(12)]
assert all(H[i, j] == H[q[i], q[j]] for i in range(12) for j in range(12))
plus = Matrix([[H[i, j] + H[i, k] for j, k in zip(rep, partner)] for i in rep])
minus = Matrix([[H[i, j] - H[i, k] for j, k in zip(rep, partner)] for i in rep])
assert plus == Matrix([
    [4, 2, 2, 1, 2, 2], [2, 3, 1, 0, 0, 1],
    [2, 1, 3, 0, 1, 0], [1, 0, 0, 1, 1, 1],
    [2, 0, 1, 1, 2, 1], [2, 1, 0, 1, 1, 2],
])
assert minus == Matrix([
    [0, 0, 0, 1, 0, 0], [0, 1, 1, 0, 0, -1],
    [0, 1, 1, 0, -1, 0], [1, 0, 0, 1, -1, 1],
    [0, 0, -1, 1, 0, 1], [0, -1, 0, -1, 1, 0],
])
assert plus.det() == minus.det() == H.det() == 1
print(json.dumps({
    "scope": "integer matrix arithmetic only; module formulas are supplied by the spherical cluster-tilting descent note",
    "host_projective_matrix": [list(map(int, row)) for row in C.tolist()],
    "hom_matrix": [list(map(int, row)) for row in H.tolist()],
    "plus": [list(map(int, row)) for row in plus.tolist()],
    "minus": [list(map(int, row)) for row in minus.tolist()],
    "determinants": {"full": 1, "plus": 1, "minus": 1},
}, indent=2))
