"""Specialize the normalized weight-eight cyclic first face over GF(256).

The five old sites are numbered 1 to 5 in the two incidence tables. On each
arc use the original ordinary sites first, then the private sites, then the
nine supplementary ordinary sites on an increasing arc. The last three
ordinary increasing sites replace a different combined right leaf by L'_c.
This last type has no scalar cut and contributes no row to this face.

Every operation coordinate receives a reproducible nonzero field value from
its seed and its index tuple. In particular all three z coordinates of a given
terminal source have the same coefficient (the source class is a linear
combination of y4,y5,y6,z4+z5+z6). Source coefficients, all product
coefficients and all uses of an extension coordinate are shared across words.
The combined terminal pure right-leaf coefficient and common private top
coefficient are one. The normalized signs are reduced modulo two.
"""

import json
import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import cache
from hashlib import sha256
from itertools import permutations, product


OLD = tuple(range(1, 6))
ARCS = tuple(permutations(OLD, 2))
LABELS = (4, 5, 6)
SCALAR = "1"
FIRST = ("q4", "q5")
Y = ("y4", "y5", "y6")
Z = ("z4", "z5", "z6")
THIRD = ("d4", "d5", "d6")
OLD_CUTS = (SCALAR,) + FIRST + Y + Z + THIRD
SINGLE_CUTS = (SCALAR, "s1")
DOUBLE_CUTS = (SCALAR, "s1", "s2", "s12")
DEGREE = {
    cut: degree
    for degree, cuts in enumerate(
        ((SCALAR,), FIRST + ("s1", "s2"), Y + Z + ("s12",), THIRD)
    )
    for cut in cuts
}

# Per private site, bit (k-1) of its mask retains the optional arrow to old k.
PRIVATE_EXITS = {
    (1, 2): (20, 0, 0),
    (1, 3): (26, 0, 0),
    (1, 4): (22, 0, 0),
    (1, 5): (10, 8, 0),
    (2, 1): (12, 0),
    (2, 3): (0, 0, 0),
    (2, 4): (1, 1, 0),
    (2, 5): (8, 8, 0),
    (3, 1): (8, 8),
    (3, 2): (0, 0),
    (3, 4): (2, 0, 0),
    (3, 5): (8, 8, 0),
    (4, 1): (4, 0),
    (4, 2): (21, 20),
    (4, 3): (0, 0),
    (4, 5): (5, 0, 0),
    (5, 1): (14, 8),
    (5, 2): (12, 0),
    (5, 3): (2, 0),
    (5, 4): (2, 0),
}
# Bit 4*a+b chooses ordinary increasing site a (0..9) and its opposite
# ordinary decreasing site b (0..3). Private sites are skipped in both lists.
# The asymmetric replacement between marked sites has zero scalar pair cut.
OPPOSITE_MASK = {
    (1, 2): 0xC404C43300,
    (1, 3): 0xF3150D1600,
    (1, 4): 0x217AD80402,
    (1, 5): 0x44600C8F10,
    (2, 3): 0x207708804D,
    (2, 4): 0x4086088709,
    (2, 5): 0x4C50261181,
    (3, 4): 0x2C30980480,
    (3, 5): 0x4380069100,
    (4, 5): 0x801024D030,
}


@dataclass(frozen=True)
class Satellite:
    tail: int
    head: int
    private: bool
    exits: int
    initial_copies: int
    terminal_sources: int
    terminal_leaves: tuple
    reverse_leaves: tuple


def graph():
    satellite, on, ordinary = {}, defaultdict(list), defaultdict(list)
    for arc in ARCS:
        i, j = arc
        base = 1 if i < j else 4
        extras = 9 if i < j else 0
        kinds = (
            ["original"] * base
            + ["private"] * len(PRIVATE_EXITS[arc])
            + ["extra"] * extras
        )
        for index, kind in enumerate(kinds):
            v = 6 + len(satellite)
            if kind == "private":
                site = Satellite(
                    i, j, True, PRIVATE_EXITS[arc][index - base], 2, 0, (), ()
                )
            else:
                ordinary_index = len(ordinary[arc])
                ordinary[arc].append(v)
                terminal = LABELS
                reverse = (4,) if i > j and index == 0 else (4, 5)
                if i < j and ordinary_index >= 7:
                    omitted = LABELS[ordinary_index % 3]
                    terminal = reverse = tuple(
                        label for label in LABELS if label != omitted
                    )
                initial = 3 if i > j or kind == "extra" else 0
                sources = 1 if i > j and 1 <= index <= 3 else 2
                site = Satellite(i, j, False, 0, initial, sources, terminal, reverse)
            satellite[v] = site
            on[arc].append(v)

    modified = set()
    for (i, j), mask in OPPOSITE_MASK.items():
        for a, v in enumerate(ordinary[i, j]):
            for b, w in enumerate(ordinary[j, i]):
                if mask & (1 << (4 * a + b)):
                    modified.add(frozenset((v, w)))
    assert len(satellite) == 190
    assert sum(s.exits.bit_count() for s in satellite.values()) == 38
    assert len(modified) == 115
    return satellite, on, modified


