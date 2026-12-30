#!/usr/bin/env python3
"""Fixed certificate for Schiffler--Serhiyenko Conjecture 8.3.

    uv run python experiments/homological-implications/dimer_individual_syzygy_counterexample.py --write data/homological-implications/dimer-individual-syzygy-counterexample.json
    uv run python experiments/homological-implications/dimer_individual_syzygy_counterexample.py data/homological-implications/dimer-individual-syzygy-counterexample.json

All algebra and module operations use the source-faithful Python QPA engine.
The checker reconstructs one fixed witness; it performs no candidate search.
"""
from __future__ import annotations

import argparse
import importlib.metadata
import json
from datetime import datetime, timezone
from pathlib import Path

import qpa


ARROWS = [[1, 2, 'a'], [2, 3, 'b'], [3, 1, 'c'], [1, 4, 'd'],
          [4, 3, 'e'], [3, 5, 'f'], [5, 2, 'g'], [5, 6, 'h'],
          [6, 3, 'i'], [2, 7, 'j'], [7, 1, 'k'], [3, 8, 'l'],
          [8, 4, 'm']]
SPEC = {
    'field': {'kind': 'prime', 'characteristic': 3},
    'vertices': 8, 'arrows': ARROWS,
    'potential': [[1, ['a', 'b', 'c']], [-1, ['c', 'd', 'e']],
                  [-1, ['b', 'f', 'g']], [1, ['f', 'h', 'i']],
                  [-1, ['a', 'j', 'k']], [1, ['e', 'l', 'm']]],
    'module_side': 'right', 'path_product': 'traversal order',
    'M': {
        'dimension_vector': [1, 1, 2, 1, 0, 1, 1, 1],
        'arrow_matrices': {
            'a': [[0]], 'b': [[1, 1]], 'c': [[0], [1]], 'd': [[1]],
            'e': [[0, 0]], 'i': [[0, 1]], 'j': [[1]], 'k': [[1]],
            'l': [[0], [1]], 'm': [[1]],
        },
    },
}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def encode(module):
    return {'dimension_vector': module.dimension_vector,
            'arrow_matrices': [[[entry.representative for entry in row]
                                for row in matrix]
                               for matrix in module.arrow_matrices]}


def construct(spec):
    require(spec == SPEC, 'Certificate does not specify the fixed witness')
    path = qpa.PathAlgebra(qpa.Field.prime(3),
                          qpa.Quiver.indexed(8, [tuple(a) for a in ARROWS]))
    derivatives = {}
    for sign, cycle in spec['potential']:
        for index, arrow in enumerate(cycle):
            word = cycle[index + 1:] + cycle[:index]
            term = path.generator(word[0])
            for name in word[1:]:
                term = term * path.generator(name)
            if sign < 0:
                term = -term
            derivatives[arrow] = derivatives[arrow] + term if arrow in derivatives else term
    algebra = path.quotient([derivatives[a[2]] for a in ARROWS])
    module = algebra.module_from_integer_matrices(
        spec['M']['dimension_vector'],
        [(name, matrix) for name, matrix in spec['M']['arrow_matrices'].items()])
    return algebra, module


