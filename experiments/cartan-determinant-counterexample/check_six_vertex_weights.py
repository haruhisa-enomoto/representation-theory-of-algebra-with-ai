"""Check compatible positive arrow weights on six vertices in three free pairs."""

import json
from collections import Counter, defaultdict
from itertools import combinations, product


def weight_equations(orientations):
    # Vertices 0,1,2 are representatives. Conjugation adds 3 modulo 6.
    types = [(i, j + shift) for i, j in combinations(range(3), 2) for shift in (0, 3)]
    edge_label = {}
    for label, ((i, j), direction) in enumerate(zip(types, orientations)):
        if direction == 0:
            continue
        if direction < 0:
            i, j = j, i
        edge_label[i, j] = label
        edge_label[(i + 3) % 6, (j + 3) % 6] = label

    words = defaultdict(set)
    paths = [(i,) for i in range(6)]
    while paths:
        path = paths.pop()
        if len(path) > 1:
            counts = Counter(edge_label[edge] for edge in zip(path, path[1:]))
            words[path[0], path[-1]].add(tuple(counts[i] for i in range(6)))
        for target in range(6):
            if target in path or (path[-1], target) not in edge_label:
                continue
            if any((earlier, target) in edge_label for earlier in path[:-1]):
                continue
            paths.append((*path, target))

    equations = set()
    for vectors in words.values():
        first = min(vectors)
        for vector in vectors:
            if vector != first:
                equations.add(tuple(x - y for x, y in zip(vector, first)))
    return equations


def main():
    weights = sorted(product((1, 2), repeat=6), key=sum)
    histogram = Counter()
    for orientations in product((-1, 0, 1), repeat=6):
        equations = weight_equations(orientations)
        for weight in weights:
            if all(sum(x * y for x, y in zip(row, weight)) == 0 for row in equations):
                histogram[weight.count(2)] += 1
                break
        else:
            raise ValueError(f"No weight found for {orientations}")
    print(json.dumps(dict(sorted(histogram.items())), sort_keys=True))
    assert histogram == {0: 589, 1: 120, 2: 12, 3: 8}


if __name__ == "__main__":
    main()
