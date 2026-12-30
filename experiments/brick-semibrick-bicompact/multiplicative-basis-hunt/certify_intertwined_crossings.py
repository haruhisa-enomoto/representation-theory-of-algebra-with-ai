"""Characteristic-zero certificates for proportional loop actions on doubled-line crossings."""

import argparse
from collections import defaultdict
from math import lcm

import numpy as np
import sympy as sp
import engine
import qpa_bridge
from certify_endpoint_overlap_parameter import parameter_cover
from certify_residual_endpoint_tables import emit
from certify_small_leaf_blocks import (
    a, b, c, d, x, z, u, v, p, q, zero, build, classify,
)
from certify_two_by_two_crossings import common_relations, factors, lower_relations
from certify_pure_crossing_actions import (
    binomial, endpoint, finite_languages, finite_monomial_cuts, words_of,
)
from certify_uniserial_projective_rows import arrows


def difference(left, right):
    return [(1, left), (-1, right)]


def common():
    return common_relations() + [zero(p + q + p), zero(q + p + q)]


def integral(table):
    # All input structure constants have first been compared to exact QPA over Q.
    return np.where(table > engine.PR // 2, table - engine.PR, table)


def kernel_relations(rows, paths):
    matrix = sp.Matrix(np.vstack(rows).tolist())
    relations = []
    for vector in matrix.nullspace():
        denominator = lcm(*(int(t.q) for t in vector))
        relations.append([(int(denominator * t), w) for t, w in zip(vector, paths) if t])
    return relations


def support_cut(algebra, sources, targets):
    extra = []
    for (i, j), words in algebra.basis.items():
        rows = []
        for source in sources:
            for target in targets:
                left = integral(algebra.M[i, j, source])
                right = integral(algebra.M[target, i, source])
                for first in range(left.shape[1]):
                    for last in range(right.shape[0]):
                        rows.append((left[:, first, :] @ right[last]).T)
        extra.extend(kernel_relations(rows, words))
    return extra


def socle(algebra):
    spaces = {}
    for (i, j), words in algebra.basis.items():
        rows = []
        for h, (source, target) in enumerate(arrows):
            arrow = algebra.basis[target, source].index((h,))
            if source == i:
                rows.append(integral(algebra.M[target, i, j][arrow]).T)
            if target == j:
                rows.append(integral(algebra.M[i, j, source][:, arrow, :]).T)
        vectors = kernel_relations(rows, words)
        if vectors:
            spaces[i, j] = vectors
    return spaces


def quotient_fibers(algebra, left, right):
    # Kill the socle line left - t*right in its QPA path block.
    source, target = endpoint(left)
    block = target, source
    assert endpoint(right) == (source, target)
    soc = socle(algebra)[block]
    assert zero(left) in soc and zero(right) in soc
    paths = algebra.basis[block]
    src, dst = paths.index(left), paths.index(right)
    keep = {pair: [i for i in range(len(basis)) if pair != block or i != src]
            for pair, basis in algebra.basis.items()}
    dims = [[len(keep[i, j]) for j in range(3)] for i in range(3)]
    def fiber(t):
        result = engine.Algebra(3, dims, {})
        for (i, j, k), matrix in algebra.M.items():
            data = matrix[keep[i, j], :, :][:, keep[j, k], :].copy()
            if (i, k) == block:
                data[:, :, dst] += t * data[:, :, src]
            result.M[i, j, k] = data[:, :, keep[i, k]] % engine.PR
        return result
    return fiber


def cover_off(fiber, center, excluded, *, regular_center=False):
    return parameter_cover(fiber(center + 1), fiber(center - 1), fiber(center),
                           trials=48, excluded=tuple(t-center for t in excluded),
                           stop_at_excluded=True, regular_center=regular_center)


def equal_actions():
    relations = common() + [difference(x + p, p + z), difference(z + q, q + x),
                            difference(x * 2, p + q), difference(z * 2, q + p),
                            [(1, u * 2), (-1, u + v), (-1, v + u), (1, v * 2)]]
    upper = build(relations)
    assert upper.total_dim() == 38
    leaf = relations + support_cut(upper, {1}, {0, 2})
    yield classify("single leaf top", leaf, "finite")
    residual = relations + support_cut(upper, {0}, {1, 2})
    model = build(residual)
    assert model.total_dim() == 29
    presentation = [difference(a + u, a + v), difference(d + u, d + v),
                    zero(a + u * 2), zero(d + u * 2)]
    short = build(presentation)
    assert model.basis == short.basis
    assert all(np.array_equal(matrix, short.M[key]) for key, matrix in model.M.items())
    left, right = v + u + b, u * 2 + b
    assert socle(model) == {(1, 0): [zero(right), zero(left)],
                            (2, 0): [zero(u * 2 + c), zero(v + u + c)]}
    yield classify("single hub top", residual, "missing")
    for word in (left, right):
        yield classify(["socle coordinate", word], residual + [zero(word)], "finite")
    fiber = quotient_fibers(model, left, right)
    yield {"label": "nonzero ratio in a socle line", "dimension": 28, "center": 1,
           "excluded": [0], **cover_off(fiber, 1, (0,))}


def parameter_actions():
    ambient = build(common())
    words = words_of(ambient)
    # Record all contextual identifications inside the finite monomial language.
    # An edge W -> w of weight j says W = r^j w.
    edges = defaultdict(list)
    killed = set()
    rules = [(x + p, p + z, 0), (p + z, x + p, 0),
             (z + q, q + x, 1), (q + x, z + q, -1)]
    for word in words:
        for source, target, weight in rules:
            for i in range(len(word) - len(source) + 1):
                if word[i:i+len(source)] != source:
                    continue
                nxt = word[:i] + target + word[i+len(source):]
                if nxt in words:
                    edges[word].append((nxt, weight))
                else:
                    killed.add(word)
    normal = {}
    unseen = set(words)
    while unseen:
        first = min(unseen)
        potential = {first: 0}
        stack = [first]
        while stack:
            w = stack.pop()
            for nxt, increment in edges[w]:
                value = potential[w] - increment
                if nxt in potential:
                    assert potential[nxt] == value
                else:
                    potential[nxt] = value
                    stack.append(nxt)
        unseen -= potential.keys()
        if killed.intersection(potential):
            continue
        low = min(potential.values())
        assert max(potential.values()) - low <= 1
        representative = min(w for w, value in potential.items() if value == low)
        normal.update({w: (representative, value-low) for w, value in potential.items()})

    anchor = build(common() + [difference(x + p, p + z), difference(z + q, q + x)])
    basis = {pair: [normal[w][0] if w[0] != "e" else w for w in block]
             for pair, block in anchor.basis.items()}
    assert all(len(set(block)) == len(block) for block in basis.values())
    assert {w for block in basis.values() for w in block if w[0] != "e"} == {w for w, _ in normal.values()}
    def fiber(t):
        result = engine.Algebra(3, anchor.cartan(), {})
        for (i, j, k), table in result.M.items():
            for r, last in enumerate(basis[i, j]):
                for s, first in enumerate(basis[j, k]):
                    if first[0] == "e" or last[0] == "e":
                        word, degree = (last if first[0] == "e" else first), 0
                    else:
                        entry = normal.get(first + last)
                        if entry is None:
                            continue
                        word, degree = entry
                    table[r, s, basis[i, k].index(word)] = (t if degree else 1) % engine.PR
        return result
    unity = fiber(1)
    assert all(np.array_equal(unity.M[key], m) for key, m in anchor.M.items())
    yield {"label": "two nonzero proportionalities with r different from one",
           "dimension": anchor.total_dim(), "center": 2, "excluded": [0, 1],
           **cover_off(fiber, 2, (0, 1), regular_center=True)}


def path_classes(algebra, words):
    # Fixed rational QPA products identify the path classes of the support quotient.
    groups = defaultdict(set)
    for word in sorted(words):
        source, vertex = arrows[word[0]]
        vector = np.eye(len(algebra.basis[vertex, source]), dtype=np.int64)[
            algebra.basis[vertex, source].index(word[:1])]
        for arrow in word[1:]:
            target = arrows[arrow][1]
            i = algebra.basis[target, vertex].index((arrow,))
            vector = vector @ integral(algebra.M[target, vertex, source][i])
            vertex = target
        if np.any(vector):
            assert np.all(vector >= 0) and np.sum(vector) == 1
            groups[algebra.basis[vertex, source][int(np.argmax(vector))]].add(word)
    assert set(groups) == words_of(algebra)
    return groups


def graded_language(groups, sign):
    representative = {}
    for canon, group in groups.items():
        low = min(sign * w.count(1) for w in group)
        best = [w for w in group if sign * w.count(1) == low]
        assert len(best) == 1
        representative[canon] = best[0]
    words = set(representative.values())
    assert factors(words) == words
    relations = [zero(w) for w in qpa_bridge.monomial_relations(arrows, words)]
    assert words_of(build(relations)) == words
    return representative, relations


def one_mixed_actions():
    monomial = common() + [zero(z + q)]
    ambient = build(monomial)
    defining = monomial + [difference(x + p, p + z)]
    upper = build(defining)
    maxima = (v + u + b, v + u + c, v + c)
    lower_words = factors(maxima)
    lower = classify("three maximal crossing paths", lower_relations(maxima), "missing")
    yield lower
    vertices = {0, 1, 2}
    languages = finite_languages()
    for j in sorted(vertices):
        for src, dst in [({j}, vertices-{j}), (vertices-{j}, {j})]:
            label = [sorted(src), sorted(dst)]
            relations = defining + support_cut(upper, src, dst)
            algebra = build(relations)
            dims = [len(algebra.basis[2, 1]), len(algebra.basis[1, 2])]
            if sum(dims) <= 3:
                yield {"label": label, "cross_dimensions": dims}
                continue
            if src != {0} and dst != {2}:
                yield classify(label, relations, "finite")
                continue
            groups = path_classes(algebra, words_of(ambient))
            assert all(groups[w] == {w} for w in lower_words)
            # The universal upper maps onto the displayed monomial lower.
            assert all(all(word not in lower_words for _, word in rel) for rel in relations)
            z_rep, z_rel = graded_language(groups, -1)
            z_words = set(z_rep.values())
            yield from finite_monomial_cuts(z_words, [maxima], languages, [label, "z-heavy"], z_rel)
            for word in maxima:
                shorts = {w for w in z_words if endpoint(w) == endpoint(word) and len(w) in (1, 3)}
                assert shorts <= lower_words
                assert len({(len(w), w.count(1)) for w in shorts}) == len(shorts)
            assert {w for w in groups if len(w) == 5 and endpoint(w) == endpoint(c)} == {
                u * 2 + c, v + u + c, v * 2 + c}
            bx = {w for w in groups if len(w) == 5 and endpoint(w) == endpoint(b)}
            assert v + u + b in bx and bx <= {u * 2 + b, u + v + b, v + u + b}
            assert all(z_rep[w] == w for w in bx | {u * 2+c, v + u+c, v * 2+c})
            if u + v + b in bx:
                yield binomial([label, "z-heavy mixed quintics"], z_rel, v + u + b, u + v + b)
            x_rep, x_rel = graded_language(groups, 1)
            assert x_rep[u*2+c] == u+v+c and x_rep[v+u+c] == v+u+c and x_rep[v*2+c] == v*2+c
            yield binomial([label, "x-heavy mixed quintics"], x_rel, v+u+c, u+v+c)

            # The exceptional equation is VUc = t V²c, with V²c in the socle.
            mixed, pure = v+u+c, v*2+c
            assert zero(pure) in socle(algebra)[2, 0]
            extensions = [word for i in range(4) for word in ((i,)+mixed, mixed+(i,))
                          if all(arrows[h][1] == arrows[k][0] for h,k in zip(word,word[1:]))]
            smaller = build(relations + [zero(word) for word in extensions])
            fiber = quotient_fibers(smaller, mixed, pure)
            yield {"label": [label, "one pure quintic"], "dimension": smaller.total_dim()-1,
                   "center": 1, "excluded": [0], **cover_off(fiber, 1, (0,))}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=("mixed", "equal", "parameter"))
    case = parser.parse_args().case
    functions = {"mixed": one_mixed_actions, "equal": equal_actions, "parameter": parameter_actions}
    emit("doubled-line-crossing-actions-" + case, list(functions[case]()))
