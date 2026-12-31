"""Cyclic counts by generating series and a comparison with monotone lifts.

Only the combinatorics of words and formal series is used here.
"""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from math import comb, gcd
from pathlib import Path

OUTPUT = Path("data/nakayama-algebras/cyclic-counts.json")


def substitute(poly, i, j):
    # [x^i y^j] poly(xy, y(1+x)), for terms with y-degree at least one.
    return sum(poly[p, j-p]*comb(j-p, i-p) for p in range(min(i+1, j)))


def product(f, g, i, j):
    # Assume both series are divisible by y.
    return sum(f[p, q]*g[i-p, j-q] for p in range(i+1) for q in range(1, j))


def linear(limit, regular):
    b, sub = Counter(), Counter()
    for n in range(1, limit+1):
        for i in range(n):
            j = n-i
            b[i, j] = (n == 1) + b[i-1, j] - b[i, j-1] + product(b, sub, i, j)
        for i in range(n):
            j = n-i
            sub[i, j] = substitute(b, i, j) if regular else b[i, j]
    return b


def regular_counts(limit):
    b = linear(limit+1, True)
    # Compute E(log F) via F E(log F) = E(F), E=x d/dx + y d/dy, F=(1-x)B/y.
    f, elog, cyc = Counter(), Counter(), Counter()
    for n in range(1, limit+1):
        for i in range(n+1):
            j = n-i
            f[i, j] = b[i, j+1] - b[i-1, j+1]
            elog[i, j] = n*f[i, j] - sum(
                elog[p, q]*f[i-p, j-q]
                for p in range(i+1) for q in range(j+1) if 0 < p+q < n
            )
            assert i*j or elog[i, j] == 0
            cyc[i, j] = Fraction(elog[i, j], n) + substitute(cyc, i, j)
    result = Counter()
    for key, value in cyc.items():
        value *= sum(key)
        assert value.denominator == 1 and value >= 0
        result[key] = int(value)
    return result


def unrestricted_counts(limit):
    # All periodic words including cuts, by leaf insertion.
    b = linear(limit, False)
    full, cuts, result = Counter(), Counter(), Counter()
    for n in range(1, limit+1):
        full[0, n] = Fraction(1, n)
        for i in range(1, n):
            m = n-i
            full[i, m] = sum(
                full[l, m-l]*comb(2*m+i-l-1, i-l)
                for l in range(min(i+1, m))
            )
        # Subtract the Euler derivative of the cut series -log(1-B).
        for i in range(n):
            j = n-i
            cuts[i, j] = n*b[i, j] + product(b, cuts, i, j)
            value = n*full[i, j] - cuts[i, j]
            closed = sum((4**h-comb(2*h, h))*comb(n, 2*h)*comb(n-2*h, i-h)
                         for h in range(1, min(i, j)+1))
            assert value.denominator == 1 and value == closed
            result[i, j] = int(value)
        assert sum(result[i, n-i] for i in range(n)) == 4**n//2-comb(2*n, n)
    return result


def word_summary(n, counts):
    by_leaves = [counts[i, n-i] for i in range(n)]
    total = sum(by_leaves)
    orbit_sum = sum(sum(counts[i, d-i] for i in range(d))
                    for d in (gcd(n, j) for j in range(n)))
    assert orbit_sum % n == 0
    return dict(labelled=total, rotation_classes=orbit_sum//n, by_leaves=by_leaves)

def lifts(n):
    # Nonnegative differences of a lift in one period, summing to n.
    for bars in combinations(range(1, 2*n), n-1):
        offsets = [0] + [bar-i-1 for i, bar in enumerate(bars)]
        lower = min(x-i for i, x in enumerate(offsets))
        for cmin in range(2, n+1):
            yield [x-lower+cmin for x in offsets]


def classify(f):
    # Restrict the monotone map to its image until it acts by translation.
    admissible = True
    while True:
        n = len(f)
        fnext = f[1:]+[f[0]+n]
        image = [x for x, y in zip(f, fnext) if x < y]
        if len(image) == n:
            return f[0] == 1, admissible
        # At repeated values the first image point strictly above i
        # must equal i+1 or f(i+1). This is the local word rule.
        staircase = {x % n for x in image}
        for i in range(n):
            if f[i] == fnext[i]:
                h = i+1
                while h % n not in staircase:
                    h += 1
                if h not in (i+1, fnext[i]):
                    admissible = False
        m = len(image)
        pos = {x % n: j-(x//n)*m for j, x in enumerate(image)}
        following = [f[x % n]+(x//n)*n for x in image]
        f = [pos[x % n]+(x//n)*m for x in following]


def compare(n, expected):
    words = [Counter(), Counter()]
    representatives = [set(), set()]
    for f in lifts(n):
        finite, regular = classify(f)
        if not finite:
            continue
        leaves = n - len({i % n for i in f})
        c = tuple(x-i for i, x in enumerate(f))
        key = min(c[j:]+c[:j] for j in range(n))
        for j in range(1+int(regular)):
            words[j][leaves] += 1
            representatives[j].add(key)
    for j, name in enumerate(("finite", "regular")):
        item = expected[name]
        obtained = [words[j][i] for i in range(n)]
        assert item["by_leaves"] == obtained, (n, name, item, obtained)
        assert item["rotation_classes"] == len(representatives[j])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=30)
    parser.add_argument("--direct", type=int, default=10)
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    assert 1 <= args.direct <= args.limit
    finite = unrestricted_counts(args.limit)
    regular = regular_counts(args.limit)
    rows = []
    for n in range(1, args.limit+1):
        row = dict(n=n, finite=word_summary(n, finite), regular=word_summary(n, regular))
        if n <= args.direct:
            compare(n, row)
        print(n, *(row[key][stat] for key in ("finite", "regular")
                   for stat in ("labelled", "rotation_classes")))
        rows.append(row)
    certificate = dict(direct=args.direct, rows=rows)
    if args.verify:
        assert json.loads(OUTPUT.read_text()) == certificate
    else:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_text(json.dumps(certificate, indent=2)+"\n")


if __name__ == "__main__":
    main()
