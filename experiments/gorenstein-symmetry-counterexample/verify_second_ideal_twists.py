"""All coefficient checks for the second ideal, using exact integer matrices."""

from math import comb

import sympy as sp


def hilbert(n):
    return (n + 1) * (n + 2) * (n + 3) // 6


def h0(n):
    return comb(n + 3, 3) if n >= 0 else 0


def upper_hom(source, target):
    a, i = source
    b, j = target
    if a in ("O", "I"):
        if b in ("O", "I"):
            return max(0, h0(j - i) - int(a == "O" and b == "I"))
        if a == "O":
            return 1 if b == "k" else 2
        return 3 if b == "k" else 8
    if b in ("O", "I"):
        return 0
    return {("k", "k"): 1, ("k", "K"): 2, ("K", "k"): 3, ("K", "K"): 7}[a, b]


def euler_column(source, target):
    obj, twist = target
    if obj in ("O", "I"):
        return hilbert(twist - source) - int(obj == "I")
    return 1 if obj == "k" else 2


def coefficient(t):
    h = hilbert(t)
    if t <= -4:
        return h * (h - 1)
    if t >= 1:
        return (h - 1) * (h - 2)
    return {-3: 0, -2: 3, -1: 0}[t]


def verify(t):
    old = range(-3, 1)
    proper = [
        ("O", -3),
        ("O", -2),
        ("O", -1),
        ("k", 0),
        ("K", 0),
        ("I", 0),
        ("I", t),
    ]
    beilin = sp.Matrix([[h0(j - i) for j in old] for i in old])
    col = sp.Matrix([[euler_column(i, obj) for obj in proper] for i in old])
    kmat = beilin.inv() * col
    euler = kmat.T * beilin * kmat
    hom = sp.Matrix([[upper_hom(i, j) for j in proper] for i in proper])
    for z in (-3, -2, -1, 0, 2):
        actual = (1 - z) ** 4 * (hom + sp.Rational(z, 1 - z) * euler).det()
        assert actual == 1 + coefficient(t) * z, (t, z, actual)


if __name__ == "__main__":
    for twist in (*range(-10, 0), *range(1, 8)):
        verify(twist)
    print("85 exact interpolation checks passed; only twists -3 and -1 are reciprocal.")
