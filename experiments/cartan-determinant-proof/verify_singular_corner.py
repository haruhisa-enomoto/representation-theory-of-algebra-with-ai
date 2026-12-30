"""Certify a two-object singular syzygy system and its source-arrow lifts.

The complete default run invokes the existing sharp-transport verifier as a
CLI, then uses only qpa-rust and GAP operations. No experiment is imported.
--source-dir reuses an existing successful sharp-transport work directory;
that replay does not recheck its presentation-to-End(M) identification.
"""
from __future__ import annotations
import argparse
from importlib.metadata import version
import json
from pathlib import Path
import resource
import signal
import subprocess
import sys
import time
import qpa

ARROWS = [('v1','v2','a1'),('v1','v2','a2'),('v2','v1','a3'),('v2','v3','a4'),
          ('v2','v4','a5'),('v3','v2','a6'),('v3','v4','a7'),('v4','v3','a8')]
RELATIONS = [[1,3],[2,3],[2,4],[2,5],[3,1],[4,6],[4,7],[7,8],
             [1,5,8,6],[5,8,6,3],[5,8,6,5,8,6]]
LABELS = ['P0','P1','P2','P3','S0','S1','K1','S2','K2','S3','K3',
          'L1100','L2100','L1010']


def ints(matrix):
    return [[int(c.representative) for c in row] for row in matrix]


def maps(morphism):
    return [ints(matrix) for matrix in morphism.vertex_matrices]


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


def verify_corner(data, output):
    f=qpa.Field.prime(2); zero=f.element(0); one=f.element(1)
    tensor=[[[zero for _ in range(48)] for _ in range(48)] for _ in range(48)]
    for i,row in enumerate(data['corner_opposite_multiplication']):
        for j,terms in enumerate(row):
            for k,c in terms:
                tensor[i][j][k-1]=one if c else zero
    sc=qpa.StructureConstantsAlgebra(f,tensor)
    presentation=sc.as_quiver_algebra(); D=presentation.algebra
    assert D.quotient_algebra.dimension()=='48' and presentation.loewy_length==9
    p=qpa.PathAlgebra(f,qpa.Quiver(['v1','v2','v3','v4'],ARROWS))
    words=[]
    for relation in RELATIONS:
        w=p.generator('a'+str(relation[0]))
        for i in relation[1:]: w=w*p.generator('a'+str(i))
        words.append(w)
    explicit=qpa.QuiverAlgebra.from_quotient_algebra(p.quotient(words))
    assert explicit.qpa_text()==D.qpa_text()
    images=[[int(c.representative) for c in row] for row in presentation.generator_images]
    assert [(i,c) for i,c in enumerate(images[4]) if c]==[(9,1)]
    assert [(i,c) for i,c in enumerate(images[6]) if c]==[(10,1)]
    assert data['object_degrees'][14][9]==data['object_degrees'][14][10]==2
    (output/'corner-presentation.txt').write_text(D.qpa_text())

    def ideal(indices):
        element=D.generator('a'+str(indices[0]))
        for i in indices[1:]: element=element*D.generator('a'+str(i))
        element=D.element_as_indec_projective(element)
        return element.module.subrepresentation([element])

    U,V,W=ideal([1]),ideal([3]),ideal([5,8,6])
    wu=W.isomorphism_to(U)
    assert wu is not None and wu.is_isomorphism
    simples=D.simple_modules(); projectives=D.indecomposable_projectives()
    assert [p.dimension for p in projectives]==[7,12,14,15]
    records=[]
    targets=[('U',U,qpa.MatrixModule.direct_sum([U,V]),'U+V'),
             ('V',V,U,'U'),
             ('S3',simples[0],qpa.MatrixModule.direct_sum([simples[1],U]),'S2+U'),
             ('S0',simples[3],projectives[2],'P1')]
    for label,module,target,target_label in targets:
        cover=module.projective_cover(); kernel=cover.kernel(); inc=cover.kernel_inclusion()
        iso=kernel.isomorphism_to(target)
        assert iso is not None and iso.is_isomorphism and cover.is_surjective
        assert inc.compose(cover).is_zero
        assert inc.short_exact_sequence_with(cover).is_short_exact_sequence
        assert cover.source.top().dimension_vector==module.top().dimension_vector
        records.append({'source':label,'target':target_label,
            'source_dimension_vector':module.dimension_vector,
            'cover_dimension_vector':cover.source.dimension_vector,
            'kernel_dimension_vector':kernel.dimension_vector,
            'cover_matrices':maps(cover),'kernel_inclusion_matrices':maps(inc),
            'kernel_target_isomorphism_matrices':maps(iso)})
    return {'dimension':48,'loewy_length':9,'quiver_arrows':ARROWS,
        'monomial_relations':RELATIONS,'generator_images':images,
        'presentation_vertex_order':['P3','P2','P1','P0'],
        'Cartan_projective_rows':D.cartan_matrix(),
        'U_dimension_vector':U.dimension_vector,'V_dimension_vector':V.dimension_vector,
        'U_arrow_matrices':[ints(m) for m in U.arrow_matrices],
        'V_arrow_matrices':[ints(m) for m in V.arrow_matrices],
        'W_isomorphic_U':True,'W_to_U_matrices':maps(wu),'cover_sequences':records}


