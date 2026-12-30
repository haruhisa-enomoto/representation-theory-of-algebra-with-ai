"""Normal path counts for the component and the quartic quotient tests."""

from collections import Counter
import json
from itertools import product
from random import Random
from math import gcd
from sage.all import matrix, ZZ


def normal_paths():
    seed = [(2, 1)] * 2 + [(0, 2)] + [(1, 0)] * 2 + [(2, 1)] * 2 + [(0, 2)]
    x = [(1, 3)] * 2 + [(3, 1)] + [(0, 1)] * 2 + [(0, 3)] * 2 + [(3, 0)]
    z = [(3, 0)] + [(2, 0)] * 4 + [(2, 3)] * 4 + [(3, 1)]
    y = [(0, 3)] * 2 + [(3, 2)] + [(1, 2)] * 2 + [(1, 3)] * 2
    word = [(3, 0)] * 2 + [(3, 1)] * 2 + seed + x + z + y + [(0, 3), (1, 3)]
    substitutions = {
        n: (37 + i, 2 * (1 - i) + u)
        for i in range(2)
        for u, n in enumerate(q for q, a in enumerate(word) if a == (i, 1 - i))
    }
    words = {(i, ()): i for i in range(4)}
    for n, (source, target) in enumerate(word):
        for (i, p), j in list(words.items()):
            if j == source:
                words[i, p + substitutions.get(n, (n,))] = target
    return words, word


def leaf_products():
    words, Q = normal_paths()
    assert len(words) == 2503
    positive = {p for s, p in words if p}

    def paths(i, j, length=None):
        return [
            p
            for (s, p), t in words.items()
            if s == i and t == j and p and (length is None or len(p) == length)
        ]

    tables = {}
    for i in (0, 1):
        loops = paths(i, i)
        assert len(loops) == 20
        assert all(u + v not in positive for u in loops for v in loops)
        for t in (2, 3):
            X, Y = paths(t, i), paths(i, t)
            top = sum(all(Q[a][1] != i for a in r[:-1]) for r in X)
            rk = sum(any(p + r in positive for p in Y) for r in X)
            tables[f"{i},{t}"] = [len(X), top, rk]
    assert tables == {
        "0,2": [56, 24, 12],
        "1,2": [56, 8, 4],
        "0,3": [88, 16, 2],
        "1,3": [88, 32, 20],
    }
    single_rank = {}
    for i, t, prefixes in [(0, 2, [(6,)]), (1, 3, [(12,), (38,)])]:
        # Equal-length distinct prefixes yield disjoint outputs for distinct suffixes.
        single_rank[f"{i},{t}"] = sum(
            any(y + x in positive for y in prefixes) for x in paths(t, i)
        )
    assert single_rank == {"0,2": 12, "1,3": 18}
    quotient3 = [
        [
            sum(
                3 not in (Q[a][1] for a in p[:-1])
                for (s, p), t in words.items()
                if s == i and t == j
            )
            for j in range(3)
        ]
        for i in range(3)
    ]
    assert quotient3 == [[9, 2, 6], [0, 1, 2], [4, 4, 9]]
    tau = [1, 0, 2, 3]
    V = [[len(paths(i, j, 1)) for j in range(4)] for i in range(4)]
    h2 = [[len(paths(i, j, 2)) for j in range(4)] for i in range(4)]
    R = [[min(h2[i][j], h2[tau[i]][tau[j]]) for j in range(4)] for i in range(4)]
    assert [sum(map(sum, x)) for x in (V, R)] == [35, 112]
    assert all(Q[v[0]][1] == 2 and Q[v[1]][1] == 1 for v in paths(0, 0, 4))
    assert len(paths(0, 0, 4)) == len(paths(1, 1, 4)) == 8
    assert len(paths(2, 1, 3)) == 16 and all(Q[p[0]][1] == 1 for p in paths(2, 1, 3))
    assert len(paths(1, 1, 2)) == 4 and all(Q[p[0]][1] == 3 for p in paths(1, 1, 2))
    assert all(Q[p[0]][1] != 2 for p in paths(1, 0, 2))
    a = [37, 38]
    b = [[0, 1], [2, 3]]
    c = [21, 4]
    d = [6, 33]
    active = set()
    cubic = set()
    for i in (0, 1):
        j = 1 - i
        active.add((c[i], a[i]))
        for u in range(2):
            active |= {(a[i], b[j][u]), (b[i][u], a[i]), (b[i][u], d[i])}
            cubic.add((a[i], b[j][u], a[j]))
            for v in range(2):
                cubic.add((b[i][u], a[i], b[j][v]))
                p = (a[i], b[j][u], a[j], b[i][v])
                assert (p in positive) == (i == 1)
    assert active | cubic <= positive
    wt = Counter((Q[p[0]][0], Q[p[-1]][1]) for p in active)
    assert all(v <= R[i][j] for (i, j), v in wt.items())
    return dict(
        leaf_ranks=tables,
        single_ranks=single_rank,
        quotient_by_3=quotient3,
        V=V,
        quadratic=h2,
        common=R,
        protected_pairs=sorted(active),
        protected_cubics=sorted(cubic),
        quartics_at_zero=sorted(paths(0, 0, 4)),
        quartics_at_one=sorted(paths(1, 1, 4)),
    )


