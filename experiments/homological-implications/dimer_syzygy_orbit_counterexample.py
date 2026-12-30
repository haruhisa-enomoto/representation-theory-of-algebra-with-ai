#!/usr/bin/env python3
"""Fixed certificate for Schiffler--Serhiyenko Conjecture 6.9.

    uv run python experiments/homological-implications/dimer_syzygy_orbit_counterexample.py --write data/homological-implications/dimer-syzygy-orbit-counterexample.json
    uv run python experiments/homological-implications/dimer_syzygy_orbit_counterexample.py data/homological-implications/dimer-syzygy-orbit-counterexample.json

All algebra/module operations use the source-faithful Python QPA engine.
No representation census or search is used by this certificate checker.
"""
from __future__ import annotations

import argparse
import importlib.metadata
import json
from datetime import datetime, timezone
from pathlib import Path

import qpa


ARROWS = [[1, 2, 'a'], [2, 3, 'p0'], [3, 4, 'p1'], [4, 5, 'p2'],
          [5, 1, 'p3'], [2, 6, 'q0'], [6, 7, 'q1'], [7, 8, 'q2'], [8, 1, 'q3']]
CYCLES = [['a', 'p0', 'p1', 'p2', 'p3'], ['a', 'q0', 'q1', 'q2', 'q3']]
SPEC = {
    'field': {'kind': 'prime', 'characteristic': 3},
    'vertices': 8, 'arrows': ARROWS,
    'potential': [[1, CYCLES[0]], [-1, CYCLES[1]]],
    'module_side': 'right', 'path_product': 'traversal order',
    'vertex_involution': [1, 2, 6, 7, 8, 3, 4, 5],
    'M': {'dimension_vector': [1, 1, 0, 0, 1, 1, 1, 0],
          'identity_arrows': ['p3', 'a', 'q0', 'q1']},
    'N': {'dimension_vector': [1, 1, 1, 1, 0, 0, 0, 1],
          'identity_arrows': ['q3', 'a', 'p0', 'p1']},
}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def construct(spec):
    require(spec == SPEC, 'The certificate does not specify the fixed witness')
    path = qpa.PathAlgebra(qpa.Field.prime(3),
                          qpa.Quiver.indexed(8, [tuple(a) for a in ARROWS]))
    derivatives = {}
    for sign, cycle in spec['potential']:
        for index, arrow in enumerate(cycle):
            word = cycle[index+1:] + cycle[:index]
            term = path.generator(word[0])
            for name in word[1:]:
                term = term * path.generator(name)
            if sign == -1:
                term = -term
            derivatives[arrow] = derivatives[arrow] + term if arrow in derivatives else term
    algebra = path.quotient([derivatives[a[2]] for a in ARROWS])
    modules = []
    for label in ('M', 'N'):
        record = spec[label]
        dimensions = record['dimension_vector']
        matrices = [(name, [[int(name in record['identity_arrows'])]])
                    for source, target, name in ARROWS
                    if dimensions[source-1] and dimensions[target-1]]
        modules.append(algebra.module_from_integer_matrices(dimensions, matrices))
    return algebra, modules[0], modules[1]


def encode(module):
    return {'dimension_vector': module.dimension_vector,
            'arrow_matrices': [[[x.representative for x in row] for row in matrix]
                               for matrix in module.arrow_matrices]}


