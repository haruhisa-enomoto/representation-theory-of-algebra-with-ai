"""Finite boundary and thin-form checks for a candidate, not a global alpha bound."""
import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path

import qpa

VERTICES = ['o', 'a', 'b', 'c']
DEGREES = [1, 1, 2]
ARROWS = [('o', 'a', 'u'), ('o', 'b', 'w')] + [
    (VERTICES[1+t], VERTICES[1+(t+DEGREES[j]) % 3], f'x{j}_{t}')
    for t in range(3) for j in range(3)
]


def algebra():
    path = qpa.PathAlgebra(qpa.Field.prime(5), qpa.Quiver(VERTICES, ARROWS))
    def x(j, t):
        return path.generator(f'x{j}_{t % 3}')
    u, w = path.generator('u'), path.generator('w')
    relations = []
    for t in range(3):
        relations += [x(j,t)*x(j,t+DEGREES[j]) for j in range(3)]
        relations += [x(i,t)*x(j,t+DEGREES[i]) + x(j,t)*x(i,t+DEGREES[j])
                      for i in range(3) for j in range(i+1,3)]
    relations += [u*x(2,0)-w*x(0,1), u*x(0,0), u*x(1,0), w*x(1,1), w*x(2,1)]
    relations += [u*x(2,0)*x(j,2) for j in range(3)]
    return path.quotient(relations)


def serialize(module):
    end = module.endomorphism_algebra()
    radical_dimension = len(end.radical_basis_matrices)
    assert end.dimension - radical_dimension == 1, 'absolute indecomposability not certified'
    return {
        'dimension_vector': module.dimension_vector,
        'endomorphism_dimension': end.dimension,
        'endomorphism_radical_dimension': radical_dimension,
        'actions': {
            arrow[2]: [[int(entry.representative) for entry in row] for row in matrix]
            for arrow, matrix in zip(ARROWS, module.arrow_matrices, strict=True)
            if module.dimension_vector[VERTICES.index(arrow[0])]
            and module.dimension_vector[VERTICES.index(arrow[1])]
        },
    }


def deserialize(A, saved):
    module = A.module_from_integer_matrices(saved['dimension_vector'], list(saved['actions'].items()))
    end = module.endomorphism_algebra()
    assert end.dimension == saved['endomorphism_dimension']
    assert len(end.radical_basis_matrices) == saved['endomorphism_radical_dimension']
    assert end.dimension - len(end.radical_basis_matrices) == 1
    return module


def boundary(A):
    assert int(A.dimension()) == 28
    projectives, injectives = A.indecomposable_projectives(), A.indecomposable_injectives()
    assert len(projectives) == len(injectives) == 4
    P = projectives[0]
    N = P.radical()
    S = P.radical_inclusion().cokernel()
    assert P.dimension_vector == [1,1,1,1]
    assert N.dimension_vector == [0,1,1,1] and len(N.decompose()) == 1
    assert S.dimension_vector == [1,0,0,0] and S.is_injective and not S.is_projective
    seeds = [(f'I{i}', M, 'ending') for i,M in enumerate(injectives)]
    seeds += [(f'P{i}', M, 'starting') for i,M in enumerate(projectives)]
    radicals, quotients = [], []
    for i,P in enumerate(projectives):
        parts = P.radical().decompose()
        assert len(parts) == 1
        radicals.append([serialize(M) for M in parts])
        seeds.append((f'radP{i}', parts[0], 'starting'))
    expected = {0: [], 1: [[0,2,2,3],[1,0,0,0]],
                2: [[0,3,2,2],[1,0,0,0]], 3: [[1,2,3,2]]}
    for i,I in enumerate(injectives):
        quotient = I.socle_inclusion().cokernel()
        parts = quotient.decompose() if quotient.dimension else []
        assert sorted(M.dimension_vector for M in parts) == sorted(expected[i])
        quotients.append([serialize(M) for M in parts])
        for M in parts:
            if M.dimension_vector == S.dimension_vector:
                assert M.isomorphic_to(S)
            else:
                seeds.append((f'I{i}/soc', M, 'ending'))
    assert len(seeds) == 15
    return seeds, radicals, quotients


def sequence(module, side, max_middle=2):
    pair = module.almost_split_sequence(side)
    assert pair is not None
    inc, epi = pair
    assert inc.is_injective and epi.is_surjective and inc.compose(epi).is_zero
    assert inc.source.dimension + epi.range.dimension == inc.range.dimension
    parts = inc.range.decompose()
    assert len(parts) >= 1
    if max_middle is not None:
        assert len(parts) <= max_middle
    return {'first': serialize(inc.source), 'last': serialize(epi.range),
            'middle': [serialize(M) for M in parts]}


