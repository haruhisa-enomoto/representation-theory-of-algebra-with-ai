from pathlib import Path
import re
import json
import time
import importlib.metadata
import argparse
import hashlib
import qpa

ROOT=Path('data/commutative-auslander-reiten')
ROOT.mkdir(parents=True,exist_ok=True)
start=time.monotonic()
def report(**data):
    data['seconds']=round(time.monotonic()-start,3)
    print(json.dumps(data),flush=True)

parser=argparse.ArgumentParser()
parser.add_argument('--verify',type=Path)
args=parser.parse_args()
source_path=Path('references/items/arxiv/2608.09701v1/source/Mainfilenew_revised_1_.tex')
if args.verify:
    certificate=json.loads(args.verify.read_text())
    supports=certificate['input']['quadratic_supports']
    module_supports=certificate['input']['module_supports']
    source_hash=certificate['input']['source_sha256']
else:
    source=source_path.read_text()
    supports=eval('['+re.search(r'supports := \[(.*?)\n\];',source,re.S).group(1)+']',{'__builtins__':{}},{})
    module_supports={label:[int(a) for a in indices.split(',')]
        for label,indices in re.findall(r'\b([ab][123]) := lin\(\[([0-9,]+)\]\);',source)}
    source_hash=hashlib.sha256(source_path.read_bytes()).hexdigest()
assert len(supports)==91 and len(module_supports)==6
k=qpa.Field.prime(2)
MAX=8
vertices=[f'g{d}' for d in range(MAX+1)]
arrows=[(vertices[d],vertices[d+1],f'x{i}_{d}') for d in range(MAX) for i in range(1,15)]
P=qpa.PathAlgebra(k,qpa.Quiver(vertices,arrows))
x={(d,i):P.generator(f'x{i}_{d}') for d in range(MAX) for i in range(1,15)}
rels=[]
for d in range(MAX-1):
    rels.extend(x[d,j]*x[d+1,i]-x[d,i]*x[d+1,j]
        for i in range(1,14) for j in range(i+1,15))
    for (i,j),support in zip([(i,j) for i in range(2,15) for j in range(i,15)],supports,strict=True):
        ell=P.zero()
        for a in support: ell=ell+x[d+1,a]
        rels.append(x[d,i]*x[d+1,j]+x[d,1]*ell)
R=P.quotient(rels)
report(stage='graded_cover',dimension=R.dimension(),vertices=MAX+1,relations=len(rels))
projectives=R.indecomposable_projectives()
assert projectives[0].dimension_vector==[1,14,14,1]+[0]*(MAX-3)
P0=qpa.MatrixModule.direct_sum([projectives[0],projectives[0]])
gens=[j.image(projectives[0].minimal_generating_set()[0]) for j in P0.direct_sum_inclusions()]
def lin(support):
    a=R.zero()
    for i in support: a=a+R.generator(f'x{i}_0')
    return a
relations=[gens[0].act_by_quotient_element(lin(module_supports[f'a{j}']))+
           gens[1].act_by_quotient_element(lin(module_supports[f'b{j}'])) for j in range(1,4)]
U=P0.subrepresentation_inclusion(relations).cokernel()
assert U.dimension_vector==[2,25,4]+[0]*(MAX-2)
res=U.projective_resolution()
cover0=res.differential(0)
cover1=res.differential(1)
cover2=res.differential(2)
omega2=cover1.kernel()
omega3=cover2.kernel()
report(stage='positive_syzygies',U=U.dimension_vector,
       P1_top=cover1.source.top().dimension_vector,
       Omega2=omega2.dimension_vector,
       P2_top=cover2.source.top().dimension_vector,
       Omega3=omega3.dimension_vector)

def transpose(matrix):
    return [list(row) for row in zip(*matrix)]

# DU normalized to support [0,2].  Duality reverses the arrows and
# internal degrees; commutativity identifies the opposite action.
u_actions=U.arrow_matrices
du_dims=[U.dimension_vector[2-d] if 0<=2-d<=MAX else 0 for d in range(MAX+1)]
du_actions=[]
for d in range(MAX):
    if du_dims[d] and du_dims[d+1]:
        old=1-d
        for i in range(14):
            du_actions.append((f'x{i+1}_{d}',transpose(u_actions[14*old+i])))
