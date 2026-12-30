"""Verify the annihilator of e3 A at the two balanced ordered endpoints."""

from collections import Counter, defaultdict
from functools import cache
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
BASE = {
    (12, 0): (7,),
    (15, 12): (17,),
    (15, 13): (18,),
    (16, 7): (11, 21),
    (16, 12): (11, 27),
    (16, 13): (11, 28),
    (21, 15): (27, 29),
    (21, 17): (25,),
    (21, 18): (26,),
    (24, 16): (28, 29),
    (27, 0): (21,),
    (27, 2): (4,),
    (27, 3): (5,),
    (27, 19): (22,),
    (28, 2): (9,),
    (28, 19): (23,),
    (29, 12): (0, 17),
    (29, 13): (0, 18),
    (33, 4): (12, 14),
    (33, 21): (12, 19),
    (33, 22): (12, 20),
    (33, 27): (35,),
    (34, 4): (13, 14),
    (34, 21): (13, 19),
    (34, 27): (36,),
    (35, 0): (12, 19),
    (35, 2): (12, 14),
    (35, 19): (12, 20),
    (36, 0): (13, 19),
    (36, 2): (13, 14),
    (37, 2): (15,),
    (37, 3): (16,),
    (38, 0): (7,),
    (38, 1): (8,),
    (38, 29): (7, 15),
}
CUBIC = {(x, s): (y, p, s) for x, y, p in [(25, 9, 12), (26, 10, 13)] for s in (19, 20)}
ARROWS = [tuple(map(int, edge)) for edge, count in RUNS for _ in range(count)]
C = [[21, 22, 102, 143], [22, 21, 102, 143], [56, 56, 265, 372], [88, 88, 417, 585]]


def normal_basis():
    words = {(i, ()): i for i in range(4)}
    for a, (start, finish) in enumerate(ARROWS):
        for (source, w), target in tuple(words.items()):
            if start == target:
                words[source, w + (a,)] = finish
    blocks = defaultdict(list)
    for (source, w), target in words.items():
        blocks[source, target].append(w)
    assert [[len(blocks[i, j]) for j in range(4)] for i in range(4)] == C
    return blocks


def verify(rules, blocks):
    @cache
    def normal(w):
        for pos, (a, b) in enumerate(zip(w, w[1:])):
            if a >= b:
                tail = rules.get((a, b))
                if tail is None:
                    return None
                return normal(w[:pos] + tail + w[pos + 2 :])
        return w

    incoming = [a for a, (_, t) in enumerate(ARROWS) if t == 2]
    assert incoming == [6, 11, 32, 33, 34]
    assert normal((27, 2)) == (4,) and normal((27, 3)) == (5,)
    exceptional = [(), (33,), (34,), (35,), (36,), (38,)]
    sizes = []
    for j in range(4):
        input_words = blocks[2, j]
        columns = {
            w: [(a, z) for a in incoming if (z := normal((a,) + w)) is not None]
            for w in input_words
        }
        occurrences = Counter(entry for column in columns.values() for entry in column)
        assert all(
            not c or any(occurrences[r] == 1 for r in c) for c in columns.values()
        )
        killed = {w for w, c in columns.items() if not c}
        assert killed == {(5,) + p for p in blocks[1, j]} | {
            (4,) + p for p in blocks[1, j] if p not in exceptional
        }
        sizes.append(len(killed))
        assert all(normal((a,) + p) == (a,) + p for p in blocks[1, j] for a in (4, 5))
    assert sizes == [44, 41, 202, 283]
    return {
        "rules": len(rules),
        "annihilator_row_2": sizes,
        "total": sum(sizes),
        "kernel_bound_with_symmetric_dimensions": 2 * max(sizes[:2]) + sum(sizes[2:]),
    }


if __name__ == "__main__":
    blocks = normal_basis()
    print(json.dumps([verify(BASE, blocks), verify(BASE | CUBIC, blocks)]))
