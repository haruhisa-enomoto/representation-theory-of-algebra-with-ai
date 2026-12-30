#!/usr/bin/env python3
"""Exact symbolic checks for j0-complete.md."""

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


def check_zero(expr):
    assert sp.expand(expr) == 0, sp.factor(expr)


R = matrix()
V = sp.Matrix([v0, v1, v2, v3, v4])
rows = list(R * V - sp.Matrix([1, 0, 0, 0, 0]))

# Equation (8): the a=1 elimination.
r_a1 = [sp.expand(q.subs(a, 1)) for q in rows]
delta = v0 - v1
check_zero(r_a1[2] - (v2 - delta - k * x * v3 - k * w * v4))
check_zero(
    (2 * v1 - k * (x + w) * v3 - k * (w + z) * v4)
    - (r_a1[1] + r_a1[2])
)

# Equations (12), (14), (16), (17), (21).
R12 = matrix(a=1, w=0, x=0, z=0, d=0, e=0)
check_zero(R12.det() - 2 * (b + 1))

R14 = matrix(a=1, w=0, x=0)
check_zero(R14.adjugate()[0, 0] - (2 * b - e * k * z + 2))

R16 = matrix(a=1, w=0, z=0, d=0, e=0, b=0, y=0)
check_zero(R16.det() - (2 - H * x**2))

R17 = R16.subs({x: 1, h * k: 3})
# Direct substitutions are used for the two coprime factorizations of 3.
for hv, kv in ((1, 3), (3, 1)):
    RR = R16.subs({x: 1, h: hv, k: kv})
    AA = RR.inv()
    expected = sp.Matrix(
        [
            [1, -1, -1, -kv, 0],
            [0, -1, -1, -kv, 0],
            [1, -3, -2, -2 * kv, 0],
            [0, -hv, -hv, -2, 0],
            [hv, -2 * hv, -hv, -4, 1],
        ]
    )
    assert AA == expected

R21 = matrix(a=1, h=1, k=1, w=0, x=1, z=0, d=0, e=0, y=0)
check_zero(R21.det() - 1)
check_zero(
    sum(
        (R21 * sp.Matrix([b + 1, b, 2 * b + 1, 2 * b, 1])
         - sp.Matrix([1, 0, 0, 0, 0]))
    )
)

# Equation (22), obtained from rows one and three when a=z=0.
r_a0z0 = [sp.expand(q.subs({a: 0, z: 0})) for q in rows]
identity22 = (
    (1 - H * w**2) * v0
    + (1 - H * w * x) * v1
    - k * w * e * v2
    - k * w * b * v4
)
check_zero(identity22 - (r_a0z0[1] + k * w * r_a0z0[3]))

# Kernel (24).
R24 = matrix(a=0, h=1, k=1, w=1, x=1, z=0)
assert R24 * sp.Matrix([0, 1, 0, 1, 0]) == sp.zeros(5, 1)

# Equations (25)--(26).
R_x0 = matrix(a=0, z=0, x=0)
rx0 = list(R_x0 * V - sp.Matrix([1, 0, 0, 0, 0]))
q = k * w
M = H * w**2
identity25 = v0 + v2 - (M - 2) * v1
check_zero(identity25 - (rx0[1] + rx0[2] + q * rx0[4]))
identity26 = v1 - (M - 1) * v0 - q * e * v2 - b * (v1 + v2)
check_zero(identity26 - (rx0[1] + q * rx0[3] - b * rx0[2]))

R28 = matrix(a=0, z=0, x=0, d=0, e=0, b=0, y=0)
check_zero(R28.det() - 1)

# Equations (31)--(32).
R31 = matrix(a=0, h=1, k=1, w=0, x=0, z=1, b=0, y=0)
check_zero(R31.det() - (1 - e))
R32 = R31.subs(e, 2)
A32 = R32.inv()
expected32 = sp.Matrix(
    [
        [1, d + 2, -d - 2, -d - 1, d + 2],
        [0, -1, 2, 1, -1],
        [0, 1, -1, -1, 1],
        [0, 2, -2, -1, 2],
        [1, d, -d, -d, d + 1],
    ]
)
assert A32 == expected32

# Equations (33)--(34).
R_a0w0 = matrix(a=0, w=0)
rw0 = list(R_a0w0 * V - sp.Matrix([1, 0, 0, 0, 0]))
T = H * x * z
identity33 = (
    v0
    - 1
    - T * v1
    - (d + k * z * e) * v2
    - (k * z * b + y) * v4
)
check_zero(identity33 - (rw0[0] + k * z * rw0[3]))

X = H * x**2
Z = H * z**2
identity34 = x * (1 - Z) * v0 + (x + z) * v1 + z * (1 - X) * v2
check_zero(identity34 - (x * rw0[1] + z * rw0[2] + k * x * z * rw0[4]))

# Singular exceptional branch in (38).
Rsing = matrix(a=0, h=1, k=1, w=0, x=1, z=1, e=1, b=0, y=0)
kernel = sp.Matrix([d + 1, 0, 1, 1, d + 1])
assert Rsing * kernel == sp.zeros(5, 1)

# Determinant (40).
R40 = matrix(a=0, h=1, k=1, w=0, z=1, b=0, y=0)
check_zero(R40.det() + (x + 1) * (e + x**2 - x - 1))

print("all j=0 residual identities verified")
