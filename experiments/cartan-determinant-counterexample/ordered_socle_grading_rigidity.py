"""Verify the twists and grading equations for the ordered four-vertex example."""
from collections import defaultdict
from functools import cache
from fractions import Fraction
import json


RUNS = [
    ("30", 2), ("31", 2), ("21", 2), ("02", 1), ("10", 2), ("21", 2),
    ("02", 1), ("13", 2), ("31", 1), ("01", 2), ("03", 2), ("30", 2),
    ("20", 4), ("23", 4), ("31", 1), ("03", 2), ("32", 1), ("12", 2),
    ("13", 2), ("03", 1), ("13", 1),
]
REPLACE = {7: (38, 0), 8: (38, 1), 15: (37, 2), 16: (37, 3)}
RULES = {
    (21, 17): (25,), (25, 19): (22,), (21, 18): (26,), (26, 19): (23,),
    (37, 2, 12): (11, 27), (37, 2, 13): (11, 28),
    (27, 2): (9,), (27, 3): (10,),
    (17, 0): (6, 21), (17, 1): (11, 21), (18, 0): (6, 24), (18, 1): (11, 24),
}
PRIMITIVE_EXPANSION = {
    25: (21, 17), 26: (21, 18), 22: (21, 17, 19),
    23: (21, 18, 19), 9: (27, 2), 10: (27, 3),
}


SEPARATING_WEIGHTS = {0: -8,
 1: 5,
 2: -9,
 3: -2,
 4: -1,
 5: 6,
 6: -4,
 9: -12,
 10: -5,
 11: 9,
 12: 15,
 13: 6,
 14: -3,
 17: -1,
 18: 10,
 19: -11,
 20: -6,
 21: -5,
 22: -17,
 23: -6,
 24: 6,
 25: -6,
 26: 5,
 27: -3,
 28: -12,
 29: 2,
 30: 1,
 31: 6,
 32: -2,
 33: -1,
 34: -3,
 35: 1,
 36: -3,
 37: 0,
 38: 4}
SOCLE_COORDINATES = [((19, 17), (2, 38, 1, 17, 19, 37)), ((14, 13), (1, 6, 9, 12, 29, 36)),
 ((14, 13), (1, 6, 10, 13, 14, 38)), ((14, 13), (2, 38, 1, 11, 23, 37)),
 ((14, 13), (2, 38, 1, 11, 28, 29, 38)), ((14, 13), (3, 38, 0, 11, 25, 29, 38)),
 ((14, 13), (3, 38, 0, 11, 27, 29, 35)), ((14, 13), (3, 38, 1, 11, 28, 29, 36)),
 ((32, 27), (1, 6, 23, 37)), ((32, 27), (2, 38, 1, 37, 2, 38)),
 ((32, 27), (3, 38, 1, 17, 19, 37)), ((19, 18), (2, 38, 1, 37, 3, 35)),
 ((19, 11), (1, 6, 9, 12, 14, 34)), ((19, 11), (1, 6, 10, 13, 14, 33)),
 ((20, 6), (2, 38, 0, 11, 21, 30, 32)), ((20, 6), (2, 38, 0, 18, 19, 31, 32)),
 ((20, 6), (2, 38, 0, 18, 20, 30, 32)), ((20, 17), (1, 6, 9, 13, 14, 35)),
 ((21, 11), (4, 38, 1, 11, 22, 31, 32)), ((21, 11), (5, 38, 0, 11, 23, 30, 32))]


Z = (2, 38, 1, 17, 19, 37)
SINGLE_WEIGHTS = [
    -40, -31, 37, -12, 8, 8, -4, None, None, 41, -8, 5, -14, -4, 6,
    None, None, 14, 24, -16, -4, -22, -24, -14, -12, -8, 2, 4, 14,
    -14, 8, -8, -6, -4, 12, -12, -6, -14, 8,
]


PREFIX = {0: [(0,), (1,)], 1: [(2,), (3,)]}
SUFFIX = {
    2: {0: [(30, 32), (31, 32)], 1: [(33,), (34,)]},
    3: {0: [(30,), (31,), (37,)], 1: [(35,), (36,), (38,)]},
}
# Source rows in the nonzero twelve-rule fiber; reproduced in the cited record.
SECOND = ((8, 4, 4, 2), (6, 4, 2, 0), (0, 4, 6, 18), (0, 0, 12, 32))