def compare_parts(A, left, right):
    remaining = [deserialize(A, M) for M in right]
    for record in left:
        module = deserialize(A, record)
        index = next((i for i,M in enumerate(remaining) if module.isomorphic_to(M)), None)
        assert index is not None, 'nonisomorphic saved decomposition'
        remaining.pop(index)
    assert not remaining


def syzygy_family(A, output, verify):
    """Check the four nonzero F5 parameters against the explicit proof models."""
    saved = json.loads(output.read_text()) if verify else None
    result = {'schema_version': 1, 'kind': 'syzygy-family', 'field': 'F_5',
              'engine': 'qpa-rust Python binding', 'engine_version': version('qpa-rust'),
              'module_side': 'right', 'path_products': 'traversal order',
              'scope': 'all four nonzero F5 parameters; universal statement proved separately',
              'parameters': {}}
    if saved is not None:
        assert saved['kind'] == result['kind'] and saved['field'] == 'F_5'
        assert set(saved['parameters']) == {'1', '2', '3', '4'}
    for parameter in range(1, 5):
        M = A.module_from_integer_matrices([1,1,1,1], [
            ('u', [[1]]), ('w', [[1]]), ('x0_2', [[1]]), ('x2_2', [[parameter]])])
        K = M.first_syzygy()
        assert K.dimension_vector == [0,3,2,3] and not K.is_projective
        parts = [serialize(X) for X in K.decompose()]
        end = K.endomorphism_algebra()
        if parameter == 4:
            expected = [serialize(A.simple_modules()[3]),
                        serialize(A.indecomposable_projectives()[3].radical())]
            compare_parts(A, parts, expected)
            assert end.dimension == 4 and len(end.radical_basis_matrices) == 2
        else:
            inverse = pow(parameter, -1, 5)
            model = A.module_from_integer_matrices([0,3,2,3], [
                ('x0_0', [[0,0],[0,1],[0,0]]),
                ('x1_0', [[0,1],[0,0],[0,0]]),
                ('x2_0', [[1,0,0],[0,0,1],[0,0,0]]),
                ('x0_1', [[0,1,0],[0,0,0]]),
                ('x1_1', [[0,0,inverse],[0,0,0]]),
                ('x2_1', [[0,0,0],[0,0,-1]]),
                ('x0_2', [[0,0,0],[0,0,0],[0,0,1]]),
                ('x1_2', [[0,0,1],[0,0,-inverse],[0,0,0]])])
            assert K.isomorphic_to(model)
            expected = [serialize(model)]
            assert end.dimension == 3 and len(end.radical_basis_matrices) == 2
        record = {'seed': serialize(M), 'syzygy_summands': parts,
                  'proof_model_summands': expected,
                  'endomorphism_dimension': end.dimension,
                  'endomorphism_radical_dimension': len(end.radical_basis_matrices)}
        if saved is not None:
            old = saved['parameters'][str(parameter)]
            assert deserialize(A, old['seed']).isomorphic_to(M)
            for key in ['syzygy_summands', 'proof_model_summands']:
                compare_parts(A, old[key], record[key])
            for key in ['endomorphism_dimension', 'endomorphism_radical_dimension']:
                assert old[key] == record[key]
        result['parameters'][str(parameter)] = record
        print('parameter', parameter, 'summands', len(parts), 'End dimension', end.dimension, flush=True)
    if verify:
        print('PASS: four syzygies, explicit proof models and endomorphism dimensions replayed.')
    else:
        result['date'] = datetime.now().astimezone().isoformat(timespec='seconds')
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(result, indent=2)+'\n')
        print(output)


