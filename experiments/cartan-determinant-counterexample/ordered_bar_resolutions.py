"""Integral transferred bar complexes on the ordered four-vertex profile."""

from collections import defaultdict
from functools import cache
from itertools import product
import json


RUNS = [
    ("30", 2),
    ("31", 2),
    ("21", 2),
    ("02", 1),
    ("10", 2),
    ("21", 2),
    ("02", 1),
    ("13", 2),
    ("31", 1),
    ("01", 2),
    ("03", 2),
    ("30", 2),
    ("20", 4),
    ("23", 4),
    ("31", 1),
    ("03", 2),
    ("32", 1),
    ("12", 2),
    ("13", 2),
    ("03", 1),
    ("13", 1),
]

TWELVE = {
    (15, 12): (11, 27),
    (15, 13): (11, 28),
    (17, 0): (6, 21),
    (17, 1): (11, 21),
    (18, 0): (6, 24),
    (18, 1): (11, 24),
    (37, 2): (15,),
    (37, 3): (16,),
    (38, 0): (7,),
    (38, 1): (8,),
    (21, 17): (25,),
    (25, 19): (22,),
    (21, 18): (26,),
    (26, 19): (23,),
    (27, 2): (9,),
    (27, 3): (10,),
}

SEVEN_SWITCHES = {
    (15, 7): (17, 20),
    (15, 8): (6, 21),
    (16, 7): (18, 20),
    (16, 8): (6, 24),
    (21, 15): (27, 29),
    (24, 16): (28, 29),
    (16, 12): (6, 28),
}

TWENTY_TWO_CHANGES = {
    (27, 2): (4,),
    (27, 3): (5,),
    (16, 13): (6, 27),
    (17, 2): (6, 9),
    (17, 3): (6, 10),
}

BALANCED = {
    (15, 12): (17,),
    (15, 13): (18,),
    (16, 12): (11, 27),
    (16, 13): (11, 28),
    (21, 15): (27, 29),
    (29, 12): (0, 17),
    (29, 13): (0, 18),
    (27, 0): (21,),
    (38, 29): (7, 15),
    (21, 17): (25,),
    (21, 18): (26,),
    (27, 2): (4,),
    (27, 3): (5,),
    (37, 2): (15,),
    (37, 3): (16,),
    (38, 0): (7,),
    (38, 1): (8,),
    (12, 0): (7,),
    (16, 7): (11, 21),
    (33, 27): (35,),
    (34, 27): (36,),
    (28, 2): (9,),
    (27, 19): (22,),
    (28, 19): (23,),
    (33, 4): (12, 14),
    (35, 2): (12, 14),
    (34, 4): (13, 14),
    (36, 2): (13, 14),
    (33, 21): (12, 19),
    (35, 0): (12, 19),
    (34, 21): (13, 19),
    (36, 0): (13, 19),
    (33, 22): (12, 20),
    (35, 19): (12, 20),
    (24, 16): (28, 29),
}

SOCLE_COORDINATES = [
    ((19, 17), (2, 38, 1, 17, 19, 37)),
    ((14, 13), (1, 6, 9, 12, 29, 36)),
    ((14, 13), (1, 6, 10, 13, 14, 38)),
    ((14, 13), (2, 38, 1, 11, 23, 37)),
    ((14, 13), (2, 38, 1, 11, 28, 29, 38)),
    ((14, 13), (3, 38, 0, 11, 25, 29, 38)),
    ((14, 13), (3, 38, 0, 11, 27, 29, 35)),
    ((14, 13), (3, 38, 1, 11, 28, 29, 36)),
    ((32, 27), (1, 6, 23, 37)),
    ((32, 27), (2, 38, 1, 37, 2, 38)),
    ((32, 27), (3, 38, 1, 17, 19, 37)),
    ((19, 18), (2, 38, 1, 37, 3, 35)),
    ((19, 11), (1, 6, 9, 12, 14, 34)),
    ((19, 11), (1, 6, 10, 13, 14, 33)),
    ((20, 6), (2, 38, 0, 11, 21, 30, 32)),
    ((20, 6), (2, 38, 0, 18, 19, 31, 32)),
    ((20, 6), (2, 38, 0, 18, 20, 30, 32)),
    ((20, 17), (1, 6, 9, 13, 14, 35)),
    ((21, 11), (4, 38, 1, 11, 22, 31, 32)),
    ((21, 11), (5, 38, 0, 11, 23, 30, 32)),
]

TWELVE_GRADING = [
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    2,
    2,
    3,
    3,
    1,
    1,
    1,
    2,
    2,
    2,
    1,
    1,
    1,
    1,
    1,
    3,
    3,
    1,
    2,
    2,
    2,
    2,
    1,
    1,
    1,
    2,
    1,
    1,
    1,
    1,
    1,
    1,
]

