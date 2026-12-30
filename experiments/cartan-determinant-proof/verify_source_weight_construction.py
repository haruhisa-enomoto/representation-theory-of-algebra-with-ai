"""Construct and certify a good weighted degeneration from the 48-dim source.

Only ADR(R), its modules and its multiplication are constructed. No target
algebra, target resolution, category enlargement or experiments import is used.
All algebra, module and scalar-space operations use qpa-rust's QPA APIs.
"""
from pathlib import Path
from importlib.metadata import version
import argparse
import json
import resource
import signal
import time
import qpa

ARROW_WEIGHTS=[1,2,2,2,2,2,5,3]
PATH_BASIS=[
 (0,0,[]),(0,0,[1,2]),(0,0,[1,3,4]),(0,0,[1,3,6,8,4]),
 (0,0,[1,3,4,1,2]),(0,0,[1,3,6,8,4,1,2]),
 (0,1,[1]),(0,1,[1,3,5]),(0,1,[1,3,4,1]),
 (0,1,[1,3,6,8,5]),(0,1,[1,3,6,8,4,1]),
 (0,2,[1,3]),(0,2,[1,3,6,8]),(0,2,[1,3,6,7]),(0,3,[1,3,6]),
 (1,0,[2]),(1,0,[3,4]),(1,0,[3,6,8,4]),
 (1,0,[3,4,1,2]),(1,0,[3,6,8,4,1,2]),
 (1,1,[]),(1,1,[3,5]),(1,1,[3,4,1]),
 (1,1,[3,6,8,5]),(1,1,[3,6,8,4,1]),
 (1,2,[3]),(1,2,[3,6,8]),(1,2,[3,6,7]),(1,3,[3,6]),
 (2,0,[4]),(2,0,[6,8,4]),(2,0,[4,1,2]),(2,0,[6,8,4,1,2]),
 (2,1,[5]),(2,1,[4,1]),(2,1,[6,8,5]),(2,1,[6,8,4,1]),
 (2,2,[]),(2,2,[6,8]),(2,2,[6,7]),(2,3,[6]),
 (3,0,[8,4]),(3,0,[8,4,1,2]),(3,1,[8,5]),(3,1,[8,4,1]),
 (3,2,[8]),(3,2,[7]),(3,3,[])]

def ints(matrices):
    return [[[int(c.representative) for c in row] for row in matrix] for matrix in matrices]

def coeffs(basis,element):
    return [int(c.representative) for c in basis.coefficients(element)]

def basis_for(M,elements):
    basis=M.element_space(M.basis_elements()).basis_from_vectors(elements)
    assert basis is not None and len(basis)==M.dimension
    return basis

def word(A,indices):
    result=A.generator('a'+str(indices[0]))
    for i in indices[1:]:result=result*A.generator('a'+str(i))
    return result

def build_source(field):
    p=qpa.PathAlgebra(field,qpa.Quiver(['v'],[('v','v','x'),('v','v','y')]))
    x,y=p.generator('x'),p.generator('y')
    R=p.quotient([x*x,y*y*y,y*x-x*y*y])
    assert R.dimension()=='6'
    A=R.adr_algebra().algebra
    assert A.quotient_algebra.dimension()=='48'
    return A

def adapted_basis(A,P):
    elements=[[] for _ in P];weights=[[] for _ in P];algebra=[];manifest=[]
    for i,j,path in PATH_BASIS:
        z=A.vertex_elements[i] if not path else word(A,path)
        v=A.element_as_indec_projective(z)
        e=P[i].element(v.external_representation)
        assert e.support_vertices==[j+1]
        w=sum(ARROW_WEIGHTS[a-1] for a in path)
        assert (w==0)==(not path)
        elements[i].append(e);weights[i].append(w);algebra.append(z)
        manifest.append({'source':i,'target':j,'path':path,'weight':w,
            'projective_coordinates':ints([e.external_representation])[0]})
    bases=[basis_for(M,es) for M,es in zip(P,elements)]
    assert sum(len(b) for b in bases)==48
    return elements,weights,algebra,manifest,bases

def multiplication_certificate(A,P,algebra,manifest,bases):
    offsets=[0]
    for M in P:offsets.append(offsets[-1]+M.dimension)
    products=[];strict_terms=0
    for i,x in enumerate(algebra):
        for j,y in enumerate(algebra):
            z=x*y
            if z==A.zero():continue
            source=manifest[i]['source'];target=manifest[j]['target']
            assert manifest[i]['target']==manifest[j]['source']
            v=A.element_as_indec_projective(z)
            coordinates=coeffs(bases[source],P[source].element(v.external_representation))
            terms=[]
            for local,c in enumerate(coordinates):
                if not c:continue
                k=offsets[source]+local
                assert manifest[k]['target']==target
                slack=manifest[k]['weight']-manifest[i]['weight']-manifest[j]['weight']
                assert slack>=0
                strict_terms+=int(slack>0)
                terms.append([k,c])
            products.append({'left':i,'right':j,'terms':terms})
    return {'dimension':48,'nonzero_products':products,
        'nonzero_product_count':len(products),'strict_weight_terms':strict_terms,
        'all_2304_products_checked':True}

