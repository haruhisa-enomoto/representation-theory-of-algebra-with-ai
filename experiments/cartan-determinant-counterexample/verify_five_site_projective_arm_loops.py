"""Ordinary open Ext^5 words on the two-color pentagon by suffix and length."""

import itertools
from collections import Counter
import json

arrows = tuple(itertools.product((1, -1), range(2)))


def legal(a, b):
    return (a[1] != b[1]) if a[0] == b[0] else (a[0] == 1)


def ordinary_degree(word):
    legal_runs = []
    current = 0
    for a, b in zip(word, word[1:]):
        if legal(a, b):
            current += 1
        elif current:
            legal_runs.append(current)
            current = 0
    if current:
        legal_runs.append(current)
    if any(length % 3 == 1 for length in legal_runs):
        return None
    return len(word) - sum((length + 1) // 3 for length in legal_runs)


def suffix_type(word):
    if word[-2][0] != word[-1][0]:
        return "switch"
    if all(a[0] == 1 for a in word[-3:]) and word[-3][1] == word[-1][1] != word[-2][1]:
        return "three_alternating_positive"
    if word[-2] == word[-1] and word[-1][0] == -1:
        return "two_identical_negative"
    return "other"


def supports():
    census = {}
    for length in (5, 6, 7):
        count = Counter()
        for word in itertools.product(arrows, repeat=length):
            if sum(a[0] for a in word) % 5 == 0 and ordinary_degree(word) == 5:
                count[suffix_type(word)] += 1
        census[length] = dict(sorted(count.items()))
    return census


def top_types():
    words = Counter()
    for length in (3, 4):
        for w in itertools.product(arrows, repeat=length):
            if sum(a[0] for a in w) % 5 != 2 or ordinary_degree(w) != 3:
                continue
            words["".join("+" if a[0] == 1 else "-" for a in w)] += 1
    return dict(sorted(words.items()))


census = supports()
total = sum((Counter(c) for c in census.values()), Counter())
assert total == {
    "switch": 160,
    "three_alternating_positive": 44,
    "two_identical_negative": 50,
    "other": 130,
}
assert top_types() == {"---": 2, "++-+": 8, "+++-": 8, "-+++": 4}
print(
    json.dumps(
        {
            "old_fifth_ext": census,
            "total": dict(total),
            "offset_two_third_types": top_types(),
            "universal_fourth_ext_generators": 300 - (160 + 44 + 50),
            "four_repaired_generators": 300 - (160 + 44),
            "original_generators": 300 - 160,
        },
        indent=2,
    )
)


def end_suffix(w):
    if len(w) == 4 and legal(w[1], w[2]) and legal(w[2], w[3]):
        return w[-3:]
    return w[-2:]


def capacity(d):
    suffixes = {
        end_suffix(w)
        for n in (3, 4)
        for w in itertools.product(arrows, repeat=n)
        if sum(a[0] for a in w) % 5 == d and ordinary_degree(w) == 3
    }
    return [
        sum(
            1
            for w in itertools.product(arrows, repeat=n)
            if sum(a[0] for a in w) % 5 == 0
            and ordinary_degree(w) == 5
            and (w[-3:] in suffixes or w[-2:] in suffixes)
        )
        for n in (5, 6, 7)
    ]


capacities = [capacity(d) for d in range(5)]
assert capacities == [
    [2, 160, 88],
    [4, 72, 64],
    [2, 148, 104],
    [4, 184, 112],
    [2, 136, 72],
]
