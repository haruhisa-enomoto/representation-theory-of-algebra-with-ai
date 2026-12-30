"""Certify the characteristic-zero doubled-line tables with a surviving triple crossing."""

from itertools import product

from certify_residual_endpoint_tables import emit
from certify_small_leaf_blocks import (
    a, b, c, d, x, z, u, v, p, q, zero, build, classify, endpoint_quotient,
)
from certify_uniserial_projective_rows import arrows


def factors(words):
    return {word[start:end] for word in words for start in range(len(word))
            for end in range(start + 1, len(word) + 1)}


def common_relations():
    # X,Z,P,Q generate the two-leaf corner. A second endpoint radical
    # action kills either two-dimensional crossed block.
    letters = (x, z, p, q)
    allowed = {p, x + p, p + z, p + q + p, q, q + x, z + q, q + p + q}
    bad = {x * 3, z * 3, u * 3, v * 3}
    for length in range(1, 6):
        for sequence in product(letters, repeat=length):
            word = sum(sequence, ())
            if any(arrows[i][1] != arrows[j][0] for i, j in zip(word, word[1:])):
                continue
            if arrows[word[0]][0] != arrows[word[-1]][1] and word not in allowed:
                bad.add(word)
    return [zero(word) for word in sorted(bad)
            if not (factors([word]) - {word}) & bad]


def lower_relations(maximal):
    words = factors(maximal)
    extensions = {word + (i,) for word in words for i in range(4)
                  if arrows[word[-1]][1] == arrows[i][0]}
    return [zero(word) for word in sorted(extensions - words) if word[1:] in words]


def both_triples():
    relations = common_relations() + [zero(x + p), zero(p + z)]
    reverse = q + p + q
    for first, second in product((0, 1), repeat=2):
        extra = [([(1, word), (-1, reverse)] if coefficient else zero(word))
                 for word, coefficient in [(q + x, first), (z + q, second)]]
        yield classify(["two triple crossings", first, second], relations + extra, "finite")


def one_triple():
    relations = common_relations() + [zero(x + p), zero(p + z), zero(q + p + q)]
    yield classify("both reverse products nonzero",
                   relations + [[(1, q + x), (-1, z + q)]], "finite")
    pure = relations + [zero(z + q), zero(z * 2), zero(v * 2)]
    upper = build(pure)
    vertices = {0, 1, 2}
    for vertex in sorted(vertices):
        other = vertices - {vertex}
        for sources, targets in [({vertex}, other), (other, {vertex})]:
            cut = pure + endpoint_quotient(upper, sources, targets)
            block = build(cut)
            label = [sorted(sources), sorted(targets)]
            hs = [len(block.basis[2, 1]), len(block.basis[1, 2])]
            if sum(hs) <= 3:
                yield {"label": label, "dimension": block.total_dim(), "cross_dimensions": hs}
            elif sources == {0}:
                residual = cut
            else:
                yield classify(label, cut, "finite")
    remaining = build(residual)
    assert set(remaining.basis[1, 0]) == {
        b, u + b, v + b, u * 2 + b, u + v + b, v + u + b, u + v + u + b,
    }
    assert set(remaining.basis[2, 0]) == {c, u + c, v + c, v + u + c, u + v + u + c}
    # These equalities use the displayed monomial upper, so membership in
    # its QPA path basis is the nonvanishing test.
    for path in (x * 2 + a, u + v + c, u * 2 + c, v * 2):
        assert path not in remaining.basis[arrows[path[-1]][1], arrows[path[0]][0]]
    for coefficient in (0, 1):
        line = [(1, v + c)]
        if coefficient:
            line.append((1, u + v + u + c))
        yield classify(["relation on Vc", coefficient], residual + [line], "finite")
    maximal = (v + u + b, v + u + c, v + c)
    lower = lower_relations(maximal)
    algebra = build(lower)
    assert {w for ws in algebra.basis.values() for w in ws if w[0] != "e"} == factors(maximal)
    result = classify("three maximal paths", lower, "missing")
    assert tuple(result["weight"]) == (-2, 2, 1)
    yield result


if __name__ == "__main__":
    zero_products = [zero(path) for path in
                     (x + p, p + z, q + x, z + q, u * 2, x * 2, v * 2, z * 2, u + v, v + u)]
    base = classify("endpoint radicals kill both crossing spaces", zero_products, "finite")
    assert base["max_brick_length"] == 7
    emit("doubled-line-two-by-two-return-paths", [base, *both_triples(), *one_triple()])