def calculate(spec):
    algebra, M = construct(spec)
    require(int(algebra.dimension()) == 37, 'Expected algebra dimension 37')
    require(M.is_indecomposable, 'M must be indecomposable')
    require(not M.is_projective, 'M must be nonprojective')
    require(len(M.hom_basis_to(M)) == 1, 'Expected End(M) to have dimension 1')
    projectives, simples = algebra.indecomposable_projectives(), algebra.simple_modules()
    omega_chain = []
    X = simples[1]
    for _ in range(3):
        X = X.first_syzygy()
        omega_chain.append(X)
    require(X.isomorphic_to(M), 'M must be Ω³S₂, without discarding projective summands')
    resolution = M.projective_resolution()
    P0 = qpa.MatrixModule.direct_sum([projectives[1], projectives[5]])
    P1 = qpa.MatrixModule.direct_sum([projectives[0], projectives[7]])
    require(resolution.object(0).isomorphic_to(P0), 'Expected projective cover P₂⊕P₆')
    require(resolution.object(1).isomorphic_to(P1), 'Expected next projective P₁⊕P₈')
    require(M.first_syzygy().dimension_vector == [1, 0, 0, 1, 0, 0, 0, 1],
            'Expected ΩM supported at vertices 1, 4, 8')
    tau_M = M.d_tr()
    hom = M.hom_basis_to(tau_M)
    require(len(hom) == 1, 'Expected dim Hom(M,τM)=1')
    require(not hom[0].is_zero, 'The recorded map to τM must be nonzero')
    ext_dimension = M.ext1(M).dimension
    require(ext_dimension == 0, 'M should still be rigid')
    answer = {
        'algebra_dimension': int(algebra.dimension()),
        'projective_dimension_vectors': [P.dimension_vector for P in projectives],
        'M': encode(M), 'M_indecomposable': True, 'M_nonprojective': True,
        'M_endomorphism_dimension': len(M.hom_basis_to(M)),
        'omega_chain_from_S2': [encode(X) for X in omega_chain],
        'M_is_third_syzygy_S2': True,
        'minimal_presentation': {'P0_vertices': [2, 6], 'P1_vertices': [1, 8]},
        'omega_M': encode(M.first_syzygy()),
        'Hom_P0_M_dimension': len(P0.hom_basis_to(M)),
        'Hom_P1_M_dimension': len(P1.hom_basis_to(M)),
        'tau_M': encode(tau_M), 'Hom_M_tau_M_dimension': len(hom),
        'nonzero_map_M_to_tau_M': [
            [[entry.representative for entry in row] for row in matrix]
            for matrix in hom[0].vertex_matrices],
        'Ext1_M_M_dimension': ext_dimension,
    }
    require(answer['Hom_P0_M_dimension'] == answer['Hom_P1_M_dimension'] == 2,
            'Presentation Hom spaces must both have dimension 2')
    return answer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate', type=Path, nargs='?')
    parser.add_argument('--write', type=Path)
    args = parser.parse_args()
    require(bool(args.write) != bool(args.certificate),
            'Supply exactly one of --write OUTPUT or CERTIFICATE')
    if args.write:
        record = {
            'schema': 1,
            'provenance': {
                'constructing_agent': '/root/fresh_candidates',
                'generated_utc': datetime.now(timezone.utc).isoformat(),
                'engine': 'source-faithful Python QPA',
                'qpa_rust_version': importlib.metadata.version('qpa-rust'),
                'scope': 'one fixed algebra and module over F_3',
                'independent_mathematical_audit': False,
            },
            'specification': SPEC,
            'computed': calculate(SPEC),
        }
        args.write.parent.mkdir(parents=True, exist_ok=True)
        args.write.write_text(json.dumps(record, indent=2) + '\n')
        print(json.dumps({'status': 'GENERATED', 'path': str(args.write)}))
    else:
        record = json.loads(args.certificate.read_text())
        require(record.get('schema') == 1, 'Unsupported certificate schema')
        actual = calculate(record['specification'])
        require(actual == record['computed'], 'Computed certificate mismatch')
        print(json.dumps({
            'status': 'PASS', 'field': 'F_3',
            'qpa_rust_version': importlib.metadata.version('qpa-rust'),
            'algebra_dimension': actual['algebra_dimension'],
            'M_is_third_syzygy_S2': True,
            'M_endomorphism_dimension': actual['M_endomorphism_dimension'],
            'Hom_M_tau_M_dimension': actual['Hom_M_tau_M_dimension'],
            'Ext1_M_M_dimension': actual['Ext1_M_M_dimension'],
        }, indent=2))


if __name__ == '__main__':
    main()
