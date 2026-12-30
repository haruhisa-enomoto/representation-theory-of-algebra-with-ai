"""Verify interval counts and global dimension in the characteristic-zero incidence constructions."""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import partial
from itertools import combinations

MASKS = [
    48,
    160,
    96,
    288,
    188,
    227,
    364,
    314,
    80,
    384,
    476,
    467,
    118,
    422,
    510,
    503,
    121,
    425,
    509,
    507,
    140,
]
FACES = dict(
    V="V",
    c="cV",
    e="eV",
    f="fV",
    t="t",
    w="wt",
    h="ht",
    r="rVt",
    D="DwrfVt",
    L="LhcrVt",
)
MINIMA = [0, 1, 2, 3, 8, 9, 20]
LOCAL = {12, 14, 15}


def coefficient(i, j):
    return MASKS[i] & ~MASKS[j] == 0


def indices(mask):
    while mask:
        first = mask & -mask
        yield first.bit_length() - 1
        mask ^= first


class Intervals:
    def __init__(self, points, comparable):
        self.points = points
        self.up = [
            sum(1 << j for j, y in enumerate(points) if comparable(x, y))
            for x in points
        ]
        self.down = [
            sum(1 << j for j, m in enumerate(self.up) if m & (1 << i))
            for i in range(len(points))
        ]
        self.u = [m ^ (1 << i) for i, m in enumerate(self.up)]
        self.d = [m ^ (1 << i) for i, m in enumerate(self.down)]
        assert all(self.up[j] & ~m == 0 for m in self.up for j in indices(m))
        assert all(self.u[i] & self.d[i] == 0 for i in range(len(points)))

    def reduce(self, mask):
        while True:
            for i in indices(mask):
                below, above = self.d[i] & mask, self.u[i] & mask
                if any(below & ~self.down[j] == 0 for j in indices(below)) or any(
                    above & ~self.up[j] == 0 for j in indices(above)
                ):
                    mask ^= 1 << i
                    break
            else:
                return mask

    def betti(self, mask, rational=False):
        faces = defaultdict(list)

        def simplices(chain, higher):
            faces[len(chain) - 1].append(chain)
            for v in indices(higher):
                simplices(chain + (v,), higher & self.u[v])

        simplices((), mask)
        top = max(faces)
        ranks = defaultdict(int)
        for d in range(top + 1):
            index = {c: i for i, c in enumerate(faces[d - 1])}
            cols = [[index[c[:j] + c[j + 1 :]] for j in range(d + 1)] for c in faces[d]]
            if rational:
                from sympy import QQ
                from sympy.polys.matrices import DomainMatrix

                entries = {
                    i: {j: QQ((-1) ** t) for t, j in enumerate(col)}
                    for i, col in enumerate(cols)
                }
                ranks[d] = DomainMatrix(entries, (len(cols), len(index)), QQ).rank()
            else:
                pivots = {}
                for col in cols:
                    v = sum(1 << i for i in col)
                    while v and v.bit_length() in pivots:
                        v ^= pivots[v.bit_length()]
                    if v:
                        pivots[v.bit_length()] = v
                ranks[d] = len(pivots)
        return {
            d: n
            for d in range(-1, top + 1)
            if (n := len(faces[d]) - ranks[d] - ranks[d + 1])
        }

    def evaluate(self, positive_pair=None):
        print(
            "points, weak intervals",
            len(self.points),
            sum(x.bit_count() for x in self.up),
        )
        hist = Counter()
        cache = {}
        for i, strict in enumerate(self.u):
            for j in indices(strict):
                m = self.reduce(strict & self.d[j])
                if m not in cache:
                    cache[m] = self.betti(m)
                hist[max(cache[m], default=-2) + 2] += 1
        print(
            "F2 strict-interval highest-Ext histogram (0 means acyclic)",
            sorted(hist.items()),
        )
        if positive_pair:
            i, j = map(self.points.index, positive_pair)
            m = self.reduce(self.u[i] & self.d[j])
            print(
                "rational interval",
                positive_pair,
                "remaining vertices",
                m.bit_count(),
                "reduced Betti",
                self.betti(m, True),
            )


