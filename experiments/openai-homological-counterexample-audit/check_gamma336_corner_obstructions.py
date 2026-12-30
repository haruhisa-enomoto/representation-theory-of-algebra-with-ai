"""Certify base-module failures on six corners of quotients of Gamma336.

Construct the corner by eliminating vertices, verify its embedding using the
regular representation, and find an infinite-pd summand of Omega^2 N_0 e.
All algebra and module operations use QPA over Q.
"""

import argparse
from collections import Counter
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path

import qpa
import sympy as sp


def quotient(presentation):
    field = qpa.Field.rational()
    quiver = qpa.Quiver(presentation['vertices'], [tuple(a) for a in presentation['arrows']])
    path = qpa.PathAlgebra(field, quiver)
    relations = []
    for terms in presentation['relations']:
        relation = path.zero()
        for coefficient, word in terms:
            coefficient = Fraction(coefficient)
            relation += path.element(quiver.path(word)).scale_left(
                field.element(coefficient.numerator, coefficient.denominator))
        if not relation.is_zero:
            relations.append(relation)
    return path.quotient(relations)


def clean(polynomial):
    return {word: coefficient for word, coefficient in polynomial.items() if coefficient}


def corner_presentation(source, killed_path):
    # In this corner, any path visiting vertex 0 has two returns, hence is
    # zero. First quotient out vertex 0, then compress excursions through 1.
    arrows = {a[2]: (a[0], a[1]) for a in source['arrows']
              if a[0] != '0' and a[1] != '0'}
    source_relations = []
    for terms in source['relations'] + [[[1, killed_path]]]:
        kept_terms = [(c, w) for c, w in terms if all(x in arrows for x in w)]
        if kept_terms:
            source_relations.append(kept_terms)
    kept = ['2', '3', '4']
    paths = {}
    new_arrows = []
    for name, (s, t) in arrows.items():
        if s in kept and t in kept:
            paths[(name,)] = name
            new_arrows.append((s, t, name))
    for x, (s, t) in arrows.items():
        if s not in kept or t != '1':
            continue
        for y, (u, v) in arrows.items():
            if u == '1' and v in kept:
                name = 'c_' + x + '_' + y
                paths[(x, y)] = name
                new_arrows.append((s, v, name))

    def compress(word):
        result = []
        i = 0
        while i < len(word):
            length = 2 if arrows[word[i]][1] == '1' else 1
            result.append(paths[tuple(word[i:i+length])])
            i += length
        return tuple(result)

    relations = []
    for terms in source_relations:
        s = arrows[terms[0][1][0]][0]
        t = arrows[terms[0][1][-1]][1]
        prefixes = ([[x] for x, (u, v) in arrows.items() if u in kept and v == '1']
                    if s == '1' else [[]])
        suffixes = ([[x] for x, (u, v) in arrows.items() if u == '1' and v in kept]
                    if t == '1' else [[]])
        for prefix in prefixes:
            for suffix in suffixes:
                relation = Counter()
                for coefficient, word in terms:
                    relation[compress(prefix + word + suffix)] += Fraction(coefficient)
                if clean(relation):
                    relations.append(clean(relation))

    # Presentation substitutions, not module-category computations.
    while True:
        choice = next(((i, word[0], coefficient)
                       for i, relation in enumerate(relations)
                       for word, coefficient in relation.items()
                       if len(word) == 1 and all(word[0] not in other
                                                for other in relation if other != word)), None)
        if choice is None:
            break
        index, name, coefficient = choice
        replacement = {word: -c/coefficient for word, c in relations[index].items()
                       if word != (name,)}
        new_relations = []
        for j, relation in enumerate(relations):
            if j == index:
                continue
            total = Counter()
            for word, c in relation.items():
                partial = {(): c}
                for letter in word:
                    part = replacement if letter == name else {(letter,): Fraction(1)}
                    expanded = Counter()
                    for x, d in partial.items():
                        for y, e in part.items():
                            expanded[x+y] += d*e
                    partial = clean(expanded)
                total.update(partial)
            if clean(total):
                new_relations.append(clean(total))
        relations = new_relations
        new_arrows = [arrow for arrow in new_arrows if arrow[2] != name]
    names = {arrow[2] for arrow in new_arrows}
    return {'vertices': kept, 'arrows': new_arrows,
            'relations': [[[str(c), list(word)] for word, c in relation.items()]
                          for relation in relations],
            'arrow_paths': {name: list(word) for word, name in paths.items() if name in names}}


def wedge(a, b):
    if a & b:
        return 0, 0
    inversions = sum((b & ((1 << i)-1)).bit_count() for i in range(4) if a >> i & 1)
    return a | b, (-1)**inversions


def d0(mask):
    generators = [i for i in range(4) if mask >> i & 1]
    differentials = {0: [(-2, 4, 1)], 1: [(2, 4, 2)], 2: [(-1, 1, 2)], 3: []}
    result = Counter()
    for j, x in enumerate(generators):
        for c, a, b in differentials[x]:
            factors = ([1 << y for y in generators[:j]] + [a, b]
                       + [1 << y for y in generators[j+1:]])
            target, coefficient = 0, c*(-1)**j
            for factor in factors:
                target, sign = wedge(target, factor)
                coefficient *= sign
            result[target] += coefficient
    return clean(result)


def base_module(algebra):
    bases = [[mask for mask in range(16) if mask.bit_count() == 4-i] for i in (2, 3, 4)]
    positions = [{mask: j for j, mask in enumerate(basis)} for basis in bases]
    actions = []
    for i in (2, 3):
        for x in 'EFHts':
            matrix = [[0]*len(bases[i-2]) for _ in bases[i-1]]
            for row, mask in enumerate(bases[i-1]):
                terms = d0(mask) if x == 's' else {}
                if x != 's':
                    target, coefficient = wedge(1 << 'EFHt'.index(x), mask)
                    if coefficient:
                        terms[target] = coefficient
                for target, coefficient in terms.items():
                    matrix[row][positions[i-2][target]] += coefficient
            actions.append((f'{x}{i}', matrix))
    return algebra.module_from_matrices([6, 4, 1], actions)


