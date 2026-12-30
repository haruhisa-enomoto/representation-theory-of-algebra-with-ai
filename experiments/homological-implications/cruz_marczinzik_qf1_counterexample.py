#!/usr/bin/env python3
"""Generate or check the fixed 21-dimensional QF-1 counterexample.

All algebra/module calculations use the source-faithful Python QPA engine.
This is a single-witness certificate checker, not a search program.

    uv run python experiments/homological-implications/cruz_marczinzik_qf1_counterexample.py --write data/homological-implications/cruz-marczinzik-qf1-counterexample.json
    uv run python experiments/homological-implications/cruz_marczinzik_qf1_counterexample.py data/homological-implications/cruz-marczinzik-qf1-counterexample.json
"""
from __future__ import annotations

import argparse
import importlib.metadata
import json
from pathlib import Path

import qpa


ARROWS = [
    [1, 5, 'u'], [2, 4, 'v'], [2, 4, 'w'], [3, 2, 'x'],
    [4, 1, 'y'], [4, 3, 'z'], [5, 2, 't'],
]
RELATIONS = [
    [[1, ['v', 'y']]], [[1, ['w', 'z']]],
    [[1, ['x', 'v']]], [[1, ['t', 'w']]],
    [[1, ['u', 't', 'v']]], [[1, ['w', 'y', 'u']]],
    [[1, ['z', 'x']], [-1, ['y', 'u', 't']]],
]
SPEC = {
    'field': {'kind': 'prime', 'characteristic': 3},
    'vertices': 5, 'arrows': ARROWS, 'relations': RELATIONS,
    'module_side': 'right', 'path_product': 'traversal order',
    'bad_module': {'dimension_vector': [1, 0, 0, 0, 1],
                   'nonzero_arrow_actions': [['u', [[1]]]]},
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def algebra_from_spec(spec: dict):
    require(spec == SPEC, 'Certificate presentation or field does not match the fixed witness')
    field = qpa.Field.prime(spec['field']['characteristic'])
    quiver = qpa.Quiver.indexed(spec['vertices'], [tuple(a) for a in spec['arrows']])
    path_algebra = qpa.PathAlgebra(field, quiver)
    relations = []
    for relation in spec['relations']:
        polynomial = None
        for coefficient, word in relation:
            require(coefficient in (-1, 1) and word, 'Unexpected relation term')
            term = path_algebra.generator(word[0])
            for arrow in word[1:]:
                term = term * path_algebra.generator(arrow)
            if coefficient == -1:
                term = -term
            polynomial = term if polynomial is None else polynomial + term
        relations.append(polynomial)
    return path_algebra.quotient(relations)


def projective_resolution_data(module, bound=5) -> list[list[int]]:
    resolution = module.projective_resolution()
    answer = []
    for degree in range(bound + 1):
        term = resolution.object(degree)
        require(term.is_projective, f'Resolution term {degree} is not projective')
        # The top gives the multiplicities of indecomposable projectives.
        answer.append([0] * 5 if term.is_zero else term.radical_series()[0])
    require(answer[-1] == [0] * 5, 'Projective resolution did not terminate')
    return answer


def injective_resolution_data(module, simples, bound=5) -> dict:
    resolution = module.injective_resolution()
    multiplicities, projective = [], []
    # QPA's injective resolution stores the original module in degree zero,
    # followed by I^0 in degree -1, I^1 in degree -2, etc.
    for index in range(bound + 1):
        term = resolution.object(-index - 1)
        require(term.is_injective, f'Coresolution term {index} is not injective')
        multiplicities.append([len(s.hom_basis_to(term)) for s in simples])
        projective.append(term.is_projective)
    require(multiplicities[-1] == [0] * 5, 'Injective coresolution did not terminate')
    return {'injective_multiplicities': multiplicities, 'terms_are_projective': projective}


def calculate(spec: dict) -> dict:
    algebra = algebra_from_spec(spec)
    simples = algebra.simple_modules()
    projectives = algebra.indecomposable_projectives()
    injectives = algebra.indecomposable_injectives()
    answer = {
        'dimension': int(algebra.dimension()),
        'global_dimension': int(algebra.global_dimension_bounded(5)),
        'dominant_dimension': int(algebra.dominant_dimension_bounded(5)),
        'projective_dimension_vectors': [p.dimension_vector for p in projectives],
        'injective_dimension_vectors': [i.dimension_vector for i in injectives],
        'projectives_are_injective': [p.is_injective for p in projectives],
        'injectives_are_projective': [i.is_projective for i in injectives],
        'simple_projective_dimensions': [s.projective_dimension(5) for s in simples],
        'simple_resolutions': [projective_resolution_data(s) for s in simples],
        'projective_coresolutions': [injective_resolution_data(p, simples) for p in projectives],
        'nonprojective_injective_resolutions': [projective_resolution_data(injectives[j]) for j in (3, 4)],
    }
    higher_translates = []
    for index, inj in enumerate(injectives):
        syzygy = inj
        for _ in range(3):
            syzygy = syzygy.first_syzygy()
        translated = syzygy.d_tr()
        expected_simple = None if index < 3 else index - 2
        if expected_simple is None:
            require(translated.is_zero, f'tau_4 I_{index+1} should vanish')
        else:
            require(translated.isomorphic_to(simples[expected_simple - 1]),
                    f'tau_4 I_{index+1} is not the expected simple')
        higher_translates.append({
            'dimension_vector': translated.dimension_vector,
            'is_zero': translated.is_zero,
            'isomorphic_simple': expected_simple,
            'projective_dimension': translated.projective_dimension(5),
        })
    answer['tau4_injectives'] = higher_translates
    bad = spec['bad_module']
    x = algebra.module_from_integer_matrices(
        bad['dimension_vector'], [(name, matrix) for name, matrix in bad['nonzero_arrow_actions']])
    answer['bad_module'] = {
        'endomorphism_dimension': len(x.hom_basis_to(x)),
        'is_indecomposable': x.is_indecomposable,
        'projective_dimension': x.projective_dimension(5),
        'injective_dimension': x.injective_dimension(5),
        'dominant_dimension': int(x.dominant_dimension(5)),
        'codominant_dimension': int(x.dual().dominant_dimension(5)),
    }
    require((answer['dimension'], answer['global_dimension'], answer['dominant_dimension']) == (21, 4, 4),
            'Dimension or higher Auslander invariants differ from the claimed values')
    require(answer['simple_projective_dimensions'] == [3, 3, 3, 4, 4],
            'Simple projective dimensions differ from the claimed values')
    require([d['projective_dimension'] for d in higher_translates] == [0, 0, 0, 3, 3],
            'Higher translate projective dimensions differ from the claimed values')
    require(answer['bad_module'] == {
        'endomorphism_dimension': 1, 'is_indecomposable': True,
        'projective_dimension': 4, 'injective_dimension': 4,
        'dominant_dimension': 0, 'codominant_dimension': 0,
    }, 'The stated module obstruction failed')
    return answer


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate', nargs='?', type=Path)
    parser.add_argument('--write', type=Path)
    args = parser.parse_args()
    require(bool(args.write) != bool(args.certificate), 'Provide either --write PATH or a certificate PATH')
    if args.write:
        certificate = {
            'schema': 'qf1-even-global-dimension-counterexample-v1',
            'constructing_agent': '/root/fresh_candidates',
            'date': '2026-09-27',
            'backend': {'name': 'source-faithful QPA Rust Python',
                        'package_version': importlib.metadata.version('qpa-rust')},
            'specification': SPEC,
            'computed': calculate(SPEC),
        }
        args.write.parent.mkdir(parents=True, exist_ok=True)
        args.write.write_text(json.dumps(certificate, indent=2) + '\n')
        print(f'Wrote exact GF(3) certificate: {args.write}')
    else:
        certificate = json.loads(args.certificate.read_text())
        require(certificate['schema'] == 'qf1-even-global-dimension-counterexample-v1', 'Unknown certificate schema')
        actual = calculate(certificate['specification'])
        require(actual == certificate['computed'], 'Certificate resolution tables or invariants do not match QPA')
        print('PASS: fixed GF(3) witness has dimension 21, global=dominant=4, pd tau_4(DA)=3,')
        print('and a brick with dominant=codominant=0 (projective=injective dimension 4).')
        print('All recorded finite resolution and translate tables match the certificate.')


if __name__ == '__main__':
    main()