# Ten edges, five polygon groups, four vertices, then the circle mark.
EDGES = [(0, 1), (1, 0), (0, 2), (2, 3), (3, 0), (1, 2), (3, 2), (3, 1), (3, 0), (2, 1)]
GROUPS = [(1, 3, 4, 5), (0, 4, 5, 6), (1, 2, 6, 7), (0, 2, 7, 8, 9), (1, 3, 8, 9)]
MARK = {2, 3, 4, 15, 17, 18}
SHORT_EDGES = [
    (0, 1),
    (1, 2),
    (2, 0),
    (0, 3),
    (3, 0),
    (1, 0),
    (3, 1),
    (3, 2),
    (1, 2),
    (3, 2),
]
SHORT_GROUPS = [(1, 2, 3, 5, 6), (0, 2, 6, 7), (4, 5, 7, 8), (0, 4, 8, 9), (0, 1, 3, 9)]
SHORT_MARK = {3, 4, 15, 18}
ROOTS = [10, 11, 12, 13, 14, 19]
FORK, ANCHOR, OTHER = 0, 15, 16


def polygon_order(x, y, *, edges, groups, mark):
    if x == y:
        return True
    if x == 19:
        return y in mark
    if y >= 19:
        return False
    if x < 10 and y >= 15:
        return y - 15 in edges[x]
    if 10 <= x < 15:
        es = groups[x - 10]
        if y < 10:
            return y in es
        if y >= 15:
            return any(y - 15 in edges[e] for e in es)
    return False


FACE_MARK = {1, 3, 10, 12, 14}


def face_order(x, y):
    if x == 19 or y == 19:
        return x == y or (x == 19 and y in FACE_MARK)
    return polygon_order(y, x, edges=EDGES, groups=GROUPS, mark=MARK)


FACE_WEIGHTS = [(1,0),(0,0),(0,1),(0,0),(0,0),(0,0),(1,0),(1,-1),(Fraction(1,2),-1),(Fraction(1,2),-1)]

def product(g,h):
    return g[0] + Fraction(2)**g[1]*h[0], g[1]+h[1]

def inverse(g):
    return -g[0]*Fraction(2)**(-g[1]), -g[1]

def verify_face_monodromy():
    arrows = {}
    def add(a,b,g):
        arrows[a,b] = g
        arrows[b,a] = inverse(g)
    for i,(a,b) in enumerate(EDGES):
        add(a+15,i,(0,0))
        add(i,b+15,FACE_WEIGHTS[i])
    for j,es in enumerate(GROUPS,10):
        lower = [i for i in range(19) if i != j and face_order(i,j)]
        root = min(lower)
        paths = {root:(0,0)}
        stack = [root]
        while stack:
            i = stack.pop()
            for k in lower:
                if (i,k) not in arrows:
                    continue
                step = product(paths[i],arrows[i,k])
                if k in paths:
                    assert paths[k] == step
                else:
                    paths[k] = step
                    stack.append(k)
        assert len(paths) == len(lower)
        for i,p in paths.items():
            add(i,j,inverse(p))
    def transport(loop):
        g = (0,0)
        for a,b in zip(loop,loop[1:]+loop[:1]):
            g = product(g,arrows[a,b])
        return g
    marked_cycle = [1,10,3,14]
    horizontal = [[2,12,7,13],[4,10,5,11]]
    assert transport(marked_cycle) == (Fraction(1, 2), -1)
    assert all(transport(c) == (-1,0) for c in horizontal)
    for b in range(19):
        left = {i for i in range(19) if not face_order(i,b)}
        assert any(set(c) <= left for c in horizontal)
        seen = {next(iter(left))}
        while True:
            step = {i for i in left if any(face_order(i,j) or face_order(j,i) for j in seen)}
            if step == seen:
                break
            seen = step
        assert seen == left
    print('marked and horizontal monodromies', [transport(c) for c in [marked_cycle] + horizontal])

