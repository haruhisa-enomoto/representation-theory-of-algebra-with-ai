"""Exact GF(2) certificate for a selective-image radical-grading repair.

All algebra/module operations use qpa-rust or the GAP operations called by
QPA. Radical assembly follows QPA's EndOfBasicModuleAsQuiverAlgebra:
off-diagonal Hom bases plus radicals of the individual endomorphism rings.
No global radical calculation or bound-quiver presentation is used.

Run with an external 180-second wall guard; the script also bounds its GAP
subprocess by the remaining time and uses a 1.5 GiB address-space limit.
"""
from __future__ import annotations
import argparse
from importlib.metadata import version
import json
from pathlib import Path
import resource
import subprocess
import time
import qpa
import sympy as sp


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


def gap_program(output_dir):
    companion = Path(__file__).with_name('selective_image_radical_powers.g').resolve()
    if not companion.is_file():
        raise FileNotFoundError(f'GAP companion missing: {companion}')
    return ('scDirectory := ' + json.dumps(str(output_dir) + '/') + ';;\n'
            + 'Read(' + json.dumps(str(companion)) + ');;\nQUIT;\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path,
                        default=Path('.research-scratch/cartan-determinant-proof/selective-image-graded-corner'))
    parser.add_argument('--timeout', type=float, default=180)
    parser.add_argument('--memory-mib', type=int, default=1536)
    args = parser.parse_args()
    started = time.monotonic()
    memory = args.memory_mib * 1024 * 1024
    resource.setrlimit(resource.RLIMIT_AS, (memory, memory))
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(['v'], [('v','v','x'),('v','v','y')])
    path = qpa.PathAlgebra(field,quiver)
    x,y = path.generator('x'),path.generator('y')
    base = path.quotient([x*x,y*y*y,y*x-x*y*y])
    assert base.dimension()=='6' and base.loewy_length==4
    algebra = base.adr_algebra().algebra
    projectives,simples = algebra.indecomposable_projectives(),algebra.simple_modules()
    syzygies = [simple.first_syzygy() for simple in simples]
    assert [simple.projective_dimension(5) for simple in simples]==[1,2,3,4]
    assert sum(map(sum,algebra.cartan_matrix()))==48
    closure_sources=[*simples,syzygies[1],syzygies[2],syzygies[3]]
    closure_targets=[projectives[1],syzygies[1],syzygies[2],syzygies[3],
                     projectives[1],qpa.MatrixModule.direct_sum([projectives[2],syzygies[1]]),
                     qpa.MatrixModule.direct_sum([projectives[3],syzygies[2]])]
    for source,target in zip(closure_sources,closure_targets):
        isomorphism=source.first_syzygy().isomorphism_to(target)
        assert isomorphism is not None and isomorphism.is_isomorphism
    old = [*projectives,simples[0],simples[1],syzygies[1],simples[2],syzygies[2],simples[3],syzygies[3]]
    old_labels = ['P0','P1','P2','P3','S0','S1','K1','S2','K2','S3','K3']
    enlarged = list(old)
    for source_index,basis_index,dimension_vector in [(2,2,[1,1,0,0]),(2,3,[2,1,0,0]),(3,0,[1,0,1,0])]:
        source = syzygies[source_index]
        matrix = source.endomorphism_algebra().radical_basis_matrices[basis_index]
        image = source.endomorphism_from_matrix(matrix).image_module()
        assert image.dimension_vector==dimension_vector
        assert not any(image.isomorphic_to(module) for module in enlarged)
        enlarged.append(image)
    enlarged_labels = [*old_labels,'L1100','L2100','L1010']
    cartan = [list(row) for row in zip(*algebra.cartan_matrix())]
    manifests = {
        'old11': export_category(old,old_labels,'old11',output_dir,cartan),
        'images14': export_category(enlarged,enlarged_labels,'images14',output_dir,cartan),
    }
    assert manifests['old11']['endomorphism_dimension']==174
    assert manifests['images14']['endomorphism_dimension']==242
    (output_dir/'input-manifest.json').write_text(json.dumps(manifests,indent=2)+'\n')
    print(f'Both supported Hom-block exports finished in {time.monotonic()-started:.3f}s.',flush=True)
    gap_file = output_dir/'compute-powers.g'
    gap_file.write_text(gap_program(output_dir))
    with (output_dir/'gap.log').open('w') as log:
        subprocess.run(['gap','-q','--quitonbreak','-m','128m','-o','1g','-K','1200m',str(gap_file)],
                       stdout=log,stderr=subprocess.STDOUT,check=True,
                       timeout=max(1,args.timeout-(time.monotonic()-started)))
    t=sp.Symbol('t')
    results, matrices = {}, {}
    for name in ['old11','images14']:
        result=json.loads((output_dir/f'{name}-powers.json').read_text())
        C=sp.zeros(4)
        for degree,layer in enumerate(result['graded_corner_layers']):
            C += t**degree*sp.Matrix(layer)
        assert C.subs(t,0)==sp.eye(4)
        assert C.subs(t,1)==sp.Matrix(cartan)
        assert result['radical_dimensions'][-1]==0
        assert result['radical_dimensions'][0]==manifests[name]['endomorphism_dimension']
        assert result['radical_dimensions'][1]==manifests[name]['radical_dimension']
        result['graded_Cartan']=[[str(entry) for entry in row] for row in C.tolist()]
        result['graded_Cartan_determinant']=str(sp.expand(C.det()))
        results[name]=result;matrices[name]=C
    shear=sp.eye(4);shear[2,3]=t**4-t**3
    assert (matrices['images14']-shear*matrices['old11']).applyfunc(sp.expand)==sp.zeros(4)
    for name in results:
        assert sp.expand(matrices[name].det())==1-t**4+t**5
    certificate={
        'field':'GF(2)','qpa_rust_version':version('qpa-rust'),
        'A_simple_projective_dimensions':[1,2,3,4], 'A_Cartan':cartan,
        'syzygy_identities_verified':['Omega S0=P1','Omega S1=K1','Omega S2=K2','Omega S3=K3','Omega K1=P1','Omega K2=P2+K1','Omega K3=P3+K2'],
        'manifests':manifests,'results':results,
        'row_identity':'C_images14(t)=(I+(t^4-t^3)E_34) C_old11(t), with one-based E_34.',
        'graded_Cartan_determinant':'1-t^4+t^5',
        'radical_certification':'For a basic sum of pairwise nonisomorphic indecomposables, off-diagonal Hom blocks plus the radicals of diagonal endomorphism rings form the Jacobson radical. QPA supplies all those bases; their quotient factors have dimension one. GAP checks basis ranks and computes terminating powers by ProductSpace.',
        'status':'verified-computationally over GF(2); not independently audited or owner-checked',
        'runtime_seconds':time.monotonic()-started,
    }
    (output_dir/'certificate-GF2.json').write_text(json.dumps(certificate,indent=2)+'\n')
    print(json.dumps({'graded_Cartan_determinant':'1-t^4+t^5',
      'row_identity_verified':True,
      'old11_self_loop_dimensions':results['old11']['self_loop_dimensions'],
      'images14_self_loop_dimensions':results['images14']['self_loop_dimensions'],
      'runtime_seconds':time.monotonic()-started}),flush=True)


if __name__=='__main__':
    main()
