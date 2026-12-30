"""Decide the bounded positive elementary factorization of the four-vertex matrix."""

import json
from collections import Counter
from functools import lru_cache

C = ((21, 22, 102, 143), (22, 21, 102, 143), (56, 56, 265, 372), (88, 88, 417, 585))
Q = ((0, 2, 1, 2), (2, 0, 1, 2), (0, 0, 0, 2), (3, 3, 5, 0))
ed = [(i, j) for i in range(4) for j in range(4) if Q[i][j]]
identity = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
stats = Counter()


@lru_cache(None)
def solve(m, caps):
    stats["visited"] += 1
    if m == identity:
        return ()
    r = [[0] * 4 for _ in range(4)]
    for (i, j), v in zip(ed, caps):
        r[i][j] = v
    # Every positive path has a unique first arrow and a unique last arrow.
    for i in range(4):
        for j in range(4):
            d = m[i][j] - (i == j)
            if (
                sum(r[i][k] * m[k][j] for k in range(4)) < d
                or sum(m[i][k] * r[k][j] for k in range(4)) < d
            ):
                stats["first_last"] += 1
                return None
    left = []
    right = []
    for p, ((i, j), v) in enumerate(zip(ed, caps)):
        if not v:
            continue
        if all(m[k][j] - m[k][i] >= (k == j) for k in range(4)):
            right.append((p, i, j))
        if all(m[i][k] - m[j][k] >= (k == i) for k in range(4)):
            left.append((p, i, j))
    use_left = len(left) < len(right)
    choices = left if use_left else right
    if not choices:
        stats["no_end"] += 1
    for p, i, j in choices:
        v = caps[:p] + (caps[p] - 1,) + caps[p + 1 :]
        if use_left:
            w = m[:i] + (tuple(x - y for x, y in zip(m[i], m[j])),) + m[i + 1 :]
        else:
            w = tuple(row[:j] + (row[j] - row[i],) + row[j + 1 :] for row in m)
        sol = solve(w, v)
        if sol is not None:
            return ((i, j),) + sol if use_left else sol + ((i, j),)
    return None


def check(bounds):
    stats.clear()
    solve.cache_clear()
    witness = solve(C, tuple(bounds[i][j] for i, j in ed))
    assert witness is None
    return {
        "multiplicity_bounds": bounds,
        "factorization": witness,
        "visited": stats["visited"],
        "capacity_failures": stats["first_last"],
        "no_end": stats["no_end"],
        "cache_hits": solve.cache_info().hits,
    }


if __name__ == "__main__":
    # Every arrow yields its own path, independently of its position in the word.
    relaxed = [
        [0 if (i, j) not in ed else 2 if j == 3 else C[i][j] for j in range(4)]
        for i in range(4)
    ]
    print(
        json.dumps(
            {
                "cartan": C,
                "primitive_upper_bounds": check(Q),
                "only_incoming_at_3_and_support": check(relaxed),
            },
            indent=2,
        )
    )