def check_embeddings(by):
    for j in range(4):
        joined = [a + p for leaf in (0, 1) for a in PREFIX[leaf] for p in by[leaf, j]]
        assert len(joined) == len(set(joined)) and set(joined) <= by[3, j]
    for i in range(4):
        for j, suffixes in SUFFIX.items():
            joined = [p + b for leaf in (0, 1) for p in by[i, leaf] for b in suffixes[leaf]]
            assert len(joined) == len(set(joined)) and set(joined) <= by[i, j]
    for j, suffixes in SUFFIX.items():
        joined = [a + p + b for x in (0, 1) for y in (0, 1)
                  for p in by[x, y] for a in PREFIX[x] for b in suffixes[y]]
        assert len(joined) == len(set(joined)) and set(joined) <= by[3, j]
    return [[len(by[i, j]) for j in range(4)] for i in range(4)]


def volume_bound():
    diagonal = abs(SECOND[0][0] - SECOND[1][1])
    off_diagonal = abs(SECOND[0][1] - SECOND[1][0])
    two_to_leaves = abs(SECOND[2][0] - SECOND[2][1])
    assert (diagonal, off_diagonal, two_to_leaves) == (4, 2, 4)
    return 3 * 6 * (diagonal + off_diagonal) + 6 * two_to_leaves




def rational_rank(rows):
    pivots = {}
    for row in rows:
        vector = list(map(Fraction, row))
        for col in sorted(pivots):
            coefficient = vector[col]
            if coefficient:
                vector = [x - coefficient * y for x, y in zip(vector, pivots[col])]
        pivot = next((i for i, x in enumerate(vector) if x), None)
        if pivot is not None:
            pivots[pivot] = [x / vector[pivot] for x in vector]
    return len(pivots)


