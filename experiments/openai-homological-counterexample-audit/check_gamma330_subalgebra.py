"""Construct the 330-dimensional subalgebra and certify a failed N_1 witness.

The subalgebra is generated inside Gamma336 by Gamma and the six return
arrows at levels 1, 2, 3. QPA computes its presentation as the faithful
image of a finite containing algebra. An idempotent in End(Omega^4 N_1)
exhibits a summand with a nonintegral Cartan coordinate.
"""

import argparse
from collections import Counter
from datetime import datetime
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path

import qpa
import sympy as sp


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


def build_original(source):
    field = qpa.Field.rational()
    quiver = qpa.Quiver([str(i) for i in range(5)], [tuple(a) for a in source['arrows']])
    path = qpa.PathAlgebra(field, quiver)
    relations = []
    for terms in source['relations']:
        relation = path.zero()
        for coefficient, word in terms:
            relation += path.element(quiver.path(word)).scale_left(field.element(coefficient))
        relations.append(relation)
    return path.quotient(relations)


def build_subalgebra(source, original):
    field = qpa.Field.rational()
    returns = {f'{x}{i}' for i in (1, 2, 3) for x in 'uv'}
    arrows = [tuple(a) for a in source['arrows'] if a[2][0] not in 'uv' or a[2] in returns]
    names = {a[2] for a in arrows}
    quiver = qpa.Quiver([str(i) for i in range(5)], arrows)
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
    assert len(bridges) == 80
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
    assert int(containing.dimension()) == 372
    regular = qpa.MatrixModule.direct_sum(original.indecomposable_projectives())
    representation = containing.module_from_matrices(
        regular.dimension_vector,
        [(arrow[2], matrix) for arrow, matrix in zip(original.quiver.arrows, regular.arrow_matrices)
         if arrow[2] in names])
    annihilator = representation.annihilator()
    assert len(annihilator) == 42
    relations += [x.quotient_element.representative for x in annihilator]
    subalgebra = path.quotient(relations)
    assert int(subalgebra.dimension()) == 330
    presentation = {'vertices': list(range(5)), 'arrows': arrows,
                    'relations': [[(str(coefficient), [str(a) for a in word.walk])
                                   for word, coefficient in relation.terms]
                                  for relation in relations]}
    return subalgebra, presentation


def scalar_matrix(matrix):
    return [[[str(x) for x in row] for row in component] for component in matrix]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--presentation', type=Path, default=Path(
        'data/openai-homological-counterexample-audit/gamma336-verification.json'))
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    source = json.loads(args.presentation.read_text())
    original = build_original(source)
    assert int(original.dimension()) == 336
    algebra, presentation = build_subalgebra(source, original)
    cartan = sp.Matrix(algebra.cartan_matrix())
    assert cartan == sp.Matrix([[1, 0, 0, 0, 0], [15, 11, 2, 0, 0],
                               [30, 35, 13, 2, 0], [30, 50, 35, 13, 2],
                               [13, 30, 30, 15, 3]])
    assert cartan.det() == 27
    n0 = module(algebra, 0)
    syzygy = n0
    base = []
    for degree in range(5):
        base.append({'degree': degree, 'dimension_vector': syzygy.dimension_vector,
                     'projective': syzygy.is_projective})
        assert syzygy.is_projective == (degree == 4)
        if degree < 4:
            syzygy = syzygy.first_syzygy()
    assert syzygy.dimension_vector == [3, 0, 0, 0, 0]
    print('PASS: dim B=330 and pd_B N_0=4', flush=True)

    fourth = module(algebra, 1).nth_syzygy(4)
    assert fourth.dimension_vector == [36, 35, 13, 2, 0]
    inverse = cartan.inv()
    witness = None
    for index, endomorphism in enumerate(fourth.hom_basis_to(fourth)):
        if not endomorphism.compose(endomorphism).add(endomorphism.negate()).is_zero:
            continue
        summand = endomorphism.image_module()
        coordinates = sp.Matrix([summand.dimension_vector]) * inverse
        if any(x.q != 1 for x in coordinates):
            witness = {'endomorphism_basis_index': index,
                       'idempotent_vertex_matrices': scalar_matrix(endomorphism.vertex_matrices),
                       'summand_dimension_vector': summand.dimension_vector,
                       'euler_coordinates': [str(x) for x in coordinates]}
            break
    assert witness is not None
    assert witness['summand_dimension_vector'] == [8, 10, 2, 0, 0]
    assert witness['euler_coordinates'] == ['-68/27', '0', '2/3', '-4/9', '8/27']
    result = {'date': datetime.now().astimezone().isoformat(),
              'backend': 'qpa-rust', 'version': version('qpa-rust'),
              'linear_algebra': 'sympy ' + sp.__version__, 'field': 'Q',
              'script_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
              'input_sha256': sha256(args.presentation.read_bytes()).hexdigest(),
              'convention': 'right modules, QPA traversal products',
              'subalgebra_presentation': presentation,
              'cartan': algebra.cartan_matrix(), 'N0_syzygies': base,
              'N1_fourth_syzygy_dimension_vector': fourth.dimension_vector,
              'N1_fourth_syzygy_arrow_matrices': scalar_matrix(fourth.arrow_matrices),
              'infinite_pd_summand': witness,
              'scope': 'N_0 has pd 4 and N_1 has infinite pd over this subalgebra; '
                       'its finitistic dimension is not determined.'}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print('PASS: a direct summand of Omega^4 N_1 has nonintegral Cartan coordinates.')


if __name__ == '__main__':
    main()
