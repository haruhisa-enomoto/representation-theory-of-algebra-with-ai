"""Certify structural ingredients for findim(B61)=2 and findim(B139)=3 over Q."""

import argparse
from fractions import Fraction
from collections import Counter
from datetime import datetime
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path

import qpa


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


def module(algebra, m, size):
    bases = [[(mask, j) for mask in range(16) if mask.bit_count() == size - 1 - i
              for j in range(m + 1)] for i in range(size)]
    positions = [{v: n for n, v in enumerate(b)} for b in bases]
    actions = []
    for i in range(size-1):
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


def build_original(source, size):
    field = qpa.Field.rational()
    quiver = qpa.Quiver([str(i) for i in range(size)], [tuple(a) for a in source['arrows']])
    path = qpa.PathAlgebra(field, quiver)
    relations = []
    for terms in source['relations']:
        relation = path.zero()
        for coefficient, word in terms:
            relation += path.element(quiver.path(word)).scale_left(field.element(coefficient))
        relations.append(relation)
    return path.quotient(relations)


def build_subalgebra(source, original, size):
    levels = [size - 2]
    field = qpa.Field.rational()
    returns = {f'{x}{i}' for i in levels for x in 'uv'}
    arrows = [tuple(a) for a in source['arrows'] if a[2][0] not in 'uv' or a[2] in returns]
    names = {a[2] for a in arrows}
    quiver = qpa.Quiver([str(i) for i in range(size)], arrows)
    path = qpa.PathAlgebra(field, quiver)
    relations = []
    # Keep only relations wholly supported on the chosen generators.
    # Setting omitted terms to zero would construct a different quotient.
    for terms in source['relations']:
        if not all(name in names for _, word in terms for name in word):
            continue
        relation = path.zero()
        for coefficient, word in terms:
            relation += path.element(quiver.path(word)).scale_left(field.element(coefficient))
        relations.append(relation)
    bridges = [b.leading_monomial for b in original.canonical_basis()
               if not any(str(a)[0] in 'uv' for a in b.leading_monomial.walk)]

    for u in arrows:
        if u[2] not in returns:
            continue
        for v in arrows:
            if v[2] not in returns:
                continue
            for bridge in bridges:
                if bridge.source == u[1] and bridge.target == v[0]:
                    word = [u[2]] + [str(a) for a in bridge.walk] + [v[2]]
                    relations.append(path.element(quiver.path(word)))
    containing = path.quotient(relations)
    print('containing',containing.dimension(),flush=True)
    regular = qpa.MatrixModule.direct_sum(original.indecomposable_projectives())
    representation = containing.module_from_matrices(
        regular.dimension_vector,
        [(arrow[2], matrix) for arrow, matrix in zip(original.quiver.arrows, regular.arrow_matrices)
         if arrow[2] in names])
    annihilator = representation.annihilator()
    print('annihilator',len(annihilator),flush=True)
    relations += [x.quotient_element.representative for x in annihilator]
    subalgebra = path.quotient(relations)
    print('subalgebra',subalgebra.dimension(),flush=True)
    presentation = {'vertices': list(range(size)), 'arrows': arrows,
                    'relations': [[(str(coefficient), [str(a) for a in word.walk])
                                   for word, coefficient in relation.terms]
                                  for relation in relations]}
    return subalgebra, presentation, {'containing_dimension': int(containing.dimension()),
                                      'annihilator_dimension': len(annihilator)}


def scalar_matrix(matrix):
    return [[[str(x) for x in row] for row in component] for component in matrix]


def core(presentation, minimum):
    names = {a[2] for a in presentation['arrows']
             if int(a[0]) >= minimum and int(a[1]) >= minimum}
    arrows = [(str(int(a)-minimum), str(int(b)-minimum), x[0])
              for a, b, x in presentation['arrows'] if x in names]
    raw = [[(c, [x[0] for x in word]) for c, word in terms
            if all(x in names for x in word)] for terms in presentation['relations']]
    raw = [terms for terms in raw if terms]
    field = qpa.Field.rational()
    path = qpa.PathAlgebra(field, qpa.Quiver(['0', '1'], arrows))
    relations = [relation_element(path, terms) for terms in raw]
    return path.quotient(relations), {'vertices': [0, 1], 'arrows': arrows, 'relations': raw}


def relation_element(path, terms):
    result = path.zero()
    for coefficient, word in terms:
        coefficient = Fraction(coefficient)
        result += path.element(path.quiver.path(word)).scale_left(
            path.field.element(coefficient.numerator, coefficient.denominator))
    return result


