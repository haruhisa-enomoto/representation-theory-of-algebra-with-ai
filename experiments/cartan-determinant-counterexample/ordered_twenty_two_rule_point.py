"""Replay the 22-rule PBW point and the two relation-count tests over every field."""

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
REPLACE = {7: (38, 0), 8: (38, 1), 15: (37, 2), 16: (37, 3)}
# Old, 39-label quadratic rules, including all four primitive substitutions.
RULES = {
    (15, 7): (17, 20),
    (15, 8): (6, 21),
    (15, 12): (11, 27),
    (15, 13): (11, 28),
    (16, 7): (18, 20),
    (16, 8): (6, 24),
    (16, 12): (6, 28),
    (16, 13): (6, 27),
    (17, 0): (6, 21),
    (17, 1): (11, 21),
    (17, 2): (6, 9),
    (17, 3): (6, 10),
    (18, 0): (6, 24),
    (18, 1): (11, 24),
    (21, 15): (27, 29),
    (21, 17): (25,),
    (21, 18): (26,),
    (24, 16): (28, 29),
    (25, 19): (22,),
    (26, 19): (23,),
    (27, 2): (4,),
    (27, 3): (5,),
    (37, 2): (15,),
    (37, 3): (16,),
    (38, 0): (7,),
    (38, 1): (8,),
}


def expand(w):
    return tuple(b for a in w for b in REPLACE.get(a, (a,)))


def field_independent_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            col = min(row)
            coeff = row[col]
            if col not in pivots:
                assert abs(coeff) == 1
                pivots[col] = {k: coeff * v for k, v in row.items()}
                break
            pivot = pivots[col]
            row = {
                k: val
                for k in row.keys() | pivot.keys()
                if (val := row.get(k, 0) - coeff * pivot.get(k, 0))
            }
    return len(pivots)


def verify():
    by = defaultdict(set)
    for i in range(4):
        by[i, i].add(())
    for a, (s, t) in enumerate(ARROWS):
        for i in range(4):
            by[i, t].update(p + REPLACE.get(a, (a,)) for p in by[i, s])
    words = set.union(*by.values()) - {()}
    letters = sorted(w[0] for w in words if len(w) == 1)
    forbidden = {
        w + (a,)
        for w in words
        for a in letters
        if ARROWS[w[-1]][1] == ARROWS[a][0]
        and w + (a,) not in words
        and w[1:] + (a,) in words
    }
    tails = {expand(r): expand(z) for r, z in RULES.items() if expand(r) != expand(z)}
    assert len(tails) == 22 and set(tails) <= forbidden

    def weight(w):
        return len(w) + sum(a in (17, 18) for a in w)

    assert all(weight(r) > weight(z) for r, z in tails.items())

    @cache
    def normal(w):
        if w in words:
            return w
        for i in range(len(w) - 1):
            for size in (2, 3, 4):
                r = w[i : i + size]
                if len(r) == size and r in forbidden:
                    if r not in tails:
                        return None
                    return normal(w[:i] + tails[r] + w[i + size :])
        raise AssertionError(w)

    diamonds = 0
    for r, s in product(forbidden, repeat=2):
        for k in range(1, min(len(r), len(s))):
            if r[-k:] != s[:k]:
                continue
            diamonds += 1
            a = normal(tails[r] + s[k:]) if r in tails else None
            b = normal(r[:-k] + tails[s]) if s in tails else None
            assert a == b
    for a, b in product(range(39), repeat=2):
        if a > b and ARROWS[a][1] == ARROWS[b][0]:
            expect = RULES.get((a, b))
            assert normal(expand((a, b))) == (expand(expect) if expect else None)

    # Longest nonzero generator words, using the directed graph of appends.
    outgoing = defaultdict(list)
    indegree = Counter()
    for w in words:
        for a in letters:
            if ARROWS[w[-1]][1] == ARROWS[a][0] and (z := normal(w + (a,))):
                outgoing[w].append(z)
                indegree[z] += 1
    queue = deque(w for w in words if not indegree[w])
    depths = {w: len(w) for w in words}
    while queue:
        w = queue.popleft()
        for z in outgoing[w]:
            depths[z] = max(depths[z], 1 + depths[w])
            indegree[z] -= 1
            if not indegree[z]:
                queue.append(z)
    assert not any(indegree.values())
    layers = [
        [
            [sum(depths[w] == d for w in by[i, j] if w) for j in range(4)]
            for i in range(4)
        ]
        for d in (1, 2)
    ]
    assert layers == [
        [[0, 0, 2, 5], [0, 0, 2, 5], [2, 2, 0, 2], [4, 4, 1, 0]],
        [[4, 6, 4, 0], [6, 4, 2, 0], [0, 2, 6, 18], [0, 0, 12, 32]],
    ]
    expected = {
        ((a, 21), (b, 19), (a, c)) for a in (6, 11) for b, c in ((17, 22), (18, 23))
    } | {
        ((38, b, 37, 2), (d, 29), (38, b, 11, f, 29))
        for b in (0, 1)
        for d, f in ((12, 27), (13, 28))
    }
    actual = {
        (x, y, z)
        for i in (0, 1)
        for x, y in product(by[i, i] - {()}, repeat=2)
        if (z := normal(x + y))
    }
    assert actual == expected
    ranks = []
    for i in (0, 1):
        for j in (0, 1):
            through = {
                z for a, b in product(by[i, 3], by[3, j]) if (z := normal(a + b))
            }
            assert through == by[i, j] - {()}
        for j in (2, 3):
            incoming, returning = by[j, i], by[i, j]
            multiples = {
                z for x, c in product(incoming, by[i, i] - {()}) if (z := normal(x + c))
            }
            rows = {
                x: {(y, z): 1 for y in returning if (z := normal(y + x))}
                for x in incoming
            }
            ranks.append(
                (
                    len(incoming) - len(multiples),
                    field_independent_rank(rows.values()),
                    field_independent_rank(rows[x] for x in sorted(multiples)),
                )
            )
    assert ranks == [(22, 12, 2), (16, 22, 6), (8, 4, 0), (20, 22, 6)]
    endpoints = lambda w: (ARROWS[w[0]][0], ARROWS[w[-1]][1])
    incidence = {}
    for ij in ((0, 2), (1, 2), (0, 3), (1, 3)):
        incidence[str(ij)] = [
            sum(endpoints((a,)) == ij for a in letters),
            sum(endpoints(w) == ij for w in forbidden),
            sorted(w for w in by[ij] if 1 <= len(w) <= 2),
        ]
    return dict(
        dimension=len(words) + 4,
        diamonds=diamonds,
        old_active=len(RULES),
        max_radical_depth=max(depths.values()),
        layers=layers,
        corner_ranks=ranks,
        incidence=incidence,
    )


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
