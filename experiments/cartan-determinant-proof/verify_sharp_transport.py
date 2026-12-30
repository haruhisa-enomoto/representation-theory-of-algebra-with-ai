"""Reconstruct the fixed GF(2) selective-image category and its sharp modules.

The adjacent sharp_transport.g uses GAP matrix spaces, quotient spaces and
products. All module/Hom/decomposition operations use qpa-rust. Restrictions
along the free algebra onto B^op are used only for Hom and decomposition,
never for projective covers, syzygies or stable Hom over the free algebra.
"""
from __future__ import annotations

import argparse
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import resource
import signal
import subprocess
import time

import qpa


LABELS = ['P0', 'P1', 'P2', 'P3', 'S0', 'S1', 'K1', 'S2', 'K2',
          'S3', 'K3', 'L1100', 'L2100', 'L1010']


def integer_matrix(matrix):
    return [[int(value.representative) for value in row] for row in matrix]


def write_matrices(stream, name, matrices):
    stream.write(name + ' := [\n')
    for index, matrix in enumerate(matrices):
        stream.write(json.dumps(integer_matrix(matrix), separators=(',', ':'))
                     + '*One(scField)')
        stream.write(',\n' if index + 1 < len(matrices) else '\n')
    stream.write('];;\n')


def source_category():
    field = qpa.Field.prime(2)
    path = qpa.PathAlgebra(field, qpa.Quiver(['v'], [('v', 'v', 'x'), ('v', 'v', 'y')]))
    x, y = path.generator('x'), path.generator('y')
    base = path.quotient([x*x, y*y*y, y*x-x*y*y])
    assert base.dimension() == '6' and base.loewy_length == 4
    algebra = base.adr_algebra().algebra
    projectives = algebra.indecomposable_projectives()
    simples = algebra.simple_modules()
    syzygies = [simple.first_syzygy() for simple in simples]
    assert [simple.projective_dimension(5) for simple in simples] == [1, 2, 3, 4]
    assert sum(map(sum, algebra.cartan_matrix())) == 48
    modules = [*projectives, simples[0], simples[1], syzygies[1], simples[2],
               syzygies[2], simples[3], syzygies[3]]
    for source_index, basis_index, dimension_vector in [
            (2, 2, [1, 1, 0, 0]), (2, 3, [2, 1, 0, 0]), (3, 0, [1, 0, 1, 0])]:
        source = syzygies[source_index]
        matrix = source.endomorphism_algebra().radical_basis_matrices[basis_index]
        image = source.endomorphism_from_matrix(matrix).image_module()
        assert image.dimension_vector == dimension_vector
        modules.append(image)
    assert len({tuple(m.dimension_vector) for m in modules}) == 14
    return field, algebra, modules


def export_category(modules, output_dir):
    """QPA Hom-block construction used by EndOfBasicModuleAsQuiverAlgebra."""
    total = qpa.MatrixModule.direct_sum(modules)
    inclusions = total.direct_sum_inclusions()
    projections = total.direct_sum_projections()
    end_basis, offdiagonal_positions, diagonal_radical = [], [], []
    hom_dimensions, residue_dimensions = [], []
    for i, source in enumerate(modules):
        row = []
        for j, target in enumerate(modules):
            maps = source.hom_basis_to(target)
            row.append(len(maps))
            for morphism in maps:
                embedded = projections[i].compose(morphism).compose(inclusions[j])
                end_basis.append(embedded.endomorphism_matrix())
                if i != j:
                    offdiagonal_positions.append(len(end_basis))
        hom_dimensions.append(row)
        small_end = source.endomorphism_algebra()
        small_radical = small_end.radical_basis_matrices
        residue_dimensions.append(small_end.dimension - len(small_radical))
        for matrix in small_radical:
            morphism = source.endomorphism_from_matrix(matrix)
            embedded = projections[i].compose(morphism).compose(inclusions[i])
            diagonal_radical.append(embedded.endomorphism_matrix())
    assert residue_dimensions == [1] * 14
    assert len(end_basis) == sum(map(sum, hom_dimensions)) == 242
    assert len(offdiagonal_positions) + len(diagonal_radical) == 228
    projectors = [projections[i].compose(inclusions[i]).endomorphism_matrix()
                  for i in range(14)]
    with (output_dir / 'images14-bases.g').open('w') as stream:
        stream.write('scField := GF(2);;\n')
        write_matrices(stream, 'scEndBasis', end_basis)
        write_matrices(stream, 'scDiagonalRadical', diagonal_radical)
        write_matrices(stream, 'scProjectors', projectors)
        stream.write('scOffdiagonalPositions := ' + json.dumps(offdiagonal_positions) + ';;\n')
    return {
        'object_labels': LABELS,
        'object_dimensions': [module.dimension_vector for module in modules],
        'Hom_dimensions': hom_dimensions,
        'endomorphism_dimension': 242,
        'radical_dimension': 228,
        'endomorphism_residue_dimensions': residue_dimensions,
        'total_module_dimension': total.dimension,
    }


