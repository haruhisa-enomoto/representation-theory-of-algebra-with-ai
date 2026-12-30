#!/usr/bin/env python3
"""Generate or check the fixed diamond counterexample to Wang's Conjecture 4.13.

All algebra and module operations use the source-faithful Python QPA engine.
The checker reconstructs the recorded indecomposables and verifies closure
under irreducible maps; it does not repeat a search over algebra presentations.

    uv run python experiments/homological-implications/wang_cartan_tau_tilting_counterexample.py --write data/homological-implications/wang-cartan-tau-tilting-counterexample.json
    uv run python experiments/homological-implications/wang_cartan_tau_tilting_counterexample.py data/homological-implications/wang-cartan-tau-tilting-counterexample.json
"""
from __future__ import annotations

import argparse
import importlib.metadata
import itertools
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import qpa

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.ar_knitting_qpa import knit_indecomposables


ARROWS = [[1, 2, 'a'], [2, 4, 'b'], [1, 3, 'c'], [3, 4, 'd']]
SPEC = {
    'field': {'kind': 'prime', 'characteristic': 3},
    'vertices': 4,
    'arrows': ARROWS,
    'relations': {
        'A': [[[1, ['a', 'b']]]],
        'B': [[[1, ['a', 'b']], [-1, ['c', 'd']]]],
    },
    'module_side': 'right',
    'path_product': 'traversal order',
    'cartan_convention': 'C[i][j] = dim Hom(P_i, P_j)',
}
EXPECTED_COUNTS = {'A': [1, 4, 10, 18, 23], 'B': [1, 4, 10, 16, 15]}
EXPECTED_MODULES = {'A': 14, 'B': 11}
EXPECTED_CARTAN = [[1, 0, 0, 0], [1, 1, 0, 0],
                   [1, 0, 1, 0], [1, 1, 1, 1]]


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def make_algebras(spec):
    require(spec == SPEC, 'Certificate does not specify the fixed diamond witness')
    field = qpa.Field.prime(3)
    path = qpa.PathAlgebra(field, qpa.Quiver.indexed(4, [tuple(x) for x in ARROWS]))
    a, b, c, d = (path.generator(x) for x in 'abcd')
    return {'A': path.quotient([a*b]), 'B': path.quotient([a*b-c*d])}


def encode_module(module):
    return {
        'dimension_vector': module.dimension_vector,
        'arrow_matrices': [
            [[entry.representative for entry in row] for row in matrix]
            for matrix in module.arrow_matrices
        ],
    }


def decode_module(algebra, record):
    require(len(record['arrow_matrices']) == len(ARROWS), 'Wrong arrow matrix count')
    dimensions = record['dimension_vector']
    return algebra.module_from_integer_matrices(
        dimensions,
        [(arrow[2], matrix) for arrow, matrix in zip(ARROWS, record['arrow_matrices'])
         if dimensions[arrow[0] - 1] and dimensions[arrow[1] - 1]],
    )


def find_module(modules, candidate):
    for index, module in enumerate(modules):
        if (module.dimension_vector == candidate.dimension_vector
                and module.isomorphic_to(candidate)):
            return index
    return None


def check_catalog(algebra, modules, label):
    require(len(modules) == EXPECTED_MODULES[label], f'{label}: wrong catalog size')
    for index, module in enumerate(modules):
        require(module.is_indecomposable, f'{label}: module {index} decomposes')
        require(find_module(modules[:index], module) is None,
                f'{label}: repeated isomorphism class {index}')
    for projective in algebra.indecomposable_projectives():
        require(find_module(modules, projective) is not None,
                f'{label}: catalog omits an indecomposable projective')
    checked_endpoints = 0
    for index, module in enumerate(modules):
        for method in ('irreducible_morphisms_ending_in',
                       'irreducible_morphisms_starting_in'):
            try:
                maps = getattr(module, method)()
            except qpa.InvalidInputError as error:
                if 'decompose a zero map source' not in str(error):
                    raise
                maps = []
            for morphism in maps:
                for endpoint in (morphism.source, morphism.range):
                    if endpoint.is_zero:
                        continue
                    for summand in endpoint.decompose():
                        if summand.is_zero:
                            continue
                        checked_endpoints += 1
                        require(find_module(modules, summand) is not None,
                                f'{label}: catalog not AR-closed at module {index}')
    return checked_endpoints


