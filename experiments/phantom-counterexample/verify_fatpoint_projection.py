"""Check finite inputs to the class-zero fat-point projection construction.

All quotient-algebra, module, and Ext operations use QPA over Q. The theorem
for every n>=2 and the completed deformation hull are proved in the note;
this verifier checks the five explicit parameters n=2,...,6.
"""
from __future__ import annotations

import argparse
from importlib.metadata import version
import json
from pathlib import Path

import qpa


def build(n: int):
    if n < 2:
        raise ValueError('The nontrivial deformation construction requires n>=2')
    field = qpa.Field.rational()
    names = ['a', 'b'] + [f'c{i}' for i in range(n)] + ['e']
    quiver = qpa.Quiver(['1', '2', '3'],
        [('1', '2', 'a'), ('1', '2', 'b')] +
        [('2', '3', name) for name in names[2:]])
    path = qpa.PathAlgebra(field, quiver)
    a, b = path.generator('a'), path.generator('b')
    c = [path.generator(f'c{i}') for i in range(n)]
    e = path.generator('e')
    relations = [a*c[i+1] - b*c[i] for i in range(n-1)]
    relations += [b*c[-1], a*e-b*e]
    algebra = path.quotient(relations)
    u_values = [1, 0] + [1] + [0]*(n-1) + [0]
    e_values = [1, 1] + [0]*n + [1]
    modules = {
        name: algebra.module_from_integer_matrices([1, 1, 1],
            [(arrow, [[value]]) for arrow, value in zip(names, values)])
        for name, values in [('U', u_values), ('E', e_values)]
    }
    return algebra, modules


def verify(n: int):
    algebra, modules = build(n)
    dimension = int(algebra.dimension())
    assert dimension == 2*n+7, (n, dimension)
    simple_pd = [m.projective_dimension(3) for m in algebra.simple_modules()]
    assert simple_pd == [2, 1, 0], (n, simple_pd)
    expected = {'U,U': [1, 1, 1], 'E,E': [1, 0, 0],
                'U,E': [0, 0, 1], 'E,U': [0, 0, 1]}
    table = {}
    for source, module in modules.items():
        syzygy = module.first_syzygy()
        for target, other in modules.items():
            key = f'{source},{target}'
            table[key] = [len(module.hom_basis_to(other) or []),
                          module.ext1(other).dimension,
                          syzygy.ext1(other).dimension]
            assert table[key] == expected[key], (n, key, table[key])
    return {'n': n, 'algebra_dimension': dimension,
            'simple_projective_dimensions': simple_pd,
            'ext_dimensions_0_1_2': table,
            'projected_self_hom_dimensions_from_proved_triangle': [1, 1, 1, 1],
            'deformation_hull_from_proof': f'Q[t]/(t^{n})'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path,
        default=Path('data/phantom-counterexample/fatpoint-projection.json'))
    args = parser.parse_args()
    result = {
        'schema': 1,
        'backend': {'name': 'qpa-rust Python binding', 'version': version('qpa-rust')},
        'field': 'Q',
        'conventions': 'Right modules with row matrices; traversal-order products.',
        'scope': 'Exact module checks for n=2,3,4,5,6 only; the all-n theorem and deformation claims use the linked proof.',
        'cases': [verify(n) for n in range(2, 7)],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'passed', 'certificate': str(args.output),
        'parameters': [c['n'] for c in result['cases']],
        'dimensions': [c['algebra_dimension'] for c in result['cases']],
        'ext_pairs': 4*len(result['cases'])}, indent=2))


if __name__ == '__main__':
    main()
