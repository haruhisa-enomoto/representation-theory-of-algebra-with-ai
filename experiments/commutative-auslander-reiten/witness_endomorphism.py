"""Exact End/Hom diagnostic for the recorded rational ARC witness.

Generate a certificate from existing source artifacts, or replay the embedded
inputs and generator matrices with --verify. Algebra, module and Ext operations
use QPA. The verifier does not re-audit the source witness's all-degree proof.
"""
import argparse
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path

import qpa


SOURCE = Path('data/auslander-reiten-counterexample/arc-5376-witness.json')
CONE = Path('data/auslander-reiten-counterexample/arc-super-connecting/witness112.json')
OUTPUT = Path('data/commutative-auslander-reiten/witness-endomorphism.json')
NAMES = ['a', 'b', 'c1', 'c2', 'c3', 'c4', 'd1', 'd2', 'd3']


def sparse(matrix):
    return [[i, j, str(c)] for i, row in enumerate(matrix)
            for j, c in enumerate(row) if not c.is_zero]


def dense(entries, size, field):
    matrix = [[field.element(0)] * size for _ in range(size)]
    for i, j, c in entries:
        value = Fraction(c)
        matrix[i][j] = field.element(value.numerator, value.denominator)
    return matrix


def radical_dimensions(module):
    answer = [module.dimension]
    while not module.is_zero:
        module = module.radical()
        answer.append(module.dimension)
    return answer


