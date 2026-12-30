"""One scalar crossing: the invertible transport and the five three-dimensional reverse blocks."""

from certify_residual_endpoint_tables import emit
from certify_small_leaf_blocks import b, c, x, z, u, v, p, q, zero, build, classify
from certify_intertwined_crossings import difference, graded_language, path_classes, support_cut
from certify_pure_crossing_actions import (
    binomial, endpoint, finite_languages, finite_monomial_cuts, single_lower, words_of,
)
from certify_two_by_two_crossings import factors


def surviving_triple(relations, chain):
    upper = build(relations)
    vertices = {0, 1, 2}
    maxima = (v + u + b, v + u + c, v + c)
    languages = finite_languages()
    for vertex in sorted(vertices):
        for sources, targets in [({vertex}, vertices-{vertex}), (vertices-{vertex}, {vertex})]:
            label = ["chain" if chain else "plane", sorted(sources), sorted(targets)]
            cut = relations + support_cut(upper, sources, targets)
            model = build(cut)
            dims = [len(model.basis[2, 1]), len(model.basis[1, 2])]
            if dims != [1, 3]:
                assert min(dims) == 0 or max(dims) <= 2
                yield {"label": label, "cross_dimensions": dims}
                continue
            if sources != {0}:
                yield classify(label, cut, "finite")
                continue
            lower_words = factors(maxima)
            assert all(all(w not in lower_words for _, w in rel) for rel in cut)
            if not chain:
                words = words_of(model)
                assert all(len(rel) == 1 for rel in cut)
                yield from finite_monomial_cuts(words, [maxima], languages, label, cut)
                yield from single_lower(cut, words, maxima, label)
                continue

            # The monomial ambient imposes two consequences of QPQ=QX²
            # instead of this binomial, making its list of paths finite.
            ambient = build([line for line in relations if len(line) == 1] +
                            [zero(q+p+q+x*3), zero((q+p)*2+q)])
            groups = path_classes(model, words_of(ambient))
            assert all(groups[w] == {w} for w in lower_words)
            x_rep, x_cut = graded_language(groups, 1)
            z_rep, z_cut = graded_language(groups, -1)
            for w in maxima:
                parallel = [path for path in groups if endpoint(path) == endpoint(w)]
                for length in (1, 3):
                    short = [x_rep[path] for path in parallel if len(path) == length]
                    assert set(short) <= lower_words
                    assert len({path.count(1) for path in short}) == len(short)
            assert {w for w in groups if len(w)==5 and endpoint(w)==endpoint(maxima[1])} == {maxima[1]}
            other = u + v + b
            quintics = {u*2 + b, other, maxima[0]}
            assert {w for w in groups if len(w)==5 and endpoint(w)==endpoint(maxima[0])} == quintics
            assert all(z_rep[w] == w for w in quintics)
            yield from finite_monomial_cuts(set(x_rep.values()), [maxima], languages, label, x_cut)
            yield classify([label, "z-heavy monomial"], z_cut + [zero(maxima[0])], "finite")
            yield binomial([label, "z-heavy binomial"], z_cut, maxima[0], other)


def run():
    transported = [zero(x + p), zero(p + z), difference(z + q, q + x),
                   difference(x * 2, p + q), difference(z * 2, q + p),
                   [(1, u * 2), (-1, u + v), (-1, v + u), (1, v * 2)]]
    yield classify("invertible polynomial transport", transported, "finite")
    common = [zero(w) for w in (x+p, p+z, p+q+p)]
    plane = common + [zero(w) for w in (z+q+p+q, q+p+q+x, z+q+x, z*2+q, q+x*2,
                                         x*3, z*3, u*3, v*3)]
    chain = common + [zero(w) for w in (q+x*3, x*4, u*4)]
    models = [
        ("independent loop products", plane + [zero(q+p+q)]),
        ("independent triple and loop", plane + [zero(z+q), zero(v*2), zero(z*2)]),
        ("one loop chain", chain + [zero(z+q), zero(q+p+q), zero(z*2), zero(v*2)]),
        ("shifted loop action", chain + [difference(z+q, q+x*2), zero(q+p+q), zero(z*3), zero(v*3)]),
        ("triple in the loop chain", chain + [zero(z+q), difference(q+p+q, q+x*2), zero(z*2), zero(v*2)]),
    ]
    for label, relations in models:
        algebra = build(relations)
        assert (len(algebra.basis[2, 1]), len(algebra.basis[1, 2])) == (1, 3)
        yield classify(label, relations, "missing")
        if label in ("independent triple and loop", "triple in the loop chain"):
            yield from surviving_triple(relations, chain=(label == "triple in the loop chain"))


if __name__ == "__main__":
    emit("doubled-line-one-dimensional-crossing-transport", list(run()))