def calculate(algebra, modules):
    projectives = algebra.indecomposable_projectives()
    tau = [module.d_tr() for module in modules]
    hom_tau = [[len(module.hom_basis_to(target)) for target in tau]
               for module in modules]
    rigid = [i for i in range(len(modules)) if hom_tau[i][i] == 0]
    counts = [1, 0, 0, 0, 0]
    choices = {'0': [[]]}
    counts_by_support = {}
    for size in range(1, 5):
        choices[str(size)] = []
        for indices in itertools.combinations(rigid, size):
            if any(hom_tau[i][j] or hom_tau[j][i]
                   for i, j in itertools.combinations(indices, 2)):
                continue
            support = sorted({vertex + 1 for i in indices
                              for vertex, entry in enumerate(modules[i].dimension_vector)
                              if entry})
            if len(support) != size:
                continue
            counts[size] += 1
            choices[str(size)].append(list(indices))
            support_key = ','.join(map(str, support))
            counts_by_support[support_key] = counts_by_support.get(support_key, 0) + 1
    return {
        'dimension': int(algebra.dimension()),
        'cartan': [[len(source.hom_basis_to(target)) for target in projectives]
                   for source in projectives],
        'projective_dimension_vectors': [p.dimension_vector for p in projectives],
        'hom_tau': hom_tau,
        'support_tau_tilting_counts': counts,
        'support_tau_tilting_choices': choices,
        'counts_by_support': counts_by_support,
    }


def generate():
    result = {
        'schema': 1,
        'provenance': {
            'constructing_agent': '/root/fresh_candidates',
            'generated_utc': datetime.now(timezone.utc).isoformat(),
            'engine': 'source-faithful Python QPA',
            'qpa_rust_version': importlib.metadata.version('qpa-rust'),
            'evidence_scope': 'exact fixed-witness computation over F_3',
            'independent_mathematical_audit': False,
        },
        'specification': SPEC,
        'algebras': {},
    }
    for label, algebra in make_algebras(SPEC).items():
        census = knit_indecomposables(algebra, expected_count=EXPECTED_MODULES[label])
        require(census.complete, f'{label}: AR knitting did not exhaust')
        modules = list(census.modules)
        result['algebras'][label] = {
            'modules': [encode_module(m) for m in modules],
            'computed': calculate(algebra, modules),
        }
    return result


def verify(certificate):
    require(certificate.get('schema') == 1, 'Unsupported certificate schema')
    algebras = make_algebras(certificate['specification'])
    summary = {}
    for label, algebra in algebras.items():
        record = certificate['algebras'][label]
        modules = [decode_module(algebra, m) for m in record['modules']]
        endpoints = check_catalog(algebra, modules, label)
        actual = calculate(algebra, modules)
        require(actual == record['computed'], f'{label}: computed certificate mismatch')
        require(actual['dimension'] == 9, f'{label}: dimension is not nine')
        require(actual['cartan'] == EXPECTED_CARTAN, f'{label}: incorrect Cartan matrix')
        require(actual['support_tau_tilting_counts'] == EXPECTED_COUNTS[label],
                f'{label}: incorrect support τ-tilting coefficients')
        summary[label] = {'indecomposables': len(modules),
                          'checked_irreducible_endpoints': endpoints,
                          'counts': actual['support_tau_tilting_counts']}
    require(summary['A']['counts'][3] > summary['B']['counts'][3],
            'The stated Cartan monotonicity inequality was not violated')
    return {'status': 'PASS', 'field': 'F_3',
            'qpa_rust_version': importlib.metadata.version('qpa-rust'),
            'algebras': summary, 'equal_cartan': True, 'counterexample': '18 > 16'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate', type=Path, nargs='?')
    parser.add_argument('--write', type=Path)
    args = parser.parse_args()
    require(bool(args.write) != bool(args.certificate),
            'Supply exactly one of --write OUTPUT or CERTIFICATE')
    if args.write:
        certificate = generate()
        args.write.parent.mkdir(parents=True, exist_ok=True)
        args.write.write_text(json.dumps(certificate, indent=2) + '\n')
        print(json.dumps({'status': 'GENERATED', 'path': str(args.write),
                          'counts': {name: item['computed']['support_tau_tilting_counts']
                                     for name, item in certificate['algebras'].items()}}))
    else:
        print(json.dumps(verify(json.loads(args.certificate.read_text())), indent=2))


if __name__ == '__main__':
    main()