def exceptional_tops(A, output, verify):
    """Check the matrix syzygy model and three members of the unbounded family."""
    saved = json.loads(output.read_text()) if verify else None
    cases = []
    for m in [1, 2, 3]:
        r = 2*m-1
        X = [[-int(i == j) + int(i < m-1 and j == m+i)
              for j in range(r)] for i in range(r)]
        Y = [[int(1 <= i < m and j == m+i-1)
              for j in range(r)] for i in range(r)]
        cases.append((f'family-{m}', X, Y, m, 1+m*(m-1)))
    # The singular-X example distinguishes XY from Y in the general formula.
    cases += [('singular-X', [[-1,0],[0,0]], [[0,0],[1,0]], 1, 1),
              ('no-simple-top', [[-1,0],[0,0]], [[1,0],[0,0]], 0, 2)]
    result = {'schema_version': 1, 'kind': 'exceptional-tops', 'field': 'F_5',
              'engine': 'qpa-rust Python binding', 'engine_version': version('qpa-rust'),
              'module_side': 'right', 'path_products': 'traversal order',
              'scope': 'five specified matrix pairs; unbounded assertion proved separately',
              'cases': {}}
    if saved is not None:
        assert saved['kind'] == result['kind'] and saved['field'] == 'F_5'
        assert set(saved['cases']) == {label for label, *_ in cases}
    S = A.simple_modules()[3]
    for label, X, Y, expected, expected_end in cases:
        r = len(X)
        I = [[int(i == j) for j in range(r)] for i in range(r)]
        actions = [('u', I), ('w', X), ('x0_2', I), ('x2_2', I), ('x1_2', Y)]
        M = A.module_from_integer_matrices([r]*4, actions)
        end = M.endomorphism_algebra()
        assert end.dimension == expected_end
        if label.startswith('family-'):
            assert len(end.radical_basis_matrices) == expected_end-1
        # Blocks use p,q,h at a; r,d at b; s,z02,z12 at c.
        dims = [0,3*r,2*r,3*r]
        model_actions = {}
        def block(arrow, source_block, target_block, matrix, sign=1):
            source, target, _ = next(a for a in ARROWS if a[2] == arrow)
            rows, cols = dims[VERTICES.index(source)], dims[VERTICES.index(target)]
            mat = model_actions.setdefault(arrow, [[0]*cols for _ in range(rows)])
            for i in range(r):
                for j in range(r):
                    mat[source_block*r+i][target_block*r+j] += sign*matrix[i][j]
        block('x0_0', 1, 1, I)
        block('x1_0', 0, 1, I)
        block('x2_0', 0, 0, I)
        block('x2_0', 0, 1, I, -1)
        block('x2_0', 1, 0, Y, -1)
        block('x2_0', 1, 2, I)
        block('x0_1', 0, 0, I)
        block('x0_1', 0, 1, X)
        block('x1_1', 0, 2, X)
        block('x2_1', 1, 2, I, -1)
        block('x0_2', 2, 2, I)
        block('x1_2', 1, 2, I, -1)
        model = A.module_from_integer_matrices(dims, list(model_actions.items()))
        K = M.first_syzygy()
        assert K.isomorphic_to(model)
        parts = K.decompose()
        multiplicity = sum(U.isomorphic_to(S) for U in parts)
        top = K.radical_inclusion().cokernel()
        assert top.dimension_vector == [0,2*r,r,expected]
        assert multiplicity == expected
        record = {'X': X, 'Y': Y, 'seed_dimension_vector': M.dimension_vector,
                  'seed_endomorphism_dimension': end.dimension,
                  'seed_endomorphism_radical_dimension': len(end.radical_basis_matrices),
                  'syzygy_dimension_vector': K.dimension_vector,
                  'syzygy_top_dimension_vector': top.dimension_vector,
                  'simple_c_direct_summand_multiplicity': multiplicity,
                  'syzygy_summands': [serialize(U) for U in parts]}
        if saved is not None:
            old = saved['cases'][label]
            for key in record.keys() - {'syzygy_summands'}:
                assert old[key] == record[key], (label, key)
            compare_parts(A, old['syzygy_summands'], record['syzygy_summands'])
        result['cases'][label] = record
        print(label, 'simple-c multiplicity', multiplicity, 'syzygy summands', len(parts), flush=True)
    if verify:
        print('PASS: five matrix syzygy models and simple summand multiplicities replayed.')
    else:
        result['date'] = datetime.now().astimezone().isoformat(timespec='seconds')
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(result, indent=2)+'\n')
        print(output)


