"""Contracted three-arrow cycles in graded six-vertex Nakayama word complexes over F₂.

The ordinary path multiplication is checked against QPA before the cochain search.
Cochain matrices use bit vectors in monomial bases.  A bit attached to an
elimination row tracks its preimage, including during the Massey calculation.
"""

from collections import Counter, defaultdict
from functools import lru_cache
from importlib.metadata import version
from itertools import product
import json
from pathlib import Path
import platform

import qpa


def bit_indices(a):
    while a:
        b = a & -a
        yield (b.bit_length() - 1)
        a ^= b


class BinarySpan:
    def __init__(self):
        self.pivots = {}

    def add(self, v, c=0):
        while v:
            j = v.bit_length() - 1
            if j not in self.pivots:
                self.pivots[j] = (v, c)
                return (False, 0)
            w, d = self.pivots[j]
            v ^= w
            c ^= d
        return (True, c)

    def contains(self, v):
        while v:
            j = v.bit_length() - 1
            if j not in self.pivots:
                return False
            v ^= self.pivots[j][0]
        return True


class WordCochains:
    def __init__(self, period, length, p_total=0, socle=0):
        self.m = period
        self.L = length
        self.cut = p_total
        self.socle = socle
        self.raw = {
            (i, j): [
                (a, b)
                for a in range(3)
                for b in range(2)
                if (i - a + 2 * b - j) % period == 0
            ]
            for i in range(period)
            for j in range(period)
        }

    def x_degree(self, i):
        return self.cut if i % self.m == 0 else 0

    def y_degree(self, i):
        return self.socle - self.x_degree(i + 2) - self.x_degree(i + 1)

    def path_degree(self, i, a, b):
        return sum((self.x_degree(i - h) for h in range(a))) + (
            self.y_degree(i - a) if b else 0
        )

    def nonzero_product(self, X, Y, Z):
        if self.hom_dimension(X, Y) != 1 or self.hom_dimension(Y, Z) != 1:
            return None
        a = self.hom_complex(X, Y)
        b = self.hom_complex(Y, Z)
        c = self.hom_complex(X, Z)
        (d,) = a[4]
        (e,) = b[4]
        f = d + e
        if not c[3].get(f):
            return False
        comp = 0
        for h in bit_indices(a[3][d][0]):
            i, j, p, q = a[0][d][h]
            for k in bit_indices(b[3][e][0]):
                r, s, u, v = b[0][e][k]
                if j == r and p + u <= 2 and (q + v <= 1):
                    comp ^= 1 << c[1][f][i, s, p + u, q + v]
        return not c[2][f].contains(comp)

    @lru_cache(maxsize=None)
    def word_complex(self, o):
        i, word, _ = o
        vs = [i]
        hs = [0]
        out = [[] for k in range(len(word) + 1)]
        inc = [[] for k in out]
        for k, (s, a, b) in enumerate(word):
            w = (vs[-1] + s * (-a + 2 * b)) % self.m
            src, tgt = (k, k + 1) if s == 1 else (k + 1, k)
            deg = self.path_degree(vs[k] if s == 1 else w, a, b)
            hs.append(hs[-1] + s * (1 - deg))
            vs.append(w)
            out[src].append((tgt, a, b))
            inc[tgt].append((src, a, b))
        return (vs, hs, out, inc)

    @lru_cache(maxsize=10000)
    def hom_complex(self, A, B):
        x, h, _, inx = self.word_complex(A)
        y, k, outy, _ = self.word_complex(B)
        slots = defaultdict(list)
        for i, v in enumerate(x):
            for j, w in enumerate(y):
                for a, b in self.raw[v, w]:
                    slots[k[j] - h[i] + self.path_degree(v, a, b)].append((i, j, a, b))
        idx = {n: {t: l for l, t in enumerate(s)} for n, s in slots.items()}
        im = {}
        hom = {}
        prev = BinarySpan()
        if slots:
            for d in range(min(slots), max(slots) + 1):
                diff = BinarySpan()
                ker = []
                for c, (i, j, a, b) in enumerate(slots[d]):
                    out = 0
                    for j2, u, v in outy[j]:
                        if u + a < 3 and v + b < 2:
                            out ^= 1 << idx[d + 1][i, j2, a + u, b + v]
                    for i2, u, v in inx[i]:
                        if u + a < 3 and v + b < 2:
                            out ^= 1 << idx[d + 1][i2, j, a + u, b + v]
                    dep, s = diff.add(out, 1 << c)
                    if dep:
                        ker.append(s)
                im[d] = prev
                total = BinarySpan()
                total.pivots = prev.pivots.copy()
                hom[d] = [v for v in ker if not total.add(v)[0]]
                prev = BinarySpan()
                for v, _ in diff.pivots.values():
                    prev.add(v)
        return (slots, idx, im, hom, tuple((n for n, H in hom.items() for _ in H)))

    @lru_cache(maxsize=None)
    def hom_dimension(self, A, B):
        return len(self.hom_complex((0, *A[1:]), ((B[0] - A[0]) % self.m, *B[1:]))[4])

    @lru_cache(maxsize=None)
    def product_test(self, A, B, C):
        r = A[0]
        return self.nonzero_product(
            (0, *A[1:]), ((B[0] - r) % self.m, *B[1:]), ((C[0] - r) % self.m, *C[1:])
        )

    def compose(self, X, Y, Z, a, da, b, db):
        CX = self.hom_complex(X, Y)
        CY = self.hom_complex(Y, Z)
        CZ = self.hom_complex(X, Z)
        v = 0
        for h in bit_indices(a):
            i, j, p, q = CX[0][da][h]
            for k in bit_indices(b):
                j2, l, r, s = CY[0][db][k]
                if j == j2 and p + r < 3 and (q + s < 2):
                    v ^= 1 << CZ[1][da + db][i, l, p + r, q + s]
        return v

    def nullhomotopy(self, X, Y, t, deg):
        if not t:
            return 0
        cs, ids, _, _, _ = self.hom_complex(X, Y)
        x, h, _, inx = self.word_complex(X)
        y, k, outy, _ = self.word_complex(Y)
        d = BinarySpan()
        for u, (i, j, a, b) in enumerate(cs.get(deg - 1, [])):
            v = 0
            for j2, r, s in outy[j]:
                if a + r < 3 and b + s < 2:
                    v ^= 1 << ids[deg][i, j2, a + r, b + s]
            for i2, r, s in inx[i]:
                if a + r < 3 and b + s < 2:
                    v ^= 1 << ids[deg][i2, j, a + r, b + s]
            d.add(v, 1 << u)
        yes, r = d.add(t)
        assert yes
        return r

    @lru_cache(maxsize=None)
    def contains_identity(self, X, Y, Z):
        C, D, E = (
            self.hom_complex(X, Y),
            self.hom_complex(Y, Z),
            self.hom_complex(Z, X),
        )
        (a,) = C[4]
        (b,) = D[4]
        (c,) = E[4]
        assert a + b + c == 1
        (x,) = C[3][a]
        (y,) = D[3][b]
        (z,) = E[3][c]
        xy = self.compose(X, Y, Z, x, a, y, b)
        yz = self.compose(Y, Z, X, y, b, z, c)
        H = self.nullhomotopy(X, Z, xy, a + b)
        K = self.nullhomotopy(Y, X, yz, b + c)
        t = self.compose(X, Z, X, H, a + b - 1, z, c) ^ self.compose(
            X, Y, X, x, a, K, b + c - 1
        )
        C = self.hom_complex(X, X)
        return not C[2][0].contains(t)


