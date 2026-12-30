"""Native-QPA tangent gauge test for mixed canonical extensions of S29.

Python generates the cotangent/Hochschild matrices. Native QPA computes every
quotient product, structure-constant algebra, kernel and rank over GF(2).
"""
from pathlib import Path
import argparse
import itertools
import importlib.metadata
import json
import time
import qpa

OUT=Path('data/commutative-auslander-reiten')
OUT.mkdir(parents=True,exist_ok=True)
INPUT=Path('data/commutative-auslander-reiten/quartic-canonical-extensions.json')
parser=argparse.ArgumentParser()
parser.add_argument('--verify',type=Path)
args=parser.parse_args()
expected=json.loads(args.verify.read_text()) if args.verify else None
if expected:
    data={'names':[f'x{i}' for i in range(1,15)],'source_supports':expected['source_supports'],
          'quartic_monomials':expected['quartic_monomials'],'linear_cubic_functionals':[expected['lambda4']]}
else:
    data=json.loads(INPUT.read_text())
start=time.monotonic()
def report(stage,**kw):
    print(json.dumps({'stage':stage,'seconds':round(time.monotonic()-start,2),**kw}),flush=True)
k=qpa.Field.prime(2)
K=qpa.PathAlgebra(k,qpa.Quiver(['k'],[]))
def linear(rows,n=None):
    n=len(rows[0]) if n is None else n
    return K.module_from_matrices([len(rows)],[]).homomorphism_to(K.module_from_matrices([n],[]),[rows])
def rank(rows,n=None):
    return linear(rows,n).image_module().dimension
names=data['names']
P=qpa.PathAlgebra(k,qpa.Quiver(['v'],[('v','v',n) for n in names]))
x=[P.generator(n) for n in names]
rel=[x[j]*x[i]-x[i]*x[j] for i in range(14) for j in range(i+1,14)]
quads=[]
for (i,j),support in zip([(i,j) for i in range(1,14) for j in range(i,14)],data['source_supports'],strict=True):
    z=x[i]*x[j]
    for a in support:z=z+x[0]*x[a-1]
    rel.append(z)
    d={tuple(sorted((i,j))):1}
    for a in support:
        w=tuple(sorted((0,a-1)));d[w]=d.get(w,0)^1
    quads.append({w:c for w,c in d.items() if c})
A=P.quotient(rel)
assert A.dimension()=='30'
ax=[A.generator(n) for n in names]
abasis=A.canonical_basis()
def word_of(a):
    w=a.external_representation[0][0]
    return () if w==[1] else tuple(v-2 for v in w)
basis=[A.one()]+ax+[a for a in abasis if len(word_of(a))==2]
words=[word_of(a) for a in basis]
assert len(basis)==29 and len(set(words))==29
index={w:i for i,w in enumerate(words)}
deg=[len(w) for w in words]
def sc(a):
    z=[0]*29
    for w,c in a.external_representation:
        w=() if w==[1] else tuple(v-2 for v in w)
        if len(w)<=2:z[index[w]]=c.representative
    return z
smul=[[sc(a*b) for b in basis] for a in basis]
quartics=[tuple(v-2 for v in w) for w in data['quartic_monomials']]
qfun={quartics[i]:c for i,c in data['linear_cubic_functionals'][0]}
cubics=list(itertools.combinations_with_replacement(range(14),3))
cindex={w:i for i,w in enumerate(cubics)}
def residual(i,j):
    out={tuple(sorted(words[i]+words[j])):1}
    for h,c in enumerate(smul[i][j]):
        if c:out[words[h]]=out.get(words[h],0)^1
    return {w:c for w,c in out.items() if c}
res=[[residual(i,j) for j in range(29)] for i in range(29)]
# Canonical vector-space basis S then its dual; dual S_d has weight 4-d.
weights=deg+[4-d for d in deg]
bydeg={d:[i for i,w in enumerate(weights) if w==d] for d in range(5)}
assert [len(bydeg[d]) for d in range(5)]==[1,14,28,14,1]
table=[[[0]*58 for _ in range(58)] for _ in range(58)]
for i in range(29):
    for j in range(29):
        table[i][j][:29]=smul[i][j]
        for s in range(29):
            table[i][j][29+s]=sum(qfun.get(tuple(sorted(words[s]+w)),0) for w in res[i][j])%2
    for d in range(29):
        for s in range(29):
            table[i][29+d][29+s]=smul[i][s][d]
        table[29+d][i]=table[i][29+d][:]
R=qpa.StructureConstantsAlgebra(k,[[[k.element(c) for c in row] for row in plane] for plane in table])
assert R.dimension==58
assert all(not c or weights[h]==weights[i]+weights[j] for i in range(58) for j in range(58) for h,c in enumerate(table[i][j]))
report('base_ring',dimension=R.dimension,hilbert=[len(bydeg[d]) for d in range(5)])

