"""Check the characteristic-zero loop obstruction in the six-vertex ARC presentation.

From the repository root, supply the rational presentation produced by
experiments/auslander-reiten-counterexample/present_arc_192.py as the argument.
The verifier prints its compact rational certificate as JSON.
"""

import argparse
import json
from collections import defaultdict
from fractions import Fraction
from importlib.metadata import version
from pathlib import Path

import qpa


# Relation numbers are one-based. Arrow numbers are those in the presentation.
# Each row is the coefficient of one quotient-normal word in a differentiated
# relation. An unknown (a,b) is the coefficient of arrow b in D(arrow a).
CHECKS = (
    (31, (10, 12), {(10, 10): 1, (0, 0): -1}),
    (70, (22, 24), {(22, 22): 1, (24, 24): 1, (25, 25): -1, (0, 0): -1}),
    (65, (20, 25), {(20, 20): 1, (25, 25): 1, (24, 24): -1, (0, 0): -1}),
    (80, (27, 6), {(7, 6): -1, (22, 22): -1, (20, 20): -1, (6, 7): -1}),
    (14, (4, 7), {(6, 7): 2}),
    (17, (4, 6), {(7, 6): 2}),
    (34, (11, 13), {(11, 11): 1, (0, 0): -1}),
)


def quotient(presentation):
    field = qpa.Field.rational()
    vertices = [f"v{i}" for i in presentation["vertices"]]
    names = [arrow["name"] for arrow in presentation["arrows"]]
    sites = [(arrow["source"], arrow["target"]) for arrow in presentation["arrows"]]
    arrows = [(vertices[s], vertices[t], name) for name, (s, t) in zip(names, sites)]
    paths = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    relations = []
    for terms in presentation["relations"]:
        relation = paths.zero()
        for numerator, denominator, word in terms:
            value = paths.generator(word[0])
            for letter in word[1:]:
                value = value * paths.generator(letter)
            value = value.scale_left(field.element(numerator) / field.element(denominator))
            relation += value
        relations.append(relation)
    return paths.quotient(relations), sites


def verify(presentation):
    algebra, sites = quotient(presentation)
    dimension = int(algebra.dimension())
    assert dimension == 192
    basis = algebra.canonical_basis()
    # QPA encodes a vertex path by 1,...,6 and an arrow by 7 plus its index.
    offset = len(presentation["vertices"]) + 1
    words = [tuple(b.external_representation[0][0]) for b in basis]
    arrows = [algebra.generator(arrow["name"]) for arrow in presentation["arrows"]]
    idem = [algebra.generator(f"v{i}") for i in range(offset - 1)]
    radical_components = defaultdict(list)
    for word, b in zip(words, basis):
        if word[0] >= offset:
            pair = (sites[word[0] - offset][0], sites[word[-1] - offset][1])
            radical_components[pair].append((tuple(x-offset for x in word), b))

    report = []
    total_variables = sum(len(radical_components[pair]) for pair in sites)
    assert total_variables == 308
    weighted_sum = defaultdict(Fraction)
    weights = [1, Fraction(-1, 2), Fraction(-1, 2), Fraction(-1, 2),
               Fraction(-1, 4), Fraction(-1, 4), 0]
    for (number, selected_word, expected), weight in zip(CHECKS, weights):
        row = defaultdict(Fraction)
        target_word = [offset + x for x in selected_word]
        for numerator, denominator, word in presentation["relations"][number-1]:
            letters = [int(s[1:]) for s in word]
            prefixes = [idem[sites[letters[0]][0]]]
            for a in letters:
                prefixes.append(prefixes[-1] * arrows[a])
            suffixes = [idem[sites[letters[-1]][1]]]
            for a in reversed(letters):
                suffixes.append(arrows[a] * suffixes[-1])
            suffixes.reverse()
            for i, a in enumerate(letters):
                for replacement_word, value in radical_components[sites[a]]:
                    product = prefixes[i] * value * suffixes[i+1]
                    for out_word, coefficient in product.external_representation:
                        if out_word == target_word:
                            row[a, replacement_word] += (
                                Fraction(numerator, denominator) * Fraction(str(coefficient))
                            )
        row = {name: val for name, val in row.items() if val}
        assert row == {(a, (b,)): val for (a, b), val in expected.items()}
        for (a, (b,)), value in row.items():
            weighted_sum[a, b] += weight * value
        report.append(dict(relation=number, normal_word=selected_word,
                           coefficients=[[a, b, str(value)] for (a, (b,)), value in sorted(row.items())]))
    assert {k:v for k,v in weighted_sum.items() if v} == {(10, 10): 1}

    # The subcorner admits four independent generators over k[t]/(t^2)
    # for each of its two regular rows. They and their t-multiples give all
    # eight quotient-normal words in that row, up to nonzero rational scalars.
    t = arrows[10] + arrows[11]
    assert (t*t).is_zero
    row_dimensions = {}
    for site, choices in [(2, [[], [16], [17], [16,15]]),
                          (3, [[], [14], [15], [14,17]])]:
        out = []
        for seq in choices:
            value = idem[site]
            for a in seq:
                value = value * arrows[a]
            for b in (value, value*t):
                terms = b.external_representation
                assert len(terms)==1 and Fraction(str(terms[0][1])) != 0
                out.append(tuple(terms[0][0]))
        desired = {word for word in words if
                   (word[0] < offset and word[0] == site + 1) or
                   (word[0] >= offset and sites[word[0]-offset][0] == site and
                    sites[word[-1]-offset][1] in (2,3))}
        assert len(desired) == len(out) == 8 and set(out) == desired
        row_dimensions[site] = len(out)
    return dict(field="QQ", engine=f"qpa-rust {version('qpa-rust')}",
                algebra_dimension=dimension, normalized_variables=total_variables,
                rows=report, first_six_row_multipliers=[str(x) for x in weights[:6]],
                dual_number_row_dimensions=row_dimensions)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("presentation", type=Path)
    args = cli.parse_args()
    result = verify(json.loads(args.presentation.read_text()))
    print(json.dumps(result, indent=2))
