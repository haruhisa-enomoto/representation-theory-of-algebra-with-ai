"""Check both graded comparisons at the antipodal cyclic return."""

import sympy as s

old = list(range(-3, 1))


def sec(n):
    return 0 if n < 0 or n % 2 else (1 + n // 2)


G = s.Matrix([[sec(j - i) for j in old] for i in old])


def sign(e, a):
    return e if a % 2 else 1


marks = [("o", i) for i in old[:-1]] + [("k", 0), ("K", 0), ("I", -3), ("I", 0)]


def make(e):
    V = W = -1
    D = 1

    def element(i, a):
        key, t = a
        v = sign(e, -i)
        if key == "k":
            return v
        if key == "K":
            return (W - 1) * v
        return sec(t - i) - (sign(e, t) * v if key == "I" else 0)

    U = s.Matrix([[element(i, a) for a in marks] for i in old])

    def pair(a, b):
        x, i = a
        y, j = b
        ev = sign(e, -i)
        if x in ("o", "I") and y in ("o", "I"):
            # I/I or I/O are all forms; O/I remove evaluation for nonnegative twist.
            return sec(j - i) - (
                sign(e, j - i) if x == "o" and y == "I" and j >= i else 0
            )
        if x == "o":
            return ev * (1 if y == "k" else (W - 1))
        if x == "I":
            return ev * (V if y == "k" else W + V * W - D - V)
        if y in ("o", "I"):
            return 0
        return {
            ("k", "k"): 1,
            ("k", "K"): V - 1,
            ("K", "k"): W,
            ("K", "K"): 1 + W * (V - 1),
        }[x, y]

    H = s.Matrix([[pair(a, b) for b in marks] for a in marks])
    J = G.inv() * U
    return J, H


def total():
    z = s.symbols("z")
    arrays = [make(1), make(-1)]
    Fs = [s.eye(4) - G * j * h.inv() * j.T for j, h in arrays]
    print("G", G)
    print("Fs", Fs)
    determinant = s.factor((s.eye(4) - z * Fs[0] * Fs[1]).det())
    assert determinant == 1 - 4 * z
    print("DET", determinant)

    def C(z):
        v = s.zeros(46)
        for i in range(8):
            v[4 * i : 4 * i + 4, 4 * i : 4 * i + 4] = G
            a = (i - 1) % 8
            v[4 * i : 4 * i + 4, 4 * a : 4 * a + 4] = (z if i == 0 else 1) * G
        for i, (j, h) in enumerate(arrays):
            q = 32 + 7 * i
            r = i * 4
            u = (r - 1) % 8
            v[4 * r : 4 * r + 4, q : q + 7] = G * j
            v[q : q + 7, 4 * u : 4 * u + 4] = (z if not i else 1) * j.T * G
            v[q : q + 7, q : q + 7] = h
        return v

    for a in [2, 3]:
        m = C(s.Integer(a))
        n = C(s.Rational(1, a)).T
        dt = m.det()
        print(a, dt, n.det())
        assert dt == 1 - 4 * a and n.det() == 1 - s.Rational(4, a)
        if dt:
            g = m.inv() * n
            p = n * m.inv()

            def bad(v):
                return any(any(a % i != 0 for i in s.primefactors(x.q)) for x in v)

            failed_cols = [i for i in range(32, 46) if bad(g.col(i))]
            failed_rows = [i for i in range(32, 46) if bad(p.row(i))]
            assert failed_cols == [i for i in range(32, 46) if i not in (35, 42)]
            assert failed_rows == list(range(32, 46))
            print("badcol", failed_cols)
            print("badrow", failed_rows)


if __name__ == "__main__":
    total()