def quotient(points, order, zero):
    intervals = Intervals(points, order)
    mask = sum(1 << points.index(x) for x in zero)
    surviving = set()
    checked = 0
    for i, x in enumerate(points):
        if x in zero:
            continue
        for j in indices(intervals.u[i]):
            if points[j] in zero:
                continue
            portion = mask & intervals.u[i] & intervals.d[j]
            if portion:
                assert intervals.betti(intervals.reduce(portion)) == {}
                checked += 1
            else:
                surviving.add((x, points[j]))
    return surviving, checked


def projective_cover_model(points, coeff, roots, fork, anchor, other):
    local = (fork, anchor, other)
    middle = [(b, y) for b in points for y in FACES if b in local or y in "Vcef"]
    lower = [("p", b) for b in points]
    removed = {(other, y) for y in "twh"}
    base_points = [
        x
        for x in lower + middle
        if x not in removed and x not in [("p", b) for b in roots]
    ]

    def original(x, y):
        a, b = x
        u, v = y
        if a == "p" and u == "p":
            return coeff(b, v)
        if a == "p":
            if v == "V" or (u == anchor and v in "tw"):
                return True
            if v == "c":
                return not coeff(u, b)
            if v == "e" or (v == "f" and u != anchor) or (v == "h" and u == anchor):
                return coeff(b, u)
            return u == anchor and b != anchor and coeff(b, u)
        return u != "p" and coeff(a, u) and v in FACES[b]

    upper = {p: {x for x in base_points if original(("p", p), x)} for p in roots}
    hull = {
        p: {x for x in base_points if any(original(x, y) for y in upper[p])}
        for p in roots
    }
    cut = {p: hull[p] - upper[p] for p in roots}
    pts = base_points + [(kind, p) for p in roots for kind in ("b", "s")]

    def order(x, y):
        if x == y:
            return True
        a, b = x
        u, v = y
        if y in base_points:
            return x in base_points and original(x, y)
        if x in base_points:
            return x in (hull[v] if u == "s" else cut[v])
        return a == "b" and u == "s" and b == v

    return pts, order


def verify_models(points, coeff, roots, fork, anchor, other, witness):
    old, relation = projective_cover_model(points, coeff, roots, fork, anchor, other)
    Intervals(old, relation).evaluate(witness)
    cells = [(fork, y) for y in "twh"] + [(other, y) for y in "rDL"]
    rest = [x for x in old if x not in cells]
    predecessors = {x for x in rest if any(relation(x, c) for c in cells)}
    successors = {x for x in rest if any(relation(c, x) for c in cells)}
    bridge = ("g", 0)
    joined = rest + [bridge]

    def order(x, y):
        if x == bridge:
            return y == bridge or y in successors
        if y == bridge:
            return x in predecessors
        return relation(x, y) or (x in predecessors and y in successors)

    old_zero = [x for x in old if x[0] == "b"] + cells
    new_zero = [x for x in joined if x[0] in ("b", "g")]
    left, i = quotient(old, relation, old_zero)
    right, j = quotient(joined, order, new_zero)
    assert left == right
    print("surviving strict maps, nonempty zero intervals", len(left), i, j)
    Intervals(joined, order).evaluate(witness)
    reduced = [x for x in joined if x not in [(anchor, "w"), (anchor, "t")]]
    Intervals(reduced, order).evaluate(witness)


if __name__ == "__main__":
    verify_models(range(21), coefficient, MINIMA, 12, 15, 14, (("p", 4), (14, "V")))
    verify_face_monodromy()
    verify_models(range(20), face_order, [15, 16, 17, 18, 19], 2, 12, 13, (("p", 0), (10, "V")))
    for edges, groups, mark in [
        (EDGES, GROUPS, MARK),
        (SHORT_EDGES, SHORT_GROUPS, SHORT_MARK),
    ]:
        order = partial(polygon_order, edges=edges, groups=groups, mark=mark)
        verify_models(
            range(20), order, ROOTS, FORK, ANCHOR, OTHER, (("p", 0), (15, "V"))
        )
