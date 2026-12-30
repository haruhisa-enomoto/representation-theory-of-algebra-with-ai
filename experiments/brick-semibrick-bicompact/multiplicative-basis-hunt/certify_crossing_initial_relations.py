"""Complex quotients of the doubled line with one reverse loop chain."""

from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product
from math import gcd

from certify_intertwined_crossings import difference, support_cut
from certify_pure_crossing_actions import (
    endpoint, finite_languages, finite_monomial_cuts, inversion, words_of,
)
from certify_residual_endpoint_tables import emit
from certify_small_leaf_blocks import a, b, c, d, x, z, u, v, p, q, zero, build, classify
from certify_two_by_two_crossings import factors, lower_relations


def path_orders(words, blocks):
    degrees = {w: (w.count(1), w.count(3)) for w in words}
    orders = {}
    for i, j in product(range(-8, 9), repeat=2):
        if gcd(i, j) != 1:
            continue
        weight = {w: i * l + j * r for w, (l, r) in degrees.items()}
        if any(len({weight[w] for w in block}) != len({degrees[w] for w in block})
               for block in blocks.values()):
            continue
        for sign in (1, -1):
            key = {w: (weight[w], sign * inversion(w)) for w in words}
            if any(len({key[w] for w in block}) != len(block) for block in blocks.values()):
                continue
            ordering = tuple(tuple(sorted(block, key=key.__getitem__)) for block in blocks.values())
            orders.setdefault(ordering, ((i, j, sign), key))
    assert orders
    return list(orders.values())


def forced_words(rows, factors_of):
    # If a row has one term dividing all of its other terms, the ideal contains it.
    killed = set()
    while True:
        divisors = set()
        for row in rows:
            surviving = row - killed
            divisors.update(w for w in surviving if all(w in factors_of[t] for t in surviving))
        new = {w for w, factors_w in factors_of.items() if factors_w & divisors} - killed
        if not new:
            return killed
        killed.update(new)


def support_test(words, lower_sets):
    blocks = defaultdict(list)
    contexts = defaultdict(lambda: defaultdict(dict))
    for w in sorted(words):
        blocks[endpoint(w)].append(w)
        for h in range(len(w)):
            for j in range(h + 1, len(w) + 1):
                mid = w[h:j]
                contexts[endpoint(mid)][w[:h], w[j:]][mid] = w
    orders = path_orders(words, blocks)
    languages = [factors(group) for group in lower_sets]
    factors_of = {w: factors([w]) for w in words}
    all_orders = (1 << len(orders)) - 1

    @lru_cache(None)
    def signature(support):
        end = endpoint(support[0])
        rows = {frozenset(action[w] for w in support if w in action)
                for action in contexts[end].values()} - {frozenset()}
        killed = forced_words(rows, factors_of)
        rows = {row - killed for row in rows} - {frozenset()}
        masks = [0] * len(languages)
        for j, (_, key) in enumerate(orders):
            initial = killed | {max(row, key=key.__getitem__) for row in rows}
            for h, language in enumerate(languages):
                if initial & language:
                    masks[h] |= 1 << j
        return tuple(masks)

    choices = []
    for group in lower_sets:
        signatures = set()
        for w in group:
            parallel = blocks[endpoint(w)]
            for n in range(1, len(parallel) + 1):
                for support in combinations(parallel, n):
                    if w in support:
                        signatures.add(signature(support))
        choices.append(sorted(signatures))
    for selection in product(*choices):
        valid = all_orders
        for k in range(len(languages)):
            available = 0
            for sig in selection:
                available |= sig[k]
            valid &= available
        assert valid, (lower_sets, selection)
    return {"orders": [label for label, _ in orders], "supports_checked": signature.cache_info().currsize,
            "distinct_signatures": list(map(len, choices))}


def run():
    fork = (v + u + b, v + u + c, v + c)
    branch = (v + u + b, v * 2 + b)
    long_out = (v + u * 2 + b,)
    long_in = (d + u * 3,)
    for lower in (fork, branch, long_out):
        yield classify(["lower", lower], lower_relations(lower), "missing")
    # The corner on z,y in the factor language of dU³ is a scalar vertex
    # and a length-four regular spoke over the other vertex. Its orbit count is exact.
    assert {w for w in factors(long_in) if endpoint(w) == (2, 0)} == {d + u * i for i in range(4)}
    assert {w for w in factors(long_in) if endpoint(w) == (0, 0)} == {u * i for i in range(1, 4)}
    assert not any(endpoint(w) == (2, 2) for w in factors(long_in))

    common = [zero(w) for w in (x+p, p+z, p+q+p, q+p+q)]
    arm = common + [zero(w) for w in (q+x*3, x*4, u*4, z+q, z*2, v*2)]
    plane = common + [zero(w) for w in (z+q+x, z*2+q, q+x*2, x*3, z*3, u*3, v*3)]
    cases = {"arm": {(0, True): (fork, long_out), (0, False): (long_out, long_in),
                     (1, True): (long_out, long_in), (1, False): (long_out,), (2, True): (long_in,)},
             "plane": {(1, False): (branch,)}}
    finite = finite_languages()
    vertices = set(range(3))
    for name, rel in (("arm", arm), ("plane", plane)):
        model = build(rel)
        for vertex, top in product(range(3), (True, False)):
            source, target = {vertex}, vertices - {vertex}
            if not top:
                source, target = target, source
            label = [name, sorted(source), sorted(target)]
            cut = rel + support_cut(model, source, target)
            assert all(len(row) == 1 for row in cut)
            if any(row[0][1][0] == "e" or len(row[0][1]) == 1 for row in cut):
                assert name == "arm" and (vertex, top) == (2, False)
                yield {"label": label, "arrow_or_vertex_deleted": True}
                continue
            upper = build(cut)
            dims = [len(upper.basis[2, 1]), len(upper.basis[1, 2])]
            if dims != [1, 3]:
                assert min(dims) == 0 or max(dims) <= 2
                yield {"label": label, "cross_dimensions": dims}
                continue
            if (vertex, top) not in cases[name]:
                assert name == "plane" and (vertex == 0 or (vertex, top) == (2, True))
                continue
            words = words_of(upper)
            lower_sets = cases[name][vertex, top]
            assert all(factors(group) <= words for group in lower_sets)
            yield from finite_monomial_cuts(words, lower_sets, finite, label, cut)
            yield {"label": label, "dimension": upper.total_dim(), "lowers": lower_sets,
                   **support_test(words, lower_sets)}

    shifted = common + [zero(w) for w in (q+x*3, x*4, u*4, z*3, v*3)] + [difference(z+q, q+x*2)]
    model = build(shifted)
    for vertex in (1, 2):
        for top in (True, False):
            source, target = {vertex}, vertices - {vertex}
            if not top:
                source, target = target, source
            cut = shifted + support_cut(model, source, target)
            label = ["shifted", sorted(source), sorted(target)]
            if any(w[0] == "e" or len(w) == 1 for row in cut for _, w in row):
                yield {"label": label, "arrow_or_vertex_deleted": True}
                continue
            upper = build(cut)
            dims = [len(upper.basis[2, 1]), len(upper.basis[1, 2])]
            if dims == [1, 3]:
                yield classify(label, cut, "finite")
            else:
                assert min(dims) == 0 or max(dims) <= 2
                yield {"label": label, "cross_dimensions": dims}


if __name__ == "__main__":
    emit("doubled-line-initial-relations", list(run()))