DU=R.module_from_matrices(du_dims,du_actions)
K=DU.projective_cover().kernel()
report(stage='dual_syzygy',DU=DU.dimension_vector,Omega_DU=K.dimension_vector)
k_actions=K.arrow_matrices

def cosy_shift(d):
    # C=Omega^{-1}U has C_j=D(K_{2-j}); C(d)_j=C_{j+d}.
    dims=[K.dimension_vector[2-a-d] if 0<=2-a-d<=MAX else 0 for a in range(MAX+1)]
    actions=[]
    for a in range(MAX):
        if dims[a] and dims[a+1]:
            old=1-a-d
            assert 0<=old<MAX
            for i in range(14):
                actions.append((f'x{i+1}_{a}',transpose(k_actions[14*old+i])))
    shifted=R.module_from_matrices(dims,actions)
    assert shifted.dimension==K.dimension, 'cover truncates the shifted target'
    return shifted

source_support=[d for d,n in enumerate(omega3.dimension_vector) if n]
cosy_support=[2-d for d,n in enumerate(K.dimension_vector) if n]
lo=min(cosy_support)-max(source_support)
hi=max(cosy_support)-min(source_support)

# Generation in degree3 makes Hom(Omega3,C(d)) vanish for d<-4.
top3=omega3.top().dimension_vector
assert top3==[0,0,0,212,0,0,0,0,0]
C=cosy_shift(-4)
selected=[1,2]
names=[('a','b',f'x{i}_3') for i in selected]+[('b','c',f'x{i}_4') for i in selected]
A=qpa.PathAlgebra(k,qpa.Quiver(['a','b','c'],names))
def restricted(module):
    acts=[]
    matrices=module.arrow_matrices
    for old in [3,4]:
        for i in selected:
            acts.append((f'x{i}_{old}',matrices[14*old+i-1]))
    return A.module_from_matrices(module.dimension_vector[3:6],acts)
X=restricted(omega3); Y=restricted(C)
report(stage='restricted_hom_start',arrows=selected,source=X.dimension_vector,target=Y.dimension_vector)
h=X.hom_dimension_to(Y)
assert h==0
report(stage='restricted_hom',arrows=selected,dimension=h)
# At degree -2, every map Omega3->C lands in the highest target layer.
# Its dimension is therefore 212*31; the projective-cover Hom has
# dimension 18*54. Only the smaller correction Hom(Omega2,C(-2))
# needs a native Hom calculation.
h2minus2=omega2.hom_dimension_to(cosy_shift(-2))
ext4minus2=212*31-18*54+h2minus2
assert ext4minus2>0
results={
    'cover_dimension':int(R.dimension()),
    'U':U.dimension_vector,
    'Omega2':omega2.dimension_vector,
    'P2_top':cover2.source.top().dimension_vector,
    'Omega3':omega3.dimension_vector,
    'Omega3_top':top3,
    'dual_syzygy':K.dimension_vector,
    'restricted_arrows':selected,
    'restricted_source_dimensions':X.dimension_vector,
    'restricted_target_dimensions':Y.dimension_vector,
    'restricted_hom_dimension':h,
    'Hom_Omega2_C_internal_minus2':h2minus2,
    'Ext4_internal_minus2':ext4minus2,
    'Ext4_support_containment':[-3,-2],
}
if args.verify:
    assert results==certificate['results'], (results,certificate['results'])
    report(stage='verified',certificate=str(args.verify),results=results)
else:
    payload={
        'schema':'commutative-arc-quartic-seed-width-v1',
        'engine':{'name':'qpa-rust','version':importlib.metadata.version('qpa-rust')},
        'field':2,
        'input':{'quadratic_supports':supports,'module_supports':module_supports,'source_sha256':source_hash},
        'results':results,
    }
    out=ROOT/'quartic-seed-width.json'
    out.write_text(json.dumps(payload,indent=2)+'\n')
    report(stage='complete',output=str(out),results=results)
