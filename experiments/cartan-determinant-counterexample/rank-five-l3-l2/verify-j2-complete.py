#!/usr/bin/env python3
"""Exact symbolic checks for j2-complete.md."""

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
rows = list(R * V - sp.Matrix([0, 0, 1, 0, 0]))

# Equation (6).
r1 = [sp.expand(q.subs(a, 1)) for q in rows]
delta = v0 - v1
zero(r1[2] - (v2 - 1 - delta - k * x * v3 - k * w * v4))
zero(
    (2 * v1 - 1 - k * (x + w) * v3 - k * (w + z) * v4)
    - (r1[1] + r1[2])
)

# Determinants (10), (14), and the family in (18).
R10 = matrix(a=1, h=1, k=1, w=1, x=0, z=0, d=0, e=0)
zero(R10.det() - (b + y + 1))
assert R10 * sp.Matrix([1, 1, 1, 1, 0]) == sp.Matrix([0, 0, 1, 0, 0])

R14 = matrix(a=1, h=1, k=1, w=0, x=1, z=0, d=0, e=0, y=0)
zero(R14.det() - 1)
assert R14 * sp.Matrix([b + 1, b + 1, 2 * b + 2, 2 * b + 1, 1]) == sp.Matrix(
    [0, 0, 1, 0, 0]
)

R18 = matrix(a=1, h=1, k=1, w=0, x=0, z=1, d=0, e=0, y=0)
zero(R18.det() - 1)
assert R18 * sp.Matrix([b + 1, 1, b + 1, b, 1]) == sp.Matrix([0, 0, 1, 0, 0])

# Equation (19) and kernel (20).
r_a0 = [sp.expand(q.subs(a, 0)) for q in rows]
identity19 = (
    (1 - H * w**2) * v0
    + (1 - H * w * x) * v1
    - k * w * e * v2
    - k * (w * b + z) * v4
)
zero(identity19 - (r_a0[1] + k * w * r_a0[3]))

R20 = matrix(a=0, h=1, k=1, w=1, x=1, z=0)
assert R20 * sp.Matrix([0, 1, 0, 1, 0]) == sp.zeros(5, 1)

# Cofactor (21).
Adj = R.adjugate()
C4_a0x0 = sp.factor(Adj[4, 2].subs({a: 0, x: 0}))
formula21 = h * d * (H * w**3 - 2 * w + z) + e * (
    H * (w**2 - w * z + z**2) - 1
)
zero(C4_a0x0 - formula21)

# Three exact strata in (22)--(24).
R_i = matrix(a=0, h=1, k=1, w=1, x=0, z=1)
zero(R_i.det())

for hv, kv in ((1, 2), (2, 1)):
    R_ii = matrix(a=0, h=hv, k=kv, w=1, x=0, z=0, e=0)
    zero(R_ii.det() - (1 - b) * (d + 1))

R_iii = matrix(a=0, h=1, k=1, w=1, x=0, z=0)
Adj_iii = R_iii.adjugate()
zero(Adj_iii[0, 2] - d)
zero(Adj_iii[2, 2] - (y + 1))

# Cofactor (25).
C4_a0w0 = sp.factor(Adj[4, 2].subs({a: 0, w: 0}))
formula25 = h * d * (x + z) + e * (H * z**2 - 1) + h * x * (H * x * z + 1)
zero(C4_a0w0 - formula25)

# The two determinant-one families in (27)--(28).
R_b0 = matrix(a=0, w=0, z=0, d=0, e=0, b=0, y=0)
zero(R_b0.det() - 1)

R_X1 = matrix(a=0, h=1, k=1, w=0, x=1, z=0, d=0, e=0, y=0)
zero(R_X1.det() - 1)

print("all j=2 residual identities verified")
