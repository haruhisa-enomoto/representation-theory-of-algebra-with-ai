"""Doubled-line algebras with two-dimensional crossings, one nonzero loop action on each."""

from itertools import permutations, product
import json
from pathlib import Path

import numpy as np
import engine
from certify_endpoint_overlap_parameter import parameter_cover
from certify_residual_endpoint_tables import emit
from certify_small_leaf_blocks import (
    a, b, c, d, x, z, u, v, p, q, zero, build, classify, endpoint_quotient,
)
from certify_two_by_two_crossings import common_relations, factors
from certify_uniserial_projective_rows import arrows


def crossed_relations(same_leaf):
    forbidden = [p + q + p, q + p + q, p + z]
    forbidden.extend([z + q, z * 2, v * 2] if same_leaf else [q + x])
    return common_relations() + [zero(word) for word in forbidden]


def words_of(algebra):
    return {word for block in algebra.basis.values() for word in block if word[0] != "e"}


def forbidden_models():
    seeds = json.loads(Path(__file__).with_name("loopless_cover_seeds.json").read_text())
    arrow_index = {pair: i for i, pair in enumerate(arrows)}
    models = set()
    for maxima, _ in seeds["infinite"]:
        for permutation in permutations(range(3)):
            for reverse in (False, True):
                renamed = [[permutation[int(vertex)] for vertex in (m[::-1] if reverse else m)]
                           for m in maxima]
                pairs = [list(zip(path, path[1:])) for path in renamed]
                if all(pair in arrow_index for path in pairs for pair in path):
                    models.add(tuple(sorted(tuple(arrow_index[pair] for pair in path)
                                            for path in pairs)))
    return sorted(models)


def finite_languages():
    seeds = json.loads(Path(__file__).with_name("loopless_cover_seeds.json").read_text())
    languages = []
    for index, maxima in enumerate(seeds["finite"]):
        for perm in permutations("012"):
            for reverse in (False, True):
                paths = ["".join(perm[int(i)] for i in (w[::-1] if reverse else w)) for w in maxima]
                language = {w[i:j] for w in paths for i in range(len(w)) for j in range(i + 2, len(w) + 1)}
                languages.append(((index, perm, reverse), language))
    return languages


def finite_monomial_cuts(words, lowers, languages, label, relations):
    vertex_words = {word: str(arrows[word[0]][0]) + "".join(str(arrows[i][1]) for i in word)
                    for word in words}
    cuts = []
    for deleted in product(*lowers):
        remaining = {encoded for w, encoded in vertex_words.items()
                     if all(target not in factors([w]) for target in deleted)}
        witness = next((index for index, language in languages if remaining <= language), None)
        if witness is None:
            yield classify([label, "monomial cut", deleted],
                           relations + [zero(w) for w in deleted], "finite")
        else:
            cuts.append({"deleted": deleted, "upper": witness})
    if cuts:
        yield {"label": label, "monomial_upper_containments": cuts}


def common_arm_factors(word):
    # A degree-three initial relation can be separated by the number of x-arm arrows.
    return sum(i in (0, 1) for i in word)


def inversion(word):
    # Give b degree (1,0), d degree (0,1), and the other arrows degree zero.
    return sum(word[:index].count(3) for index, letter in enumerate(word) if letter == 1)


def endpoint(word):
    return arrows[word[0]][0], arrows[word[-1]][1]


def binomial(label, relations, left, right):
    assert endpoint(left) == endpoint(right) and sorted(left) == sorted(right)
    assert inversion(left) != inversion(right)
    return classify(label, relations + [[(1, left), (-1, right)]], "finite")


def single_lower(relations, words, maximal, label):
    lower_words = factors(maximal)
    # For each possible maximal coordinate hit, check all strictly shorter
    # initial terms and the extremal arm degree through that coordinate.
    binomials = set()
    for word in maximal:
        parallel = [path for path in words if endpoint(path) == endpoint(word)]
        assert len(word) in (3, 5)
        for length in (1, 3):
            if length < len(word) or length == len(word) == 3:
                short = [path for path in parallel if len(path) == length]
                assert set(short) <= lower_words
                assert len({common_arm_factors(path) for path in short}) == len(short)
        if len(word) == 5:
            quintics = [path for path in parallel if len(path) == 5]
            weights = [common_arm_factors(path) for path in quintics]
            weight = common_arm_factors(word)
            assert weight in (min(weights), max(weights))
            tied = [path for path in quintics if path != word and common_arm_factors(path) == weight]
            assert len(tied) <= 1
            if tied:
                binomials.add(tuple(sorted([word, tied[0]])))
    yield {"label": label, "unique_lower": maximal, "mixed_pairs": sorted(binomials)}
    for left, right in sorted(binomials):
        yield binomial([label, left, right], relations, left, right)