def verify_lifts(data):
    f,A,modules=source_category(); M=qpa.MatrixModule.direct_sum(modules)
    incl=M.direct_sum_inclusions(); proj=M.direct_sum_projections()
    rows=[]; arrows=[]
    for name,source,target in [('a1',2,3),('a3',3,2)]:
        end=M.endomorphism_from_matrix([[f.element(c) for c in row] for row in data[name+'_lift']])
        morphism=incl[source].compose(end).compose(proj[target]); arrows.append(morphism)
        rebuilt=proj[source].compose(morphism).compose(incl[target])
        assert rebuilt.vertex_matrices==end.vertex_matrices and not morphism.is_zero
        image=morphism.image_module()
        matches=[LABELS[i] for i,m in enumerate(modules)
                 if m.dimension_vector==image.dimension_vector and m.isomorphic_to(image)]
        end_image=image.endomorphism_algebra()
        rows.append({'arrow':name,'source':LABELS[source],'target':LABELS[target],
            'map_matrices':maps(morphism),'image_dimension_vector':image.dimension_vector,
            'image_matches':matches,'image_arrow_matrices':[ints(m) for m in image.arrow_matrices],
            'image_End_dimension':end_image.dimension,
            'image_End_radical_dimension':len(end_image.radical_basis_matrices)})
    f_map,g_map=arrows; H=f_map.image_module()
    assert H.dimension_vector==[2,2,1,0] and rows[0]['image_End_dimension']==1
    assert rows[0]['image_matches']==[] and rows[1]['image_matches']==['P3']
    assert g_map.is_injective and g_map.compose(f_map).is_zero
    cokernel=g_map.cokernel(); iso=cokernel.isomorphism_to(H)
    assert iso is not None and iso.is_isomorphism
    assert f_map.kernel().isomorphic_to(modules[3])
    assert not f_map.compose(g_map).is_zero
    return {'source_A_Cartan':A.cartan_matrix(),'lifts':rows,
        'g_injective':True,'g_then_f_zero':True,'f_then_g_nonzero':True,
        'f_then_g_matrices':maps(f_map.compose(g_map)),
        'coker_g_isomorphic_image_f':True,'coker_g_to_H_matrices':maps(iso),
        'kernel_f_isomorphic_P3':True,
        'repair_candidate':'H=image(f)=coker(g), dimension vector (2,2,1,0), End(H)=GF(2), absent from M14'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir',type=Path,default=Path('.research-scratch/cartan-determinant-proof/singular-corner'))
    parser.add_argument('--sharp-verifier',type=Path,default=Path(__file__).with_name('verify_sharp_transport.py'))
    parser.add_argument('--source-dir',type=Path)
    parser.add_argument('--certificate',type=Path)
    parser.add_argument('--timeout',type=float,default=180)
    parser.add_argument('--memory-mib',type=int,default=1536)
    args=parser.parse_args(); started=time.monotonic()
    limit=args.memory_mib*1024*1024; resource.setrlimit(resource.RLIMIT_AS,(limit,limit))
    def expired(signum,frame): raise TimeoutError('singular-corner diagnostic time limit')
    signal.signal(signal.SIGALRM,expired); signal.setitimer(signal.ITIMER_REAL,args.timeout)
    output=args.output_dir.resolve(); output.mkdir(parents=True,exist_ok=True)
    source=args.source_dir.resolve() if args.source_dir else output/'sharp-source'
    def run(command,log_name):
        with (output/log_name).open('w') as log:
            subprocess.run(command,stdout=log,stderr=subprocess.STDOUT,check=True,
                timeout=max(1,args.timeout-(time.monotonic()-started)))
    if args.source_dir is None:
        run([sys.executable,str(args.sharp_verifier.resolve()),'--output-dir',str(source),
             '--timeout',str(args.timeout),'--memory-mib',str(args.memory_mib)],'sharp-source.log')
    data=json.loads((source/'sharp-actions.json').read_text())
    corner=verify_corner(data,output)
    print('Corner and four cover sequences verified',time.monotonic()-started,flush=True)
    launch=output/'lifts.g'
    launch.write_text('spInputPath := '+json.dumps(str(source/'images14-bases.g'))+';;\n'
        'spOutputPath := '+json.dumps(str(output/'arrow-lifts.json'))+';;\n'
        'Read('+json.dumps(str(Path(__file__).with_name('singular_corner_lifts.g').resolve()))+');;\n')
    run(['gap','-q','--quitonbreak','-m','128m','-o','1g','-K','1200m',str(launch)],'lifts.log')
    lifts=verify_lifts(json.loads((output/'arrow-lifts.json').read_text()))
    certificate={'field':'GF(2)','date':'2026-10-24','qpa_rust_version':version('qpa-rust'),
        'GAP_version':data['GAP_version'],'QPA_version':data['QPA_version'],
        'corner_is_B_opposite':True,'corner':corner,'source_lifts':lifts,
        'predecessor_inputs_reused':args.source_dir is not None,
        'source_API':'qpa StructureConstantsAlgebra.as_quiver_algebra, element_as_indec_projective, subrepresentation, projective_cover, kernel, isomorphism_to; GAP quotient matrix-space operations',
        'scope':'Fixed corner, U,V,S3,S0 cover sequences and two source-arrow lifts; no module census or enlargement.',
        'status':'verified-computationally over GF(2); constructing-agent certificate, no independent proof audit',
        'runtime_seconds':time.monotonic()-started,
        'peak_self_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        'peak_child_rss_kib':resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss}
    certificate_path=args.certificate or output/'certificate-GF2.json'
    certificate_path.parent.mkdir(parents=True,exist_ok=True)
    certificate_path.write_text(json.dumps(certificate,indent=2)+'\n')
    signal.setitimer(signal.ITIMER_REAL,0)
    print(json.dumps({'syzygies':['Omega U=U+V','Omega V=U','Omega S3=S2+U'],
        'repair_candidate':lifts['repair_candidate'],'runtime_seconds':certificate['runtime_seconds']}),flush=True)


if __name__=='__main__': main()
