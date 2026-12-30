"""Signed scalar product faces with two regular uppers, over a prime field."""
from collections import Counter, defaultdict
from functools import cache
from hashlib import sha256
import json
from pathlib import Path
from itertools import permutations
from typing import NamedTuple


class Satellite(NamedTuple):
    tail: int
    head: int
    index_on_arc: int
    kind: str


HERE = Path(__file__).resolve().parent
shape = json.loads((HERE / "balanced_165_profile.json").read_text())
exchange = json.loads((HERE / "terminal_exchange_165_profile.json").read_text())
transfer = json.loads((HERE / "relocated_165_profile.json").read_text())
old_sites = range(5)
satellites = {}
on_arc = defaultdict(list)
for i, j in permutations(old_sites, 2):
    direction = "increasing" if i < j else "decreasing"
    counts = shape[f"satellites_per_{direction}_arc"]
    for kind in ("original", "private", "extra"):
        for _ in range(counts[kind]):
            v = 5 + len(satellites)
            satellites[v] = Satellite(i, j, len(on_arc[i, j]), kind)
            on_arc[i, j].append(v)
private_exits = defaultdict(set)
for i, j, old, count in shape["private_third_old_uppers"]:
    private = [v for v in on_arc[i, j] if satellites[v].kind == "private"]
    for v in private[:count]:
        private_exits[v].add(old)
vacant = {tuple(sorted(pair)) for pair in shape["removed_upper_pairs"]}
vacant.update(map(tuple, exchange["old_to_ordinary_entrances_deleted"]))
vacant.difference_update(tuple(sorted(pair)) for pair in transfer["added_regular_oriented"])
vacant.update(map(tuple, transfer["deleted_old_to_decreasing_ordinary"]))
assert len(vacant) == 119 and len(satellites) == 160
PRIME = 1009
sites = tuple(old_sites) + tuple(satellites)
lower = {v: [satellites[v].head] for v in satellites}
for i in old_sites:
    lower[i] = [j for j in old_sites if j != i] + [v for v,t in satellites.items() if t.tail == i]
middles = defaultdict(list)
for i in sites:
    for k in lower[i]:
        for j in lower[k]:
            middles[i, j].append(k)


def regular_count(i, j):
    # This function is called only at the endpoints of an existing two-lower path.
    if i in old_sites and j in old_sites:
        return 2 if i == j else 4 if i < j else 3
    if i not in old_sites and j not in old_sites:
        first, last = satellites[i], satellites[j]
        assert first.head == last.tail
        if first.tail != last.head:
            return 1
        forward = (first.index_on_arc + last.index_on_arc) % 2 == 0
        return int((first.tail < first.head) == forward)
    old, v = (i, j) if i in old_sites else (j, i)
    site = satellites[v]
    if old == site.tail:
        return int(i == v and satellites[v].kind != "private")
    if old == site.head:
        return 0
    if satellites[v].kind == "private":
        return int((i == v) == (old in private_exits[v]))
    return int(j == v and (old, v) not in vacant)


@cache
def beta(i, middle, j, copy):
    if len(middles[i, j]) == 1:
        return 1
    source = f"1/{i}/{middle}/{j}/{copy}".encode()
    return 1 + int.from_bytes(sha256(source).digest()[:4], "big") % (PRIME - 1)


def regular_type(i, j):
    if i in old_sites and j in old_sites:
        return "old-diagonal" if i == j else "old-off-diagonal"
    if i not in old_sites and j not in old_sites:
        return ("opposite-satellites" if satellites[i].tail == satellites[j].head
                else "consecutive-satellites")
    old, v = (i, j) if i in old_sites else (j, i)
    if old == satellites[v].tail:
        return "ordinary-to-tail"
    return "private/third-old" if satellites[v].kind == "private" else "ordinary/third-old"


def rank(columns):
    frequency = Counter(row for column in columns for row in column)
    order = {row: i for i, row in enumerate(sorted(frequency, key=lambda x: (frequency[x], x)))}
    pivots = {}
    for column in columns:
        vector = {order[r]: t for r, t in column.items()}
        while vector:
            row = min(vector)
            coefficient = vector[row]
            if row not in pivots:
                inverse = pow(coefficient, -1, PRIME)
                pivots[row] = {r: inverse * t % PRIME for r, t in vector.items()}
                break
            for r, t in pivots[row].items():
                value = (vector.get(r, 0) - coefficient * t) % PRIME
                if value:
                    vector[r] = value
                else:
                    vector.pop(r, None)
    return len(pivots)


def main():
    upper = defaultdict(list)
    for a, b in sorted(middles):
        upper[a].extend((b, h) for h in range(regular_count(a, b)))
    rows = {}
    columns = []
    upper_counts = Counter()
    for a in sites:
        for b, h in upper[a]:
            upper_counts[regular_type(a, b)] += 1
            for c, t in upper[b]:
                if a in lower[c]:
                    rows[c, a, b, h, t] = len(rows)
    for a in sites:
        for b, h in upper[a]:
            for c in lower[b]:
                for d in lower[c]:
                    if a not in lower[d]:
                        continue
                    column = {}
                    for t in range(regular_count(b, d)):
                        row = rows[d, a, b, h, t]
                        column[row] = (column.get(row, 0) + beta(b, c, d, t)) % PRIME
                    for t in range(regular_count(c, a)):
                        row = rows[b, c, a, t, h]
                        column[row] = (column.get(row, 0) - beta(c, d, a, t)) % PRIME
                    columns.append({k: value for k, value in column.items() if value})
    result = rank(columns)
    assert result == len(rows) == 5415
    by_satellite_count = Counter(sum(v not in old_sites for v in (a, b, c)) for c, a, b, h, t in rows)
    print(json.dumps({"field": PRIME, "seed": 1, "physical_regular_uppers": dict(sorted(upper_counts.items())),
                      "target_by_satellite_count": by_satellite_count, "source": len(columns),
                      "nonzero_columns": sum(bool(v) for v in columns), "target": len(rows), "rank": result},
                     indent=2))


if __name__ == "__main__":
    main()
