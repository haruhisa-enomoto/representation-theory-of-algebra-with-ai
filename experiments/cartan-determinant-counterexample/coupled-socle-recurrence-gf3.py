"""Five determinant-correcting socle lines and the specific bA/eA detector."""
import argparse, importlib.metadata, json, resource, subprocess, sys, time
from pathlib import Path
REPOSITORY=Path(__file__).resolve().parents[2]
ROOT=REPOSITORY/'data/cartan-determinant-counterexample/2026-10-24-coupled-socle-recurrence-gf3'
ROOT.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(REPOSITORY))
from lib.cartan_search.presentations import composable_words
ARROWS=[(0,1,'a'),(1,0,'b'),(1,2,'c'),(2,1,'d'),(0,1,'e'),(2,0,'f')]
NAMES={name:i for i,(_,_,name)in enumerate(ARROWS)}
LINES=[[(1,'acdba')],[(1,'bacdb')],[(1,'bacf')],[(1,'bacdb'),(1,'bacf')],[(1,'bacdb'),(2,'bacf')]]
def dump(path,value):
    tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(value,indent=2)+'\n');tmp.replace(path)
def det(c):return c[0][0]*(c[1][1]*c[2][2]-c[1][2]*c[2][1])-c[0][1]*(c[1][0]*c[2][2]-c[1][2]*c[2][0])+c[0][2]*(c[1][0]*c[2][1]-c[1][1]*c[2][0])
def worker(number):
    resource.setrlimit(resource.RLIMIT_AS,(1536*1024**2,)*2)
    import qpa
    started=time.monotonic();path=ROOT/f'socle-line-{number}.json'
    r={'schema':'coupled-socle-lines-pilot-v1','field':'GF(3)','backend':{'name':'qpa-rust','version':importlib.metadata.version('qpa-rust')},'arrows':ARROWS,'zero_relations':['dc','eb','be','fa'],'mixed_relations':[['ecf','ab'],['dba','fe']],'radical_truncation_length':6,'socle_line':LINES[number],'module_side':'right','Cartan_convention':'projectives index rows','phase':'quotient','resolution_bound':8,'projective_dimension_guard':768,'memory_limit_bytes':1536*1024**2}
    def save():r.update(elapsed_seconds=time.monotonic()-started,peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss);dump(path,r)
    def mats(ms):return [[[x.representative for x in row]for row in m]for m in ms]
    def mod(M):return {'dimension_vector':M.dimension_vector,'arrow_matrices':mats(M.arrow_matrices)}
    save();field=qpa.Field.prime(3);P=qpa.PathAlgebra(field,qpa.Quiver(['0','1','2'],[(str(i),str(j),name)for i,j,name in ARROWS]));x=[P.generator(name)for _,_,name in ARROWS]
    def el(word):
        indices=[NAMES[c]for c in word]if isinstance(word,str)else word
        ans=x[indices[0]]
        for i in indices[1:]:ans=ans*x[i]
        return ans
    relations=[el(s)for s in r['zero_relations']]+[el(s)-el(t)for s,t in r['mixed_relations']]+[el(w)for w in composable_words([(i,j,k)for k,(i,j,_)in enumerate(ARROWS)],6)]
    correction=el(LINES[number][0][1]).scale_left(field.element(LINES[number][0][0]))
    for coefficient,word in LINES[number][1:]:correction=correction+el(word).scale_left(field.element(coefficient))
    base=P.quotient(relations);z=base.element(correction);assert not z.is_zero
    assert all((z*base.generator(name)).is_zero and(base.generator(name)*z).is_zero for _,_,name in ARROWS)
    r['socle_nonzero_and_annihilation_verified']=True
    A=P.quotient(relations+[correction]);C=A.cartan_matrix();expected=[[5,4,2],[5,5,3],[2,3,2]]if number==0 else[[5,5,2],[4,5,3],[2,3,2]]
    assert C==expected and det(C)==-1 and A.is_admissible
    r.update(Cartan=C,dimension=sum(map(sum,C)),Cartan_determinant=-1,phase='b_e_arrow_ideals');save()
    bmap=A.homomorphism_of_projectives_from_matrix([[A.generator('b')]],[1],[2]);emap=A.homomorphism_of_projectives_from_matrix([[A.generator('e')]],[2],[1])
    assert bmap.source.dimension_vector==C[0] and emap.source.dimension_vector==C[1]
    ideals={'b':bmap.image_module(),'e':emap.image_module()};r['arrow_ideals']={name:mod(M)for name,M in ideals.items()};r['specific_cycle_checks']={};save()
    matches={}
    for name,other in [('b','e'),('e','b')]:
        r['phase']=f'syzygy_decomposition_{name}';save();M=ideals[name];cover=M.projective_cover();inc=cover.kernel_inclusion();K=inc.source
        assert inc.short_exact_sequence_with(cover).is_short_exact_sequence
        summands=K.decompose();D=qpa.MatrixModule.direct_sum(summands);assert D is not None and D.isomorphic_to(K)
        row={'module':mod(M),'projective':mod(cover.source),'kernel':mod(K),'cover_matrices':mats(cover.vertex_matrices),'kernel_inclusion_matrices':mats(inc.vertex_matrices),'exactness_verified':True,'summands':[mod(N)for N in summands],'decomposition_direct_sum_isomorphic_verified':True,'searched_summand':other,'match':None}
        for i,N in enumerate(summands):
            if N.dimension_vector!=ideals[other].dimension_vector:continue
            iso=ideals[other].isomorphism_to(N)
            if iso is not None:
                assert iso.is_isomorphism;row['match']={'summand_index':i,'isomorphism_matrices':mats(iso.vertex_matrices)};break
        r['specific_cycle_checks'][name]=row;matches[name]=row['match']is not None;save()
    if all(matches.values()):r.update(phase='complete',outcome='infinite_pd_b_e_direct_summand_cycle');save();return
    if number==0:r.update(phase='complete',outcome='specific_cycle_not_found_prior_prefix_retained',prior_resolution_prefix=str(ROOT/'socle-correction.json'));save();return
    r['phase']='simple_resolution';r['simple_resolutions']=[];save()
    for s,S in enumerate(A.simple_modules()):
        record={'simple':s,'steps':[]};r['simple_resolutions'].append(record);M=S
        for degree in range(9):
            top=M.top().dimension_vector;coverdim=sum(top[i]*sum(C[i])for i in range(3))
            if coverdim>768:
                record.update(outcome='projective_size_guard',next_cover_dimension=coverdim,nonzero_syzygy_degree=degree);r.update(phase='complete',outcome='resolution_size_guard');save();return
            r['current_simple']=s;r['current_degree']=degree;save();cover=M.projective_cover();inc=cover.kernel_inclusion();K=inc.source
            assert cover.is_surjective and inc.is_injective and inc.compose(cover).is_zero
            if K.is_zero:
                assert cover.is_isomorphism
                cx=M.finite_complex(0,[cover]);assert cx.homology(-1).is_zero and cx.homology(0).is_zero
            else:assert inc.short_exact_sequence_with(cover).is_short_exact_sequence
            record['steps'].append({'degree':degree,'module':mod(M),'projective':mod(cover.source),'top_multiplicities':top,'cover_matrices':mats(cover.vertex_matrices),'kernel':mod(K),'kernel_inclusion_matrices':mats(inc.vertex_matrices),'exactness_verified':True});save()
            if K.is_zero:record.update(outcome='finite',projective_dimension=degree);break
            if degree==8:record.update(outcome='pd_greater_than_8',omega9_dimension_vector=K.dimension_vector);r.update(phase='complete',outcome='gldim_greater_than_8');save();return
            M=K
    r.update(phase='complete',outcome='COUNTEREXAMPLE_CANDIDATE',global_dimension=max(x['projective_dimension']for x in r['simple_resolutions']));save()
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--worker',type=int);parser.add_argument('--cases',type=int,nargs='*',default=list(range(5)));args=parser.parse_args()
    if args.worker is not None:worker(args.worker)
    else:
        rows=[]
        for number in args.cases:
            started=time.monotonic()
            with(ROOT/f'socle-line-{number}.log').open('w')as log:
                try:
                    p=subprocess.run([sys.executable,str(Path(__file__).resolve()),'--worker',str(number)],stdout=log,stderr=subprocess.STDOUT,timeout=180)
                    disposition='completed'if p.returncode==0 else f'exit_{p.returncode}'
                except subprocess.TimeoutExpired:disposition='external_180_second_timeout'
            d=json.loads((ROOT/f'socle-line-{number}.json').read_text())if(ROOT/f'socle-line-{number}.json').exists()else{}
            row={'case':number,'disposition':disposition,'phase':d.get('phase'),'outcome':d.get('outcome'),'wall_seconds':time.monotonic()-started};rows.append(row);dump(ROOT/'socle-family-disposition.json',rows);print(json.dumps(row),flush=True)
            if disposition!='completed'or d.get('outcome')=='COUNTEREXAMPLE_CANDIDATE':break