def thin_forms(A, output, verify):
    """Check the 27 constant representatives in the proved thin-module covering list."""
    specs = [([1,0,0,0], []), ([1,0,1,0], ['w']),
             ([1,0,1,1], ['w','x2_2']), ([1,1,0,0], ['u'])]
    rows = [([1,1,0,1], ['u','xj_2']), ([1,1,1,0], ['w','xj_0']),
            ([1,1,1,0], ['u','x2_1']), ([1,1,1,0], ['u','w']),
            ([1,1,1,1], ['w','xj_2','x2_2']),
            ([1,1,1,1], ['w','xj_0','x2_2']),
            ([1,1,1,1], ['w','xj_0','x2_0']),
            ([1,1,1,1], ['u','xj_2','x2_2']),
            ([1,1,1,1], ['u','x2_1','xj_2']),
            ([1,1,1,1], ['u','xj_1','x2_1']),
            ([1,1,1,1], ['u','w','x2_2']),
            ([1,1,1,1], ['u','w','xj_2']),
            ([1,1,1,1], ['u','w','x1_2','x2_2']),
            ([1,1,1,1], ['u','w','x2_0','x0_1'])]
    for dims, arrows in rows:
        for j in (range(2) if any('j' in arrow for arrow in arrows) else [0]):
            specs.append((dims, [arrow.replace('j', str(j)) for arrow in arrows]))
    assert len(specs) == 27
    result = {'schema_version': 1, 'kind': 'thin-forms', 'field': 'F_5',
              'engine': 'qpa-rust Python binding', 'engine_version': version('qpa-rust'),
              'algebra_dimension': int(A.dimension()), 'module_side': 'right',
              'path_products': 'traversal order', 'complete': False,
              'scope': '27 constant thin forms, ending sequences except projectives',
              'forms': {}}
    saved = json.loads(output.read_text()) if output.exists() else None
    if verify:
        assert saved is not None and saved['complete']
        assert set(saved['forms']) == {str(i) for i in range(1, 28)}
    if saved is not None:
        for key in ['schema_version','kind','field','algebra_dimension','module_side','path_products']:
            assert saved[key] == result[key]
    for i, (dims, arrows) in enumerate(specs):
        label = str(i+1)
        M = A.module_from_integer_matrices(dims, [(arrow, [[1]]) for arrow in arrows])
        seed = serialize(M)
        old = saved['forms'].get(label) if saved else None
        if old is not None:
            assert deserialize(A, old['seed']).isomorphic_to(M)
        if old is not None and not verify:
            record = old
        else:
            print('thin form', label, arrows, 'projective', M.is_projective, flush=True)
            record = {'seed': seed, 'projective': M.is_projective,
                      'sequence': None if M.is_projective else sequence(M, 'ending', None)}
            if verify:
                assert old is not None and old['projective'] == record['projective']
                if not M.is_projective:
                    for key in ['first','last']:
                        assert deserialize(A, old['sequence'][key]).isomorphic_to(
                            deserialize(A, record['sequence'][key]))
                    compare_parts(A, old['sequence']['middle'], record['sequence']['middle'])
        result['forms'][label] = record
        if not verify:
            result['date'] = datetime.now().astimezone().isoformat(timespec='seconds')
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(json.dumps(result, indent=2)+'\n')
        count = None if record['projective'] else len(record['sequence']['middle'])
        print('thin form', label, 'middle count', count, flush=True)
    result['complete'] = True
    if not verify:
        output.write_text(json.dumps(result, indent=2)+'\n')
    print('PASS: all 27 thin forms completed.', output, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--verify', action='store_true')
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--syzygy-family', action='store_true')
    modes.add_argument('--exceptional-tops', action='store_true')
    modes.add_argument('--thin-forms', action='store_true')
    args = parser.parse_args()
    if args.output is None:
        name = ('thin-forms.json' if args.thin_forms else
                'exceptional-tops.json' if args.exceptional_tops else
                'syzygy-family.json' if args.syzygy_family else 'certificate.json')
        args.output = Path('data/auslander-questions/three-graded-two-middle-candidate') / name
    A = algebra()
    if args.thin_forms:
        thin_forms(A, args.output, args.verify)
        return
    if args.exceptional_tops:
        exceptional_tops(A, args.output, args.verify)
        return
    if args.syzygy_family:
        syzygy_family(A, args.output, args.verify)
        return
    seeds, radicals, quotients = boundary(A)
    result = {'schema_version': 1, 'algebra_dimension': 28,
              'engine': 'qpa-rust Python binding', 'engine_version': version('qpa-rust'),
              'field': 'F_5', 'module_side': 'right', 'path_products': 'traversal order',
              'scope': '15 designated boundary sequences with absolute indecomposability; no global alpha bound',
              'vertices': VERTICES, 'arrows': ARROWS, 'projective_radicals': radicals,
              'injective_socle_quotients': quotients, 'sequences': {}}
    saved = json.loads(args.output.read_text()) if args.verify else None
    if saved is not None:
        assert saved['schema_version'] == 1 and saved['algebra_dimension'] == 28
        assert saved['field'] == 'F_5' and saved['module_side'] == 'right'
        assert set(saved['sequences']) == {label for label,_,_ in seeds}
        for key, fresh in [('projective_radicals', radicals), ('injective_socle_quotients', quotients)]:
            assert len(saved[key]) == len(fresh)
            for a,b in zip(saved[key], fresh, strict=True):
                compare_parts(A, a, b)
    for label, M, side in seeds:
        record = sequence(M, side)
        if label == 'I0':
            assert len(record['middle']) == 2
        if saved is not None:
            old = saved['sequences'][label]
            assert old['side'] == side
            assert deserialize(A, old['seed']).isomorphic_to(M)
            for key in ['first', 'last']:
                assert deserialize(A, old[key]).isomorphic_to(deserialize(A, record[key]))
            compare_parts(A, old['middle'], record['middle'])
        result['sequences'][label] = {'side': side, 'seed': serialize(M), **record}
        print(label, side, len(record['middle']), flush=True)
    if saved is not None:
        print('PASS: all 15 sequences and the complete boundary replayed up to isomorphism.')
    else:
        result['date'] = datetime.now().astimezone().isoformat(timespec='seconds')
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2)+'\n')
        print(args.output)


if __name__ == '__main__':
    main()