def word_shapes(m, L, P):
    mono = [(1, 0), (2, 0), (0, 1), (1, 1)]
    active = [()]
    ret = []
    for n in range(L + 1):
        for t in active:
            rev = tuple(((-s, a, b) for s, a, b in t[::-1]))
            if t <= rev and P.hom_dimension((0, t, 0), (0, t, 0)) == 2:
                ret.append(t)
        nex = []
        for t in active:
            for s, (a, b) in product((-1, 1), mono):
                if t:
                    r, u, v = t[-1]
                    if r == s and a + u < 3 and (b + v < 2):
                        continue
                    if r != s and (a <= u and b <= v or (u <= a and v <= b)):
                        continue
                nex.append(t + ((s, a, b),))
        active = nex
    return ret


def hunt(L):
    """Check every position-zero triple that passes the degree, product, and auxiliary weight tests."""
    m = 6
    P = WordCochains(m, 1, -13, -4)
    ts = word_shapes(m, L, P)
    S = [(i, t, 0) for t in ts for i in range(m)]

    def levels(w):
        u = v = 0
        res = [(u, v)]
        for s, a, b in w:
            u -= s * a
            v -= s * b
            res.append((u, v))
        return res

    @lru_cache(maxsize=None)
    def aw(A, B):
        C = P.hom_complex(A, B)
        (p,) = C[4]
        (v,) = C[3][p]
        wa, wb = (levels(A[1]), levels(B[1]))
        xx = set()
        for h in bit_indices(v):
            i, j, a, b = C[0][p][h]
            xx.add((wb[j][0] - wa[i][0] + a, wb[j][1] - wa[i][1] + b))
        assert len(xx) == 1
        return xx.pop()

    counts = Counter()
    ex = 0
    for X in [u for u in S if u[0] == 0]:
        for Y in S:
            if P.hom_dimension(X, Y) != 1:
                continue
            for Z in S:
                if P.hom_dimension(Y, Z) != 1 or P.hom_dimension(Z, X) != 1:
                    continue
                C = (X, Y, Z)
                e = [(C[i], C[(i + 1) % 3]) for i in range(3)]
                if sum((P.hom_complex(a, b)[4][0] for a, b in e)) != 1:
                    continue
                if any(
                    (
                        P.product_test(C[i], C[(i + 1) % 3], C[(i + 2) % 3])
                        for i in range(3)
                    )
                ):
                    continue
                ws = [aw(a, b) for a, b in e]
                w = (sum((a for a, b in ws)), sum((b for a, b in ws)))
                if w != (0, 0):
                    continue
                prod = P.contains_identity(X, Y, Z)
                counts[prod] += 1
                if not prod and ex < 7:
                    print("ZERO-on-contracted", X, Y, Z, flush=True)
                    ex += 1
    print("computed", L, len(ts), counts, flush=True)
    return {
        "edge_limit": L,
        "eligible_shapes": len(ts),
        "identity_massey": counts[True],
        "zero_massey": counts[False],
    }