def main():
    arrow = [tuple(map(int, edge)) for edge, count in RUNS for _ in range(count)]
    paths = {(i, ()): i for i in range(4)}
    for a, (source, target) in enumerate(arrow):
        for (start, word), end in list(paths.items()):
            if end == source:
                paths[start, word + REPLACE.get(a, (a,))] = target
    paths_by_block = defaultdict(set)
    for (start, word), end in paths.items():
        if word:
            paths_by_block[start, end].add(word)
    words = set().union(*paths_by_block.values())
    letters = sorted(w[0] for w in words if len(w) == 1)
    forbidden = {
        w + (a,) for w in words for a in letters
        if arrow[w[-1]][1] == arrow[a][0] and w + (a,) not in words
        and w[1:] + (a,) in words
    }
    sizes = sorted(set(map(len, forbidden)))

    @cache
    def reduce(word):
        if word in words:
            return word
        for start in range(len(word) - 1):
            for size in sizes:
                part = word[start:start + size]
                if len(part) == size and part in forbidden:
                    if part not in RULES:
                        return None
                    return reduce(word[:start] + RULES[part] + word[start + size:])
        raise ValueError(word)

    assert all(a in forbidden for a in RULES)
    assert len(words) == 2499 and (19, 17) in forbidden and reduce((19, 17)) is None
    left_extensions = [a for a in letters if arrow[a][1] == arrow[Z[0]][0]]
    right_extensions = [a for a in letters if arrow[a][0] == arrow[Z[-1]][1]]
    assert Z in words and arrow[Z[0]][0] == arrow[Z[-1]][1] == 3
    assert all(reduce((a,) + Z) is None for a in left_extensions)
    assert all(reduce(Z + (a,)) is None for a in right_extensions)
    new_rules = {**RULES, (19, 17): Z}
    weight = lambda word: sum(SINGLE_WEIGHTS[a] for a in word)
    assert all(weight(left) == weight(right) for left, right in new_rules.items())
    spaces = {a: sorted(w for w in paths_by_block[arrow[a]] if weight(w) == weight((a,)))
              for a in sorted(set(Z))}
    assert spaces == {1: [(1,)], 2: [(2,), (2, 38, 1, 37, 2)], 17: [(17,)],
                      19: [(19,)], 37: [(37,)], 38: [(38,), (38, 1, 37, 2, 38)]}
    assert all((a,) not in RULES.values() for a in set(Z))
    assert all((19, 17) != Z[i:i + 2] for i in range(len(Z) - 1))
    blocks_with_vertices = {ij: set(group) for ij, group in paths_by_block.items()}
    for i in range(4):
        blocks_with_vertices[i, i].add(())
    check_embeddings(blocks_with_vertices)
    assert volume_bound() == 132
    separating = SEPARATING_WEIGHTS
    outputs = defaultdict(list)
    for pair, word in SOCLE_COORDINATES:
        outputs[tuple(pair)].append(tuple(word))

    def weight(w):
        return sum(separating[a] for a in w)

    def old_degree(w):
        return sum(2 if a in (25, 26, 27, 28) else 3 if a in (9, 10, 22, 23)
                   else 1 for a in w)

    assert len(words) == 2499 and sorted(separating) == letters
    assert len(outputs) == 8 and sum(map(len, outputs.values())) == 20
    assert outputs[(19, 17)] == [(2, 38, 1, 17, 19, 37)]
    assert all(weight(a) == weight(z) and old_degree(a) == old_degree(z)
               for a, z in RULES.items())
    primitive = set(letters) - set(PRIMITIVE_EXPANSION)
    assert all((a,) not in RULES.values() for a in primitive)
    assert all(reduce(w) == (a,) and old_degree(w) == old_degree((a,))
               for a, w in PRIMITIVE_EXPANSION.items())

    # Every competing H-character path for a primitive generator lies
    # strictly higher in old degree, and is already decomposable.
    for a in primitive:
        for w in paths_by_block[arrow[a]]:
            if w != (a,) and weight(w) == separating[a]:
                assert old_degree(w) > old_degree((a,))
                assert len(w) > 1 or w[0] not in primitive

    equations = list(RULES.items())
    scalar_pairs_tested = 0
    domains = []
    for pair, targets in outputs.items():
        a, b = pair
        assert a in primitive and b in primitive and reduce(pair) is None
        start, middle = arrow[a]
        assert arrow[b][0] == middle
        finish = arrow[b][1]
        assert len(set(targets)) == len(targets)
        assert len({old_degree(z) for z in targets}) == 1
        for z in targets:
            assert z in paths_by_block[start, finish] and len(z) >= 3
            assert old_degree(z) > old_degree(pair) and weight(z) == weight(pair)
            assert all(reduce((c,) + z) is None for c in letters if arrow[c][1] == start)
            assert all(reduce(z + (c,)) is None for c in letters if arrow[c][0] == finish)
            equations.append((pair, z))

        # Ordinary products of any H-equal inputs in these two Peirce blocks
        # must avoid every selected target coordinate.
        left = [x for x in paths_by_block[start, middle] if weight(x) == separating[a]]
        right = [y for y in paths_by_block[middle, finish] if weight(y) == separating[b]]
        scalar_pairs_tested += len(left) * len(right)
        assert all(reduce(x + y) not in targets for x in left for y in right)
        domains.append([list(pair), len(targets), old_degree(targets[0]), len(left), len(right)])

    rows = [[z.count(a) - w.count(a) for a in letters] for w, z in equations]
    rank = rational_rank(rows)
    assert len(letters) == 35 and rank == 31
    cycle_weights = [weight((0, 17)), weight((1, 18))]
    assert cycle_weights == [-9, 15]
    assert all(arrow[a] == arrow[b][::-1] for a, b in [(0, 17), (1, 18)])
    assert all(any(arrow[a] == (i, j) for a in primitive)
               for i, j in [(3, 0), (0, 2), (2, 1), (1, 3)])
    print(json.dumps({"basis_dimension": len(words) + 4, "relations": len(rows),
                      "rational_rank": rank, "signed_cycle_weights": cycle_weights,
                      "generator_count": len(primitive), "single_product_weight_spaces": spaces,
                      "common_ideal_bound": volume_bound(), "old_products_tested": scalar_pairs_tested,
                      "pair_target_count_degree_and_input_dimensions": domains}, sort_keys=True))


if __name__ == "__main__":
    main()
