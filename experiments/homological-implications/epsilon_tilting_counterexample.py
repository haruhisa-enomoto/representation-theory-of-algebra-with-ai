#!/usr/bin/env python3
"""Fixed certificate for Brundan--Stroppel's epsilon-T conjecture.

uv run python experiments/homological-implications/epsilon_tilting_counterexample.py --write data/homological-implications/epsilon-tilting-counterexample.json
uv run python experiments/homological-implications/epsilon_tilting_counterexample.py data/homological-implications/epsilon-tilting-counterexample.json

This constructs one three-vertex algebra and checks explicit module data with
the source-faithful QPA engine. The filtration argument is in the proof note.
"""
from __future__ import annotations

import argparse
import importlib.metadata
import json
from datetime import datetime, timezone
from pathlib import Path

import qpa


SPEC = {
    'field': {'characteristic': 3, 'kind': 'prime'},
    'vertices': 3, 'arrows': [[1, 2, 'a'], [2, 3, 'b']], 'relations': [],
    'module_side': 'right', 'path_product': 'traversal order',
    'source_left_algebra': 'opposite of the displayed path algebra',
    'strata': [[1, 2], [3]], 'stratum_order': 'first < second',
    'epsilon': ['-', '+'],
    'standard_dimensions': [[1, 1, 0], [0, 1, 0], [0, 0, 1]],
    'proper_standard_dimensions': [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
    'costandard_dimensions': [[1, 0, 0], [1, 1, 0], [1, 1, 1]],
    'proper_costandard_dimensions': [[1, 0, 0], [0, 1, 0], [1, 1, 1]],
    'projective_counterexample_simple_vertex': 1,
    'injective_counterexample_simple_vertex': 2,
}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def interval(algebra, left, right):
    dimensions = [int(left <= v <= right) for v in range(1, 4)]
    return algebra.module_from_integer_matrices(
        dimensions, [(name, [[1]]) for source, target, name in SPEC['arrows']
                     if dimensions[source-1] and dimensions[target-1]])


def calculate(spec):
    require(spec == SPEC, 'Certificate must describe the fixed witness')
    algebra = qpa.PathAlgebra(qpa.Field.prime(3), qpa.Quiver.indexed(
        3, [tuple(arrow) for arrow in spec['arrows']])).quotient([])
    require(int(algebra.dimension()) == 6, 'Expected dimension 6')
    simples = algebra.simple_modules()
    projectives = algebra.indecomposable_projectives()
    injectives = algebra.indecomposable_injectives()
    D = [interval(algebra, 1, 2), simples[1], simples[2]]
    Dbar = simples
    N = injectives
    Nbar = [simples[0], simples[1], injectives[2]]
    for name, modules in [('standard', D), ('proper_standard', Dbar),
                          ('costandard', N), ('proper_costandard', Nbar)]:
        require([M.dimension_vector for M in modules] == spec[name+'_dimensions'],
                'Incorrect '+name+' dimension vectors')
    # The projective standard flags are 0→S3→P1→[1,2]→0,
    # 0→S3→P2→S2→0, and P3=S3.
    for index in (0, 1):
        maps = simples[2].hom_basis_to(projectives[index])
        require(len(maps) == 1, 'Expected unique S3 inclusion into a projective')
        require(maps[0].is_injective, 'Standard-flag map must be injective')
        require(maps[0].cokernel().isomorphic_to(D[index]),
                'Incorrect standard quotient')
    require(projectives[2].isomorphic_to(simples[2]), 'P3 must be S3')
    M, V = simples[0], simples[1]
    require(M.is_simple and M.is_indecomposable, 'M must be a simple indecomposable')
    require(M.isomorphic_to(injectives[0]), 'M must be I1')
    require(M.projective_dimension(2) == 1, 'Expected pd(S1)=1')
    require(M.first_syzygy().isomorphic_to(projectives[1]), 'Expected ΩS1=P2')
    require(not any(M.isomorphic_to(X) for X in D),
            'S1 must not be a standard object; simplicity then precludes a standard flag')
    require(V.injective_dimension(2) == 1, 'Expected id(S2)=1')
    require(not V.is_injective, 'S2 must be noninjective')
    require(V.isomorphic_to(D[1]) and V.isomorphic_to(Nbar[1]),
            'S2 must be both standard and proper costandard')
    require(not any(V.isomorphic_to(X) for X in N),
            'S2 must not be costandard; simplicity precludes a costandard flag')
    return {
        'algebra_dimension': int(algebra.dimension()),
        'projective_dimensions': [X.dimension_vector for X in projectives],
        'injective_dimensions': [X.dimension_vector for X in injectives],
        'simple_projective_dimensions': [X.projective_dimension(2) for X in simples],
        'simple_injective_dimensions': [X.injective_dimension(2) for X in simples],
        'projective_standard_flags_verified': True,
        'M': {'simple_vertex': 1, 'projective_dimension': M.projective_dimension(2),
              'injective': M.is_injective, 'standard_filtered': False,
              'endomorphism_dimension': len(M.hom_basis_to(M))},
        'V': {'simple_vertex': 2, 'injective_dimension': V.injective_dimension(2),
              'injective': V.is_injective, 'costandard_filtered': False,
              'standard_and_proper_costandard': True},
    }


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
                           'scope': 'one fixed algebra over F_3',
                           'independent_mathematical_audit': False},
            'specification': SPEC, 'computed': calculate(SPEC),
        }
        args.write.parent.mkdir(parents=True, exist_ok=True)
        args.write.write_text(json.dumps(certificate, indent=2)+'\n')
        print(json.dumps({'status': 'GENERATED', 'path': str(args.write)}))
    else:
        certificate = json.loads(args.certificate.read_text())
        require(certificate.get('schema') == 1, 'Unsupported schema')
        actual = calculate(certificate['specification'])
        require(actual == certificate['computed'], 'Certificate mismatch')
        print(json.dumps({'status': 'PASS', 'field': 'F_3',
                          'qpa_rust_version': importlib.metadata.version('qpa-rust'),
                          'algebra_dimension': actual['algebra_dimension'],
                          'M_projective_dimension': actual['M']['projective_dimension'],
                          'M_standard_filtered': False,
                          'V_injective_dimension': actual['V']['injective_dimension'],
                          'V_costandard_filtered': False}, indent=2))


if __name__ == '__main__':
    main()
