#!/usr/bin/env python3
"""Exact checks for the cap-free rank-five L5 mesh-block exclusion.

The symbolic identities verify the proof.  The finite loop at the end is an
independent sanity screen and is not used for cap-free exhaustiveness.
"""

from fractions import Fraction

import sympy as s


a, b, c, d, epsilon, k = s.symbols("a b c d epsilon k", integer=True)

R = s.Matrix(
    [
        [1, 1, -a, -b, -c],
        [-a, 1, 1, -a, -b],
        [-b, -a, 1, 1, -a],
        [-c, -b, -a, 1, 1],
        [-d, -c, -b, -a, 1],
    ]
)
K = a**2 - a + b - 1
F = a*b + a*c + 2*a - b**2 - b + c + 1
G = (
    a**3 + a**2*b + a**2*c - a**2*d + a**2 - a*b**2
    + 2*a*b*c + a*c + a*d - 2*a - b**3 + b**2 - b*c
    - b*d + 2*b + c**2 - c + d - 1
)
G0 = s.expand(G.subs(d, 0))

assert s.expand(R.det() + F*G) == 0
assert s.expand(G - (G0 - K*d)) == 0

# Reduce F-epsilon and G0-epsilon modulo K by putting
# b=k-a^2+a+1 and taking the k-constant terms.
b_k = k - a**2 + a + 1
f0 = s.expand((F - epsilon).subs(b, b_k).subs(k, 0))
g0 = s.expand((G0 - epsilon).subs(b, b_k).subs(k, 0))
assert s.expand(
    (a + 1)**2*g0
    - (f0 + 2*epsilon)*f0
    + epsilon*(a**2 + 2*a - epsilon + 1)
) == 0


def check_family(substitutions: dict[s.Symbol, s.Expr | int], sign: int) -> None:
    assert s.expand(F.subs(substitutions) - sign) == 0
    assert s.expand(G.subs(substitutions) - sign) == 0
    assert s.expand(R.det().subs(substitutions) + 1) == 0


# The complete families from the divisor proof.
check_family({a: 0, c: b*(b + 1), d: b**3 + b**2 + b + 2}, 1)
check_family({a: 0, b: 1, c: 2}, 1)
check_family({a: 1, b: 2, c: 1, d: 0}, 1)
check_family({a: 1, b: 4, c: 7, d: 10}, 1)
check_family({a: 0, b: 2, c: 4, d: 4}, -1)
check_family({b: 3*a + 3, c: 6*a + 10, d: 10*a + 24}, -1)

# Under det R=-1, A=-adj(R)=R^{-1}.
A = -R.adjugate()

A_plus = s.simplify(
    A.subs({a: 0, c: b*(b + 1), d: b**3 + b**2 + b + 2})
)
assert s.expand(A_plus[1, 0] + (b - 1)*(b + 2)) == 0
assert s.expand(A_plus[0, 1] - (-b**2 - b + 1)) == 0
assert s.expand(A_plus[1, 2] - (-2*b**3 - 4*b**2 + 1)) == 0
assert s.expand(A_plus[0, 3] - (-b**2 - b + 1)) == 0
assert s.expand(A_plus[1, 4] - (-b**2 - b + 1)) == 0
assert [A_plus[i, i].subs(b, 0) for i in range(5)] == [-1]*5

A_free = s.simplify(A.subs({a: 0, b: 1, c: 2}))
assert [A_free[i, i] for i in range(5)] == [0, d - 1, d - 1, d - 1, 0]
assert A_free[0, 1] == A_free[4, 2] == A_free[0, 3] == -1

for substitutions in (
    {a: 1, b: 2, c: 1, d: 0},
    {a: 1, b: 4, c: 7, d: 10},
):
    inverse = A.subs(substitutions)
    assert all(
        inverse[row, column] < 0
        for row, column in ((1, 0), (0, 1), (1, 2), (0, 3), (1, 4))
    )

inverse_exception = A.subs({a: 0, b: 2, c: 4, d: 4})
assert all(inverse_exception[i, i] < 0 for i in range(5))

inverse_negative = s.simplify(
    A.subs({b: 3*a + 3, c: 6*a + 10, d: 10*a + 24})
)
assert [s.factor(inverse_negative[i, i]) for i in range(5)] == [
    -a**2 - 2*a - 2,
    -16*a**2 - 37*a - 37,
    -36*a**2 - 87*a - 97,
    -16*a**2 - 37*a - 37,
    -a**2 - 2*a - 2,
]


def f_value(aa: int, bb: int, cc: int) -> int:
    return aa*bb + aa*cc + 2*aa - bb*bb - bb + cc + 1


def g0_value(aa: int, bb: int, cc: int) -> int:
    return (
        aa**3 + aa**2*bb + aa**2*cc + aa**2 - aa*bb**2
        + 2*aa*bb*cc + aa*cc - 2*aa - bb**3 + bb**2
        - bb*cc + 2*bb + cc**2 - cc - 1
    )


def is_classified(aa: int, bb: int, cc: int, dd: int, sign: int) -> bool:
    if sign == 1:
        return (
            (aa == 0 and bb != 1 and cc == bb*(bb + 1)
             and dd == bb**3 + bb**2 + bb + 2)
            or (aa == 0 and bb == 1 and cc == 2)
            or (aa, bb, cc, dd) in {(1, 2, 1, 0), (1, 4, 7, 10)}
        )
    return (
        (aa, bb, cc, dd) == (0, 2, 4, 4)
        or (bb == 3*aa + 3 and cc == 6*aa + 10 and dd == 10*aa + 24)
    )


# Independent bounded sanity screen.
for aa in range(31):
    for bb in range(121):
        for sign in (1, -1):
            cc = Fraction(bb*bb + bb - aa*bb - 2*aa + sign - 1, aa + 1)
            if cc.denominator != 1 or cc < 0:
                continue
            cc_int = cc.numerator
            kk = aa*aa - aa + bb - 1
            gg0 = g0_value(aa, bb, cc_int)
            if kk == 0:
                if gg0 == sign:
                    assert (sign, aa, bb, cc_int) == (1, 0, 1, 2)
                continue
            dd = Fraction(gg0 - sign, kk)
            if dd.denominator != 1 or dd < 0:
                continue
            dd_int = dd.numerator
            assert f_value(aa, bb, cc_int) == sign
            assert is_classified(aa, bb, cc_int, dd_int, sign)

print("rank-five L5 cap-free closure: PASS")