V = [[0, 0, 2, 5], [0, 0, 2, 5], [4, 4, 0, 4], [4, 4, 1, 0]]
R = [[4, 6, 2, 0], [6, 4, 2, 0], [0, 0, 12, 32], [0, 0, 12, 32]]
arrows = [(i, j, a) for i, j in product(range(4), repeat=2) for a in range(V[i][j])]
pairs = [(a, b) for a in arrows for b in arrows if a[1] == b[0]]
triples = [(a, b, c) for a, b in pairs for c in arrows if c[0] == b[1]]


def minor(mu, i, j):
    rows = [("L", a, k) for a in arrows if a[0] == i for k in range(R[a[1]][j])]
    rows += [("R", c, k) for c in arrows if c[1] == j for k in range(R[i][c[0]])]
    offsets = {(side, a): r for r, (side, a, k) in enumerate(rows) if k == 0}
    # Negating the whole L summand lets us use ordinary 0/1 columns.
    vectors = []
    for a, b, c in triples:
        if a[0] == i and c[1] == j:
            m = mu[a, b] << offsets.get(("R", c), 0)
            n = mu[b, c] << offsets.get(("L", a), 0)
            vectors.append(m ^ n)
    triangular = {}
    selected = []
    for v in vectors:
        f = v
        while f:
            p = f.bit_length() - 1
            if p not in triangular:
                selected.append(v)
                triangular[p] = f
                break
            f ^= triangular[p]
    rowids = sorted(triangular)
    mat = matrix(ZZ, [[(v >> p) & 1 for v in selected] for p in rowids])
    return len(rows) - len(selected), int(mat.det())


def cubic_minors():
    # The lower bounds 8 and 4 follow by restricting to first arrows going to
    # leaves together with the last arrow 3->2. All other lower bounds are zero.
    best = {(i, j): 0 for i, j in product(range(4), repeat=2)}
    records = {f"{i}{j}": [] for i, j in best}
    for seed in range(60):
        r = Random(seed)
        mu = {(a, b): r.getrandbits(R[a[0]][b[1]]) for a, b in pairs}
        for i, j in best:
            if best[i, j] == 1:
                continue
            dim, det = minor(mu, i, j)
            if dim != {(2, 2): 8, (3, 2): 4}.get((i, j), 0):
                continue
            old = best[i, j]
            best[i, j] = gcd(old, det)
            if best[i, j] != old:
                records[f"{i}{j}"].append([seed, det])
        if all(n == 1 for n in best.values()):
            break
    assert all(n == 1 for n in best.values()), best
    return records


if __name__ == "__main__":
    print(
        json.dumps(
            {"leaf_products": leaf_products(), "cubic_minors": cubic_minors()}, indent=2
        )
    )
