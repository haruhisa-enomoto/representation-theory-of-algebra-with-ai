"""Guarded exact QPA construction of Cone(N_F[-2]^7 -> N_G)."""
import argparse
import gzip
import hashlib
import importlib.metadata
import json
import resource
import time
from pathlib import Path
from zipfile import ZipFile

import qpa


def encode_matrices(matrices):
    return [[[[x.numerator, x.denominator] for x in row] for row in matrix]
            for matrix in matrices]


def encode_module(module):
    return {'dimension_vector': module.dimension_vector,
            'matrices': encode_matrices(module.arrow_matrices)}


def main():
    root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser()
    parser.add_argument('--bundle', type=Path, default=root / 'data/gorenstein-symmetry-counterexample/liu_shen_higher_serre.zip')
    parser.add_argument('--output', type=Path, default=root / '.research-scratch/gorenstein-symmetry-counterexample/changed-projectors-replay/mutated_ny.json')
    parser.add_argument('--ext', action='store_true')
    parser.add_argument('--homology', action='store_true')
    parser.add_argument('--memory-gib', type=int, default=3)
    parser.add_argument('--cpu-seconds', type=int, default=180)
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_AS, (args.memory_gib*2**30, args.memory_gib*2**30))
    resource.setrlimit(resource.RLIMIT_CPU, (args.cpu_seconds, args.cpu_seconds+5))
    started = time.monotonic()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    if args.bundle.suffix == '.zip':
        with ZipFile(args.bundle) as archive:
            bundle_bytes = archive.read('higher_serre_modules.json')
    else:
        bundle_bytes = args.bundle.read_bytes()
    bundle = json.loads(bundle_bytes)
    result = {'field': 'Q', 'engine': 'qpa-rust',
              'version': importlib.metadata.version('qpa-rust'),
              'input_bundle': str(args.bundle),
              'input_sha256': hashlib.sha256(bundle_bytes).hexdigest(),
              'convention': 'QPA right row modules; cochain degree is minus QPA degree',
              'guards': {'memory_gib': args.memory_gib, 'cpu_seconds': args.cpu_seconds},
              'relations': bundle['relations'], 'resolutions': {}}

    def save(stage, **fields):
        result.update(stage=stage, elapsed_seconds=time.monotonic()-started,
                      max_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        args.output.write_text(json.dumps(result, separators=(',', ':'))+'\n')
        print(json.dumps({'stage': stage, **fields,
                          'elapsed_seconds': result['elapsed_seconds'],
                          'max_rss_kib': result['max_rss_kib']}), flush=True)

    field = qpa.Field.rational()
    names = [f'a{i}' for i in range(1,5)]+[f'b{i}' for i in range(1,6)]
    quiver = qpa.Quiver(['1','2','3'],
        [('1','2',name) for name in names[:4]]+
        [('2','3',name) for name in names[4:]])
    path = qpa.PathAlgebra(field, quiver)
    relations = []
    for row in bundle['relations']:
        terms = [(path.generator(f'a{i}')*path.generator(f'b{j}')).scale_left(field.element(c))
                 for c,j,i in row]
        relation = terms[0]
        for term in terms[1:]:
            relation = relation + term
        relations.append(relation)
    algebra = path.quotient(relations)
    wrapper = qpa.QuiverAlgebra.from_quotient_algebra(algebra)
    assert int(algebra.dimension()) == 25
    modules, resolutions = {}, {}
    for name in ('F','G'):
        record = bundle['negative'][name]
        matrices = [[[field.element(int(n),int(d)) for n,d in row] for row in matrix]
                    for matrix in record['matrices']]
        module = wrapper.right_module_over_path_algebra_with_dimensions(
            record['dimension_vector'], list(zip(names,matrices,strict=True)))
        assert module is not None
        modules[name] = module
        save('module_loaded', name=name, dimension_vector=module.dimension_vector)
        resolution = module.projective_resolution()
        resolutions[name] = resolution
        terms, differentials = [], []
        for degree in range(4):
            term = resolution.object(degree)
            terms.append(encode_module(term))
            if degree < 3:
                differential = resolution.differential(degree)
                differentials.append(encode_matrices(differential.vertex_matrices))
            save('resolution_term', name=name, degree=degree,
                 dimension_vector=term.dimension_vector)
        assert resolution.object(3).is_zero
        result['resolutions'][name] = {'module': record, 'terms': terms,
                                       'differentials': differentials}
        save('resolution_complete', name=name,
             dimension_vectors=[x['dimension_vector'] for x in terms])
    result['cone_expected_total_dimension'] = sum(
        sum(t['dimension_vector'])*(7 if name=='F' else 1)
        for name in ('F','G') for t in result['resolutions'][name]['terms'])
    save('resolution_pilot_complete', total_dimension=result['cone_expected_total_dimension'])
    if not args.ext:
        return
    # Avoid the generic dense Hom(P_2^4,N_G) system: use QPA's
    # canonical projective-generator maps, then its row-space complement.
    d2 = resolutions['F'].differential(2)
    p1 = resolutions['F'].object(1)
    p2 = resolutions['F'].object(2)
    ng = modules['G']
    assert p1.is_direct_sum
    projections = p1.direct_sum_projections()
    assert len(projections) == 4
    assert all(p.range.dimension_vector == [0,1,5] for p in projections)
    vertex_basis = [x for x in ng.basis_elements() if x.support_vertices == [2]]
    assert len(vertex_basis) == 66
    save('ext2_generator_maps_start', projective_hom_dimension=264,
         top_hom_dimension=187)
    image_rows = []
    for projection in projections:
        for x in vertex_basis:
            generated = x.hom_from_projective()
            assert generated is not None
            assert generated.source == projection.range
            restriction = d2.compose(projection).compose(generated)
            assert restriction.source.dimension_vector == [0,0,1]
            image_rows.append(restriction.vertex_matrices[2][0])
    representatives = qpa.complement_in_full_row_space(image_rows, field)
    assert len(representatives) == 7
    ext_maps = []
    for row in representatives:
        matrices = p2.zero_map_to(ng).vertex_matrices
        matrices[2] = [row]
        ext_maps.append(p2.homomorphism_to(ng, matrices))
    result['ext2'] = {'dimension': len(ext_maps),
        'method': 'QPA HomFromProjective, map composition, ComplementInFullRowSpace',
        'source': encode_module(p2),
        'boundary_rows': encode_matrices([image_rows])[0],
        'representatives': [encode_matrices(f.vertex_matrices) for f in ext_maps]}
    save('ext2_basis_complete', dimension=len(ext_maps))

    g0 = resolutions['G'].differential(0)
    lifts = []
    for index, representative in enumerate(ext_maps):
        lift = g0.lift_from_projective(representative)
        assert lift is not None
        assert lift.compose(g0) == representative
        lifts.append(lift)
        save('evaluation_lift', index=index)
    result['evaluation_lifts'] = [encode_matrices(f.vertex_matrices) for f in lifts]
    save('evaluation_lifts_complete')

    def repeat_map(f, source, target):
        value = source.zero_map_to(target)
        for projection, inclusion in zip(source.direct_sum_projections(),
                                         target.direct_sum_inclusions(), strict=True):
            value = value.add(projection.compose(f).compose(inclusion))
        return value

    copies = [qpa.MatrixModule.direct_sum([resolutions['F'].object(i)]*7)
              for i in range(3)]
    assert all(x is not None for x in copies)
    f1 = repeat_map(resolutions['F'].differential(1), copies[1], copies[0])
    f2 = repeat_map(resolutions['F'].differential(2), copies[2], copies[1])
    source = modules['F'].finite_complex(-1, [f1,f2])
    target = ng.finite_complex(1, [resolutions['G'].differential(1),
                                    resolutions['G'].differential(2)])
    evaluation = copies[2].zero_map_to(resolutions['G'].object(0))
    for projection, lift in zip(copies[2].direct_sum_projections(), lifts, strict=True):
        evaluation = evaluation.add(projection.compose(lift))
    chain_map = source.finite_chain_map_to(target, 0, [evaluation])
    cone, inclusion, projection = chain_map.mapping_cone()
    result['cone'] = {'qpa_degrees': [-1,0,1,2],
        'cochain_degree_rule': 'cochain_degree=-qpa_degree',
        'terms': {}, 'differentials': {},
        'construction': 'QPA mapping_cone of the seven lifted Ext2 basis maps'}
    expected_terms = {-1:[28,112,364], 0:[21,112,413], 1:[0,18,97], 2:[0,0,4]}
    for degree in range(-1,3):
        term = cone.object(degree)
        assert term.dimension_vector == expected_terms[degree]
        result['cone']['terms'][str(degree)] = encode_module(term)
        result['cone']['differentials'][str(degree)] = encode_matrices(cone.differential(degree).vertex_matrices)
        assert cone.differential(degree).compose(cone.differential(degree-1)).is_zero
        save('cone_term', qpa_degree=degree, dimension_vector=term.dimension_vector)
    assert cone.object(-2).is_zero and cone.object(3).is_zero
    save('projective_cone_complete', total_dimension=1169)
    if args.homology:
        result['cone']['homology_dimension_vectors'] = {}
        expected_homology = {-1:[28,84,231], 0:[21,66,187], 1:[0,0,0], 2:[0,0,0]}
        for degree in (2,1,0,-1):
            homology = cone.homology(degree)
            assert homology.dimension_vector == expected_homology[degree]
            result['cone']['homology_dimension_vectors'][str(degree)] = homology.dimension_vector
            save('cone_homology', qpa_degree=degree, dimension_vector=homology.dimension_vector)
        save('cone_and_homology_complete')
    args.output.with_suffix(args.output.suffix+'.gz').write_bytes(
        gzip.compress(args.output.read_bytes(),mtime=0))


if __name__ == '__main__':
    main()
