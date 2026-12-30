"""Construction-only three-point test of coupled nonhomogeneous relations."""
import argparse, importlib.metadata, json, resource, subprocess, sys, time
from pathlib import Path
REPOSITORY=Path(__file__).resolve().parents[2]
ROOT=REPOSITORY/'data/cartan-determinant-counterexample/2026-10-24-coupled-socle-recurrence-gf3'
ROOT.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(REPOSITORY))
from lib.cartan_search.presentations import composable_words
from lib.cartan_search.weights import equation_rref, positive_integral_weight
ARROWS=[(0,1,'a'),(1,0,'b'),(1,2,'c'),(2,1,'d'),(0,1,'e'),(2,0,'f')]
NAMES={name:i for i,(_,_,name) in enumerate(ARROWS)}
ZERO=['dc','eb','be','fa']
MIXED=[('ecf','ab'),('dba','fe')]
def dump(path,value):
    tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(value,indent=2)+'\n');tmp.replace(path)
def det(c):return c[0][0]*(c[1][1]*c[2][2]-c[1][2]*c[2][1])-c[0][1]*(c[1][0]*c[2][2]-c[1][2]*c[2][0])+c[0][2]*(c[1][0]*c[2][1]-c[1][1]*c[2][0])
def worker(L):
    resource.setrlimit(resource.RLIMIT_AS,(1536*1024**2,)*2)
    import qpa
    started=time.monotonic();path=ROOT/f'coupled-L{L}.json'
    r={'schema':'coupled-nonhomogeneous-cartan-pilot-v1','field':'GF(3)','backend':{'name':'qpa-rust','version':importlib.metadata.version('qpa-rust'),'python':sys.version.split()[0]},'vertices':[0,1,2],'arrows':ARROWS,'zero_relations':ZERO,'mixed_relations':MIXED,'coefficients':[1,1],'radical_truncation_length':L,'module_side':'right','Cartan_convention':'projectives index rows','path_convention':'traversal order','phase':'qpa_quotient','memory_limit_bytes':1536*1024**2}
    def save():r.update(elapsed_seconds=time.monotonic()-started,peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss);dump(path,r)
    supports=[tuple(tuple(s.count(name) for _,_,name in ARROWS) for s in rel) for rel in MIXED]
    r['positive_arrow_grading']=positive_integral_weight(equation_rref(supports,6),6);assert r['positive_arrow_grading'] is None;save()
    P=qpa.PathAlgebra(qpa.Field.prime(3),qpa.Quiver(['0','1','2'],[(str(i),str(j),name)for i,j,name in ARROWS]));x=[P.generator(name)for _,_,name in ARROWS]
    def element(word):
        indices=[NAMES[c]for c in word]if isinstance(word,str)else word
        value=x[indices[0]]
        for index in indices[1:]:value=value*x[index]
        return value
    relations=[element(s)for s in ZERO]+[element(s)-element(t)for s,t in MIXED]
    truncation=composable_words([(i,j,k)for k,(i,j,_)in enumerate(ARROWS)],L)
    relations.extend(element(w)for w in truncation);r['relation_count']=len(relations);save()
    A=P.quotient(relations).as_quiver_algebra();r['phase']='Cartan';save();projectives=A.indecomposable_projectives();C=[M.dimension_vector for M in projectives]
    r.update(Cartan=C,dimension=sum(map(sum,C)),Cartan_determinant=det(C),phase='complete',outcome='negative_unimodular_gate_passed'if det(C)==-1 else'Cartan_gate_rejected',global_dimension_status='not_computed');save()
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--worker',type=int);args=parser.parse_args()
    if args.worker is not None:worker(args.worker)
    else:
        rows=[]
        for L in [6,8,10]:
            started=time.monotonic()
            with(ROOT/f'coupled-L{L}.log').open('w')as log:
                try:
                    p=subprocess.run([sys.executable,str(Path(__file__).resolve()),'--worker',str(L)],stdout=log,stderr=subprocess.STDOUT,timeout=180)
                    disposition='completed'if p.returncode==0 else f'exit_{p.returncode}'
                except subprocess.TimeoutExpired:disposition='external_180_second_timeout'
            d=json.loads((ROOT/f'coupled-L{L}.json').read_text())if(ROOT/f'coupled-L{L}.json').exists()else{}
            row={'L':L,'disposition':disposition,'outcome':d.get('outcome'),'phase':d.get('phase'),'wall_seconds':time.monotonic()-started};rows.append(row);dump(ROOT/'coupled-disposition.json',rows);print(json.dumps(row),flush=True)
            if disposition!='completed'or d.get('outcome')=='negative_unimodular_gate_passed':break
