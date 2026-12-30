"""Integral second-order contact of all leaf radical triples."""

from collections import Counter, defaultdict
from functools import cache, lru_cache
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


by = defaultdict(set)
for i in range(4):
    by[i, i].add(())
for a, (s, t) in enumerate(ARROWS):
    for i in range(4):
        by[i, t].update(w + (a,) for w in by[i, s])


@cache
def first(w):
    return next((i for i, (a, b) in enumerate(zip(w, w[1:])) if a > b), None)


@cache
def normal(w):
    i = first(w)
    if i is None:
        return w
    z = RULES.get(w[i : i + 2])
    return normal(w[:i] + z + w[i + 2 :]) if z is not None else None


def scan(w, first_step=None):
    while True:
        i = first(w) if first_step is None else first_step
        first_step = None
        if i is None:
            return
        left, r, right = w[:i], w[i : i + 2], w[i + 2 :]
        yield left, r, right
        if r not in RULES:
            return
        w = left + RULES[r] + right


@cache
def activated(left, r, right):
    return [
        (out, (r, z))
        for z in sorted(by[ARROWS[r[0]][0], ARROWS[r[1]][1]] - {()})
        if (out := normal(left + z + right)) is not None
    ]


def first_order(w, first_step=None):
    for left, r, right in scan(w, first_step):
        x, y = normal(left), normal(right)
        if x is not None and y is not None:
            yield from activated(x, r, y)


def clean(rows):
    return {
        o: {v: n for v, n in row.items() if n}
        for o, row in rows.items()
        if any(row.values())
    }


def constrained_tangent():
    pivots = {}
    equations = overlaps = 0
    for a in range(39):
        for b in range(a):
            for c in range(b):
                if ARROWS[a][1] != ARROWS[b][0] or ARROWS[b][1] != ARROWS[c][0]:
                    continue
                overlaps += 1
                w = (a, b, c)
                equations_here = defaultdict(Counter)
                for i, sign in ((0, 1), (1, -1)):
                    for out, var in first_order(w, i):
                        equations_here[out][var] += sign
                for _, row in sorted(clean(equations_here).items()):
                    equations += 1
                    while row:
                        v = min(row)
                        n = row[v]
                        if v not in pivots:
                            assert abs(n) == 1
                            pivots[v] = {k: n * u for k, u in row.items()}
                            break
                        p = pivots[v]
                        row = {
                            k: u
                            for k in row.keys() | p.keys()
                            if (u := row.get(k, 0) - n * p.get(k, 0))
                        }
    forms = {}
    for v in sorted(pivots, reverse=True):
        row = Counter()
        for k, n in pivots[v].items():
            if k != v:
                for f, m in forms.get(k, {k: 1}).items():
                    row[f] -= n * m
        forms[v] = {k: n for k, n in row.items() if n}
    return forms, overlaps, equations


def verify():
    forms, overlaps, equation_count = constrained_tangent()
    leaves = sorted(by[0, 0] - {()})
    active_left = (6, 21)
    pairs = list(product(leaves, repeat=2))
    base = {(x, y): normal(x + y) for x, y in pairs}
    assert {x for (x, y), o in base.items() if o} == {active_left}
    socle = {o for o in base.values() if o}
    assert len(socle) == 4

    @lru_cache(maxsize=32768)
    def linear(word):
        out = defaultdict(Counter)
        for z, var in first_order(word):
            out[z].update(forms.get(var, {var: 1}))
        return clean(out)

    def multiply_forms(result, a, b):
        for i, u in a.items():
            for j, v in b.items():
                result[tuple(sorted((i, j)))] += u * v

    def quadratic(word, first=None, required=None):
        out = defaultdict(Counter)
        for l, r, h in scan(word, first):
            for z in by[ARROWS[r[0]][0], ARROWS[r[1]][1]] - {()}:
                expr = forms.get((r, z), {(r, z): 1})
                if not expr:
                    continue
                for w, row in linear(l + z + h).items():
                    if required is None or w == required:
                        multiply_forms(out[w], expr, row)
        return clean(out)

    def free_linear_pair(x, y):
        out = defaultdict(Counter)
        for v, var in first_order(x + y):
            out[v][var] += 1
        return clean(out)

    D = {(x, y): free_linear_pair(x, y) for x, y in pairs}
    L = {(x, y): linear(x + y) for x, y in pairs}
    Q = {
        (x, y): quadratic(x + y, required=None if x in socle else active_left)
        for x, y in pairs
    }
    fixes = {}
    for u, s in product((25, 26), (19, 20)):
        word = (u, s, 17)
        delta = Counter(quadratic(word, 1, (25,)).get((25,), {}))
        delta.subtract(quadratic(word, 0, (25,)).get((25,), {}))
        fixes[u, s] = delta

    raw_triples = total_raw = after = direct_comparisons = free_nonzero = 0
    order_two_contacts = []
    raw_by_output = Counter()
    for x, y, z in product(leaves, repeat=3):
        p = base[x, y]
        val = defaultdict(Counter)
        if p:
            for v, row in Q[p, z].items():
                val[v].update(row)
        for w, e in L[x, y].items():
            for v, f in L[w, z].items():
                multiply_forms(val[v], e, f)
        v = base[active_left, z]
        if v:
            val[v].update(Q[x, y].get(active_left, {}))
        raw = clean(val)
        if raw:
            raw_triples += 1
            total_raw += sum(len(row) for row in raw.values())
            raw_by_output.update(raw.keys())
        first_contact = (
            x == active_left
            and len(y) == len(z) == 2
            and y[0] in (17, 18)
            and z[0] in (17, 18)
            and y[1] in (19, 20)
            and z[1] in (19, 20)
        )
        pencil_case = all(
            len(w) == 2 and w[0] == 6 and w[1] in (22, 23, 24) for w in (x, y, z)
        )
        if first_contact or pencil_case:
            assert raw == quadratic(x + y + z)
            direct_comparisons += 1
        free = defaultdict(Counter)
        if p:
            for o, row in D[p, z].items():
                free[o].update(row)
        if v:
            free[v].update(D[x, y].get(active_left, {}))
        actual_free = clean(free)
        if actual_free:
            free_nonzero += 1
        if first_contact:
            u = 25 if y[0] == 17 else 26
            o = (6, 9, 12, z[1]) if z[0] == 17 else (6, 10, 13, z[1])
            assert actual_free == {o: {((u, y[1]), (21,)): 1}}
            val[o].update(fixes[u, y[1]])
        else:
            assert not actual_free
        corrected = clean(val)
        if corrected:
            after += 1
            if after <= 10:
                order_two_contacts.append(
                    [
                        x,
                        y,
                        z,
                        [
                            [v, len(row), list(row.items())[:1]]
                            for v, row in corrected.items()
                        ],
                    ]
                )
    assert (free_nonzero, direct_comparisons, raw_triples, total_raw, after) == (
        16,
        43,
        16,
        48,
        0,
    )
    return dict(
        independent_direct_checks=direct_comparisons,
        nonzero_free_beta_triples=free_nonzero,
        overlaps=overlaps,
        equations=equation_count,
        unit_pivots=len(forms),
        pairs=len(pairs),
        nonzero_linear_pair_arrays=sum(bool(row) for row in L.values()),
        fully_retained_quadratic_pair_arrays=sum(x in socle for x, y in pairs),
        triples=len(leaves) ** 3,
        nonzero_triples_before_overlap_correction=raw_triples,
        raw_monomials_over_all_rows=total_raw,
        nonzero_triples_after_overlap_correction=after,
        first_survivors=order_two_contacts,
    )


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
