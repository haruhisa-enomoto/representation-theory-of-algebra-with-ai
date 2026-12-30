"""The smooth ordered 39-generator algebra with two exchange-invariant layers."""

from collections import Counter, defaultdict, deque
from functools import cache
from itertools import product
import json

RUNS = (
    "30:2 31:2 21:2 02:1 10:2 21:2 02:1 13:2 31:1 01:2 03:2 "
    "30:2 20:4 23:4 31:1 03:2 32:1 12:2 13:2 03:1 13:1"
)
ARROWS = [
    tuple(map(int, ij))
    for block in RUNS.split()
    for ij, n in [block.split(":")]
    for _ in range(int(n))
]
RULES = {
    (12, 0): (7,),
    (15, 12): (17,),
    (15, 13): (18,),
    (16, 7): (11, 21),
    (16, 12): (11, 27),
    (16, 13): (11, 28),
    (21, 15): (27, 29),
    (21, 17): (25,),
    (21, 18): (26,),
    (24, 16): (28, 29),
    (27, 0): (21,),
    (27, 2): (4,),
    (27, 3): (5,),
    (27, 19): (22,),
    (28, 2): (9,),
    (28, 19): (23,),
    (29, 12): (0, 17),
    (29, 13): (0, 18),
    (33, 4): (12, 14),
    (33, 21): (12, 19),
    (33, 22): (12, 20),
    (33, 27): (35,),
    (34, 4): (13, 14),
    (34, 21): (13, 19),
    (34, 27): (36,),
    (35, 0): (12, 19),
    (35, 2): (12, 14),
    (35, 19): (12, 20),
    (36, 0): (13, 19),
    (36, 2): (13, 14),
    (37, 2): (15,),
    (37, 3): (16,),
    (38, 0): (7,),
    (38, 1): (8,),
    (38, 29): (7, 15),
}
WEIGHTS = {
    **dict.fromkeys((15, 16, 37, 38), 3),
    **dict.fromkeys((29, 33, 34, 35, 36), 2),
}


def unit_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            j = min(row)
            a = row[j]
            if j not in pivots:
                assert abs(a) == 1
                pivots[j] = {k: a * v for k, v in row.items()}
                break
            pivot = pivots[j]
            row = {
                k: d
                for k in row.keys() | pivot.keys()
                if (d := row.get(k, 0) - a * pivot.get(k, 0))
            }
    return len(pivots)