# Degree-one symmetric Hochschild cochains, and all degree-one 1-cochains.
coords=[(i,j,h) for i in range(1,58) for j in range(i,58) for h in bydeg.get(weights[i]+weights[j]+1,[])]
cpos={c:i for i,c in enumerate(coords)}
gauges=[(i,h) for i in range(1,58) for h in bydeg.get(weights[i]+1,[])]
grows=[]
for a,b in gauges:
    row=[]
    for i,j,h in coords:
        row.append(((table[i][b][h] if j==a else 0)+(table[b][j][h] if i==a else 0)+(table[i][j][a] if h==b else 0))%2)
    grows.append(row)
assert len(coords)==1862 and len(grows)==798
lrows=[[0]*len(coords) for _ in cubics]
for pos,(i,j,h) in enumerate(coords):
    if i>=29 or j>=29 or h<29:continue
    s=h-29
    for w in res[i][j]:
        mon=tuple(sorted(words[s]+w))
        if len(mon)==3:lrows[cindex[mon]][pos]^=1
assert rank(lrows)==560
grank=rank(grows)
crank=rank(grows+lrows)
report('cubic_gauge',gauge_rank=grank,cubic_rank=560,combined_rank=crank,surviving_cubic_classes=crank-grank)

# Exact cotangent classification in degrees two and three.
def derivative_row(poly,d):
    out_basis=[i for i in range(29) if deg[i]==d-1]
    row=[0]*(14*len(out_basis))
    for w,c in poly.items():
        for i in range(14):
            if w.count(i)%2:
                rem=list(w);rem.remove(i)
                z=A.one()
                for v in rem:z=z*ax[v]
                coef=sc(z)
                for j,h in enumerate(out_basis):row[i*len(out_basis)+j]^=coef[h]
    return row
d2=[derivative_row(q,2) for q in quads]
d3=[derivative_row({w:1},3) for w in cubics]
r2,r3=rank(d2),rank(d3)
report('cotangent',degree2_rank=r2,degree2_classes=91-r2,degree3_rank=r3,degree3_classes=560-r3)

# Select the first individual cubic parameter whose tangent is not a gauge.
gm=linear(grows)
chosen=None
for mon,row in zip(cubics,lrows,strict=True):
    if gm.preimage_representative(gm.range.element([[k.element(c) for c in row]])) is None:
        chosen=list(mon);break
report('first_surviving_cubic',monomial=chosen)
result={'schema':'bm29-mixed-canonical-gauge-v1','engine':importlib.metadata.version('qpa-rust'),'field':'GF(2)',
        'input':str(INPUT),'source_supports':data['source_supports'],'S_basis_words':[list(w) for w in words],
        'lambda4':data['linear_cubic_functionals'][0],'quartic_monomials':data['quartic_monomials'],
        'cochain_coordinates':coords,'gauge_coordinates':gauges,'gauge_rows':grows,'cubic_rows':lrows,
        'cotangent_degree2':d2,'cotangent_degree3':d3,
        'results':{'cubic_dimension':560,'gauge_dimension':798,'cochain_dimension':1862,'gauge_rank':grank,
                   'combined_rank':crank,'surviving_cubic_classes':crank-grank,
                   'cotangent_degree2_rank':r2,'cotangent_degree2_classes':91-r2,
                   'cotangent_degree3_rank':r3,'cotangent_degree3_classes':560-r3,
                   'first_surviving_cubic_monomial':chosen}}
if expected:
    for key in ('S_basis_words','cochain_coordinates','gauge_coordinates','gauge_rows','cubic_rows',
                'cotangent_degree2','cotangent_degree3','results'):
        actual=json.loads(json.dumps(result[key]))
        if actual!=expected[key]:raise ValueError('Certificate mismatch: '+key)
    report('verified',path=str(args.verify))
else:
    (OUT/'mixed-canonical-gauge.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
    mu=[[[0]*58 for _ in range(58)] for _ in range(58)]
    mrow=lrows[cindex[tuple(chosen)]]
    for (i,j,h),c in zip(coords,mrow,strict=True):
        if c:mu[i][j][h]=mu[j][i][h]=c
    sparse=lambda t:[[i,j,h,c] for i in range(58) for j in range(58) for h,c in enumerate(t[i][j]) if c]
    coupled={'schema':'bm29-coupled-cubic-input-v1','field':'GF(2)','R_dimension':58,
             'S_basis_words':[list(w) for w in words],'weights':weights,
             'multiplication':sparse(table),'mu':sparse(mu),'cubic_monomial':chosen,
             'source_supports':data['source_supports']}
    (OUT/'mixed-canonical-input.json').write_text(json.dumps(coupled,separators=(',',':'))+'\n')
    report('saved',path=str(OUT/'mixed-canonical-gauge.json'),coupled_input=str(OUT/'mixed-canonical-input.json'))