def rank(rows,field):
    if not rows or not any(any(row) for row in rows):return 0
    scalar_rows=[[field.element(c) for c in row] for row in rows]
    return len(rows[0])-len(qpa.complement_in_full_row_space(scalar_rows,field))

def map_certificate(d,source_elements,source_weights,target_elements,target_weights,field):
    basis=basis_for(d.range,target_elements)
    rows=[coeffs(basis,d.image(e)) for e in source_elements]
    for row,u in zip(rows,source_weights):
        assert all(v>=u for v,c in zip(target_weights,row) if c)
    initial=[[c if u==v else 0 for c,v in zip(row,target_weights)]
        for row,u in zip(rows,source_weights)]
    source_rank=d.image_module().dimension
    assert rank(rows,field)==source_rank and rank(initial,field)==source_rank
    chosen_source=[]
    for i,row in enumerate(initial):
        if rank([initial[j] for j in chosen_source]+[row],field)>len(chosen_source):
            chosen_source.append(i)
        if len(chosen_source)==source_rank:break
    chosen_target=[]
    for j in range(len(target_weights)):
        columns=[[initial[i][k] for i in chosen_source] for k in chosen_target+[j]]
        if rank(columns,field)>len(chosen_target):chosen_target.append(j)
        if len(chosen_target)==source_rank:break
    minor=[[rows[i][j] for j in chosen_target] for i in chosen_source]
    assert rank(minor,field)==source_rank
    gap=sum(target_weights[j] for j in chosen_target)-sum(source_weights[i] for i in chosen_source)
    assert gap==0
    return {'source_dimension':d.source.dimension,'target_dimension':d.range.dimension,
        'source_basis_weights':source_weights,'target_basis_weights':target_weights,
        'matrix_rows_source_columns_target':rows,
        'source_rank':source_rank,'initial_rank':source_rank,
        'minor_source_indices':chosen_source,'minor_target_indices':chosen_target,
        'minor_determinant_GF2':1,'minor_total_weight_gap':gap,
        'vertex_matrices':ints(d.vertex_matrices)}

def filtered_generators(inclusion,ambient_elements,ambient_weights):
    K=inclusion.source;M=inclusion.range;top=K.top_projection()
    chosen=[];images=[];labels=[];shifts=[];flag=[]
    for degree in sorted(set(ambient_weights),reverse=True):
        stage=M.subrepresentation_inclusion([e for e,w in zip(ambient_elements,ambient_weights) if w>=degree])
        assert stage.source.dimension==sum(w>=degree for w in ambient_weights)
        _,to_kernel,intersection=inclusion.intersection(stage)
        assert to_kernel.compose(inclusion)==intersection
        for z in to_kernel.source.basis_elements():
            k=to_kernel.image(z);image=top.image(k)
            if image.is_zero or top.range.element_space(images).contains(image):continue
            assert len(image.support_vertices)==1
            chosen.append(k);images.append(image)
            labels.append(image.support_vertices[0]-1);shifts.append(degree)
        flag.append({'degree':degree,'kernel_stage_dimension':intersection.source.dimension,
            'selected_top_dimension':len(chosen)})
        if len(chosen)==top.range.dimension:break
    assert len(chosen)==top.range.dimension
    return chosen,labels,shifts,flag

def construct_cover(K,generators,labels,shifts,P,base_elements,base_weights):
    maps=[g.hom_from_projective() for g in generators]
    assert all(h is not None for h in maps)
    Q=qpa.MatrixModule.direct_sum([h.source for h in maps])
    projections=Q.direct_sum_projections();inclusions=Q.direct_sum_inclusions()
    cover=Q.zero_map_to(K);elements=[];weights=[]
    for h,proj,inc,i,s in zip(maps,projections,inclusions,labels,shifts):
        assert h.source.arrow_matrices==P[i].arrow_matrices
        cover=cover+proj.compose(h)
        for e,w in zip(base_elements[i],base_weights[i]):
            clone=h.source.element(e.external_representation)
            elements.append(inc.image(clone));weights.append(w+s)
    assert cover.is_surjective and cover.source.is_projective
    assert cover.source.top().dimension_vector==K.top().dimension_vector
    standard=K.projective_cover()
    coordinate_change=standard.lift_from_projective(cover)
    assert coordinate_change is not None and coordinate_change.is_isomorphism
    assert coordinate_change.compose(standard)==cover
    comparison={'adapted_to_standard_cover_matrices':ints(coordinate_change.vertex_matrices),
        'standard_cover_matrices':ints(standard.vertex_matrices),
        'standard_projective_dimension_vector':standard.source.dimension_vector,
        'standard_projective_arrow_matrices':ints(standard.source.arrow_matrices)}
    return cover,elements,weights,comparison

