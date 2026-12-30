"""Integer ordinary-cut census for the selected 165-site profile."""

from collections import Counter, defaultdict
from itertools import permutations
import json
from pathlib import Path

profile = json.loads(Path(__file__).with_name("balanced_165_profile.json").read_text())
cross = {(i, j, label, h): m for i, j, label, h, m in profile["crossed_left_leaves"]}
release = {frozenset(pair) for pair in profile["removed_upper_pairs"]}
directions = profile["private_third_old_uppers"]
old = range(5)
arcs = list(permutations(old, 2))
sat = {}
on = defaultdict(list)
for i, j in arcs:
    n, m, t = (1, 3, 6) if i < j else (4, 2, 0)
    for h in range(n + m + t):
        v = 5 + len(sat)
        sat[v] = (i, j, h, n <= h < n + m)
        on[i, j].append(v)
private = {v for v in sat if sat[v][-1]}
extra_out = set()
for i, j, k, n in directions:
    eligible = [v for v in on[i, j] if v in private]
    extra_out.update((v, k) for v in eligible[:n])


def first(v):
    return 2 if v < 5 or v in private else 1


def old_upper(i, j):
    yield from [("X", "X")] * (4 if i < j else 3)
    yield from [("X", label) for label in range(3 if i < j else 1)]
    mult = (2, 2, 2) if i < j else ((3, 4, 4) if (i, j) == (3, 1) else (4, 4, 3))
    for label, num in enumerate(mult):
        for h in range(num):
            yield (label, cross.get((i, j, label, h), "X"))


def cuts(a, b):
    if (a, b) == ("X", "X"):
        return (1, 2, 6, 3)
    if a == "X":
        return (1, 1, 0, 0)
    if b == "X":
        return (0, 1, 1, 0)
    return (int(a == b), 0, 0, 0)


def conv(f, g, degree):
    return sum(f[k] * g[degree - k] for k in range(degree + 1))


c1 = Counter()
c2 = Counter()
c0 = Counter({"reciprocal": 360, "old triangles": 1780, "old four": 520})
for i, j in arcs:
    middles = [k for k in old if k not in {i, j}] + on[j, i]
    for a, b in old_upper(i, j):
        f, g = cuts(a, "X"), cuts("X", b)
        c1["two letters, old"] += conv(f, g, 3)
        c1["three letters, old off diagonal"] += sum(
            conv(f, g, 1) + f[0] * g[0] * first(k) for k in middles
        )
    if i < j:
        for a, b in old_upper(i, j):
            for u, v in old_upper(j, i):
                c2["old off diagonal"] += conv(cuts(a, v), cuts(u, b), 1)
        for v in on[i, j]:
            for w in on[j, i]:
                ends = first(v) + first(w)
                c0["opposite four"] += 4 + ends
                if frozenset((v, w)) in release:
                    dest = 2 if v in private or w in private else 1
                    c1["three letters, changed opposite satellites"] += dest
                else:
                    c1["three letters, opposite satellites"] += 2 * (2 + ends)
                    c2["opposite satellites"] += ends
c1["three letters, old diagonal"] = 5 * 2 * 4 * 6
c2["old diagonal"] = 5 * 2 * 2 * 2
for v, (i, j, h, p) in sat.items():
    c0["satellite triangles"] += 66 if p else 46
    c0["one satellite four"] += 3 * (6 + first(v))
    if p:
        c1["two letters, private reverse"] += 2 * (8 + 3)
        c1["three letters, private initial"] += 2 * 5 + 1 + 4
        c2["private initial"] += 2 * (2 + 2)
    else:
        ordinary = [u for u in on[i, j] if u not in private]
        cheap = i < j and v in ordinary[-3:]
        extra = i < j and h > 3
        r = 1 if i > j and h == 0 else 2
        t = 1 if i > j and 1 <= h <= 3 else 2
        init = 3 if i > j or extra else 0
        c1["two letters, ordinary reverse"] += 9 + r
        c1["three letters, ordinary initial"] += 4 * init
        c1["three letters, ordinary terminal"] += (
            (3 - int(cheap)) * 4 + int(cheap) + 3 * t
        )
        c2["ordinary initial"] += 2 * init
        c2["ordinary terminal"] += r
    for k in old:
        if k in {i, j}:
            continue
        if frozenset((v, k)) in release:
            assert not p
            c1["three letters, changed third old"] += 2
        else:
            reciprocal = not p or (v, k) in extra_out
            c1["three letters, third old"] += (1 + int(reciprocal)) * (4 + first(v))
            if reciprocal:
                c2["third old"] += 2 + first(v)
total = [sum(d.values()) for d in (c0, c1, c2)]
assert total == [18510, 26462, 5510]
print(
    json.dumps(
        {
            "C0(8)": dict(c0),
            "C1(7)": dict(c1),
            "C2(6)": dict(c2),
            "totals": total,
            "middle_excess": total[1] - total[0] - total[2],
        },
        indent=2,
    )
)
