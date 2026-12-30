"""The doubled-line quotients with one short crossing and ZQ=QX²."""

from certify_intertwined_crossings import (
    cover_off, difference, graded_language, path_classes, quotient_fibers, socle, support_cut,
)
from certify_pure_crossing_actions import endpoint, inversion, words_of
from certify_residual_endpoint_tables import emit
from certify_small_leaf_blocks import a, b, c, d, x, z, u, v, p, q, zero, build, classify
from certify_two_by_two_crossings import factors, lower_relations


def factor_quotient(relations, ambient_words, maxima, dimension, expected_socle):
    algebra = build(relations)
    groups = path_classes(algebra, ambient_words)
    by_word = {w: basis for basis, group in groups.items() for w in group}
    keep = {by_word[w] for w in maxima}
    while True:
        below = {by_word[w] for basis in keep for w in factors(groups[basis])}
        if keep == below:
            break
        keep = below
    extra = [zero(w) for w in sorted(set(groups) - keep)]
    cut = relations + extra
    low = build(cut)
    assert low.total_dim() == dimension and words_of(low) == keep
    assert socle(low) == expected_socle
    return classify(["bimodule socle", dimension], cut, "missing")


def weight(w):
    return w.count(1) + 2 * w.count(3)


def layers(algebra, block):
    result = {}
    for w in algebra.basis[block]:
        result.setdefault(weight(w), set()).add(w)
    return result


def run():
    monomial = [zero(w) for w in (x+p, p+z, p+q+p, q+p+q, q+x*3, x*4, u*4, z*3, v*3)]
    ambient = words_of(build(monomial))
    shifted = monomial + [difference(z+q, q+x*2)]
    algebra = build(shifted)
    top = shifted + support_cut(algebra, {0}, {1, 2})
    soc = shifted + support_cut(algebra, {1, 2}, {0})
    top_alg, soc_alg = build(top), build(soc)
    fork = (v+u+b, v+u+c, v+c)
    assert all(all(w not in factors(fork) for _, w in line) for line in top)
    yield classify("top lower", lower_relations(fork), "missing")
    assert layers(top_alg, (1, 0)) == {
        1: {b}, 2: {u+b}, 3: {v+b,u*2+b}, 4: {v+u+b,u+v+b,u*3+b},
        5: {v*2+b,u+v+u+b}}
    assert layers(top_alg, (2, 0)) == {0:{c}, 1:{u+c}, 2:{v+c}, 3:{v+u+c}, 4:{v*2+c}}
    for w in (v+u+c, v+c):
        yield classify(["top", w], top + [zero(w)], "finite")
    groups = path_classes(top_alg, ambient)
    reps, cut = graded_language(groups, -1)
    for w in (v+b,u*2+b,v+u+b,u+v+b,u*3+b):
        assert reps[w] == w
    assert inversion(v+u+b) != inversion(u+v+b)
    for w in (v+b, v+u+b):
        yield classify(["top, x count minimized in the relation", w], cut+[zero(w)], "finite")

    diff_d = [(-1,d+v),(1,d+u*2)]
    socle33 = {(0,1): [zero(a+v+u),zero(a+u*3)],
               (0,2): [diff_d,zero(d+v+u)]}
    yield factor_quotient(soc, ambient, [a+u*3,a+v+u,d+v+u], 33, socle33)
    assert layers(soc_alg, (0, 1)) == {0:{a}, 1:{a+u}, 2:{a+v,a+u*2},
                                       3:{a+v+u,a+u*3}, 4:{a+v+u*2}}
    assert layers(soc_alg, (0, 2)) == {2:{d}, 3:{d+u}, 4:{d+v,d+u*2},
                                       5:{d+u+v,d+v+u}, 6:{d+v*2}}
    yield classify("socle, equal short products", soc+[difference(d+u*2,d+v)], "finite")
    for w in (a+u*3, a+v+u):
        yield classify(["socle, coordinate",w], soc+[zero(w)], "finite")
    groups = path_classes(soc_alg, ambient)
    reps, cut = graded_language(groups, 1)
    assert reps[d+v+u] == d+v+u and reps[d+u+v] == d+u+v
    assert inversion(d+v+u) != inversion(d+u+v)
    yield classify("socle, initial dVU", cut+[zero(d+v+u)], "finite")

    left, right = a+u*3, a+v+u
    assert zero(left) in socle(soc_alg)[0,1]
    extensions = [w for w in words_of(soc_alg) if len(w) == len(right)+1 and right in factors([w])]
    all_paths = {w for group in groups.values() for w in group}
    for w in all_paths:
        if len(w) == len(right)+1 and right in factors([w]):
            assert w in extensions
    base = build(soc+[zero(w) for w in extensions])
    assert base.total_dim() == 43
    fiber = quotient_fibers(base,left,right)
    yield {"label": "aU³ = t aVU", "center": 2, "excluded": [0, 1],
           **cover_off(fiber, 2, (0,1))}

    resonant = soc + [difference(v+b,u*2+b)]
    model = build(resonant)
    assert model.total_dim() == 37
    groups = path_classes(model, ambient)
    assert set.union(*(g for g in groups.values() if a+v+u in g)) == {a+v+u,a+u*3}
    socle29 = {(0,1):[zero(a+v+u)], (0,2):[diff_d,zero(d+v+u)]}
    yield factor_quotient(resonant, ambient, [a+v+u,d+v+u], 29, socle29)
    assert layers(model,(0,1)) == {0:{a},1:{a+u},2:{a+v,a+u*2},3:{a+v+u}}


if __name__ == "__main__":
    emit("doubled-line-shifted-reverse-action", list(run()))