TWENTY_TWO_GRADING = [
    1,
    1,
    2,
    2,
    5,
    5,
    4,
    2,
    2,
    2,
    2,
    4,
    4,
    4,
    2,
    3,
    3,
    4,
    4,
    1,
    1,
    1,
    6,
    6,
    1,
    5,
    5,
    3,
    3,
    1,
    1,
    1,
    3,
    1,
    1,
    1,
    1,
    1,
    1,
]


ARROWS = [tuple(map(int, code)) for code, count in RUNS for _ in range(count)]
ENDPOINTS = tuple(product(range(4), repeat=2))


def chains():
    """Decreasing composable words, including the four empty vertex words."""
    groups = {(0, i, i): [()] for i in range(4)}
    for label in reversed(range(len(ARROWS))):
        source, target = ARROWS[label]
        for (degree, start, end), words in list(groups.items()):
            if end == source:
                groups.setdefault((degree + 1, start, target), []).extend(
                    w + (label,) for w in words
                )
    return groups


def add(row, key, value):
    total = row.get(key, 0) + value
    if total:
        row[key] = total
    else:
        row.pop(key, None)


def unit_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            lead = min(row)
            coeff = row[lead]
            if lead not in pivots:
                assert abs(coeff) == 1
                pivots[lead] = {word: coeff * value for word, value in row.items()}
                break
            row = row.copy()
            for word, value in pivots[lead].items():
                add(row, word, -coeff * value)
    return len(pivots)


def socle_outputs():
    compression = {
        pair: TWELVE[pair][0] for pair in ((38, 0), (38, 1), (37, 2), (37, 3))
    }
    outputs = defaultdict(list)
    for pair, physical in SOCLE_COORDINATES:
        labels = []
        while physical:
            if physical[:2] in compression:
                labels.append(compression[physical[:2]])
                physical = physical[2:]
            else:
                labels.append(physical[0])
                physical = physical[1:]
        assert pair[0] > pair[1] and labels == sorted(set(labels))
        assert sum(TWELVE_GRADING[a] for a in labels) > sum(
            TWELVE_GRADING[a] for a in pair
        )
        outputs[pair].append(tuple(labels))
    return outputs


def contraction(blocks):
    """Apply the first-ascent matching on the monomial bar complex."""
    for i, word in enumerate(blocks):
        if len(word) > 1:
            lifted = blocks[:i] + (word[:1], word[1:]) + blocks[i + 1 :]
            return (-1) ** i, lifted
        if i + 1 < len(blocks) and word[-1] < blocks[i + 1][0]:
            return 0, None
    return 1, None  # Critical, selected by the projection.