SATELLITE, ON, MODIFIED = graph()


@cache
def left_leaves(i, j):
    counts = (2, 2, 2) if i < j else (3, 4, 4) if (i, j) == (4, 2) else (4, 4, 3)
    return tuple((label, h) for label, n in zip(LABELS, counts) for h in range(n))


def reads_first(cut, label):
    # q6 = -q4-q5 before specialization.
    return cut in FIRST and (label == 6 or cut == f"q{label}")


def quotient(cut, label):
    if reads_first(cut, label):
        return "a"
    if cut == f"z{label}":
        return "c"
    return None


def leaf_left_extension(cut, label):
    if cut == f"y{label}":
        return "a"
    if cut == f"d{label}":
        return "c"
    return None


def right_leaf_faces(label, left, right, satellite=False):
    if right == f"z{label}":
        yield "pure", left, "p"
    if right == f"d{label}":
        yield "pure", left, "b"
    can_use_mixed = (left == "s1") if satellite else (left in FIRST)
    if can_use_mixed:
        if reads_first(right, label):
            yield "mixed", SCALAR, "p"
        if right == f"y{label}":
            yield "mixed", SCALAR, "b"


class Face:
    def __init__(self, seed):
        self.seed = seed

    @cache
    def value(self, *coordinate):
        # Stable over Python versions: only ASCII integers, strings and tuples.
        payload = repr((self.seed, coordinate)).encode("ascii")
        return 1 + int.from_bytes(sha256(payload).digest()[:8], "big") % 255

    @cache
    def product(self, i, middle, j, left, right):
        """Product at a scalar middle, followed by the two exterior maps."""
        output = []

        def put(kind, a=left, b=right):
            output.append((kind, a, b, self.value("product", i, middle, j, kind)))

        if i in OLD and j in OLD:
            copies = 2 if i == j else 4 if i < j else 3
            for h in range(copies):
                put(("P", h))
            if i != j:
                for label, h in left_leaves(i, j):
                    a = quotient(left, label)
                    if a is not None:
                        put(("L", label, h), a, right)
        elif i in SATELLITE and j in OLD:
            site = SATELLITE[i]
            if site.private and j == site.tail:
                for h in (1, 2):
                    if left == f"s{h}" or left == "s12":
                        put(("Q", h), "first" if left != "s12" else "second", right)
            elif site.private and site.exits & (1 << (j - 1)):
                put(("P", 0))
            elif not site.private and site.head != j:
                put(("P", 0))
        elif i in OLD and j in SATELLITE:
            site = SATELLITE[j]
            if i == site.head:
                labels = (4, 5) if site.private else site.reverse_leaves
                for label in labels:
                    a = quotient(left, label)
                    if a is not None and (not site.private or right != SCALAR):
                        put(
                            ("LK", label) if site.private else ("L", label, 0), a, right
                        )
            elif i != site.tail:
                put(("P", 0))
        elif frozenset((i, j)) not in MODIFIED:
            put(("P", 0))
        return tuple(output)

    @cache
    def extension(self, i, j, left, right):
        """Apply the two-extension on one lower and retain the residual cuts."""
        output = []

        def put(kind, a, b, *coordinate, unit=False):
            value = 1 if unit else self.value("extension", i, j, kind, *coordinate)
            output.append((kind, a, b, value))

        if i in OLD and j in OLD:
            for h in range(4 if i < j else 3):
                kind = ("P", h)
                if DEGREE[left] == 2:
                    put(kind, SCALAR, right, "left", left)
                if DEGREE[right] == 2:
                    put(kind, left, SCALAR, "right", right)
                if left in FIRST and right in FIRST:
                    put(kind, SCALAR, SCALAR, "mixed", left, right)
            for label in LABELS if i < j else (4,):
                for mode, a, b in right_leaf_faces(label, left, right):
                    direction = left if mode == "mixed" else "c"
                    put(("R", label), a, b, mode, direction)
            for label, h in left_leaves(i, j):
                if DEGREE[right] == 2:
                    a = quotient(left, label)
                    if a is not None:
                        put(("L", label, h), a, SCALAR, "pure", right)
                if right in FIRST:
                    a = leaf_left_extension(left, label)
                    if a is not None:
                        put(("L", label, h), a, SCALAR, "mixed", right)
        elif i in OLD:
            site = SATELLITE[j]
            for h in range(site.initial_copies):
                if left in Y:
                    put(("initial", h), SCALAR, right, "pure", left)
                if left in FIRST and right in ("s1", "s2"):
                    put(("initial", h), SCALAR, SCALAR, "mixed", left, right)
            if site.private and right == "s12":
                put(("common", 0), left, SCALAR, unit=True)
        else:
            site = SATELLITE[i]
            for label in site.terminal_leaves:
                for mode, a, b in right_leaf_faces(label, left, right, satellite=True):
                    put(("R", label), a, b, mode, unit=(mode == "pure"))
            if right in Y + Z:
                for h in range(site.terminal_sources):
                    put(("source", h), left, SCALAR, right if right in Y else "sum-z")
        return tuple(output)


