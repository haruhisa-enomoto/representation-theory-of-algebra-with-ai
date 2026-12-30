"""Exact QPA check of the October 19 local PDF's Appendix A.

QPA traversal products encode A = A_left^op; right modules encode the
PDF's left modules. Python only encodes the presentation and arrow matrices.
All quotient, relation, radical, and resolution operations belong to QPA.
"""

import argparse
from collections import Counter
from datetime import datetime
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path

import qpa


def presentation():
    arrows = []
    for i in range(4):
        arrows.extend((str(i + 1), str(i), f"{x}{i}") for x in "EFHts")
        arrows.extend((str(i), str(i + 1), f"{x}{i}") for x in "uv")
    relations = []

    def add(*terms):
        # Each input word is written in the PDF's right-to-left convention.
        relations.append([(c, list(reversed(word))) for c, word in terms])

    for i in range(3):
        for x in "EFHt":
            add((1, [f"{x}{i}", f"{x}{i+1}"]))
        for j, x in enumerate("EFHt"):
            for y in "EFHt"[j + 1:]:
                add((1, [f"{x}{i}", f"{y}{i+1}"]),
                    (1, [f"{y}{i}", f"{x}{i+1}"]))
        add((1, [f"s{i}", f"s{i+1}"]))
        add((1, [f"s{i}", f"t{i+1}"]), (1, [f"t{i}", f"s{i+1}"]))
        for x, c, y, z in [('E', 2, 'H', 'E'), ('F', -2, 'H', 'F'), ('H', 1, 'E', 'F')]:
            add((1, [f"s{i}", f"{x}{i+1}"]),
                (1, [f"{x}{i}", f"s{i+1}"]),
                (c, [f"{y}{i}", f"{z}{i+1}"]))
    for i in range(5):
        def left(w, x, c=1):
            return [] if i == 0 else [(c, [f"{w}{i-1}", f"{x}{i-1}"])]

        def mixed(x, w):
            return ([] if i == 4 else [(1, [f"{x}{i}", f"{w}{i}"])]) + left(w, x)

        def scaled(terms, c):
            return [(c * a, word) for a, word in terms]

        add(*mixed('E', 'u'))
        add(*mixed('F', 'v'))
        add(*(mixed('s', 'u') + left('v', 'E', -1) + left('u', 'H', -1) + left('u', 't')))
        add(*(mixed('s', 'v') + left('u', 'F', -1) + left('v', 'H') + left('v', 't')))
        for x, w, c, v in [('H', 'u', -1, 'u'), ('E', 'v', -2, 'u'),
                            ('F', 'u', -2, 'v'), ('H', 'v', 1, 'v')]:
            add(*(mixed(x, w) + scaled(mixed('t', v), c)))
    for i in range(1, 4):
        for w in 'uv':
            for z in 'uv':
                add((1, [f"{w}{i}", f"{z}{i-1}"]))
    assert len(relations) == 97
    return arrows, relations


def build_algebra(arrows, relations, gamma=False):
    if gamma:
        arrows = [a for a in arrows if a[2][0] not in 'uv']
        relations = relations[:45]
    field = qpa.Field.rational()
    quiver = qpa.Quiver([str(i) for i in range(5)], arrows)
    path_algebra = qpa.PathAlgebra(field, quiver)
    rels = []
    for terms in relations:
        r = path_algebra.zero()
        for coefficient, word in terms:
            r = r + path_algebra.element(quiver.path(word)).scale_left(field.element(coefficient))
        rels.append(r)
    return path_algebra.quotient(rels)


def wedge(a, b):
    """Exterior-basis encoding only, for the supplied module matrices."""
    if a & b:
        return 0, 0
    inversions = sum((b & ((1 << i) - 1)).bit_count() for i in range(4) if a >> i & 1)
    return a | b, (-1) ** inversions


def d0(mask):
    generators = [i for i in range(4) if mask >> i & 1]
    differentials = {0: [(-2, 4, 1)], 1: [(2, 4, 2)], 2: [(-1, 1, 2)], 3: []}
    result = Counter()
    for j, x in enumerate(generators):
        for c, a, b in differentials[x]:
            seq = [1 << y for y in generators[:j]] + [a, b] + [1 << y for y in generators[j + 1:]]
            target, coefficient = 0, c * (-1) ** j
            for factor in seq:
                target, sign = wedge(target, factor)
                coefficient *= sign
            result[target] += coefficient
    return {a: c for a, c in result.items() if c}