def serialized_matrices(matrices):
    return [[[str(x) for x in row] for row in matrix] for matrix in matrices]


def verify_corner(source, killed_path):
    ambient_presentation = {'vertices': [str(i) for i in range(5)],
                            'arrows': source['arrows'],
                            'relations': source['relations'] + [[[1, killed_path]]]}
    ambient = quotient(ambient_presentation)
    presentation = corner_presentation(source, killed_path)
    algebra = quotient(presentation)
    dimension = int(algebra.dimension())
    assert dimension in (103, 109)
    cartan = sp.Matrix(algebra.cartan_matrix())
    expected_cartan = ([[12, 2, 0], [31, 13, 2], [25, 15, 3]] if dimension == 103
                       else [[13, 2, 0], [34, 13, 2], [27, 15, 3]])
    assert cartan == sp.Matrix(expected_cartan)
    z = sp.Symbol('z')
    graded = sp.zeros(3)
    for element in algebra.canonical_basis():
        word = element.leading_monomial
        degree = sum(len(presentation['arrow_paths'][str(x)]) for x in word.walk)
        graded[int(word.source)-2, int(word.target)-2] += z**degree
    euler = [sp.cancel(x) for x in sp.Matrix([[6*z**2, 4*z, 1]]) * graded.inv(method='DM')]
    assert euler == [z**2, -z, 1]
    ambient_corner_basis = [x for x in ambient.canonical_basis()
                            if x.leading_monomial.source in presentation['vertices']
                            and x.leading_monomial.target in presentation['vertices']]
    assert len(ambient_corner_basis) == dimension

    # Checked relations and zero annihilator certify an injective map into
    # the ambient corner. Equal dimensions then certify surjectivity.
    regular = qpa.MatrixModule.direct_sum(ambient.indecomposable_projectives())
    basis = regular.basis_elements()
    starts = [sum(regular.dimension_vector[:i]) for i in range(5)]
    actions = []
    path = ambient.original_path_algebra
    for s, t, name in presentation['arrows']:
        element = ambient.element(path.element(path.quiver.path(presentation['arrow_paths'][name])))
        rows = basis[starts[int(s)]:starts[int(s)]+regular.dimension_vector[int(s)]]
        matrix = [row.act_by(element).external_representation[int(t)] for row in rows]
        actions.append((name, matrix))
    faithful = algebra.module_from_matrices(
        [regular.dimension_vector[i] for i in (2, 3, 4)], actions)
    assert not faithful.annihilator()

    module = base_module(algebra)
    syzygies = [module.dimension_vector]
    for _ in range(2):
        assert not module.is_projective
        module = module.first_syzygy()
        syzygies.append(module.dimension_vector)
    assert syzygies in ([[6, 4, 1], [19, 11, 2], [12, 2, 0]],
                        [[6, 4, 1], [21, 11, 2], [13, 2, 0]])
    witness = None
    for index, endomorphism in enumerate(module.hom_basis_to(module)):
        if not endomorphism.compose(endomorphism).add(endomorphism.negate()).is_zero:
            continue
        summand = endomorphism.image_module()
        if summand.dimension_vector != [1, 0, 0]:
            continue
        coordinates = sp.Matrix([summand.dimension_vector])*cartan.inv()
        assert any(x.q != 1 for x in coordinates)
        witness = {'basis_index': index, 'dimension_vector': summand.dimension_vector,
                   'idempotent_vertex_matrices': serialized_matrices(endomorphism.vertex_matrices),
                   'euler_coordinates': [str(x) for x in coordinates]}
        break
    assert witness is not None
    result = {'killed_path': killed_path, 'dimension': dimension,
              'corner_presentation': presentation, 'cartan': cartan.tolist(),
              'graded_cartan': [[str(x) for x in row] for row in graded.tolist()],
              'base_graded_euler_coordinates': [str(x) for x in euler],
              'faithful_representation_annihilator_dimension': 0,
              'base_syzygy_dimensions': syzygies,
              'second_syzygy_arrow_matrices': serialized_matrices(module.arrow_matrices),
              'infinite_pd_summand': witness}
    result['cartan'] = [[int(x) for x in row] for row in result['cartan']]
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--presentation', type=Path, default=Path(
        'data/openai-homological-counterexample-audit/gamma336-verification.json'))
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    source = json.loads(args.presentation.read_text())
    paths = [['E1', 'u1'], ['F1', 'v1'], ['E2', 'H1', 'v1'],
             ['E2', 't1', 'v1'], ['F2', 'H1', 'u1'], ['F2', 't1', 'u1']]
    records = []
    for killed_path in paths:
        record = verify_corner(source, killed_path)
        records.append(record)
        print(f'PASS: {killed_path}, dimension {record["dimension"]}, infinite-pd base module.', flush=True)
    result = {'date': datetime.now().astimezone().isoformat(), 'agent': '/root',
              'backend': 'qpa-rust', 'version': version('qpa-rust'), 'field': 'Q',
              'linear_algebra': 'sympy ' + sp.__version__,
              'script_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
              'input_sha256': sha256(args.presentation.read_bytes()).hexdigest(),
              'side': 'right modules, QPA traversal products', 'corners': records,
              'scope': 'N_0 restricted to each specified three-vertex corner has infinite pd. '
                       'No assertion about finitistic dimensions or all later family members.'}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')


if __name__ == '__main__':
    main()
