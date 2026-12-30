"""Full fixed H15 repair certificate: graded determinant and global dimension4.

All algebra/module computations use qpa-rust or GAP. Radical powers are
computed once and reused for the Cartan layers and regular multiplication.
"""
from __future__ import annotations
import argparse
from importlib.metadata import version
import json
from pathlib import Path
import resource
import signal
import subprocess
import time
import qpa
import sympy as sp
LABELS=['P0','P1','P2','P3','S0','S1','K1','S2','K2','S3','K3','L1100','L2100','L1010']
def matrix_ints(matrix):
    return [[int(value.representative) for value in row] for row in matrix]


def write_matrices(stream, name, matrices):
    stream.write(name + ' := [\n')
    for index, matrix in enumerate(matrices):
        stream.write(json.dumps(matrix_ints(matrix), separators=(',', ':')) + '*One(scField)')
        stream.write(',\n' if index + 1 < len(matrices) else '\n')
    stream.write('];;\n')


def export_category(modules, labels, name, output_dir, expected_cartan):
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
    assert residue_dimensions == [1] * len(modules)
    assert len(end_basis) == sum(map(sum, hom_dimensions))
    radical_dimension = len(offdiagonal_positions) + len(diagonal_radical)
    assert len(end_basis) - radical_dimension == len(modules)
    projectors = [projections[i].compose(inclusions[i]).endomorphism_matrix()
                  for i in range(len(modules))]
    with (output_dir / f'{name}-bases.g').open('w') as stream:
        stream.write('scField := GF(2);;\n')
        write_matrices(stream, 'scEndBasis', end_basis)
        write_matrices(stream, 'scDiagonalRadical', diagonal_radical)
        write_matrices(stream, 'scProjectors', projectors)
        stream.write('scOffdiagonalPositions := ' + json.dumps(offdiagonal_positions) + ';;\n')
        stream.write('scExpectedCorner := ' + json.dumps(expected_cartan) + ';;\n')
        stream.write(f'scExpectedEndDimension := {len(end_basis)};;\n')
        stream.write(f'scExpectedRadicalDimension := {radical_dimension};;\n')
    return {
        'object_labels': labels,
        'object_dimensions': [module.dimension_vector for module in modules],
        'total_module_dimension': total.dimension,
        'Hom_dimensions': hom_dimensions,
        'endomorphism_dimension': len(end_basis),
        'radical_dimension': radical_dimension,
        'semisimple_quotient_dimension': len(modules),
        'endomorphism_residue_dimensions': residue_dimensions,
        'offdiagonal_Hom_basis_count': len(offdiagonal_positions),
        'diagonal_radical_basis_count': len(diagonal_radical),
    }


def source_category():
    f=qpa.Field.prime(2)
    p=qpa.PathAlgebra(f,qpa.Quiver(['v'],[('v','v','x'),('v','v','y')]))
    x,y=p.generator('x'),p.generator('y')
    R=p.quotient([x*x,y*y*y,y*x-x*y*y]); A=R.adr_algebra().algebra
    P,S=A.indecomposable_projectives(),A.simple_modules()
    K=[s.first_syzygy() for s in S]
    modules=[*P,S[0],S[1],K[1],S[2],K[2],S[3],K[3]]
    for i,j,d in [(2,2,[1,1,0,0]),(2,3,[2,1,0,0]),(3,0,[1,0,1,0])]:
        m=K[i]
        image=m.endomorphism_from_matrix(m.endomorphism_algebra().radical_basis_matrices[j]).image_module()
        assert image.dimension_vector==d
        modules.append(image)
    return f,A,modules


def map_matrices(morphism):
    return [matrix_ints(m) for m in morphism.vertex_matrices]


def module_matrices(module):
    return {'dimension_vector':module.dimension_vector,
            'arrow_matrices':[matrix_ints(m) for m in module.arrow_matrices]}