def rotate(word, start):
    return word[start:] + word[:start]


def necklace(word):
    return min(rotate(word, start) for start in range(len(word)))


def word_groups():
    old_two = {necklace(w) for w in permutations(OLD, 2)}
    old_three = {necklace(w) for w in permutations(OLD, 3)}
    old_four = {
        necklace(w)
        for w in product(OLD, repeat=4)
        if all(w[i] != w[i - 1] for i in range(4))
    }
    satellite_three, satellite_four = set(), set()
    for v, site in SATELLITE.items():
        i, j = site.tail, site.head
        satellite_three.add((i, v, j))
        for k in (*OLD, *ON[j, i]):
            if k != i and k != j:
                satellite_four.add(necklace((i, v, j, k)))
    return (
        ("old2", old_two, 4),
        ("old3", old_three, 2),
        ("old4", old_four, 0),
        ("satellite3", satellite_three, 2),
        ("satellite4", satellite_four, 0),
    )


def cut_options(site, total):
    if total == 0:
        return (SCALAR,)
    if site in OLD:
        return OLD_CUTS
    return DOUBLE_CUTS if SATELLITE[site].private else SINGLE_CUTS


def column(word, cuts, face, rows):
    result, seen = {}, set()

    def add(target, value):
        row = rows.setdefault(target, len(rows))
        result[row] = result.get(row, 0) ^ value

    for offset in range(len(word)):
        w, c = rotate(word, offset), rotate(cuts, offset)
        if (w, c) in seen:
            continue
        # A repeated scalar period ijij has stabilizer of order 2. Its two
        # equal contributions have the SAME integral sign (even suspended
        # lowers), so dividing this column by 2 before reduction is valid.
        seen.add((w, c))
        if len(w) < 4:
            for kind, a, b, value in face.extension(w[0], w[1], c[0], c[1]):
                add((w, kind, (a, b) + c[2:]), value)
        if len(w) >= 3 and c[1] == SCALAR:
            for kind, a, b, value in face.product(w[0], w[1], w[2], c[0], c[2]):
                add(((w[0],) + w[2:], kind, (a, b) + c[3:]), value)
    return {row: value for row, value in result.items() if value}


def field_tables():
    def multiply(a, b):
        result = 0
        while b:
            if b & 1:
                result ^= a
            b >>= 1
            a = (a << 1) ^ (0x11B if a & 128 else 0)
        return result

    table = [bytes(multiply(a, b) for b in range(256)) for a in range(256)]
    inverse = [0] + [row.index(1) for row in table[1:]]
    return table, inverse


def exact_rank(columns):
    table, inverse = field_tables()
    frequencies = Counter(row for _, col in columns for row in col)
    order = {
        row: idx
        for idx, row in enumerate(
            sorted(frequencies, key=lambda r: (frequencies[r], r))
        )
    }
    pivots, ranks = {}, Counter()
    for group, col in columns:
        vector = {order[row]: value for row, value in col.items()}
        while vector:
            row = min(vector)
            lead = vector[row]
            if row not in pivots:
                scale = table[inverse[lead]]
                pivots[row] = {r: scale[v] for r, v in vector.items()}
                ranks[group] += 1
                break
            scale = table[lead]
            for r, value in pivots[row].items():
                entry = vector.get(r, 0) ^ scale[value]
                if entry:
                    vector[r] = entry
                else:
                    vector.pop(r, None)
    return ranks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()
    rows, columns, face = {}, [], Face(args.seed)
    for group, words, total in word_groups():
        for word in sorted(words):
            for cuts in product(*(cut_options(site, total) for site in word)):
                if sum(DEGREE[c] for c in cuts) == total:
                    columns.append((group, column(word, cuts, face, rows)))
    counts = Counter(group for group, _ in columns)
    expected = {
        "old2": 480,
        "old3": 600,
        "old4": 70,
        "satellite3": 4050,
        "satellite4": 1350,
    }
    assert counts == expected, counts
    ranks = exact_rank(columns)
    rank = sum(ranks.values())
    print(
        json.dumps(
            {
                "field": "GF(256)",
                "field_modulus_hex": "0x11b",
                "seed": args.seed,
                "dimensions": dict(counts),
                "rank_by_sector": dict(ranks),
                "encountered_rows": len(rows),
                "rank": rank,
            },
            indent=2,
        )
    )
    return int(rank != len(columns))


if __name__ == "__main__":
    raise SystemExit(main())