def calculate(spec):
    algebra, M, N = construct(spec)
    projectives, simples = algebra.indecomposable_projectives(), algebra.simple_modules()
    require(M.is_indecomposable and N.is_indecomposable, 'The modules must be indecomposable')
    require(M.isomorphic_to(simples[3].first_syzygy()), 'M must equal ΩS4')
    require(N.isomorphic_to(simples[6].first_syzygy()), 'N must equal ΩS7')
    sigma = spec['vertex_involution']
    require(N.dimension_vector == [M.dimension_vector[sigma[i]-1] for i in range(8)],
            'N has the wrong involution-transformed dimensions')
    arrow_sigma = {'a': 'a', **{f'p{i}': f'q{i}' for i in range(4)},
                   **{f'q{i}': f'p{i}' for i in range(4)}}
    require(set(spec['N']['identity_arrows']) ==
            {arrow_sigma[x] for x in spec['M']['identity_arrows']}, 'N is not σM')
    resolution = N.projective_resolution()
    require(resolution.object(0).isomorphic_to(projectives[7]), 'Projective cover must be P8')
    require(resolution.object(1).isomorphic_to(projectives[5]), 'Next projective must be P6')
    require(N.first_syzygy().isomorphic_to(simples[5]), 'Kernel of P8→N must be S6')
    maps = projectives[5].hom_basis_to(projectives[7])
    require(len(maps) == 1, 'Expected one-dimensional Hom(P6,P8)')
    require(maps[0].image_module().isomorphic_to(simples[5]), 'Presentation image must be S6')
    require(maps[0].cokernel().isomorphic_to(N), 'Presentation cokernel must be N')
    tau_N = N.d_tr()
    hom_cross = len(M.hom_basis_to(tau_N))
    require(hom_cross == 1, 'Expected dim Hom(M,τN)=1')
    T = qpa.MatrixModule.direct_sum([M, N])
    require(len(T.hom_basis_to(T.d_tr())) > 0, 'The orbit sum should fail τ-rigidity')
    answer = {
        'algebra_dimension': int(algebra.dimension()),
        'projective_dimension_vectors': [p.dimension_vector for p in projectives],
        'M_endomorphism_dimension': len(M.hom_basis_to(M)),
        'N_endomorphism_dimension': len(N.hom_basis_to(N)),
        'M_is_syzygy_S4': True, 'N_is_syzygy_S7': True,
        'N_minimal_presentation_vertices': [6, 8],
        'N_first_syzygy_dimension_vector': N.first_syzygy().dimension_vector,
        'Hom_P8_M': len(projectives[7].hom_basis_to(M)),
        'Hom_P6_M': len(projectives[5].hom_basis_to(M)),
        'tau_N': encode(tau_N),
        'Hom_M_tau_N': hom_cross,
        'Hom_orbit_tau_orbit': len(T.hom_basis_to(T.d_tr())),
    }
    require(answer['algebra_dimension'] == 46, 'Expected algebra dimension 46')
    require(answer['Hom_P8_M'] == 0 and answer['Hom_P6_M'] == 1,
            'The minimal-presentation Hom obstruction is missing')
    return answer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate', type=Path, nargs='?')
    parser.add_argument('--write', type=Path)
    args = parser.parse_args()
    require(bool(args.write) != bool(args.certificate),
            'Supply exactly one of --write OUTPUT or CERTIFICATE')
    if args.write:
        certificate = {
            'schema': 1,
            'provenance': {'constructing_agent': '/root/fresh_candidates',
                           'generated_utc': datetime.now(timezone.utc).isoformat(),
                           'engine': 'source-faithful Python QPA',
                           'qpa_rust_version': importlib.metadata.version('qpa-rust'),
                           'scope': 'fixed witness over F_3',
                           'independent_mathematical_audit': False},
            'specification': SPEC, 'computed': calculate(SPEC),
        }
        args.write.parent.mkdir(parents=True, exist_ok=True)
        args.write.write_text(json.dumps(certificate, indent=2) + '\n')
        print(json.dumps({'status': 'GENERATED', 'path': str(args.write)}))
    else:
        certificate = json.loads(args.certificate.read_text())
        require(certificate.get('schema') == 1, 'Unsupported certificate schema')
        actual = calculate(certificate['specification'])
        require(actual == certificate['computed'], 'Computed certificate mismatch')
        print(json.dumps({'status': 'PASS', 'field': 'F_3',
                          'qpa_rust_version': importlib.metadata.version('qpa-rust'),
                          'algebra_dimension': actual['algebra_dimension'],
                          'M_is_syzygy_S4': True, 'N_is_syzygy_S7': True,
                          'Hom_M_tau_N': actual['Hom_M_tau_N'],
                          'Hom_orbit_tau_orbit': actual['Hom_orbit_tau_orbit']}, indent=2))


if __name__ == '__main__':
    main()