def two_socle_relations(relations, first, second):
    # Both pure paths are in the bimodule socle. Each nontrivial extension
    # of either mixed path is therefore zero in every member of the family.
    upper = build(relations)
    words = words_of(upper)
    pure_x, pure_z = a + u * 2, d + v * 2
    for word in (pure_x, pure_z):
        assert not any(word in factors([longer]) for longer in words if len(longer) > len(word))
    extensions = {w for w in words if len(w) == 6 and (first in factors([w]) or second in factors([w]))}
    base = build(relations + [zero(w) for w in sorted(extensions)] +
                 [[(1, first), (-1, pure_x)]])
    block = (arrows[second[-1]][1], arrows[second[0]][0])
    paths = base.basis[block]
    src = paths.index(second)
    dst = paths.index(pure_z)
    # Quotient the exact rational QPA table by second = t * pure_z.
    keep = {pair: [i for i in range(len(paths)) if pair != block or i != src]
            for pair, paths in base.basis.items()}
    dims = [[len(keep[i, j]) for j in range(3)] for i in range(3)]
    def fiber(parameter):
        algebra = engine.Algebra(3, dims, {})
        for (i, j, k), matrix in base.M.items():
            table = matrix[keep[i, j], :, :][:, keep[j, k], :].copy()
            if (i, k) == block:
                table[:, :, dst] += parameter * table[:, :, src]
            algebra.M[i, j, k] = table[:, :, keep[i, k]] % engine.PR
        return algebra
    record = parameter_cover(fiber(1), fiber(-1), fiber(0), trials=72)
    return {"label": ["socle relations", first, second], "dimension": sum(map(sum, dims)), **record}


def double_lower(relations, words, lowers):
    first = {a + u, a + v + u, d + v + u}
    second = {a + u + v, d + u + v, d + v}
    assert {frozenset(f) for f in lowers} == {frozenset(first), frozenset(second)}
    for arrow, pure in ((a, a + u * 2), (d, d + v * 2)):
        parallel = [w for w in words if endpoint(w) == endpoint(arrow)]
        for length in (1, 3):
            short = [w for w in parallel if len(w) == length]
            assert all(set(short) <= factors(lower) for lower in lowers)
            assert len({common_arm_factors(w) for w in short}) == len(short)
        mixed1, mixed2 = arrow + u + v, arrow + v + u
        assert {w for w in parallel if len(w) == 5} == {pure, mixed1, mixed2}
        yield binomial(["two lower models", arrow], relations, mixed1, mixed2)
    for first, second in ((a + u + v, d + v + u), (a + v + u, d + u + v)):
        yield two_socle_relations(relations, first, second)


def run():
    records = []
    models = forbidden_models()
    languages = finite_languages()
    all_vertices = {0, 1, 2}
    for same_leaf in (True, False):
        common = crossed_relations(same_leaf)
        base = build(common)
        for vertex in sorted(all_vertices):
            other = all_vertices - {vertex}
            for sources, targets in [({vertex}, other), (other, {vertex})]:
                relations = common + endpoint_quotient(base, sources, targets)
                algebra = build(relations)
                words = words_of(algebra)
                label = ["same leaf" if same_leaf else "opposite leaves", sorted(sources), sorted(targets)]
                lowers = [f for f in models if set(f) <= words]
                records.extend(finite_monomial_cuts(words, lowers, languages, label, relations))
                if len(lowers) == 2:
                    assert not same_leaf and targets == {0}
                    records.extend(double_lower(relations, words, lowers))
                elif len(lowers) == 1:
                    records.extend(single_lower(relations, words, lowers[0], label))
                else:
                    assert not lowers
                    records.append({"label": label, "no_forbidden_monomial_quotient": True})
    emit("doubled-line-pure-crossing-actions", records)


if __name__ == "__main__":
    run()
