"""Actual minimal injective prefixes, degree2, with next-cover size before kernels."""
import argparse,json,resource,time,zipfile,importlib.metadata
from pathlib import Path
import qpa
resource.setrlimit(resource.RLIMIT_AS,(12*1024**3,)*2)
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--source',type=Path,default=Path('data/gorenstein-symmetry-counterexample/corner16_F5_dense_extension_end.json'))
parser.add_argument('--output-dir',type=Path,default=Path('data/gorenstein-symmetry-counterexample'))
args=parser.parse_args()
OUT=args.output_dir;OUT.mkdir(parents=True,exist_ok=True)
rec=json.loads(args.source.read_text())
k=qpa.Field.prime(5)
P=qpa.PathAlgebra(k,qpa.Quiver(rec['vertices'],[tuple(a) for a in rec['arrows']]))
rels=[]
for terms in rec['relations']:
    rel=P.zero()
    for c,word in terms:
        t=P.generator(word[0])
        for a in word[1:]:t=t*P.generator(a)
        rel=rel+t.scale_left(k.element(int(c)))
    rels.append(rel)
A=P.quotient(rels);assert int(A.dimension())==167
start=time.monotonic()
archive=OUT/'corner16_F5_dense_prefix_modules.zip'
with zipfile.ZipFile(archive,'w'):pass
result={'field':'F5','engine':'qpa-rust'+importlib.metadata.version('qpa-rust'),'syzygy_bound':2,'module_dimension_cap':1000,'next_syzygy_preconstruction_cap':1000,'module_archive':archive.name,'sides':[]}
output=OUT/'corner16_F5_dense_capped_prefix.json'

def save():output.write_text(json.dumps(result,indent=2)+'\n')

def save_module(m,name,algebra):
    row={'field':'F5','vertices':algebra.quiver.vertices,'arrows':algebra.quiver.arrows,'dimension_vector':m.dimension_vector,'arrow_matrices':[[[int(x.representative) for x in line] for line in mat] for mat in m.arrow_matrices]}
    with zipfile.ZipFile(archive,'a',compression=zipfile.ZIP_DEFLATED) as bundle:
        bundle.writestr(name,json.dumps(row,separators=(',',':')))

for side,B in [('QPA_R',A),('QPA_Rop',A.opposite())]:
    projs=[list(p.dimension_vector) for p in B.indecomposable_projectives()]
    sidedata={'side':side,'projective_dimension_vectors':projs,'rows':[]};result['sides'].append(sidedata)
    for i,I in enumerate(B.indecomposable_injectives()):
        row={'injective':i,'pd':None,'pd_lower':0,'steps':[]};sidedata['rows'].append(row);cur=I
        for n in range(3):
            step={'degree':n,'dimension_vector':list(cur.dimension_vector),'constructed':True};row['steps'].append(step)
            print(side,i,n,cur.dimension_vector,'elapsed',time.monotonic()-start,flush=True)
            name=f'corner16_dense_prefix_{side}_I{i}_degree{n}.json'
            save_module(cur,name,B);step['matrix_module_file']=name
            save()
            if cur.dimension>1000:row['current_module_cap']=True;break
            top=list(cur.top().dimension_vector)
            nextvec=[sum(top[j]*projs[j][v] for j in range(len(top)))-cur.dimension_vector[v] for v in range(len(top))]
            step['top_dimension_vector']=top
            step['next_syzygy_dimension_vector']=nextvec
            step['next_syzygy_constructed']=False
            assert cur.is_projective==all(v==0 for v in nextvec)
            print('COVER',side,i,n,top,'NEXT',nextvec,flush=True)
            if cur.is_projective:row['pd']=n;save();break
            row['pd_lower']=n+1
            if sum(nextvec)>1000:row['next_syzygy_preconstruction_cap']=True;save();break
            save()
            if n==2:row['degree_bound_reached']=True;save();break
            cur=cur.first_syzygy();step['next_syzygy_constructed']=True
        save()
print('COMPLETED',flush=True)
