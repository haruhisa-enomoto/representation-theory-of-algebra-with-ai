"""QPA socle-line correction of the determinant-minus-five coupled source."""
import argparse, importlib.metadata, json, resource, subprocess, sys, time
from pathlib import Path
REPOSITORY=Path(__file__).resolve().parents[2]
ROOT=REPOSITORY/'data/cartan-determinant-counterexample/2026-10-24-coupled-socle-recurrence-gf3'
ROOT.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(REPOSITORY))
from lib.cartan_search.presentations import composable_words
ARROWS=[(0,1,'a'),(1,0,'b'),(1,2,'c'),(2,1,'d'),(0,1,'e'),(2,0,'f')]
NAMES={name:i for i,(_,_,name)in enumerate(ARROWS)}
COMB=[(i,j,k)for k,(i,j,_)in enumerate(ARROWS)]
def dump(path,value):
    tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(value,indent=2)+'\n');tmp.replace(path)
def det(c):return c[0][0]*(c[1][1]*c[2][2]-c[1][2]*c[2][1])-c[0][1]*(c[1][0]*c[2][2]-c[1][2]*c[2][0])+c[0][2]*(c[1][0]*c[2][1]-c[1][1]*c[2][0])
def worker():
    resource.setrlimit(resource.RLIMIT_AS,(1536*1024**2,)*2)
    import qpa
    started=time.monotonic();path=ROOT/'socle-correction.json'
    r={'schema':'negative-socle-correction-pilot-v1','field':'GF(3)','backend':{'name':'qpa-rust','version':importlib.metadata.version('qpa-rust'),'python':sys.version.split()[0]},'vertices':[0,1,2],'arrows':ARROWS,'zero_relations':['dc','eb','be','fa'],'mixed_relations':[['ecf','ab'],['dba','fe']],'coefficients':[1,1],'radical_truncation_length':6,'module_side':'right','Cartan_convention':'projectives index rows','path_convention':'traversal order','phase':'base_quotient','memory_limit_bytes':1536*1024**2,'resolution_bound':8,'projective_dimension_guard':768}
    def save():r.update(elapsed_seconds=time.monotonic()-started,peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss);dump(path,r)
    def matrices(ms):return [[[x.representative for x in row]for row in m]for m in ms]
    def module(M):return {'dimension_vector':M.dimension_vector,'arrow_matrices':matrices(M.arrow_matrices)}
    save();P=qpa.PathAlgebra(qpa.Field.prime(3),qpa.Quiver(['0','1','2'],[(str(i),str(j),name)for i,j,name in ARROWS]));x=[P.generator(name)for _,_,name in ARROWS]
    def element(word):
        indices=[NAMES[c]for c in word]if isinstance(word,str)else word
        value=x[indices[0]]
        for i in indices[1:]:value=value*x[i]
        return value
    relations=[element(s)for s in r['zero_relations']]+[element(s)-element(t)for s,t in r['mixed_relations']]+[element(w)for w in composable_words(COMB,6)]
    base=P.quotient(relations);C=base.cartan_matrix();assert C==[[5,5,2],[5,5,3],[2,3,2]] and det(C)==-5
    r['base_Cartan']=C;r['phase']='socle_path_selection';save();arrows=[base.generator(name)for _,_,name in ARROWS]
    candidates=[];classes=[]
    for length in range(5,1,-1):
        for w in composable_words(COMB,length):
            corner=(ARROWS[w[0]][0],ARROWS[w[-1]][1])
            if corner not in [(0,1),(1,0)]:continue
            z=base.element(element(w))
            if z.is_zero or not all((z*a).is_zero and(a*z).is_zero for a in arrows):continue
            zn=z.normalized()
            if any(zn==v for v in classes):continue
            classes.append(zn);candidates.append({'word':''.join(ARROWS[i][2]for i in w),'indices':w,'corner':corner,'nonzero_and_two_sided_socle_verified':True})
    r['socle_path_candidates']=candidates;save()
    if not candidates:r.update(phase='complete',outcome='no_socle_path_candidate');save();return
    chosen=candidates[0];r['selected_socle_path']=chosen;r['phase']='corrected_quotient';save()
    A=P.quotient(relations+[element(chosen['indices'])]);C=A.cartan_matrix();expected=[row[:]for row in r['base_Cartan']];i,j=chosen['corner'];expected[i][j]-=1
    assert C==expected and det(C)==-1 and A.is_admissible
    r.update(Cartan=C,dimension=sum(map(sum,C)),Cartan_determinant=-1,ideal_is_monomial=A.is_monomial,loewy_length=A.loewy_length,phase='simple_resolutions',simple_resolutions=[]);save()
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
                complex_=M.finite_complex(0,[cover]);assert complex_.homology(-1).is_zero and complex_.homology(0).is_zero
            else:assert inc.short_exact_sequence_with(cover).is_short_exact_sequence
            record['steps'].append({'degree':degree,'module':module(M),'projective':module(cover.source),'top_multiplicities':top,'cover_matrices':matrices(cover.vertex_matrices),'kernel':module(K),'kernel_inclusion_matrices':matrices(inc.vertex_matrices),'exactness_verified':True,'terminal_isomorphism':K.is_zero});save()
            if K.is_zero:record.update(outcome='finite',projective_dimension=degree);break
            if degree==8:
                record.update(outcome='pd_greater_than_8',omega9_dimension_vector=K.dimension_vector);r.update(phase='complete',outcome='gldim_greater_than_8');save();return
            M=K
    r.update(phase='complete',outcome='COUNTEREXAMPLE_CANDIDATE',global_dimension=max(x['projective_dimension']for x in r['simple_resolutions']));save()
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--worker',action='store_true');args=parser.parse_args()
    if args.worker:worker()
    else:
        started=time.monotonic()
        with(ROOT/'socle-correction.log').open('w')as log:
            try:
                p=subprocess.run([sys.executable,str(Path(__file__).resolve()),'--worker'],stdout=log,stderr=subprocess.STDOUT,timeout=180)
                disposition='completed'if p.returncode==0 else f'exit_{p.returncode}'
            except subprocess.TimeoutExpired:disposition='external_180_second_timeout'
        d=json.loads((ROOT/'socle-correction.json').read_text())if(ROOT/'socle-correction.json').exists()else{}
        record={'disposition':disposition,'phase':d.get('phase'),'outcome':d.get('outcome'),'wall_seconds':time.monotonic()-started};dump(ROOT/'socle-correction-disposition.json',record);print(json.dumps(record),flush=True)
