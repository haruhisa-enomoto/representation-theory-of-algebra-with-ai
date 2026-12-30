#!/usr/bin/env python3
"""Certify a singular quotient of the ADR algebra of a finite-gldim source.

All algebra/module operations use qpa-rust. The integer null-vector test
concerns the Cartan matrix over Z, not its reduction modulo three.
No simple resolution of the singular quotient is searched.
"""

import argparse
from datetime import datetime, timezone
import importlib.metadata
import json
from pathlib import Path
import platform
import resource
import signal
import time

import qpa


EXPECTED_CARTAN = [
    [1, 0, 1, 0, 0, 1, 0],
    [1, 1, 1, 0, 1, 0, 0],
    [0, 0, 1, 0, 0, 1, 0],
    [0, 0, 0, 1, 0, 0, 1],
    [0, 0, 2, 0, 1, 0, 0],
    [1, 1, 0, 1, 0, 1, 0],
    [0, 0, 0, 0, 0, 0, 1],
]
NULL_VECTOR = [0, -1, -1, 0, 2, 1, 0]


def scalar_matrices(matrices):
    return [[[entry.representative for entry in row] for row in matrix]
            for matrix in matrices]


def source_resolution(simple, expected_pd):
    current = simple
    steps = []
    for degree in range(5):
        cover = current.projective_cover()
        assert cover.source.is_projective
        assert cover.is_surjective
        assert cover.top().is_isomorphism
        inclusion = cover.kernel_inclusion()
        kernel = inclusion.source
        record = {
            'degree': degree,
            'target_dimension_vector': current.dimension_vector,
            'projective_dimension_vector': cover.source.dimension_vector,
            'kernel_dimension_vector': kernel.dimension_vector,
            'cover_matrices': scalar_matrices(cover.vertex_matrices),
            'kernel_inclusion_matrices': scalar_matrices(inclusion.vertex_matrices),
        }
        if kernel.is_zero:
            assert cover.is_isomorphism
            terminal = current.finite_complex(0, [cover])
            assert terminal.homology(-1).is_zero
            assert terminal.homology(0).is_zero
            assert degree == expected_pd
            record['terminal_isomorphism_and_two_term_exactness'] = True
            steps.append(record)
            return {'projective_dimension': degree, 'steps': steps}
        assert inclusion.short_exact_sequence_with(cover).is_short_exact_sequence
        record['short_exact_sequence_verified'] = True
        steps.append(record)
        current = kernel
    raise AssertionError('source resolution exceeded degree-four bound')


