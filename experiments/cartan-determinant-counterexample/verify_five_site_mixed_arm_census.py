"""Upper bounds for old cyclic groups in degrees five and six on the pentagon."""

import json

from itertools import product


def supports_degree(signs, colors, degree):
    n = len(signs)
    bonds = []
    for j in range(n):
        k = (j + 1) % n
        bonds.append(signs[j] == 1 if signs[j] != signs[k] else colors[j] != colors[k])
    if all(bonds):
        return n == 10 and degree == 6
    cut = bonds.index(False)
    linear = bonds[cut + 1 :] + bonds[:cut]
    runs = [len(r) for r in "".join("1" if b else "0" for b in linear).split("0") if r]
    return (
        all(r % 3 != 1 for r in runs)
        and sum((r + 1) // 3 for r in runs) == n - degree - 1
    )


def physical_necklace(start, signs, colors):
    word = []
    site = start
    for sign, color in zip(signs, colors):
        word.append((site, sign, color))
        site = (site + sign) % 5
    assert site == start
    return min(tuple(word[j:] + word[:j]) for j in range(len(word)))


def count(n, degree):
    words = set()
    for signs in product((1, -1), repeat=n):
        if sum(signs) % 5:
            continue
        for colors in product((0, 1), repeat=n):
            if supports_degree(signs, colors, degree):
                words.update(physical_necklace(x, signs, colors) for x in range(5))
    return len(words)


if __name__ == "__main__":
    fifth = [count(n, 5) for n in range(6, 10)]
    sixth = [count(n, 6) for n in range(7, 11)]
    assert fifth == [0, 80, 1530, 480]
    assert sixth == [0, 100, 1920, 5362]
    adjacent = (67 + 7) * (2 + 45) * 2 * 2
    nonadjacent = (10 + 16) * 71 * 2 * 4
    print(
        json.dumps(
            dict(
                fifth_by_length=fifth,
                sixth_by_length=sixth,
                mixed_fourth_cycles=adjacent,
                fourth_lower_bound=adjacent - sum(fifth),
                mixed_fifth_cycles=nonadjacent,
                fifth_lower_bound=nonadjacent - sum(sixth),
            ),
            indent=2,
        )
    )