def compute(inputs, saved_generators=None):
    raw, cone = inputs['witness'], inputs['cone']
    field = qpa.Field.rational()
    arrows = [(m['quiver_target'], m['quiver_source'], m['name'] + '_op')
              for m in raw['arrow_matrices']]
    ambient = qpa.PathAlgebra(field, qpa.Quiver(raw['vertices'], arrows))
    actions = []
    for m in raw['arrow_matrices']:
        if not m['entries']:
            continue
        rows, cols = m['shape']
        matrix = [[0] * rows for _ in range(cols)]
        for i, j, c in m['entries']:
            matrix[j - 1][i - 1] = Fraction(c)
        actions.append((m['name'] + '_op', matrix))
    witness = ambient.module_from_matrices(raw['dimension_vector'], actions)
    assert witness.dimension == 112
    hom = witness.hom_basis_with_coefficients_to(witness)
    assert hom.dimension == 15

    if saved_generators is None:
        radical = witness.endomorphism_algebra().radical_basis_matrices
        # Discovery coordinates only. Replay uses the saved maps and verifies
        # their algebra identification without depending on this basis order.
        generator_matrices = [radical[i] for i in [13, 12, 8, 9, 10, 11, 0, 2, 6]]
    else:
        generator_matrices = [dense(saved_generators[name], 112, field) for name in NAMES]

    generator_maps = []
    for matrix in generator_matrices:
        blocks, offset = [], 0
        reconstructed = [[field.element(0)] * 112 for _ in range(112)]
        for dim in witness.dimension_vector:
            block = [row[offset:offset + dim] for row in matrix[offset:offset + dim]]
            blocks.append(block if dim else [[0]])
            for i in range(dim):
                for j in range(dim):
                    reconstructed[offset + i][offset + j] = block[i][j]
            offset += dim
        assert all(a == b for row, other in zip(matrix, reconstructed)
                   for a, b in zip(row, other)), 'endomorphism mixes vertex spaces'
        generator_maps.append(witness.homomorphism_to(witness, blocks))

    basis_maps = [witness.identity()] + generator_maps
    basis_maps += [generator_maps[0].compose(generator_maps[i]) for i in range(1, 6)]
    coordinate_rows = [hom.coefficients(f) for f in basis_maps]
    scalar_algebra = qpa.PathAlgebra(field, qpa.Quiver(['v'], []))
    vector_space = scalar_algebra.module_from_matrices([15], [])
    assert vector_space.homomorphism_to(vector_space, [coordinate_rows]).is_isomorphism

    path = qpa.PathAlgebra(field, qpa.Quiver(['v'], [('v', 'v', n) for n in NAMES]))
    generators = {n: path.generator(n) for n in NAMES}
    allowed = {('a', 'b'), ('b', 'a')} | {('a', f'c{i}') for i in range(1, 5)}
    relations = [generators[s] * generators[t] for s in NAMES for t in NAMES
                 if (s, t) not in allowed]
    relations.append(generators['b'] * generators['a'] - generators['a'] * generators['b'])
    algebra = path.quotient(relations)
    assert algebra.dimension() == '15'
    evaluated = algebra.module_from_matrices([112], list(zip(NAMES, generator_matrices)))
    regular = algebra.indecomposable_projectives()[0]
    # The relations and the fifteen independent evaluated basis maps certify
    # that this presentation is the entire endomorphism algebra.
    assert generator_maps[0].compose(generator_maps[2]) != generator_maps[2].compose(generator_maps[0])
    constants = regular.endomorphism_algebra().structure_constants_algebra()
    center = constants.center().algebra
    abelian = path.quotient(relations + [generators['a'] * generators[f'c{i}']
                                       for i in range(1, 5)])

    lower = algebra.module_from_matrices(
        [111], [(name, [row[:111] for row in matrix[:111]])
                for name, matrix in zip(NAMES, generator_matrices)])
    subspace_generators, offset = [], 0
    for vd, ld, entries in zip(cone['V_dimension_vector'], cone['lower_dimension_vector'],
                               cone['structure_map']):
        rows = [[field.element(0) for _ in range(111)] for _ in range(vd)]
        for i, j, c in entries:
            value = Fraction(c)
            rows[i][offset + j] = field.element(value.numerator, value.denominator)
        subspace_generators += [lower.element([row]) for row in rows]
        offset += ld
    assert len(lower.element_space(subspace_generators).basis().basis_vectors) == 92
    inclusion = lower.subrepresentation_inclusion(subspace_generators)
    assert inclusion.source.dimension == 92  # the given span is already stable
    quotient = inclusion.cokernel()
    assert quotient.dimension == 19
    dual_quotient = quotient.dual()
    dual_regular = dual_quotient.right_acting_algebra.indecomposable_projectives()[0]

    result = {
        'endomorphism_dimension': hom.dimension,
        'radical_power_dimensions': radical_dimensions(regular),
        'center_dimension': center.dimension,
        'center_radical_power_dimensions': [len(b) for b in center.radical_series],
        'abelianization_dimension': int(abelian.dimension()),
        'abelianization_radical_power_dimensions': radical_dimensions(abelian.indecomposable_projectives()[0]),
        'evaluated_witness_dimension_top_socle': [evaluated.dimension, evaluated.top().dimension, evaluated.socle().dimension],
        'evaluated_witness_Ext1_regular': evaluated.ext1_dimension(regular),
        'quotient_dimension_top_socle': [quotient.dimension, quotient.top().dimension, quotient.socle().dimension],
        'dual_quotient_Ext1_self_regular': dual_quotient.ext1_dimensions([dual_quotient, dual_regular]),
    }
    assert result == {
        'endomorphism_dimension': 15,
        'radical_power_dimensions': [15, 14, 5, 0],
        'center_dimension': 10,
        'center_radical_power_dimensions': [10, 9, 0],
        'abelianization_dimension': 11,
        'abelianization_radical_power_dimensions': [11, 10, 1, 0],
        'evaluated_witness_dimension_top_socle': [112, 62, 96],
        'evaluated_witness_Ext1_regular': 6378,
        'quotient_dimension_top_socle': [19, 9, 10],
        'dual_quotient_Ext1_self_regular': [1068, 853],
    }
    return result, {n: sparse(m) for n, m in zip(NAMES, generator_matrices)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=OUTPUT)
    parser.add_argument('--verify', type=Path)
    args = parser.parse_args()
    if args.verify:
        certificate = json.loads(args.verify.read_text())
        result, _ = compute(certificate['inputs'], certificate['endomorphism_generators'])
        assert result == certificate['results']
        print(json.dumps({'verified': str(args.verify), 'results': result}, indent=2))
        return
    raw = json.loads(SOURCE.read_text())
    cone = json.loads(CONE.read_text())
    inputs = {
        'witness': {key: raw[key] for key in ['vertices', 'dimension_vector', 'arrow_matrices']},
        'cone': {key: cone[key] for key in ['V_dimension_vector', 'lower_dimension_vector', 'structure_map']},
    }
    result, generators = compute(inputs)
    certificate = {
        'date': datetime.now().astimezone().isoformat(),
        'agent': 'Codex', 'field': 'Q', 'qpa_version': version('qpa-rust'),
        'composition': 'row actions; multiply endomorphisms by applying the left factor first',
        'generator_entries': 'zero-based sparse rows and columns; exact rational strings',
        'source_inputs': [{'path': str(p), 'sha256': sha256(p.read_bytes()).hexdigest()} for p in [SOURCE, CONE]],
        'inputs': inputs, 'endomorphism_generators': generators, 'results': result,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(certificate, indent=2) + '\n')
    print(json.dumps({'saved': str(args.output), 'results': result}, indent=2))


if __name__ == '__main__':
    main()