def adr_modules(algebra):
    """Reproduce the documented ADR ordering with supported QPA operations."""
    projectives = algebra.indecomposable_projectives()
    entries = [(i, 0, P.identity()) for i, P in enumerate(projectives)]
    proper = []
    for depth in range(1, algebra.loewy_length + 1):
        next_entries = []
        for index, _, inclusion in entries:
            radical = inclusion.source.radical_inclusion()
            if radical.source.is_zero:
                continue
            composite = radical.compose(inclusion)
            quotient = composite.cokernel()
            proper.append((quotient, {'projective_index': index,
                                     'radical_quotient_depth': depth}))
            next_entries.append((index, depth, composite))
        entries = next_entries
    modules = list(projectives) + [M for M, _ in reversed(proper)]
    manifest = [{'projective_index': i, 'original_projective': True}
                for i in range(len(projectives))]
    manifest += [label for _, label in reversed(proper)]
    for position, (module, label) in enumerate(zip(modules, manifest), 1):
        label.update(vertex_position=position,
                     dimension_vector=module.dimension_vector,
                     loewy_length=module.loewy_length,
                     endomorphism_dimension=module.hom_dimension_to(module))
    return modules, manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate', type=Path,
        default=Path('data/cartan-determinant-proof/adr-projective-quotient-GF3.json'))
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_AS, (1536*1024**2, 1536*1024**2))
    def expired(*_):
        raise TimeoutError('180-second wall-time guard exceeded')
    signal.signal(signal.SIGALRM, expired)
    signal.alarm(180)
    started = time.monotonic()

    field = qpa.Field.prime(3)
    vertices = ['f', '0', '1']
    arrows = [('0', '1', 'a'), ('0', '1', 'b'), ('1', '0', 'v'),
              ('f', '0', 'm'), ('1', 'f', 'n')]
    path = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    a, b, v, m, n = [path.generator(name) for name in ['a', 'b', 'v', 'm', 'n']]
    R = path.quotient([a*v, v*b, m*b-m*a, b*n-a*n-a*n, n*m]).as_quiver_algebra()
    assert R.quotient_algebra.dimension() == '13'
    source_resolutions = [source_resolution(S, d)
                          for S, d in zip(R.simple_modules(), [2, 4, 3])]
    modules, manifest = adr_modules(R)
    assert len(modules) == 10
    hom_dimensions = [[X.hom_dimension_to(Y) for Y in modules] for X in modules]

    adr = R.quotient_algebra.adr_algebra()
    B = adr.algebra
    assert adr.is_finite_global_dimension_algebra
    assert B.quotient_algebra.dimension() == '77'
    assert B.cartan_matrix() == hom_dimensions
    source_cartan = R.cartan_matrix()
    expected_corner = [list(row) for row in zip(*source_cartan)]
    assert [row[:3] for row in B.cartan_matrix()[:3]] == expected_corner

    C = B.quiver_algebra_of_a_mod_aea([1, 2, 3])
    assert C.quotient_algebra.dimension() == '19'
    cartan = C.cartan_matrix()
    assert cartan == EXPECTED_CARTAN
    assert [P.dimension_vector for P in C.indecomposable_projectives()] == cartan
    assert any(NULL_VECTOR)
    product = [sum(x*y for x, y in zip(row, NULL_VECTOR)) for row in cartan]
    assert product == [0]*7

    certificate = {
        'schema': 'adr-projective-quotient-v1',
        'date_utc': datetime.now(timezone.utc).isoformat(),
        'backend': {'engine': 'qpa-rust',
                    'version': importlib.metadata.version('qpa-rust'),
                    'python': platform.python_version(), 'field': 'GF(3)'},
        'conventions': {
            'modules': 'right R-modules',
            'paths': 'traversal order: a*b means first a then b',
            'cartan': 'source-row Peirce dimensions',
            'adr': 'endomorphism category with first-map-then-second multiplication; End_R(G)^op in ordinary composition',
            'corner': 'the first three ADR vertices are the original right R-projectives; eBe is R^op',
            'left_module_source': 'A=R^op has global dimension four; B is its left-module ADR algebra',
        },
        'source': {'vertices': vertices, 'arrows': arrows,
                   'relations': ['a*v', 'v*b', 'm*b-m*a', 'b*n-2*a*n', 'n*m'],
                   'dimension': 13, 'cartan': source_cartan,
                   'simple_projective_dimensions': [2, 4, 3],
                   'global_dimension': 4, 'resolutions': source_resolutions},
        'adr': {'dimension': 77, 'modules': manifest,
                'hom_dimensions': hom_dimensions, 'cartan': B.cartan_matrix(),
                'vertices': B.quiver.vertices,
                'original_projective_vertex_positions': [1, 2, 3],
                'original_projective_corner_cartan': expected_corner,
                'finite_global_dimension_basis': 'ADR theorem, also marked by supported ADR construction'},
        'quotient': {'dimension': 19, 'vertices': C.quiver.vertices,
                     'arrows': C.quiver.arrows,
                     'relations': [str(x) for x in C.quotient_algebra.relations],
                     'cartan': cartan,
                     'integer_right_null_vector': NULL_VECTOR,
                     'integer_matrix_vector_product': product,
                     'cartan_determinant': 0,
                     'global_dimension': 'infinite by noninvertible integer Cartan matrix'},
        'source_locators': {
            'adr_ordering': 'qpa-rust v0.2.0 crates/qpa-gbnp/src/algebra_conversion.rs:470-482, proper_radical_quotients:528-550',
            'quotient_api': 'qpa.QuiverAlgebra.quiver_algebra_of_a_mod_aea, one-based vertex positions',
            'module_manifest_check': 'supported radical inclusions, cokernels and all pairwise Hom dimensions match the ADR Cartan matrix',
        },
        'checks': {'source_projective_covers': sum(len(x['steps']) for x in source_resolutions),
                   'nonzero_kernel_short_exact_sequences': sum(len(x['steps'])-1 for x in source_resolutions),
                   'terminal_isomorphisms_and_exact_two_term_complexes': 3,
                   'adr_modules': 10, 'hom_dimensions': 100,
                   'quotient_projective_dimension_vectors': 7,
                   'integer_cartan_kernel': True},
        'scope': 'Exact finite GF(3) certificate; no quotient resolution search or general ADR quotient theorem.',
        'metrics': {'elapsed_seconds': time.monotonic()-started,
                    'peak_rss_kib': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                    'wall_guard_seconds': 180, 'memory_guard_bytes': 1536*1024**2},
    }
    args.certificate.parent.mkdir(parents=True, exist_ok=True)
    args.certificate.write_text(json.dumps(certificate, indent=2)+'\n')
    signal.alarm(0)
    print(json.dumps({'certificate': str(args.certificate),
                      'source_dimension': 13, 'source_global_dimension': 4,
                      'adr_dimension': 77, 'quotient_dimension': 19,
                      'quotient_cartan_determinant': 0,
                      'metrics': certificate['metrics']}, indent=2))


if __name__ == '__main__':
    main()
