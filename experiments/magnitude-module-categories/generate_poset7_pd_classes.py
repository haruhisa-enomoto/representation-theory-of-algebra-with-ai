#!/usr/bin/env python3
"""Enumerate connected positive-definite-Tits posets on 7 points.

Fast path: enumerate all antisymmetric transitive relations on {0..6}
compatible with the natural order (masks over the 21 pairs), filter
connectivity and the repository's positive-definite Tits criterion, then
deduplicate up to isomorphism by permutation-minimal canonical form.

Output: one canonical relation per line as sorted pair tuples (JSON).
"""

from __future__ import annotations

from fractions import Fraction
from itertools import permutations
import json
import sys
import time

N = 7
PAIRS = [(l, r) for l in range(N) for r in range(l + 1, N)]
PAIR_INDEX = {pair: index for index, pair in enumerate(PAIRS)}


def transitive_masks():
    """Yield all transitive relation masks via DFS over pair choices.

    Order pairs so that transitivity can be checked incrementally: process
    pairs in lexicographic order and prune when a forced implication is
    already violated.  Simpler: brute force with fast bit rows.
    """
    total = 1 << len(PAIRS)
    for mask in range(total):
        rows = [0] * N
        for index in range(21):
            if mask & (1 << index):
                l, r = PAIRS[index]
                rows[l] |= 1 << r
        ok = True
        for l in range(N):
            reach = rows[l]
            expanded = reach
            m = reach
            while m:
                b = m & (-m)
                m ^= b
                expanded |= rows[b.bit_length() - 1]
            if expanded != reach:
                ok = False
                break
        if ok:
            yield mask, rows


def connected(rows):
    und = [0] * N
    for l in range(N):
        m = rows[l]
        und[l] |= m
        while m:
            b = m & (-m)
            m ^= b
            und[b.bit_length() - 1] |= 1 << l
    seen = 1
    frontier = 1
    while frontier:
        new = 0
        m = frontier
        while m:
            b = m & (-m)
            m ^= b
            new |= und[b.bit_length() - 1]
        frontier = new & ~seen
        seen |= new
    return seen == (1 << N) - 1


def covers(relation):
    return sorted(
        (l, r)
        for l, r in relation
        if not any((l, m) in relation and (m, r) in relation for m in range(N))
    )


def interval_components(relation, source, target):
    vertices = {
        m
        for m in range(N)
        if (source, m) in relation and (m, target) in relation
    }
    seen = set()
    components = 0
    for seed in vertices:
        if seed in seen:
            continue
        components += 1
        seen.add(seed)
        pending = [seed]
        while pending:
            left = pending.pop()
            for right in vertices - seen:
                if (left, right) in relation or (right, left) in relation:
                    seen.add(right)
                    pending.append(right)
    return components


def positive_definite_tits(relation):
    hasse = set(covers(relation))
    matrix = [[Fraction(0) for _ in range(N)] for _ in range(N)]
    for index in range(N):
        matrix[index][index] = Fraction(2)
    for l in range(N):
        for r in range(l + 1, N):
            coefficient = -int((l, r) in hasse)
            if (l, r) in relation:
                coefficient += max(0, interval_components(relation, l, r) - 1)
            matrix[l][r] = matrix[r][l] = Fraction(coefficient)
    diagonal = []
    lower = [[Fraction(0) for _ in range(N)] for _ in range(N)]
    for row in range(N):
        lower[row][row] = Fraction(1)
        pivot = matrix[row][row] - sum(
            lower[row][column] ** 2 * diagonal[column] for column in range(row)
        )
        if pivot <= 0:
            return False
        diagonal.append(pivot)
        for next_row in range(row + 1, N):
            lower[next_row][row] = (
                matrix[next_row][row]
                - sum(
                    lower[next_row][column]
                    * lower[row][column]
                    * diagonal[column]
                    for column in range(row)
                )
            ) / pivot
    return True


def canonical(relation):
    best = None
    for permutation in permutations(range(N)):
        value = 0
        ok = True
        for l, r in relation:
            a, b = permutation[l], permutation[r]
            if a > b:
                ok = False
                break
            value |= 1 << PAIR_INDEX[(a, b)]
        if ok and (best is None or value < best):
            best = value
    return best


def main():
    start = time.time()
    survivors = {}
    checked = 0
    transitive_count = 0
    connected_count = 0
    for mask, rows in transitive_masks():
        transitive_count += 1
        if not connected(rows):
            continue
        connected_count += 1
        relation = {PAIRS[i] for i in range(21) if mask & (1 << i)}
        if not positive_definite_tits(relation):
            continue
        checked += 1
        key = canonical(relation)
        if key not in survivors:
            survivors[key] = sorted(relation)
    print(
        f"# transitive={transitive_count} connected={connected_count} "
        f"pd_labeled={checked} pd_classes={len(survivors)} "
        f"time={time.time()-start:.1f}s",
        file=sys.stderr,
    )
    for key in sorted(survivors):
        print(json.dumps(survivors[key]))


if __name__ == "__main__":
    main()
