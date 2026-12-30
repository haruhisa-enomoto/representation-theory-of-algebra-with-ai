#!/usr/bin/env python3
"""Exact symbolic checks for j1-complete.md."""

import sympy as sp


a, b, d, e, h, k, w, x, y, z = sp.symbols(
    "a b d e h k w x y z", integer=True, nonnegative=True
)
v0, v1, v2, v3, v4 = sp.symbols("v0 v1 v2 v3 v4")
H = h * k


def matrix(**subs):
    R = sp.Matrix(
        [
            [1, -a, -d, -k * z, -y],
            [1, 1, -a, -k * w, -k * z],
            [-a, 1, 1, -k * x, -k * w],
            [-h * w, -h * x, -e, 1, -b],
            [-h * z, -h * w, -h * x, 1, 1],
        ]
    )
    return R.subs({globals()[name]: value for name, value in subs.items()})


def zero(expr):
    assert sp.expand(expr) == 0, sp.factor(expr)


R = matrix()
V = sp.Matrix([v0, v1, v2, v3, v4])
rows = list(R * V - sp.Matrix([0, 1, 0, 0, 0]))

# Equation (5).
r_a1 = [sp.expand(q.subs(a, 1)) for q in rows]
delta = v0 - v1
zero(r_a1[2] - (v2 - delta - k * x * v3 - k * w * v4))
zero(
    (2 * v1 - 1 - k * (x + w) * v3 - k * (w + z) * v4)
    - (r_a1[1] + r_a1[2])
)

# Equations (9)--(10) and the coordinate Farkas entries.
R9 = matrix(a=1, h=1, k=1, w=1, x=0, z=0)
det9 = -b * d + b + e * y + e + y + 1
zero(R9.det() - det9)
assert R9 * sp.Matrix([1, 1, 0, 1, 0]) == sp.Matrix([0, 1, 0, 0, 0])
Adj9 = R9.adjugate()
# Under det=-1, A=-adj.  These are the four claimed negative witnesses.
zero((-Adj9[2, 0]) + b)
zero((-Adj9[2, 2]) + (b + y + 1))
zero((-Adj9[4, 3]) - (1 - d))
zero((-Adj9[2, 4]) + (y + 1))

# Equations (14)--(15).
R14 = matrix(a=1, h=1, k=1, w=0, x=1, z=0, d=0, e=0)
zero(R14.det() - (1 - y))
R15 = R14.subs(y, 2)
A15 = R15.inv()
assert list(A15.row(4)) == [-1, 0, -1, 0, -1]

# Equations (16)--(18).
R16 = matrix(a=1, w=0, x=0)
Adj16 = R16.adjugate()
zero(Adj16[2, 1] - h * z * (b * k * z + y))
R16by0 = R16.subs({b: 0, y: 0})
Adj16by0 = R16by0.adjugate()
zero(Adj16by0[1, 1] - (1 - d - e * k * z))
zero(R16by0.det() - (H * z**2 - 2) * (d + e * k * z - 1))

R18 = R16by0.subs({h: 1, k: 1, z: 1, e: 2 - d})
zero(R18.det() + 1)
assert [sp.factor(q) for q in R18.inv().row(2)] == [-1, 0, -1, -1, 0]

# Equation (21).
r_a0 = [sp.expand(q.subs(a, 0)) for q in rows]
identity21 = (
    (1 - H * w**2) * v0
    + (1 - H * w * x) * v1
    - 1
    - k * w * e * v2
    - k * (w * b + z) * v4
)
zero(identity21 - (r_a0[1] + k * w * r_a0[3]))

# Equation (22), specialized only by a=x=0.
r_a0x0 = [sp.expand(q.subs({a: 0, x: 0})) for q in rows]
M = H * w**2
identity22 = (
    w * (1 - H * w * z) * v0
    + (w * (2 - M) - z) * v1
    + (w - z) * v2
    - w
)
zero(
    identity22
    - (
        w * r_a0x0[1]
        + (w - z) * r_a0x0[2]
        + k * w**2 * r_a0x0[4]
    )
)

# The exact combination above is intentionally checked again by direct
# expansion; equation (23) is the simpler row-zero/row-three combination.
identity23 = (
    (1 - H * w * z) * v0
    - (d + k * z * e) * v2
    - (k * z * b + y) * v4
)
zero(identity23 - (r_a0x0[0] + k * z * r_a0x0[3]))

# Diagonal cofactor (24).
Adj = R.adjugate()
C11 = sp.factor(Adj[1, 1].subs({a: 0, x: 0, z: 0}))
zero(C11 - (b + d * H * w**2 + e * k * w + h * w * y + 1))

# Equations (26)--(27).
r_a0w0 = [sp.expand(q.subs({a: 0, w: 0})) for q in rows]
T = H * x * z
X = H * x**2
Z = H * z**2
identity26 = (
    v0
    - T * v1
    - (d + k * z * e) * v2
    - (k * z * b + y) * v4
)
zero(identity26 - (r_a0w0[0] + k * z * r_a0w0[3]))

identity27 = x * (1 - Z) * v0 + (x + z) * v1 + z * (1 - X) * v2 - x
zero(
    identity27
    - (x * r_a0w0[1] + z * r_a0w0[2] + k * x * z * r_a0w0[4])
)

# Cofactors (32).
R32 = matrix(a=0, w=0, z=0)
Adj32 = R32.adjugate()
zero(Adj32[4, 1] - (e + h * x * (H * x**2 - 2)))
zero(Adj32[2, 1] - (H * x**2 - b - 1))
zero(Adj32[1, 1] - (b * (1 - H * x**2) - e * k * x + 1))
zero(
    R32.subs(e, 0).det()
    - (1 - b) * (d + 1)
    - (H * x**2 - 2) * (d - b + h * x * y)
)

# Equation (34) and inverse row (35).  Use r=kx,t=hx as independent
# positive integers with X=rt after the row reductions.
r, t = sp.symbols("r t", integer=True, positive=True)
R_reduced = sp.Matrix(
    [
        [1, 0, 0, 0, -y],
        [1, 1, 0, 0, 0],
        [0, 1, 1, -r, 0],
        [0, -t, 0, 1, -b],
        [0, 0, -t, 1, 1],
    ]
)
zero(R_reduced.det() - (1 - b * (r * t - 1) + t * y * (r * t - 2)))

for rv, tv in ((1, 2), (2, 1)):
    R35 = R_reduced.subs({r: rv, t: tv, b: 2})
    zero(R35.det() + 1)
    assert list(R35.inv().row(4)) == [0, 0, -tv, -1, -1]

print("all j=1 residual identities verified")
