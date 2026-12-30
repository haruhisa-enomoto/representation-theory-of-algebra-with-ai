#!/usr/bin/env python3
"""Verify the sixteen host identifications and finite checks of the lifting theorem.

The all-module theorem is proved in the accompanying note. This program
checks quadratic relation spaces under explicit arrow changes, and asks QPA
to check the five normal algebras and their first five lifted Kronecker modules.
"""
import argparse
import json
from importlib.metadata import version
from pathlib import Path

import qpa

ORBITS = {
    4: ([1, 2], [2, 8]), 5: ([1, 2], [2, 9]),
    6: ([1, 2], [2, 12]), 7: ([1, 2], [6, 11]),
    12: ([1, 4], [4, 8]), 13: ([1, 4], [4, 9]),
    14: ([1, 4], [4, 10]), 15: ([1, 4], [6, 11]),
    21: ([1, 6], [2, 8]), 22: ([1, 6], [2, 9]),
    24: ([1, 6], [4, 8]), 25: ([1, 6], [4, 9]),
    44: ([1, 8], [3, 12]), 46: ([1, 8], [5, 10]),
    51: ([6, 11], [1, 2]), 52: ([6, 11], [1, 4]),
}
ZERO = ((0, 0), (0, 0))
NIL = ((0, 0), (1, 0))
DIAG = ((0, 0), (0, 1))
IRRED = ((0, 1), (1, 1))
NORMALS = [(ZERO, ZERO), (ZERO, NIL), (ZERO, DIAG),
           (ZERO, IRRED), (NIL, NIL)]
# normal index, opposite-with-vertex-swap, vertex-swap, forward and return changes
CERTIFICATES = {
    4: (0, 0, 0, (1, 2), (1, 2)), 5: (1, 0, 0, (1, 2), (1, 2)),
    6: (2, 0, 0, (1, 2), (1, 2)), 7: (3, 0, 0, (1, 2), (1, 2)),
    12: (0, 0, 1, (1, 2), (2, 1)), 13: (1, 1, 1, (1, 2), (1, 2)),
    14: (2, 1, 1, (1, 2), (1, 2)), 15: (3, 1, 1, (1, 2), (1, 2)),
    21: (1, 1, 0, (2, 1), (1, 2)), 22: (4, 0, 0, (1, 2), (1, 2)),
    24: (1, 0, 1, (1, 2), (2, 1)), 25: (4, 0, 1, (1, 2), (2, 1)),
    44: (2, 1, 0, (3, 1), (1, 2)), 46: (2, 0, 1, (1, 2), (3, 1)),
    51: (3, 0, 1, (1, 2), (1, 2)), 52: (3, 1, 0, (1, 2), (1, 2)),
}


def span(rows):
    answer = {0}
    for row in rows:
        answer |= {v ^ row for v in tuple(answer)}
    return sorted(answer)


def transpose(mask):
    return sum(((mask >> (2 * i + j)) & 1) << (2 * j + i)
               for i in range(2) for j in range(2))


def change(mask, g, h):
    answer = 0
    for i in range(2):
        for j in range(2):
            if mask >> (2 * i + j) & 1:
                for k in range(2):
                    for ell in range(2):
                        if (g[i] >> k & 1) and (h[j] >> ell & 1):
                            answer ^= 1 << (2 * k + ell)
    return answer


def planes(s, t):
    return ([1 + 4 * s[0][0] + 8 * s[0][1],
             2 + 4 * s[1][0] + 8 * s[1][1]],
            [2 + t[0][0] + 4 * t[0][1],
             8 + t[1][0] + 4 * t[1][1]])


def check_identifications():
    records = []
    for orbit, (normal, opposite, swap, g, h) in CERTIFICATES.items():
        assert len(span(g)) == len(span(h)) == 4
        left, right = planes(*NORMALS[normal])
        if opposite:
            left, right = list(map(transpose, right)), list(map(transpose, left))
        if swap:
            left, right = right, left
        left = [change(m, g, h) for m in left]
        right = [change(m, h, g) for m in right]
        assert (span(left), span(right)) == tuple(map(span, ORBITS[orbit])), orbit
        records.append(dict(orbit=orbit, normal=normal, opposite=opposite,
                            vertex_swap=swap, forward_change=g, return_change=h))
    return records


def build_normal(s, t):
    parent = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver(
        ['v0', 'v1'], [('v0', 'v1', 'a'), ('v0', 'v1', 'b'),
                       ('v1', 'v0', 'c'), ('v1', 'v0', 'd')]))
    words = [['ac', 'ad', 'bc', 'bd'], ['ca', 'cb', 'da', 'db']]
    relations = []
    for masks, names in zip(planes(s, t), words):
        paths = [parent.generator(w[0]) * parent.generator(w[1]) for w in names]
        for mask in masks:
            terms = [p for i, p in enumerate(paths) if mask >> i & 1]
            value = terms[0]
            for term in terms[1:]:
                value = value + term
            relations.append(value)
    return parent.quotient(relations)


def check_normal(index):
    algebra = build_normal(*NORMALS[index])
    assert algebra.dimension() == '12'
    assert [p.dimension_vector for p in algebra.indecomposable_projectives()] == [[3, 4], [2, 3]]
    # Square-zero return ideal: every path containing return-arrow / forward /
    # return-arrow is zero. This is an algebra calculation delegated to QPA.
    for c in 'cd':
        for x in 'ab':
            for d in 'cd':
                assert (algebra.generator(c) * algebra.generator(x) * algebra.generator(d)).is_zero
    a, b = algebra.generator('a'), algebra.generator('b')
    zero = a - a
    modules = [algebra.indecomposable_projectives()[0]]
    records = []
    for m in range(1, 5):
        matrix = [[b if i == j else a if i == j + 1 else zero
                   for j in range(m)] for i in range(m + 1)]
        morphism = algebra.homomorphism_of_projectives_from_matrix(
            matrix, [2] * m, [1] * (m + 1))
        assert morphism.kernel().is_zero
        module = morphism.cokernel()
        assert module.dimension_vector == [m + 3, m + 4]
        assert module.projective_dimension(1) == 1
        assert module.ext1(module).dimension == 0
        assert module.ext1(modules[-1]).dimension == 0
        assert modules[-1].ext1(module).dimension == 0
        end = len(module.hom_basis_to(module) or [])
        assert end == 3
        records.append(dict(m=m, dimension_vector=module.dimension_vector,
                            projective_dimension=1, end_dimension=end,
                            self_ext1=0, adjacent_ext1=[0, 0]))
        modules.append(module)
    return dict(normal=index, S=NORMALS[index][0], T=NORMALS[index][1],
                dimension=12, simple_pd=[s.projective_dimension(3) for s in algebra.simple_modules()],
                return_ideal_square_zero=True, lifts=records)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    out = dict(field='GF(2)', module_side='right', engine='qpa Python binding',
               engine_version=version('qpa-rust'), identifications=check_identifications(),
               normal_forms=[check_normal(i) for i in range(len(NORMALS))])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(out, indent=2) + '\n')
    print(f'Verified {len(out["identifications"])} host identifications and 20 lifted modules across five normal forms.')


if __name__ == '__main__':
    main()
