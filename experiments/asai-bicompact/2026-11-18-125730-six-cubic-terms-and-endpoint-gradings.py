"""Classify the labels on six paths with three twice-used parallel middle arrows."""
from __future__ import annotations

import json
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path

DIRECTORY = Path(__file__).resolve().parents[2] / "data" / "asai-bicompact"
OUTPUT = DIRECTORY / "2026-11-18-125730-six-cubic-terms-and-endpoint-gradings.json"
MIDDLE = (0, 0, 1, 1, 2, 2)


def partitions(prefix=()):
    """Restricted-growth words give one spelling of each labelled-position partition."""
    if len(prefix) == 6:
        if max(prefix) >= 2 and all(prefix[i] != prefix[i + 1] for i in (0, 2, 4)):
            yield prefix
        return
    for label in range(max(prefix, default=-1) + 2):
        yield from partitions(prefix + (label,))


def relabel(word):
    labels = {}
    return tuple(labels.setdefault(x, len(labels)) for x in word)


def reorder(word, order):
    return relabel(word[i] for i in order)


def changes_of_positions():
    for permutation in permutations(range(3)):
        for flip in product(range(2), repeat=3):
            yield tuple(2 * i + (j + flip[i]) % 2 for i in permutation for j in (0, 1))


def endpoint_potentials(first, last, middle_degrees):
    """Solve alpha[first] - gamma[last] = middle_degree by graph propagation."""
    first_count = 1 + max(first)
    graph = [[] for _ in range(first_count + 1 + max(last))]
    for a, b, c in zip(first, MIDDLE, last):
        column, row = a, first_count + c
        graph[column].append((row, -middle_degrees[b]))
        graph[row].append((column, middle_degrees[b]))
    potentials = [None] * len(graph)
    for root in range(len(graph)):
        if potentials[root] is not None:
            continue
        potentials[root] = 100 * root
        pending = [root]
        while pending:
            vertex = pending.pop()
            for neighbour, delta in graph[vertex]:
                height = potentials[vertex] + delta
                if potentials[neighbour] is None:
                    potentials[neighbour] = height
                    pending.append(neighbour)
                elif potentials[neighbour] != height:
                    return None
    return potentials[:first_count], potentials[first_count:]


def grading_witness(first, last):
    # After subtracting the first middle degree, cycle constraints live in two
    # variables. The coefficient of either variable in a simple cycle is at
    # most six in absolute value. See the proof for sufficiency of this box.
    for d1, d2 in product(range(-6, 7), repeat=2):
        degrees = (0, d1, d2)
        heights = endpoint_potentials(first, last, degrees)
        if heights is None:
            continue
        alpha, gamma = heights
        for i in range(3):
            others = [b for b in range(3) if b != i]
            if degrees[others[0]] == degrees[others[1]]:
                continue
            if gamma[last[2 * i]] == gamma[last[2 * i + 1]]:
                continue
            return dict(marked_middle=i, middle=degrees, first_sums=alpha, last=gamma)
    return None


def remaining_case(first, last):
    slices = [
        {(first[2 * i], last[2 * i]), (first[2 * i + 1], last[2 * i + 1])}
        for i in range(3)
    ]
    for left, right in combinations(slices, 2):
        union = left | right
        if len({a for a, c in union}) <= 2 and len({c for a, c in union}) <= 2:
            return "two-by-two pencil"
        residual = left ^ right
        if len(left & right) == 1 and (
            len({a for a, c in residual}) == 1 or len({c for a, c in residual}) == 1
        ):
            return "cancel a common entry"
    cells = set.union(*slices)
    if len(cells) <= 3:
        return "three occupied cells"
    if len(cells) == len({a for a, c in cells}) == len({c for a, c in cells}) == 4:
        return "four diagonal entries"
    pair = ("".join(map(str, first)), "".join(map(str, last)))
    if pair in {("010212", "010213"), ("010213", "010212")}:
        return "two entries and a stack"
    if pair == ("010212", "010221"):
        return "one entry and a two-by-two block"
    raise AssertionError(f"Unclassified pair {pair}")


def main():
    words = list(partitions())
    orders = list(changes_of_positions())
    counts = Counter()
    records = []
    for first in words:
        if any(reorder(first, order) < first for order in orders):
            continue
        stabilizer = [order for order in orders if reorder(first, order) == first]
        for last in words:
            if any(reorder(last, order) < last for order in stabilizer):
                continue
            witness = grading_witness(first, last)
            case = "grading" if witness is not None else remaining_case(first, last)
            row = dict(first="".join(map(str, first)), last="".join(map(str, last)), case=case)
            if witness is not None:
                row["witness"] = witness
            records.append(row)
            counts[case] += 1
    result = dict(endpoint_partitions=len(words), raw_pairs=len(words) ** 2,
                  orbits=len(records), counts=dict(sorted(counts.items())), records=records)
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "records"}, sort_keys=True))


if __name__ == "__main__":
    main()