def sharp_diagnostic(field, source, data):
    free = qpa.PathAlgebra(field, qpa.Quiver(['v'], [('v', 'v', f'b{i}') for i in range(48)]))

    def matrix_module(actions):
        return free.module_from_integer_matrices(
            [len(actions[0])], [(f'b{i}', matrix) for i, matrix in enumerate(actions)])

    modules = [matrix_module(actions) for actions in data['sharp_actions']]
    regular = matrix_module(data['regular_actions'])
    regular_sum = qpa.MatrixModule.direct_sum(modules[:4])
    regular_isomorphism = regular.isomorphism_to(regular_sum)
    assert regular_isomorphism is not None and regular_isomorphism.is_isomorphism
    ends = []
    for index, module in enumerate(modules):
        end = module.endomorphism_algebra()
        radical_dimension = len(end.radical_basis_matrices)
        summands = []
        for piece in module.decompose():
            matches = []
            for j, candidate in enumerate(modules):
                if piece.dimension != candidate.dimension:
                    continue
                isomorphism = piece.isomorphism_to(candidate)
                if isomorphism is not None:
                    assert isomorphism.is_isomorphism
                    matches.append(LABELS[j])
            summands.append({'dimension': piece.dimension, 'matches_existing_sharp': matches})
        ends.append({'label': LABELS[index], 'End_dimension': end.dimension,
                     'End_radical_dimension': radical_dimension,
                     'End_semisimple_dimension': end.dimension-radical_dimension,
                     'summands': summands})
    homs = [[m.hom_dimension_to(n) for n in modules] for m in modules]
    assert homs[:4] == source['Hom_dimensions'][:4]
    simple_indices = [4, 5, 7, 9]
    assert all(modules[i].dimension == 1 for i in simple_indices)
    assert [[homs[i][j] for j in simple_indices] for i in simple_indices] == [
        [int(i == j) for j in range(4)] for i in range(4)]
    changes = [{'source': LABELS[i], 'target': LABELS[j],
                'original_Hom_dimension': source['Hom_dimensions'][i][j],
                'sharp_Hom_dimension': homs[i][j]}
               for i in range(14) for j in range(14)
               if homs[i][j] != source['Hom_dimensions'][i][j]]
    witness_map = modules[4].homomorphism_to(modules[0], [data['witness_comparison_matrix']])
    witness_hom = modules[4].hom_basis_with_coefficients_to(modules[0])
    witness_coordinates = [int(c.representative) for c in witness_hom.coefficients(witness_map)]
    assert int(not witness_map.is_zero) == data['witness_comparison_rank']
    assert source['Hom_dimensions'][4][0] == 1 and witness_hom.dimension == 3
    assert len(changes) == 54
    assert [row['End_semisimple_dimension'] for row in ends] == [1,1,1,1,1,1,2,1,3,1,2,1,1,2]
    return {
        'End_data': ends,
        'sharp_Hom_dimensions': homs,
        'Hom_changes': changes,
        'witness': {
            'source': 'S0', 'target': 'P0',
            'original_Hom_dimension': 1, 'sharp_Hom_dimension': 3,
            'source_radical_dimensions': data['witness_source_radical_dimensions'],
            'graded_morphism_degree': data['witness_morphism_degree'],
            'comparison_matrix': data['witness_comparison_matrix'],
            'comparison_Hom_coordinates': witness_coordinates,
            'comparison_rank': data['witness_comparison_rank'],
        },
        'sanity_checks': {
            'regular_module_is_sum_of_four_sharp_projectives': True,
            'all_56_Hom_dimensions_from_projectives_unchanged': True,
            'four_sharp_simples_dimension_one_and_pairwise_distinct': True,
            'all_sharp_action_multiplication_and_unit_relations': data['all_action_relations_checked'],
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path,
                        default=Path('.research-scratch/cartan-determinant-proof/sharp-transport'))
    parser.add_argument('--certificate', type=Path)
    parser.add_argument('--timeout', type=float, default=180)
    parser.add_argument('--memory-mib', type=int, default=1536)
    args = parser.parse_args()
    started = time.monotonic()
    memory = args.memory_mib * 1024 * 1024
    resource.setrlimit(resource.RLIMIT_AS, (memory, memory))

    def timed_out(signum, frame):
        raise TimeoutError(f'Complete diagnostic exceeded {args.timeout} seconds')

    signal.signal(signal.SIGALRM, timed_out)
    signal.setitimer(signal.ITIMER_REAL, args.timeout)
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    field, algebra, modules = source_category()
    manifest = export_category(modules, output_dir)
    (output_dir / 'input-manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
    print(f'Source category and supported Hom-block export: {time.monotonic()-started:.3f}s', flush=True)
    companion = Path(__file__).with_name('sharp_transport.g').resolve()
    assert companion.is_file()
    launch = output_dir / 'construct.g'
    launch.write_text(
        'spInputPath := ' + json.dumps(str(output_dir / 'images14-bases.g')) + ';;\n'
        'spOutputPath := ' + json.dumps(str(output_dir / 'sharp-actions.json')) + ';;\n'
        'Read(' + json.dumps(str(companion)) + ');;\nQUIT;\n')
    with (output_dir / 'gap.log').open('w') as log:
        subprocess.run(['gap', '-q', '--quitonbreak', '-m', '128m', '-o', '1g', '-K', '1200m', str(launch)],
                       stdout=log, stderr=subprocess.STDOUT, check=True,
                       timeout=max(1, args.timeout-(time.monotonic()-started)))
    data = json.loads((output_dir / 'sharp-actions.json').read_text())
    diagnostic = sharp_diagnostic(field, manifest, data)
    certificate = {
        'date': '2026-10-24', 'field': 'GF(2)',
        'qpa_rust_version': version('qpa-rust'),
        'GAP_version': data['GAP_version'], 'QPA_version': data['QPA_version'],
        'base_algebra': 'GF(2)<x,y>/(x^2,y^3,y*x-x*y^2)',
        'A_construction': 'QPA ADRAlgebra(base); right A-modules',
        'A_simple_projective_dimensions': [1,2,3,4],
        'A_Cartan': [list(row) for row in zip(*algebra.cartan_matrix())],
        'corner_convention': 'Gamma is the row-composition End matrix algebra. B=e gr_rad(Gamma)e. Sharp left B-modules are encoded as right modules over B^op via left multiplication.',
        'source_manifest': manifest,
        'corner_dimension': 48,
        'radical_dimensions': data['radical_dimensions'],
        'sharp_graded_basis_degrees': data['object_degrees'][:14],
        'diagnostic': diagnostic,
        'source_API_locators': [
            'qpa-rust v0.2.1 Python Hom/module APIs; docs/user/python-modules.md',
            'QPA lib/modulehom.gi EndOfBasicModuleAsQuiverAlgebra: off-diagonal Hom plus diagonal radicals',
            'GAP lib/vspchom.gi NaturalHomomorphismBySubspaceOntoFullRowSpace, ImagesRepresentative, PreImagesRepresentative',
            'GAP AlgebraWithOne, Subspace, ProductSpace, VectorSpace, Basis, Coefficients, RankMat',
        ],
        'status': 'verified-computationally over GF(2); no independent mathematical audit',
        'scope': 'Fixed 14-object family only; no target syzygies, AR sequences, or stable-Hom table computed.',
        'artifacts_sha256': {name: hashlib.sha256((output_dir/name).read_bytes()).hexdigest()
                             for name in ['images14-bases.g', 'sharp-actions.json']},
        'runtime_seconds': time.monotonic()-started,
        'GAP_runtime_ms': data['runtime_ms'],
        'peak_self_rss_kib': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        'peak_child_rss_kib': resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
    }
    path = args.certificate or output_dir / 'certificate-GF2.json'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(certificate, indent=2) + '\n')
    signal.setitimer(signal.ITIMER_REAL, 0)
    print(json.dumps({'witness': diagnostic['witness'],
                      'decomposable_sharps': [row for row in diagnostic['End_data'] if len(row['summands']) > 1],
                      'Hom_change_count': len(diagnostic['Hom_changes']),
                      'runtime_seconds': certificate['runtime_seconds'],
                      'certificate': str(path)}), flush=True)


if __name__ == '__main__':
    main()
