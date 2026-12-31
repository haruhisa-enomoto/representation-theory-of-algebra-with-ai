"""Capped global dimension, rank and defect via marked circular words.

All operations are on integer series and periodic words. No modules are built.
"""

import argparse
import json
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path

OUTPUT = Path("data/nakayama-algebras/joint-counts.json")


def indices(n):
    return ((i, n - i) for i in range(n + 1))


def pull(p, i, j, regular):
    if i < 0 or j < 1:
        return 0
    return sum(
        p[u, j - u]
        * (comb(j - u, i - u) if regular else comb(2 * j + i - u - 1, i - u))
        for u in range(min(i + 1, j))
    )


def step(line, cyc, cap, regular):
    # D = 1 - x + y - w * line(X,Y).  Compute y/D and the Euler
    # derivative of log((1-x)/D) in increasing total degree.
    den, new, elog, out = Counter(), Counter(), Counter(), Counter()
    for n in range(1, cap + 1):
        for i, j in indices(n):
            d = (j == n == 1) - (i == n == 1) - pull(line, i, j, regular)
            if not regular:
                d += pull(line, i - 1, j, regular)
            den[i, j] = d
            value, logd = int(j == n == 1), n * d
            for h in range(i + 1):
                for k in range(j + 1):
                    t = den[h, k]
                    if t:
                        value -= t * new[i - h, j - k]
                        logd -= t * elog[i - h, j - k]
            new[i, j], elog[i, j] = value, logd
            # The normalized old series has coefficients cyc[u,j-u]/j.
            a = n * pull(cyc, i, j, regular)
            assert j == 0 or a % j == 0
            out[i, j] = (a // j if j else 0) - logd - (j == 0)
    return new, out


def distribution(limit, regular):
    start = Counter({(0, 1): 1}), Counter()
    her = Counter({(i, 1): 1 for i in range(limit)}), Counter()
    tables = [start, her]
    result = Counter()
    for d in range(2 * limit):
        if d >= 2:
            tables.append(step(*tables[d - 2], limit, regular))
        for row, table in enumerate(tables[d]):
            for (i, j), val in table.items():
                prev = tables[d - 1][row][i, j] if d else 0
                assert val >= prev
                if val > prev:
                    assert d <= 2 * (i + j - 1)
                    result[row, i + j, d, i] = val - prev
    return result


def direct_words(n):
    # Enumerate all slopes by stars and bars, and all vertical shifts
    # for which the minimum gap is in [1,n]. Linear words are cut at n-1.
    for bars in combinations(range(1, 2 * n), n - 1):
        offsets = [0] + [bar - i - 1 for i, bar in enumerate(bars)]
        gaps = [v - i for i, v in enumerate(offsets)]
        gap = min(gaps)
        if gaps[-1] == gap and gaps.count(gap) == 1:
            yield 0, [x - gap + 1 for x in offsets]
        for step_size in range(2, n + 1):
            yield 1, [x - gap + step_size for x in offsets]


def first_meeting(f):
    # For each i interleave i, i+1, f(i), f(i+1), ... on the cover.
    n, depth = len(f), 0
    for i in range(n):
        a, b = i, i + 1
        for d in range(2 * n - 1):
            a, b = b, f[a % n] + (a // n) * n
            if a == b:
                depth = max(depth, d)
                break
        else:
            return None
    return depth


def leaf_rule(f):
    # Repeated values are the leaves. For each repeat at i find
    # the least value in the image strictly above i.
    while True:
        n = len(f)
        image = sorted({x % n for x in f})
        if len(image) == n:
            return True
        for i, b in enumerate(f[1:] + [f[0] + n]):
            if f[i] == b:
                j = next((v for v in image if v > i), image[0] + n)
                if j != i + 1 and j != b:
                    return False
        ranks = {x: i for i, x in enumerate(image)}
        f = [ranks[f[x] % n] + (f[x] // n) * len(image) for x in image]


def compare(n, tables):
    observed = Counter(), Counter()
    for row, word in direct_words(n):
        depth = first_meeting(word)
        if depth is not None:
            key = row, n, depth, n - len({x % n for x in word})
            observed[0][key] += 1
            if leaf_rule(word):
                observed[1][key] += 1
    for actual, expected in zip(observed, tables):
        assert actual == {k: v for k, v in expected.items() if k[1] == n}, (n, actual)


def generate(limit, direct):
    tables = [distribution(limit, regular) for regular in (False, True)]
    result = []
    for n in range(1, limit + 1):
        if n <= direct:
            compare(n, tables)
        counts = {}
        for r, kind in enumerate(("linear", "cyclic")):
            for name, table in zip(("all", "regular"), tables):
                entries = [
                    [d, i, count]
                    for (row, size, d, i), count in table.items()
                    if row == r and size == n
                ]
                counts[kind + "_" + name] = sorted(entries)
        total = [sum(e[2] for e in cur) for cur in counts.values()]
        assert total[0] == comb(2 * n - 2, n - 1) // n
        assert total[2] == 4**n // 2 - comb(2 * n, n)
        for k, v in tables[1].items():
            assert v <= tables[0][k]
        print(n, *total)
        result.append(dict(rank=n, counts=counts))
    return dict(
        limit=limit, direct=direct, columns=["gldim", "defect", "count"], rows=result
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--direct", type=int, default=9)
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    assert 1 <= args.direct <= args.limit
    result = generate(args.limit, args.direct)
    if args.verify:
        assert json.loads(args.output.read_text()) == result
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
