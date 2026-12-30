"""The nine-rule 33-arrow PBW family and its integral leaf-corner isomorphism."""

from collections import defaultdict
from functools import cache
from itertools import product
import json
from sympy import Matrix

WORD = "31 30 23 02 30 20 12 32 32 30 30 13 31 01 32 32 13 10 10 30 01 20 13 31 12 30 12 23 32 03 13 03 13"
ARROWS = [tuple(map(int, edge)) for edge in WORD.split()]
WEIGHTS = {21: 2, 20: 2, 11: 2, 12: 5}
# The four parameters replace 21 by 5, 20 by 13, 12 by 19,20, and 11 by 22.
# Each listed exponent tuple records the corresponding replacements.
RULES = {
    (21, 20): ((5, 13), (1, 1, 0, 0)),
    (21, 13): ((5, 13), (1, 0, 0, 0)),
    (20, 16): ((13, 16), (0, 1, 0, 0)),
    (20, 17): ((13, 17), (0, 1, 0, 0)),
    (20, 18): ((13, 18), (0, 1, 0, 0)),
    (12, 11): ((19, 20, 22), (0, 0, 1, 1)),
    (16, 12): ((16, 19, 20), (0, 0, 1, 0)),
    (20, 11): ((20, 22), (0, 0, 0, 1)),
    (13, 11): ((13, 22), (0, 0, 0, 1)),
}
ZERO_EXP = (0, 0, 0, 0)


def add_exponents(a, b):
    return tuple(x + y for x, y in zip(a, b))


@cache
def normal(word):
    for i, (a, b) in enumerate(zip(word, word[1:])):
        if a > b:
            return reduce_at(word, i)
    return word, ZERO_EXP


def reduce_at(word, i):
    rule = RULES.get(word[i : i + 2])
    if rule is None:
        return None
    target, exponents = rule
    result = normal(word[:i] + target + word[i + 2 :])
    if result is None:
        return None
    reduced, more = result
    return reduced, add_exponents(exponents, more)


def verify_diamonds():
    weight = lambda word: sum(WEIGHTS.get(a, 1) for a in word)
    for (a, b), (target, _) in RULES.items():
        assert W(a, b) and a > b and weight((a, b)) > weight(target)
        assert list(target) == sorted(set(target))
        assert (
            ARROWS[a][0] == ARROWS[target[0]][0]
            and ARROWS[b][1] == ARROWS[target[-1]][1]
        )
        assert all(W(i, j) for i, j in zip(target, target[1:]))
    lengths = []
    overlaps = 0
    for a in range(len(ARROWS)):
        tail = [b for b in range(a) if W(a, b)]
        lengths.append(1 + max((lengths[b] for b in tail), default=0))
        for b in tail:
            for c in range(b):
                if W(b, c):
                    assert reduce_at((a, b, c), 0) == reduce_at((a, b, c), 1)
                    overlaps += 1
    assert overlaps == 323 and max(lengths) == 13
    return overlaps, max(lengths)


def W(a, b):
    return ARROWS[a][1] == ARROWS[b][0]


def normal_basis():
    blocks = defaultdict(list)
    for i in range(4):
        blocks[i, i] = [()]
    for a, (i, j) in enumerate(ARROWS):
        for k in range(4):
            blocks[k, j].extend(w + (a,) for w in blocks[k, i])
    return blocks


def multiply(x, y):
    result = defaultdict(int)
    for a, r in x.items():
        for b, s in y.items():
            reduced = normal(a + b)
            if reduced is not None:
                result[reduced[0]] += r * s
    return {k: v for k, v in result.items() if v}


def basis_matrix(generators, monomials, normal_words):
    rows = []
    for expression in monomials:
        term = {(): 1}
        for index in expression:
            term = multiply(term, generators[index])
        rows.append([term.get(w, 0) for w in normal_words])
    return Matrix(rows)


def main():
    overlaps, bound = verify_diamonds()
    blocks = normal_basis()
    cartan = [[len(blocks[i, j]) for j in range(4)] for i in range(4)]
    assert sum(map(sum, cartan)) == 2503
    atomic = [
        [w for w in blocks[i, i] if w and sum(ARROWS[a][1] == i for a in w) == 1]
        for i in (0, 1)
    ]
    source = [{w: 1} for w in atomic[0]]
    target = [{w: 1} for w in atomic[1]]
    source[4][atomic[0][0]] = -1
    target[5][atomic[1][7]] = -1
    image = [
        {w: (-c if i in (4, 6) else c) for w, c in target[j].items()}
        for i, j in enumerate((0, 1, 2, 4, 3, 6, 5, 7))
    ]
    monomials = (
        [()]
        + [(i,) for i in range(8)]
        + [(0, i) for i in (1, 2, 3, 5, 6, 7)]
        + [(i, 7) for i in (1, 2, 3)]
        + [(0, i, 7) for i in (1, 2, 3)]
    )
    a, b = blocks[0, 0], blocks[1, 1]
    A = basis_matrix(source, monomials, a)
    B = basis_matrix(image, monomials, b)
    assert abs(A.det()) == abs(B.det()) == 1
    matrix = A.inv() * B
    assert abs(matrix.det()) == 1

    def mapped(x):
        v = Matrix([[x.get(w, 0) for w in a]]) * matrix
        return {w: int(c) for w, c in zip(b, v) if c}

    word_images = {w: mapped({w: 1}) for w in a}
    for x, y in product(a, repeat=2):
        assert mapped(multiply({x: 1}, {y: 1})) == multiply(
            word_images[x], word_images[y]
        )
    square = []
    for i in range(2):
        row = []
        for j in range(2):
            products = {
                r[0]
                for h in range(2)
                for x in blocks[i, h]
                if x
                for y in blocks[h, j]
                if y and (r := normal(x + y)) is not None
            }
            row.append(len(products))
        square.append(row)
    assert square == [[18, 20], [12, 16]]
    betti = [[[int(i == j) for j in range(4)] for i in range(4)]]
    counts = {(s, a): int(s == i) for a, (i, j) in enumerate(ARROWS) for s in range(4)}
    while any(counts.values()):
        betti.append(
            [
                [
                    sum(counts[s, a] for a, edge in enumerate(ARROWS) if edge[1] == t)
                    for t in range(4)
                ]
                for s in range(4)
            ]
        )
        counts = {
            (s, b): sum(counts[s, a] for a in range(b + 1, len(ARROWS)) if W(a, b))
            for s in range(4)
            for b in range(len(ARROWS))
        }
    projective_dimensions = [
        max(n for n, M in enumerate(betti) if any(M[i])) for i in range(4)
    ]
    assert projective_dimensions == [13, 13, 11, 12]
    print(
        json.dumps(
            {
                "arrows": len(ARROWS),
                "rules": len(RULES),
                "diamonds": overlaps,
                "global_dimension": bound,
                "right_simple_projective_dimensions": projective_dimensions,
                "betti": betti,
                "cartan": cartan,
                "atoms": atomic,
                "integral_map_determinant": int(matrix.det()),
                "checked_leaf_products": len(a) ** 2,
                "full_two_leaf_radical_square": square,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