def resolve_sources(P,base_elements,base_weights,field):
    results=[]
    for label in range(4):
        cover=P[label].top_projection();elements=base_elements[label];weights=base_weights[label]
        terms=[{'summands':[{'projective':label,'shift':0}]}]
        differentials=[map_certificate(cover,elements,weights,cover.range.basis_elements(),[0],field)]
        for degree in range(1,7):
            inclusion=cover.kernel_inclusion();K=inclusion.source
            if K.is_zero:
                assert cover.is_isomorphism
                complex=cover.range.finite_complex(0,[cover])
                assert complex.homology(-1).is_zero and complex.homology(0).is_zero
                assert degree-1==label+1
                break
            assert inclusion.short_exact_sequence_with(cover).is_short_exact_sequence
            generators,labels,shifts,flag=filtered_generators(inclusion,elements,weights)
            basis=basis_for(inclusion.range,elements)
            generator_coordinates=[coeffs(basis,inclusion.image(g)) for g in generators]
            new,nes,nws,comparison=construct_cover(K,generators,labels,shifts,P,base_elements,base_weights)
            differential=new.compose(inclusion)
            assert differential.top().is_zero
            record=map_certificate(differential,nes,nws,elements,weights,field)
            record['kernel_generator_coordinates_in_previous_weighted_basis']=generator_coordinates
            record['kernel_top_flag']=flag
            record['cover_coordinate_change']=comparison
            differentials.append(record)
            terms.append({'summands':[{'projective':i,'shift':s} for i,s in zip(labels,shifts)]})
            cover,elements,weights=new,nes,nws
        else:raise RuntimeError('resolution depth guard exceeded')
        results.append({'simple':label,'projective_dimension':degree-1,
            'terms':terms,'differentials_including_augmentation':differentials})
    return results

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir',type=Path,default=Path('.research-scratch/cartan-determinant-proof/source-weight-construction'))
    parser.add_argument('--certificate',type=Path)
    args=parser.parse_args();started=time.monotonic()
    cap=1536*1024**2;resource.setrlimit(resource.RLIMIT_AS,(cap,cap))
    def expired(signum,frame):raise TimeoutError('180-second guard')
    signal.signal(signal.SIGALRM,expired);signal.setitimer(signal.ITIMER_REAL,180)
    field=qpa.Field.prime(2);A=build_source(field);P=A.indecomposable_projectives()
    es,ws,algebra,manifest,bases=adapted_basis(A,P)
    products=multiplication_certificate(A,P,algebra,manifest,bases)
    resolutions=resolve_sources(P,es,ws,field)
    certificate={'date':'2026-10-24','field':'GF(2)','qpa_rust_version':version('qpa-rust'),
        'source':'QPA ADR algebra of GF(2)<x,y>/(x^2,y^3,y*x-x*y^2)',
        'module_convention':'QPA right modules; path products in traversal order',
        'source_presentation':A.qpa_text(),'source_Cartan_projective_rows':A.cartan_matrix(),
        'source_arrow_weights':ARROW_WEIGHTS,'weighted_Peirce_basis':manifest,
        'source_multiplication':products,'source_simple_resolutions':resolutions,
        'graded_global_dimension':4,'simple_projective_dimensions':[1,2,3,4],
        'rank_witness_count':sum(len(r['differentials_including_augmentation']) for r in resolutions),
        'source_operations':['ADRAlgebraOfAlgebra','BasisOfProjectives / ElementAsIndecProjective',
            'ModuleElementSpace.basis_from_vectors and coefficients','SubrepresentationInclusion',
            'IntersectionOfSubmodules','TopOfModuleProjection','HomFromProjective',
            'LiftingMorphismFromProjective','ComplementInFullRowSpace'],
        'construction_provenance':'The known repaired filtration guided the fixed path basis and arrow weights; this verifier constructs only source data and checks its own multiplication and rank inequalities.',
        'status':'verified-computationally over GF(2); no independent proof audit; no target algebra or target resolution constructed',
        'runtime_seconds':time.monotonic()-started,
        'peak_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    dest=args.certificate or args.output_dir/'certificate-GF2.json'
    dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(json.dumps(certificate,indent=2)+'\n')
    signal.setitimer(signal.ITIMER_REAL,0)
    print(json.dumps({'dimension':48,'global_dimension':4,'rank_witnesses':certificate['rank_witness_count'],
        'nonzero_products':products['nonzero_product_count'],'strict_multiplication_terms':products['strict_weight_terms'],
        'runtime_seconds':certificate['runtime_seconds'],'peak_rss_kib':certificate['peak_rss_kib'],
        'certificate':str(dest)}),flush=True)

if __name__=='__main__':main()