def verify_core(algebra):
    assert int(algebra.dimension()) == 31
    assert algebra.cartan_matrix() == [[11, 2], [15, 3]]
    basis = algebra.canonical_basis()
    hilbert = Counter(x.leading_monomial.length for x in basis)
    assert dict(hilbert) == {0: 2, 1: 7, 2: 12, 3: 10}
    returns = [x for x in basis
               if any(str(a) in 'uv' for a in x.leading_monomial.walk)]
    assert len(returns) == 24
    assert all((x*y).is_zero for x in returns for y in returns)
    gamma = qpa.PathAlgebra(qpa.Field.rational(), qpa.Quiver(
        ['0', '1'], [(a, b, x) for a, b, x in algebra.quiver.arrows if x not in 'uv']))

    def restrict(module):
        return gamma.module_from_matrices(module.dimension_vector,
            [(arrow[2], matrix) for arrow, matrix in
             zip(algebra.quiver.arrows, module.arrow_matrices)
             if arrow[2] not in 'uv' and module.dimension_vector[int(arrow[0])]
             and module.dimension_vector[int(arrow[1])]])

    projectives = algebra.indecomposable_projectives()
    restrictions = []
    for projective in projectives:
        radical = projective.radical()
        assert restrict(projective).is_projective
        assert restrict(radical).is_projective
        restrictions.append({'projective': projective.dimension_vector,
                             'radical': radical.dimension_vector,
                             'both_Gamma_projective': True})
    module_q = algebra.module_from_matrices([5, 1],
        [(x, [[int(i == j) for i in range(5)]]) for j, x in enumerate('EFHts')])
    kernel = module_q.first_syzygy()
    assert kernel.dimension_vector == [10, 2]
    assert kernel.is_in_additive_closure_of(module_q)
    assert not module_q.is_projective
    qa = algebra.as_quiver_algebra()
    s = algebra.element(algebra.original_path_algebra.element(algebra.quiver.path(['s'])))
    hom = qa.element_as_indec_projective(
        qpa.QuiverAlgebraElement.from_quotient_element(s)).hom_from_projective()
    assert hom.is_injective
    cokernel = hom.cokernel()
    assert cokernel.dimension_vector == [4, 1]
    assert not cokernel.is_projective and cokernel.first_syzygy().is_projective
    return {'dimension': 31, 'cartan': algebra.cartan_matrix(),
            'hilbert_function': [hilbert[i] for i in range(4)],
            'return_ideal_dimension': 24, 'return_ideal_square_zero': True,
            'Gamma_restrictions': restrictions,
            'Q_arrow_matrices': scalar_matrix(module_q.arrow_matrices),
            'Omega_Q_dimension_vector': kernel.dimension_vector,
            'Omega_Q_in_add_Q': True, 'Q_projective': False,
            'injective_P0_to_P1_arrow': 's',
            'injective_map_vertex_matrices': scalar_matrix(hom.vertex_matrices),
            'pd_one_cokernel_dimension_vector': cokernel.dimension_vector}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--presentation', type=Path, default=Path(
        'data/openai-homological-counterexample-audit/gamma336-verification.json'))
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    original_source = json.loads(args.presentation.read_text())
    cases, cores = [], []
    expected = {
        3: (61, [[6, 4, 1], [8, 11, 2], [7, 0, 0]]),
        4: (139, [[4, 6, 4, 1], [16, 24, 11, 2], [10, 1, 0, 0], [1, 0, 0, 0]])}
    for size in (3, 4):
        arrows = [a for a in original_source['arrows']
                  if int(a[0]) < size and int(a[1]) < size]
        names = {a[2] for a in arrows}
        relations = [[(c, w) for c, w in terms if all(x in names for x in w)]
                     for terms in original_source['relations']]
        source = {'arrows': arrows, 'relations': [r for r in relations if r]}
        interval = build_original(source, size)
        assert int(interval.dimension()) == {3: 67, 4: 183}[size]
        algebra, presentation, construction = build_subalgebra(source, interval, size)
        dimension, expected_syzygies = expected[size]
        assert int(algebra.dimension()) == dimension
        base = module(algebra, 0, size)
        syzygies = []
        for degree, vector in enumerate(expected_syzygies):
            assert base.dimension_vector == vector
            assert base.is_projective == (degree == size-1)
            syzygies.append({'degree': degree, 'dimension_vector': vector,
                             'projective': base.is_projective})
            if degree < size-1:
                base = base.first_syzygy()
        c, cp = core(presentation, size-2)
        cores.append((c, cp))
        cases.append({'dimension': dimension, 'presentation': presentation,
                      'construction': construction, 'cartan': algebra.cartan_matrix(),
                      'N0_syzygies': syzygies, 'core_presentation': cp})
        print(f'PASS: B{dimension}, pd N0={size-1}', flush=True)
    for algebra, _ in cores:
        for _, presentation in cores:
            for terms in presentation['relations']:
                assert algebra.element(relation_element(algebra.original_path_algebra, terms)).is_zero
    core_checks = verify_core(cores[0][0])
    result = {'date': datetime.now().astimezone().isoformat(), 'agent': '/root',
              'backend': 'qpa-rust', 'version': version('qpa-rust'), 'field': 'Q',
              'convention': 'right modules; QPA traversal products',
              'script_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
              'input_sha256': sha256(args.presentation.read_bytes()).hexdigest(),
              'cases': cases, 'core_presentations_mutually_imply_each_other': True,
              'core': core_checks,
              'scope': 'Finite structural checks and sharpness witnesses; the all-module '
                       'finitistic-dimension bounds use the accompanying mathematical proof.'}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print('PASS: common C31 structure and sharpness certificates', flush=True)


if __name__ == '__main__':
    main()