def verify(rules, grading, auxiliary, marked):
    weight = lambda word: sum(grading[a] for a in word)
    for pair, target in rules.items():
        assert sum(auxiliary[a] for a in pair) > sum(auxiliary[a] for a in target)
        assert weight(pair) == weight(target)

    @cache
    def normal(word):
        for i, pair in enumerate(zip(word, word[1:])):
            if pair[0] > pair[1]:
                target = rules.get(pair)
                return normal(word[:i] + target + word[i + 2 :]) if target else None
        return word

    # All critical overlaps of the 39-label presentation.
    for a, b in product(range(39), repeat=2):
        if a <= b or ARROWS[a][1] != ARROWS[b][0]:
            continue
        for c in range(b):
            if ARROWS[b][1] == ARROWS[c][0]:
                first, second = rules.get((a, b)), rules.get((b, c))
                assert (normal(first + (c,)) if first else None) == (
                    normal((a,) + second) if second else None
                )

    def moves(blocks, include_marked):
        for i, (p, q) in enumerate(zip(blocks, blocks[1:])):
            if p[-1] < q[0]:
                continue
            ordinary = normal(p + q)
            if ordinary:
                yield blocks[:i] + (ordinary,) + blocks[i + 2 :], (-1) ** i, False
            if include_marked and len(p) == len(q) == 1:
                for target in marked.get((p[0], q[0]), ()):
                    yield blocks[:i] + (target,) + blocks[i + 2 :], (-1) ** i, True

    @cache
    def transfer(blocks):
        row = {}
        for reduced, coeff, _ in moves(blocks, False):
            sign, lifted = contraction(reduced)
            if lifted:
                for word, value in transfer(lifted).items():
                    add(row, word, -sign * coeff * value)
            elif sign:
                add(row, tuple(w[0] for w in reduced), coeff)
        return row

    @cache
    def marked_survives(blocks, used):
        for reduced, _, new_mark in moves(blocks, True):
            sign, lifted = contraction(reduced)
            if lifted and marked_survives(lifted, used or new_mark):
                return True
            if sign and lifted is None and (used or new_mark):
                return True
        return False

    group = chains()
    sizes, ranks, boundaries = {}, {}, {}
    last = max(n for n, _, _ in group)
    for (n, i, j), words in sorted(group.items()):
        bins = defaultdict(list)
        for word in words:
            bars = tuple((a,) for a in word)
            if marked:
                assert not marked_survives(bars, False)
            row = transfer(bars)
            squared = {}
            for target, coeff in row.items():
                assert len(target) == n - 1 and weight(target) == weight(word)
                for out, amount in boundaries[target].items():
                    add(squared, out, coeff * amount)
            assert not squared
            bins[weight(word)].append(row)
            boundaries[word] = row
        for w, rows in bins.items():
            key = n, i, j, w
            sizes[key] = len(rows)
            ranks[key] = unit_rank(rows)
    graded = {
        k: size - ranks[k] - ranks.get((n + 1, i, j, w), 0)
        for k, size in sizes.items()
        for n, i, j, w in [k]
    }
    assert all(m >= 0 for m in graded.values())
    matrices = [
        [
            [
                sum(m for (d, a, b, w), m in graded.items() if (d, a, b) == (n, i, j))
                for j in range(4)
            ]
            for i in range(4)
        ]
        for n in range(last + 1)
    ]
    assert matrices[-1] == [[0, 96, 0, 0], [0, 288, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    top = [
        [n, i, j, w, m] for (n, i, j, w), m in sorted(graded.items()) if n >= 8 and m
    ]
    tails = []
    for i in (0, 1):
        differences = [
            (
                sum(
                    m if n == 9 else -m
                    for n, a, b, w, m in top
                    if a == i and b == 1 and w >= threshold
                ),
                threshold,
            )
            for threshold in {
                w for n, a, b, w, m in top if n == 9 and a == i and b == 1
            }
        ]
        tails.append(max(differences) if differences else (0, 0))
    return {
        "betti": matrices,
        "top_graded": top,
        "largest_filtered_surplus_and_weight": tails,
        "boundary_ranks": [
            sum(r for (d, i, j, w), r in ranks.items() if d == n)
            for n in range(last + 1)
        ],
        "marked_socle_coordinates_checked": sum(map(len, marked.values())),
    }


if __name__ == "__main__":
    standard = [1 + (a in (0, 1, 2, 3, 15, 16)) for a in range(39)]
    balanced_weight = [
        3 if a in (15, 16, 37, 38) else 2 if a in (29, 33, 34, 35, 36) else 1
        for a in range(39)
    ]
    balanced_grading = [
        1,
        1,
        1,
        1,
        2,
        2,
        1,
        2,
        2,
        2,
        1,
        2,
        1,
        1,
        2,
        2,
        2,
        3,
        3,
        2,
        3,
        2,
        3,
        3,
        2,
        5,
        5,
        1,
        1,
        3,
        1,
        1,
        1,
        1,
        1,
        2,
        2,
        1,
        1,
    ]
    repairs = {
        (x, s): (y, p, s) for x, y, p in ((25, 9, 12), (26, 10, 13)) for s in (19, 20)
    }
    repair_weight = [
        2,
        1,
        2,
        1,
        2,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        3,
        4,
        1,
        1,
        1,
        1,
        3,
        2,
        1,
        1,
        3,
        3,
        2,
        1,
        3,
        1,
        1,
        1,
        1,
        1,
        2,
        1,
        4,
        2,
    ]
    repair_grading = [
        1,
        1,
        1,
        1,
        2,
        2,
        1,
        2,
        2,
        4,
        4,
        2,
        1,
        3,
        2,
        2,
        2,
        3,
        5,
        2,
        3,
        2,
        3,
        5,
        4,
        5,
        7,
        1,
        3,
        3,
        1,
        1,
        1,
        1,
        3,
        2,
        4,
        1,
        1,
    ]
    cases = {
        "twelve": (TWELVE, TWELVE_GRADING, standard, socle_outputs()),
        "seven_switches": (TWELVE | SEVEN_SWITCHES, [0] * 39, standard, {}),
        "twenty_two": (
            TWELVE | SEVEN_SWITCHES | TWENTY_TWO_CHANGES,
            TWENTY_TWO_GRADING,
            standard,
            {},
        ),
        "balanced_layers": (BALANCED, balanced_grading, balanced_weight, {}),
        "balanced_repair": (BALANCED | repairs, repair_grading, repair_weight, {}),
    }
    print(json.dumps({name: verify(*args) for name, args in cases.items()}, indent=2))