def module(algebra, m):
    bases = [[(mask, j) for mask in range(16) if mask.bit_count() == 4 - i
              for j in range(m + 1)] for i in range(5)]
    positions = [{v: n for n, v in enumerate(b)} for b in bases]
    actions = []
    for i in range(4):
        for x in 'EFHts':
            matrix = [[0] * len(bases[i]) for _ in bases[i + 1]]
            for row, (mask, j) in enumerate(bases[i + 1]):
                if x != 's':
                    target, c = wedge(1 << 'EFHt'.index(x), mask)
                    if c:
                        matrix[row][positions[i][target, j]] += c
                else:
                    for target, c in d0(mask).items():
                        matrix[row][positions[i][target, j]] += c
                    for a, v, c in [(0, j - 1, j), (1, j + 1, m - j),
                                    (2, j, m - 2 * j), (3, j, -m)]:
                        target, sign = wedge(1 << a, mask)
                        if c and sign:
                            matrix[row][positions[i][target, v]] += sign * c
            actions.append((f'{x}{i}', matrix))
    # The checked QPA constructor supplies zero return-arrow actions.
    return algebra.module_from_matrices([len(b) for b in bases], actions)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-m', type=int, default=2)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if args.max_m < 0:
        parser.error('--max-m must be nonnegative')
    arrows, relations = presentation()
    a = build_algebra(arrows, relations)
    dim = int(a.dimension())
    assert dim == 336, dim
    print(f'QPA rational algebra dimension: {dim}', flush=True)
    basis = a.canonical_basis()
    lengths = Counter(b.leading_monomial.length for b in basis)
    hilbert = [lengths[i] for i in range(max(lengths) + 1)]
    assert hilbert == [5, 28, 70, 100, 85, 40, 8], hilbert
    return_counts = Counter(sum(str(p)[0] in 'uv' for p in b.leading_monomial.walk) for b in basis)
    assert dict(return_counts) == {0: 80, 1: 256}, return_counts
    # Check square zero without relying on the number of returns of basis tips.
    j_basis = [b for b in basis if any(str(p)[0] in 'uv' for p in b.leading_monomial.walk)]
    assert all((x * y).is_zero for x in j_basis for y in j_basis)
    gamma = build_algebra(arrows, relations, gamma=True)
    assert int(gamma.dimension()) == 80
    modules = []
    for m in range(args.max_m + 1):
        n = module(a, m)
        g = module(gamma, m)
        gamma_pd = g.projective_dimension(4)
        assert gamma_pd == 4, (m, gamma_pd)
        resolution = n.projective_resolution()
        betti = []
        for r in range(6 + 2 * m):
            term = resolution.object(r)
            betti.append(term.top().dimension_vector)
            if term.is_zero:
                break
        assert r == 5 + 2 * m and term.is_zero, (m, r, betti)
        pd = r - 1
        assert n.dimension == 16 * (m + 1)
        modules.append({'m': m, 'dimension_vector': n.dimension_vector,
                        'dimension': n.dimension, 'pd_gamma': gamma_pd,
                        'pd_A': pd, 'minimal_projective_multiplicities': betti})
        print(f'm={m}: dimension={n.dimension}, pd_Gamma={gamma_pd}, pd_A={pd}', flush=True)
    result = {'date': datetime.now().astimezone().isoformat(), 'backend': 'qpa-rust',
              'version': version('qpa-rust'), 'field': 'Q',
              'convention': 'right modules over A_left^op; QPA traversal products',
              'script_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
              'vertices': list(range(5)), 'arrows': arrows, 'relations': relations,
              'dimension': dim, 'hilbert_coefficients': hilbert,
              'gamma_dimension': 80, 'J_dimension': 256, 'J_square_zero': True,
              'cartan_matrix': a.cartan_matrix(), 'modules': modules,
              'scope': 'Finite exact checks only; the all-m theorem requires the proof audit.'}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')


if __name__ == '__main__':
    main()