def resolve_corner(data, source_cartan, output):
    field=qpa.Field.prime(2); zero=field.element(0); one=field.element(1)
    tensor=[[[zero for _ in range(48)] for _ in range(48)] for _ in range(48)]
    for i,row in enumerate(data['corner_opposite_multiplication']):
        for j,terms in enumerate(row):
            for k,c in terms: tensor[i][j][k-1]=one if c else zero
    structure=qpa.StructureConstantsAlgebra(field,tensor)
    presentation=structure.as_quiver_algebra(); D=presentation.algebra
    assert D.quotient_algebra.dimension()=='48' and presentation.loewy_length==9
    (output/'corner-presentation.txt').write_text(D.qpa_text())
    projectives=D.indecomposable_projectives(); simples=D.simple_modules()
    dimensions=[m.dimension for m in projectives]
    assert sorted(dimensions)==[7,12,14,15]
    order=[dimensions.index(d) for d in [15,14,12,7]]
    cartan=D.cartan_matrix()
    assert [[cartan[i][j] for j in order] for i in order]==source_cartan
    results=[]
    for label,index in enumerate(order):
        current=simples[index]; steps=[]; projective_dimension=None
        for degree in range(9):
            cover=current.projective_cover(); kernel=cover.kernel(); inclusion=cover.kernel_inclusion()
            assert cover.source.is_projective and cover.is_surjective
            assert inclusion.is_injective and inclusion.compose(cover).is_zero
            assert cover.source.top().dimension_vector==current.top().dimension_vector
            if kernel.is_zero:
                # QPA's three-term sequence constructor rejects the zero-kernel
                # boundary even for a projective identity. Check the endpoint
                # by an isomorphism and the exact two-term complex instead.
                assert cover.is_isomorphism
                terminal=current.finite_complex(0,[cover])
                assert terminal.homology(-1).is_zero and terminal.homology(0).is_zero
            else:
                assert inclusion.short_exact_sequence_with(cover).is_short_exact_sequence
            steps.append({'degree':degree,
                'syzygy':module_matrices(current),
                'projective':module_matrices(cover.source),
                'projective_top_dimension_vector':cover.source.top().dimension_vector,
                'next_syzygy_dimension_vector':kernel.dimension_vector,
                'cover_matrices':map_matrices(cover),
                'kernel_inclusion_matrices':map_matrices(inclusion),
                'exactness_check':'isomorphism and exact two-term complex' if kernel.is_zero else 'short exact kernel-cover sequence'})
            if kernel.is_zero:
                projective_dimension=degree
                break
            current=kernel
        assert projective_dimension is not None, 'initial depth8 did not terminate'
        result={'simple':'S'+str(label),'presentation_vertex_index':index,
                'projective_dimension':projective_dimension,'steps':steps}
        results.append(result)
        print('Resolved',result['simple'],'pd',projective_dimension,flush=True)
    assert [r['projective_dimension'] for r in results]==[1,2,3,4]
    images=[[int(c.representative) for c in row] for row in presentation.generator_images]
    generator_degrees=[sorted({data['degrees'][i] for i,c in enumerate(row) if c}) for row in images]
    return {'corner_opposite_dimension':48,'loewy_length':presentation.loewy_length,
        'presentation_text':D.qpa_text(),'generator_images':images,
        'generator_degree_supports':generator_degrees,
        'original_to_presentation_vertex_order':order,
        'Cartan_projective_rows':cartan,'simple_resolutions':results,
        'simple_projective_dimensions':[1,2,3,4],'global_dimension':4,
        'initial_depth_bound':8,'bound_extended':False,
        'terminal_API_workaround':'Nonzero kernels retain QPA short_exact_sequence_with. Zero-kernel covers are checked to be isomorphisms and to form exact two-term complexes; the three-term constructor rejects this boundary even for a GF(2)(1->2) projective identity.'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir',type=Path,default=Path('.research-scratch/cartan-determinant-proof/h15-repair'))
    parser.add_argument('--certificate',type=Path)
    parser.add_argument('--timeout',type=float,default=180)
    parser.add_argument('--memory-mib',type=int,default=1536)
    args=parser.parse_args(); started=time.monotonic()
    memory=args.memory_mib*1024*1024; resource.setrlimit(resource.RLIMIT_AS,(memory,memory))
    def expired(signum,frame): raise TimeoutError('H15 full repair exceeded its wall guard')
    signal.signal(signal.SIGALRM,expired); signal.setitimer(signal.ITIMER_REAL,args.timeout)
    output=args.output_dir.resolve(); output.mkdir(parents=True,exist_ok=True)
    field,A,modules=source_category()
    f_matrices=[[[0,1],[1,0],[0,0],[0,0]],[[1,0],[0,1],[0,0],[0,0]],[[0,1],[0,0],[0,0]],[[0]]]
    g_matrices=[[[0,0,1,0],[0,0,0,1]],[[0,0,1,0],[0,0,0,1]],[[0,1,0],[0,0,1]],[[1]]]
    f_map=modules[2].homomorphism_to(modules[3],f_matrices)
    g_map=modules[3].homomorphism_to(modules[2],g_matrices)
    H=f_map.image_module()
    assert H.dimension_vector==[2,2,1,0] and H.endomorphism_algebra().dimension==1
    assert not any(m.isomorphic_to(H) for m in modules if m.dimension_vector==H.dimension_vector)
    assert g_map.is_injective and g_map.compose(f_map).is_zero
    assert g_map.cokernel().isomorphic_to(H) and f_map.kernel().isomorphic_to(modules[3])
    modules.append(H); labels=LABELS+['H2210']
    source_cartan=A.cartan_matrix(); corner_cartan=[list(row) for row in zip(*source_cartan)]
    manifest=export_category(modules,labels,'images15',output,corner_cartan)
    assert manifest['endomorphism_dimension']==273 and manifest['radical_dimension']==258
    (output/'input-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print('H15 supported Hom-block export',time.monotonic()-started,flush=True)
    companion=Path(__file__).with_name('h15_repair.g').resolve()
    launch=output/'compute.g'
    launch.write_text('scDirectory := '+json.dumps(str(output)+'/')+';;\n'
        'spOutputPath := '+json.dumps(str(output/'regular-actions.json'))+';;\n'
        'Read('+json.dumps(str(companion))+');;\n')
    with (output/'gap.log').open('w') as log:
        subprocess.run(['gap','-q','--quitonbreak','-m','128m','-o','1g','-K','1200m',str(launch)],
            stdout=log,stderr=subprocess.STDOUT,check=True,
            timeout=max(1,args.timeout-(time.monotonic()-started)))
    layers=json.loads((output/'images15-powers.json').read_text())
    regular=json.loads((output/'regular-actions.json').read_text())
    t=sp.Symbol('t'); C=sp.zeros(4)
    for degree,layer in enumerate(layers['graded_corner_layers']): C+=t**degree*sp.Matrix(layer)
    assert C.subs(t,0)==sp.eye(4) and C.subs(t,1)==sp.Matrix(corner_cartan)
    assert sp.expand(C.det())==1 and layers['self_loop_dimensions']==[0]*15
    resolutions=resolve_corner(regular,source_cartan,output)
    certificate={'field':'GF(2)','date':'2026-10-24','qpa_rust_version':version('qpa-rust'),
        'GAP_version':regular['GAP_version'],'QPA_version':regular['QPA_version'],
        'source_algebra':'QPA ADR algebra of GF(2)<x,y>/(x^2,y^3,y*x-x*y^2), right modules',
        'source_A_simple_projective_dimensions':[1,2,3,4],
        'source_A_Cartan':source_cartan,'input_manifest':manifest,
        'adjoined_H_map_matrices':f_matrices,'source_kernel_P3_map_matrices':g_matrices,
        'H_dimension_vector':[2,2,1,0],'H_End_dimension':1,
        'graded_Cartan':[[str(x) for x in row] for row in C.tolist()],
        'graded_Cartan_determinant':'1','radical_layers':layers,
        'resolution_certificate':resolutions,
        'source_API_locators':['QPA EndOfBasicModuleAsQuiverAlgebra Hom-block radical construction',
            'GAP ProductSpace, NaturalHomomorphismBySubspace, Basis, Coefficients',
            'QPA AlgebraAsQuiverAlgebra via qpa.StructureConstantsAlgebra.as_quiver_algebra',
            'QPA projective_cover, kernel, kernel_inclusion, short_exact_sequence_with, finite_complex'],
        'status':'verified-computationally over GF(2); no independent proof audit or owner check',
        'scope':'Only the fixed fifteen-object category and all four simples of its48-dimensional graded corner; no universal closure theorem.',
        'runtime_seconds':time.monotonic()-started,
        'peak_self_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        'peak_child_rss_kib':resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss}
    destination=args.certificate or output/'certificate-GF2.json'
    destination.parent.mkdir(parents=True,exist_ok=True)
    destination.write_text(json.dumps(certificate,indent=2)+'\n')
    signal.setitimer(signal.ITIMER_REAL,0)
    print(json.dumps({'graded_Cartan_determinant':'1','global_dimension':4,
        'simple_projective_dimensions':[1,2,3,4],'runtime_seconds':certificate['runtime_seconds'],
        'certificate':str(destination)}),flush=True)


if __name__=='__main__': main()