def paths(B):
    r, s, t, u, x, y = [B.generator(n) for n in ("r", "s", "t", "u", "x", "y")]
    return (r, s, t, u, x, y)


def host(F):
    ids = [str(i) for i in range(1, 6)]
    B = qpa.PathAlgebra(
        F,
        qpa.Quiver(
            ids,
            [
                ("5", "4", "r"),
                ("4", "3", "s"),
                ("3", "2", "t"),
                ("2", "1", "u"),
                ("4", "1", "x"),
                ("5", "2", "y"),
            ],
        ),
    )
    r, s, t, u, x, y = paths(B)
    A = B.quotient([r * s * t, s * t * u, r * x - y * u])
    r, s, t, u, x, y = paths(A)
    assert int(A.dimension()) == 15 and [
        list(map(int, row)) for row in A.cartan_matrix()
    ] == [[int(j <= i) for j in range(5)] for i in range(5)]
    assert r * x == y * u and (not (r * x).is_zero)
    assert all((not z.is_zero for z in (r * s, s * t, t * u)))
    assert (r * s * t).is_zero and (s * t * u).is_zero
    print(
        "QPA ordinary five-label host dimension 15, directed Cartan matrix and all shortcut products verified"
    )


def six(F):
    n = 6
    ids = [str(i) for i in range(n)]
    B = qpa.PathAlgebra(
        F,
        qpa.Quiver(
            ids,
            [(str(i), str((i - 1) % n), "x" + str(i)) for i in range(n)]
            + [(str(i), str((i + 2) % n), "y" + str(i)) for i in range(n)],
        ),
    )

    def xy(R):
        return (
            [R.generator("x" + s) for s in ids],
            [R.generator("y" + s) for s in ids],
        )

    x, y = xy(B)
    relations = []
    for i in range(n):
        relations.extend(
            (
                x[i] * x[i - 1] * x[i - 2],
                y[i] * y[(i + 2) % n],
                x[i] * y[i - 1] - y[i] * x[(i + 2) % n],
            )
        )
    A = B.quotient(relations)
    x, y = xy(A)
    assert int(A.dimension()) == 36
    expected = [
        [
            sum(((i - a + 2 * b) % n == j for a, b in product(range(3), range(2))))
            for j in range(n)
        ]
        for i in range(n)
    ]
    assert [list(map(int, row)) for row in A.cartan_matrix()] == expected
    table = {}
    for i, a, b in product(range(n), range(3), range(2)):
        e = A.generator(ids[i])
        j = i
        for t in range(a):
            e = e * x[j]
            j = (j - 1) % n
        if b:
            e = e * y[j]
        assert not e.is_zero
        table[i, a, b] = e
    for i, a, b, c, d in product(range(n), range(3), range(2), range(3), range(2)):
        h = table[i, a, b] * table[(i - a + 2 * b) % n, c, d]
        if a + c >= 3 or b + d >= 2:
            assert h.is_zero
        else:
            assert h == table[i, a + c, b + d]
    print(
        "QPA ordinary six-label dimension 36, Cartan matrix and 216 composable basis products verified"
    )


def main():
    field = qpa.Field.prime(2)
    host(field)
    six(field)
    data = {
        "field": "F2",
        "qpa_rust": version("qpa-rust"),
        "python": platform.python_version(),
        "cyclic_vertices": 6,
        "cyclic_sums": {"primary": -13, "socle": -4},
        "qpa_composable_path_products": 216,
        "runs": [hunt(limit) for limit in (3, 4, 5)],
    }
    path = Path(
        "data/gorenstein-symmetry-counterexample/contracted_nakayama_triples.json"
    )
    path.write_text(json.dumps(data, indent=2) + "\n")
    print(path)


if __name__ == "__main__":
    main()
