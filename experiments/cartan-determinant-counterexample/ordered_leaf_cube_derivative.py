"""First derivatives of leaf-0 radical triples at the 39-rule smooth law."""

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
    for block in RUNS.split()
    for ij, n in [block.split(":")]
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
}

RULES.update({(25, s): (9, 12, s) for s in (19, 20)})
RULES.update({(26, s): (10, 13, s) for s in (19, 20)})


def check():
    by = defaultdict(set)
    for i in range(4):
        by[i, i].add(())
    for a, (source, target) in enumerate(ARROWS):
        for i in range(4):
            by[i, target].update(p + (a,) for p in by[i, source])
    descents = [
        (a, b) for a in range(39) for b in range(a) if ARROWS[a][1] == ARROWS[b][0]
    ]
    outputs = {(a, b): by[ARROWS[a][0], ARROWS[b][1]] - {()} for a, b in descents}

    @cache
    def first(word):
        return next((i for i, (a, b) in enumerate(zip(word, word[1:])) if a > b), None)

    @cache
    def normal(word):
        i = first(word)
        if i is None:
            return word
        replacement = RULES.get(word[i : i + 2])
        if replacement is None:
            return None
        return normal(word[:i] + replacement + word[i + 2 :])

    @cache
    def substitute(left, r, right):
        result = []
        for z in outputs[r]:
            out = normal(left + z + right)
            if out is not None:
                result.append((out, (r, z)))
        return result

    def derivative(word, first_selection=None):
        # Return each unit coefficient in the first-order normal evaluation.
        result = Counter()
        while True:
            i = first(word) if first_selection is None else first_selection
            first_selection = None
            if i is None:
                return result
            r = word[i : i + 2]
            a, b = normal(word[:i]), normal(word[i + 2 :])
            if a is not None and b is not None:
                result.update(substitute(a, r, b))
            z = RULES.get(r)
            if z is None:
                return result
            word = word[:i] + z + word[i + 2 :]

    C = by[0, 0] - {()}
    nonzero = {}
    for x, y, z in product(sorted(C), repeat=3):
        assert normal(x + y + z) is None
        row = derivative(x + y + z)
        if row:
            nonzero[x, y, z] = row
    expected = {}
    for h, u in ((17, 25), (18, 26)):
        for s in (19, 20):
            for j, k, l in ((17, 9, 12), (18, 10, 13)):
                for t in (19, 20):
                    variable = ((u, s), (21,))
                    expected[((6, 21), (h, s), (j, t))] = Counter(
                        {((6, k, l, t), variable): 1}
                    )
    assert nonzero == expected
    for u, s in product((25, 26), (19, 20)):
        word = (u, s, 17)
        difference = derivative(word, 0)
        difference.subtract(derivative(word, 1))
        component = {var: c for (z, var), c in difference.items() if z == (25,) and c}
        assert component == {((u, s), (21,)): 1}
    return dict(
        normal_basis=sum(map(len, by.values())),
        descending_rules=len(descents),
        formal_coefficients=sum(map(len, outputs.values())),
        leaf0_triples=len(C) ** 3,
        unconstrained_nonzero_triples=len(nonzero),
        unconstrained_nonzero_entries=sum(map(len, nonzero.values())),
        remaining_parameters=4,
        unit_diamond_constraints=4,
        tangent_cube_rank=0,
    )


@cache
def blocked(word):
    for i, (x, y) in enumerate(zip(word, word[1:])):
        if x > y:
            if (x, y) not in OLD:
                return (x, y), (word[:i], word[i + 2 :])
            return blocked(word[:i] + OLD[x, y] + word[i + 2 :])
    return None, word


OLD = RULES


def check_single_rule():
    by = defaultdict(set)
    for i in range(4):
        by[i, i].add(())
    for a, (s, t) in enumerate(ARROWS):
        for i in range(4):
            by[i, t].update(w + (a,) for w in by[i, s])
    leaves = by[0, 0] - {()}
    contexts = defaultdict(set)
    for x, y, z in product(leaves, repeat=3):
        slot, outer = blocked(x + y + z)
        assert slot is not None
        contexts[slot].add(outer)
    tested_contexts = tests = 0
    for slot, outer_words in contexts.items():
        viable = set()
        for left, right in outer_words:
            lb, lv = blocked(left)
            rb, rv = blocked(right)
            if (lb is not None and lb != slot) or (rb is not None and rb != slot):
                continue
            viable.add((left if lb else lv, right if rb else rv))
        tested_contexts += len(viable)
        a, b = slot
        for left, right in viable:
            for z in by[ARROWS[a][0], ARROWS[b][1]] - {()}:
                tests += 1
                second, _ = blocked(left + z + right)
                assert second is not None and second != slot
    assert (len(leaves), len(contexts), tested_contexts, tests) == (20, 24, 976, 388304)
    return dict(
        triples=len(leaves) ** 3,
        first_slots=len(contexts),
        surviving_contexts=tested_contexts,
        substitution_tests=tests,
    )


if __name__ == "__main__":
    print(
        json.dumps(
            {"universal_tangent": check(), "single_rule": check_single_rule()}, indent=2
        )
    )