def verify(rules=RULES, weights=WEIGHTS):
    weight = lambda w: sum(weights.get(a, 1) for a in w)
    for (a, b), z in rules.items():
        assert a > b and ARROWS[a][1] == ARROWS[b][0]
        assert tuple(sorted(set(z))) == z and weight((a, b)) > weight(z)
        assert ARROWS[a][0] == ARROWS[z[0]][0] and ARROWS[b][1] == ARROWS[z[-1]][1]
        assert all(ARROWS[c][1] == ARROWS[d][0] for c, d in zip(z, z[1:]))

    @cache
    def red(w):
        for i, (a, b) in enumerate(zip(w, w[1:])):
            if a > b:
                if (a, b) not in rules:
                    return None
                return red(w[:i] + rules[a, b] + w[i + 2 :])
        return w

    desc_depth = {}
    overlaps = 0
    for a in range(39):
        prior = [b for b in range(a) if ARROWS[a][1] == ARROWS[b][0]]
        desc_depth[a] = 1 + max((desc_depth[b] for b in prior), default=0)
        for b in prior:
            for c in range(b):
                if ARROWS[b][1] != ARROWS[c][0]:
                    continue
                left = red(rules[a, b] + (c,)) if (a, b) in rules else None
                right = red((a,) + rules[b, c]) if (b, c) in rules else None
                assert left == right, (a, b, c, left, right)
                overlaps += 1
    by = defaultdict(set)
    for i in range(4):
        by[i, i].add(())
    for a, (s, t) in enumerate(ARROWS):
        for i in range(4):
            by[i, t].update(w + (a,) for w in by[i, s])
    words = set.union(*by.values()) - {()}
    outgoing = defaultdict(list)
    incoming_count = Counter()
    for w in words:
        for a, edge in enumerate(ARROWS):
            if ARROWS[w[-1]][1] == edge[0] and (z := red(w + (a,))):
                outgoing[w].append(z)
                incoming_count[z] += 1
    depths = {w: len(w) for w in words}
    queue = deque(w for w in words if not incoming_count[w])
    while queue:
        w = queue.popleft()
        for z in outgoing[w]:
            depths[z] = max(depths[z], depths[w] + 1)
            incoming_count[z] -= 1
            if not incoming_count[z]:
                queue.append(z)
    assert not any(incoming_count.values())
    H = [
        [
            [sum(depths[w] == d for w in by[i, j] if w) for j in range(4)]
            for i in range(4)
        ]
        for d in (1, 2, 3)
    ]
    corners, medians, missing = [], [], []
    for i in (0, 1):
        C = by[i, i] - {()}
        Cpower = C.copy()
        dims = []
        while Cpower:
            dims.append(len(Cpower))
            Cpower = {z for x in Cpower for c in C if (z := red(x + c))}
        left = unit_rank([{(y, z): 1 for y in C if (z := red(x + y))} for x in C])
        right = unit_rank([{(y, z): 1 for y in C if (z := red(y + x))} for x in C])
        corners.append(dict(powers=dims + [0], left=left, right=right))
        for t in (2, 3):
            X, Y = by[t, i], by[i, t]
            XC = {z for x, c in product(X, C) if (z := red(x + c))}
            rows = {x: {(y, z): 1 for y in Y if (z := red(y + x))} for x in X}
            medians.append(
                [
                    len(X) - len(XC),
                    unit_rank(rows.values()),
                    unit_rank(rows[x] for x in sorted(XC)),
                ]
            )
        for j in (0, 1):
            through = {z for x, y in product(by[i, 3], by[3, j]) if (z := red(x + y))}
            missing.append(sorted(by[i, j] - {()} - through))
    return dict(
        dimension=len(words) + 4,
        nonzero_rules=len(rules),
        overlaps=overlaps,
        Cartan=[[len(by[i, j]) for j in range(4)] for i in range(4)],
        monomial_global_dimension=max(desc_depth.values()),
        max_radical_depth=max(depths.values()),
        H1_H2_H3=H,
        leaf_corners=corners,
        middle_vertex_ranks=medians,
        missing_through_3=missing,
    )


def certificate(repaired):
    if repaired:
        extra = {(25, s): (9, 12, s) for s in (19, 20)} | {
            (26, s): (10, 13, s) for s in (19, 20)
        }
        weights = dict.fromkeys((0, 2, 27, 33, 34, 35, 37, 38), 2)
        weights.update(dict.fromkeys((3, 15, 21, 25, 26, 29), 3))
        weights[16] = 4
        out = verify(RULES | extra, weights)
    else:
        out = verify()
    assert out["H1_H2_H3"][:2] == [
        [[0, 0, 2, 3], [0, 0, 2, 3], [1, 1, 0, 2], [4, 4, 1, 0]],
        [[2, 3, 2, 2], [3, 2, 2, 2], [3, 3, 4, 6], [0, 0, 12, 20]],
    ]
    first = (
        dict(powers=[20, 4, 0], left=1, right=4)
        if repaired
        else dict(powers=[20, 0], left=0, right=0)
    )
    assert out["leaf_corners"] == [first, dict(powers=[20, 12, 4, 0], left=6, right=5)]
    return out


if __name__ == "__main__":
    print(
        json.dumps(
            {
                "balanced_layers": certificate(False),
                "balanced_repair": certificate(True),
            },
            indent=2,
        )
    )
