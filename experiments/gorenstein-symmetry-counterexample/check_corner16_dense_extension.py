"""Reproduce the F5 dense-extension candidate using only QPA module operations.

Input is the standalone corner16_F5_modules.json certificate. No experiment
module is imported. --build-end requests QPA's complete quiver presentation;
--resolution-bound then computes actual injective resolution prefixes.
"""
from __future__ import annotations
import argparse, hashlib, importlib.metadata, json, resource, time
from pathlib import Path
import qpa
import sympy as sp


def parse_args():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source',type=Path,default=Path('data/gorenstein-symmetry-counterexample/corner16_F5_modules.json'))
    p.add_argument('--output-dir',type=Path,required=True)
    p.add_argument('--build-end',action='store_true')
    p.add_argument('--load-end',type=Path,help='Resolve an existing complete presentation without reconstructing End.')
    p.add_argument('--side',choices=['both','R','Rop'],default='both')
    p.add_argument('--resolution-bound',type=int,default=-1)
    p.add_argument('--dimension-cap',type=int,default=1000)
    p.add_argument('--memory-gib',type=int,default=12)
    return p.parse_args()


def module_record(m):
    return {'dimension_vector':m.dimension_vector,'arrow_matrices':[[[str(x.representative) for x in row] for row in mat] for mat in m.arrow_matrices]}


def algebra_record(a):
    return {'vertices':a.quiver.vertices,'arrows':a.quiver.arrows,'relations':[[[str(c.representative),[g.name for g in path.walk_or_vertex()]] for path,c in r.terms] for r in a.relations]}


def main():
    args=parse_args()
    resource.setrlimit(resource.RLIMIT_AS,(args.memory_gib*1024**3,)*2)
    args.output_dir.mkdir(parents=True,exist_ok=True)
    raw=args.source.read_bytes();data=json.loads(raw);rec=data['symmetric_corner']
    k=qpa.Field.prime(5)
    P=qpa.PathAlgebra(k,qpa.Quiver(rec['vertices'],[tuple(x) for x in rec['arrows']]))
    rels=[]
    for terms in rec['relations']:
        rel=P.zero()
        for c,word in terms:
            t=P.generator(word[0])
            for a in word[1:]:t=t*P.generator(a)
            rel=rel+t.scale_left(k.element(int(c)))
        rels.append(rel)
    S=P.quotient(rels);assert int(S.dimension())==16
    SQ=qpa.QuiverAlgebra.from_quotient_algebra(S)
    modules=[]
    for row in data['selected']:
        m=SQ.right_module_over_path_algebra_with_dimensions(row['dimension_vector'],[(a[2],[[k.element(int(v)) for v in line] for line in matrix]) for a,matrix in zip(rec['arrows'],row['arrow_matrices'],strict=True)])
        assert m is not None
        modules.append(m)
    U,V=modules[3:5]
    ext=U.ext1(V);assert ext.dimension==38
    representative=ext.basis[0]
    for f in ext.basis[1:]:representative=representative+f
    push=ext.syzygy_inclusion.push_out_with(representative)
    assert push is not None and push[0].is_injective
    E=push[0].range;assert E.dimension==18
    parts=E.decompose();assert len(parts)==1
    selected=qpa.MatrixModule.make_basic([modules[0],U]+parts)
    C=sp.Matrix([[len(x.hom_basis_to(y)) for x in selected] for y in selected])
    assert C==sp.Matrix([[16,9,18],[9,19,21],[18,21,36]])
    result={'field':'F5','engine':{'distribution':'qpa-rust','version':importlib.metadata.version('qpa-rust')},'source_sha256':hashlib.sha256(raw).hexdigest(),'symmetric_corner':rec,'Ext1_UV_coefficients':[1]*38,'extension_source_indices':{'U':3,'V':4},'middle_parts':[m.dimension for m in parts],'selected_sizes':[m.dimension for m in selected],'x_Hom_U_E':21,'y_Hom_E_U':21,'z_End_E':36,'r':17,'s':20,'Cartan':C.tolist(),'endomorphism_dimension':int(sum(C)),'determinant':int(C.det()),'lattice_tests':[True,True],'selected_modules':[module_record(m) for m in selected]}
    (args.output_dir/'corner16_F5_dense_extension.json').write_text(json.dumps(result,indent=2,default=int)+'\n')
    print('dense candidate constructed',{'dimension':int(sum(C)),'Cartan':C.tolist()},flush=True)
    if args.load_end:
        end_record=json.loads(args.load_end.read_text())
        end_paths=qpa.PathAlgebra(k,qpa.Quiver(end_record['vertices'],[tuple(x) for x in end_record['arrows']]))
        end_relations=[]
        for terms in end_record['relations']:
            relation=end_paths.zero()
            for coefficient,word in terms:
                term=end_paths.generator(word[0])
                for arrow in word[1:]:term=term*end_paths.generator(arrow)
                relation=relation+term.scale_left(k.element(int(coefficient)))
            end_relations.append(relation)
        A=end_paths.quotient(end_relations)
    elif args.build_end:
        converted=qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(selected)
        assert not converted.relations_may_be_incomplete
        A=converted.quotient_algebra
    else:
        return
    assert A is not None and int(A.dimension())==167
    (args.output_dir/'corner16_F5_dense_extension_end.json').write_text(json.dumps(algebra_record(A),indent=2)+'\n')
    print('complete QPA end presentation saved',flush=True)
    if args.resolution_bound<0:return
    result={'engine':'qpa-rust '+importlib.metadata.version('qpa-rust'),'bound':args.resolution_bound,'dimension_cap':args.dimension_cap,'results':[]}
    path=args.output_dir/'corner16_F5_dense_extension_resolutions.json'
    for side,B in [('QPA_R',A),('QPA_Rop',A.opposite())]:
        if args.side!='both' and side!='QPA_'+args.side:continue
        projective_vectors=[p.dimension_vector for p in B.indecomposable_projectives()]
        side_result={'side':side,'rows':[]};result['results'].append(side_result)
        for index,inj in enumerate(B.indecomposable_injectives()):
            row={'injective':index,'syzygies':[],'pd':None};side_result['rows'].append(row);cur=inj
            for degree in range(args.resolution_bound+1):
                row['syzygies'].append(cur.dimension_vector)
                path.write_text(json.dumps(result,indent=2)+'\n')
                print(side,index,degree,cur.dimension_vector,flush=True)
                if cur.is_projective:row['pd']=degree;break
                if cur.dimension>args.dimension_cap:row['cap_reached']=True;break
                if degree==args.resolution_bound:break
                top_vector=cur.top().dimension_vector
                next_vector=[sum(multiplicity*p[v] for multiplicity,p in zip(top_vector,projective_vectors,strict=True))-cur.dimension_vector[v]
                             for v in range(len(top_vector))]
                assert all(x>=0 for x in next_vector)
                if sum(next_vector)>args.dimension_cap:
                    row['next_syzygy_exceeds_cap']={'degree':degree+1,'top_dimension_vector':top_vector,'dimension_vector':next_vector}
                    break
                cur=cur.first_syzygy()
            path.write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':main()
