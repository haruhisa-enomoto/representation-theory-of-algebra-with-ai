"""Finite checks for an unresolved AUS-047 candidate, never a global AR census."""
import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path

import qpa

VERTICES = ['o', 'a', 'b']
DEGREES = [0, 1, 1]
ARROWS = [('o', 'a', 'u'), ('o', 'b', 'w')] + [
    (VERTICES[1+t], VERTICES[1+(t+DEGREES[j]) % 2], f'x{j}_{t}')
    for t in range(2) for j in range(3)
]


def algebra():
    field = qpa.Field.prime(5)
    path = qpa.PathAlgebra(field, qpa.Quiver(VERTICES, ARROWS))
    def x(j, t):
        return path.generator(f'x{j}_{t % 2}')
    u, w = path.generator('u'), path.generator('w')
    relations = []
    for t in range(2):
        relations += [x(j,t)*x(j,t+DEGREES[j]) for j in range(3)]
        relations += [x(i,t)*x(j,t+DEGREES[i]) + x(j,t)*x(i,t+DEGREES[j])
                      for i in range(3) for j in range(i+1,3)]
    relations += [u*x(0,0)-w*x(1,1), u*x(1,0), u*x(2,0), w*x(0,1), w*x(2,1)]
    relations += [u*x(0,0)*x(j,0) for j in range(3)]
    return path.quotient(relations)


def serialize(module):
    return {
        'dimension_vector': module.dimension_vector,
        'actions': {
            arrow[2]: [[int(value.representative) for value in row] for row in matrix]
            for arrow, matrix in zip(ARROWS, module.arrow_matrices, strict=True)
            if module.dimension_vector[VERTICES.index(arrow[0])] and module.dimension_vector[VERTICES.index(arrow[1])]
        },
    }


def sequence_record(module, side):
    pair = module.almost_split_sequence(side)
    if pair is None:
        return None
    inc, epi = pair
    assert inc.is_injective and epi.is_surjective
    assert inc.compose(epi).is_zero
    assert inc.source.dimension + epi.range.dimension == inc.range.dimension
    parts = inc.range.decompose()
    return {
        'dimensions': [inc.source.dimension_vector, inc.range.dimension_vector,
                       epi.range.dimension_vector],
        'middle_summands': [serialize(part) for part in parts],
        'middle_count': len(parts),
    }


def check(field_name, boundary):
    A = algebra()
    projectives, injectives = A.indecomposable_projectives(), A.indecomposable_injectives()
    P = projectives[0]
    inc = P.radical_inclusion()
    N, S = inc.source, inc.cokernel()
    assert int(A.dimension()) == 20
    assert P.dimension_vector == [1,2,1]
    assert N.dimension_vector == [0,2,1]
    assert len(N.decompose()) == 1
    assert S.dimension_vector == [1,0,0] and S.is_injective and not S.is_projective
    local = sequence_record(S, 'ending')
    assert local['middle_count'] == 2
    result = {'algebra_dimension': 20, 'projective': serialize(P), 'radical': serialize(N),
              'simple_quotient': serialize(S), 'sequence_ending_quotient': local,
              'boundary_sequences': {}}
    if boundary:
        seeds = [('P'+str(i), M, 'starting') for i,M in enumerate(projectives)]
        seeds += [('I'+str(i), M, 'ending') for i,M in enumerate(injectives)]
        seeds += [('N', N, 'starting')]
        # Irreducible maps into a projective come from its radical.
        # P0's radical is the already included N.
        for i in [1, 2]:
            radical = projectives[i].radical()
            assert len(radical.decompose()) == 1
            seeds.append(('radP'+str(i), radical, 'starting'))
        # Irreducible maps out of an injective go to summands of I/soc I.
        # The common new-simple summand is already covered by I0:ending.
        expected = {0: [], 1: [[1,0,0], [1,3,4]], 2: [[0,4,3], [1,0,0]]}
        for i, injective in enumerate(injectives):
            quotient = injective.socle_inclusion().cokernel()
            parts = quotient.decompose() if quotient.dimension else []
            assert sorted(M.dimension_vector for M in parts) == sorted(expected[i])
            for module in parts:
                if module.dimension_vector == [1,0,0]:
                    assert module.isomorphic_to(S)
                    continue
                seeds.append(('I'+str(i)+'/soc', module, 'ending'))
        for label, module, side in seeds:
            print(field_name, label, side, flush=True)
            record = sequence_record(module, side)
            assert record is not None and record['middle_count'] <= 2
            result['boundary_sequences'][label+':'+side] = record
    return result


def deserialize(A, record):
    return A.module_from_integer_matrices(record['dimension_vector'], list(record['actions'].items()))


def compare_sequence(A, saved, fresh):
    assert saved['dimensions'] == fresh['dimensions']
    assert saved['middle_count'] == fresh['middle_count']
    remaining = [deserialize(A, item) for item in fresh['middle_summands']]
    for item in saved['middle_summands']:
        module = deserialize(A, item)
        match = next((i for i, candidate in enumerate(remaining) if module.isomorphic_to(candidate)), None)
        assert match is not None
        remaining.pop(match)
    assert not remaining


def compare_fields(saved, fresh):
    A = algebra()
    assert saved['algebra_dimension'] == fresh['algebra_dimension']
    for key in ['projective', 'radical', 'simple_quotient']:
        assert deserialize(A, saved[key]).isomorphic_to(deserialize(A, fresh[key]))
    compare_sequence(A, saved['sequence_ending_quotient'], fresh['sequence_ending_quotient'])
    assert saved['boundary_sequences'].keys() == fresh['boundary_sequences'].keys()
    for key in saved['boundary_sequences']:
        compare_sequence(A, saved['boundary_sequences'][key], fresh['boundary_sequences'][key])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = {'schema_version': 2, 'status': 'local conditions verified; global hypothesis open',
              'engine': {'name': 'qpa-rust Python binding', 'version': version('qpa-rust')},
              'conventions': 'right modules; row actions; traversal path products; vertices o,a,b',
              'scope': 'local quotient and eleven designated sequences over F_5, including every sequence with a projective or injective middle summand',
              'vertices': VERTICES, 'arrows': ARROWS, 'fields': {}}
    for name in ['F_5']:
        print(name, 'local quotient', flush=True)
        result['fields'][name] = check(name, boundary=name == 'F_5')
    if args.verify:
        saved = json.loads(args.output.read_text())
        assert saved['vertices'] == VERTICES
        assert saved['arrows'] == [list(arrow) for arrow in ARROWS]
        assert saved['scope'] == result['scope']
        assert saved['fields'].keys() == result['fields'].keys()
        for name in result['fields']:
            compare_fields(saved['fields'][name], result['fields'][name])
        print('Finite certificate verified. The global hypothesis remains open.', flush=True)
    else:
        result['generated_at'] = datetime.now().astimezone().isoformat(timespec='seconds')
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2)+'\n')
        print('Finite certificate written. The global hypothesis remains open.', flush=True)


if __name__ == '__main__':
    main()
