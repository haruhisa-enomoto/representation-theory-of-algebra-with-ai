"""All-field two-sided radical annihilators in the repaired two-leaf corner."""

from collections import Counter, defaultdict
from functools import cache
from itertools import product
import json

RUNS = (
    "30:2 31:2 21:2 02:1 10:2 21:2 02:1 13:2 31:1 01:2 03:2 "
    "30:2 20:4 23:4 31:1 03:2 32:1 12:2 13:2 03:1 13:1"
)
ARROWS = [
    tuple(map(int, ij))
    for token in RUNS.split()
    for ij, n in [token.split(":")]
    for _ in range(int(n))
]
RULES = {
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
    (25, 19): (9, 12, 19),
    (25, 20): (9, 12, 20),
    (26, 19): (10, 13, 19),
    (26, 20): (10, 13, 20),
}


@cache
def reduced(word):
    for i, pair in enumerate(zip(word, word[1:])):
        if pair[0] > pair[1]:
            replacement = RULES.get(pair)
            return (
                None
                if replacement is None
                else reduced(word[:i] + replacement + word[i + 2 :])
            )
    return word


def radical_words():
    words = defaultdict(set)
    for i in range(4):
        words[i, i].add(())
    for a, (i, j) in enumerate(ARROWS):
        for t in range(4):
            words[t, j].update(w + (a,) for w in words[t, i])
    return {(i, j): sorted(words[i, j] - {()}) for i, j in product(range(2), repeat=2)}


def report():
    blocks = radical_words()
    result = {}
    for (i, j), basis in blocks.items():
        rows = []
        for w in basis:
            left = {
                (0, x, y)
                for h in range(2)
                for x in blocks[h, i]
                if (y := reduced(x + w))
            }
            right = {
                (1, x, y)
                for h in range(2)
                for x in blocks[j, h]
                if (y := reduced(w + x))
            }
            rows.append(left | right)
        multiplicity = Counter(coord for row in rows for coord in row)
        live = [w for w, row in zip(basis, rows) if row]
        without_private = [
            w
            for w, row in zip(basis, rows)
            if row and not any(multiplicity[c] == 1 for c in row)
        ]
        # Each private coordinate reads just the coefficient of its own word.
        # At most one live row is left after the private pivots; it is nonzero.
        assert without_private == ([(7, 15)] if (i, j) == (1, 1) else [])
        through = [
            {z for x in blocks[i, h] for y in blocks[h, j] if (z := reduced(x + y))}
            for h in range(2)
        ]
        result[f"{i}{j}"] = {
            "radical": len(basis),
            "action_rank": len(live),
            "two_sided_annihilator": len(basis) - len(live),
            "without_private_coordinate": without_private,
            "product_rank_by_middle": [len(row) for row in through],
            "radical_square": len(through[0] | through[1]),
        }
    assert [r["action_rank"] for r in result.values()] == [10, 11, 10, 12]
    assert [r["radical_square"] for r in result.values()] == [15, 18, 16, 16]
    return result


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
