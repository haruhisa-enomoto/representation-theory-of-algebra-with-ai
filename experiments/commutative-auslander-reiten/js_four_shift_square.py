"""Native construction of the four-shift square over the JS coefficient algebra."""
import argparse
import json
import time
from fractions import Fraction
from importlib.metadata import version
from pathlib import Path
import qpa

parser=argparse.ArgumentParser(description=__doc__)
mode=parser.add_mutually_exclusive_group()
mode.add_argument('--generate','--output',dest='generate',type=Path)
mode.add_argument('--verify',type=Path)
args=parser.parse_args()
expected=json.loads(args.verify.read_text()) if args.verify else None
start=time.monotonic()
def report(stage,**kw):
    print(json.dumps(dict(stage=stage,seconds=round(time.monotonic()-start,3),**kw)),flush=True)
k=qpa.Field.rational()
alpha=Fraction(expected['alpha']) if expected else Fraction(2)
beta=Fraction(expected['beta']) if expected else Fraction(2)
assert alpha==beta==2, 'This finite certificate has precisely Q, alpha=beta=2 scope.'
if expected:assert expected['field']=='Q'
sc=lambda a:k.element(Fraction(a).numerator,Fraction(a).denominator)
names=[f'g{i}' for i in range(1,6)]+['v','x','y','z']
P=qpa.PathAlgebra(k,qpa.Quiver(['q'],[('q','q',n) for n in names]))
g1,g2,g3,g4,g5,v,x,y,z=arrows=[P.generator(n) for n in names]
rels=[(g1*g3).scale_left(sc(alpha))+g2*g3,g1*g4+g2*g4,
      g3*g3+(g1*g5).scale_left(sc(alpha))-g2*g5,g4*g4+g1*g5-g2*g5,
      g1*g1,g2*g2,g3*g4,g3*g5,g4*g5,g5*g5,
      v*v,z*z,x*y,v*x+(x*z).scale_left(sc(beta)),v*y+y*z,v*x+y*y,v*y-x*x]
rels += [arrows[j]*arrows[i]-arrows[i]*arrows[j] for i in range(9) for j in range(i+1,9)]
R=P.quotient(rels)
assert R.dimension()=='96'
g1,g2,g3,g4,g5,v,x,y,z=[R.generator(n) for n in names]
one=R.one();zero=R.zero();Q=g2*g5
def matrix(n):
    out=[[zero for _ in range(8)] for _ in range(8)]
    for s in range(4):
        a=alpha**(s+n-1)
        out[2*s][2*s]=g1
        out[2*s][2*s+1]=g3.scale_left(sc(a))
        out[2*s+1][2*s]=g4
        out[2*s+1][2*s+1]=g2
    sign=(-1)**n
    for target,source,c,kind in [(1,0,v,'I'),(2,0,x,'H'),(3,1,x.scale_left(sc(1/beta)),'H'),(3,2,z,'I')]:
        out[2*target][2*source]=(c*(one if kind=='I' else Q)).scale_left(sc(sign))
        if kind=='I':out[2*target+1][2*source+1]=c.scale_left(sc(sign))
    return out
def multiply(a,b):
    out=[]
    for i in range(8):
        row=[]
        for j in range(8):
            z=zero
            for h in range(8):z=z+a[i][h]*b[h][j]
            row.append(z)
        out.append(row)
    return out
D0,D1,D2=matrix(0),matrix(1),matrix(2)
assert all(z==zero for a,b in [(D0,D1),(D1,D2)] for row in multiply(a,b) for z in row)
def encode(a):
    return [[list(word),str(c)] for word,c in a.external_representation]
encoded={f'D{i}':[[encode(z) for z in row] for row in mat] for i,mat in enumerate([D0,D1,D2])}
if expected:
    for key,value in encoded.items():
        if expected[key]!=value:raise ValueError(f'certificate mismatch: {key}')
regular=R.indecomposable_projectives()[0]
report('ring_and_differentials',R_dimension=96,R_layers=regular.radical_series(),R_socle=regular.socle().dimension)
free=qpa.MatrixModule.direct_sum([regular]*8)
g=regular.minimal_generating_set()[0]
gens=[inc.image(g) for inc in free.direct_sum_inclusions()]
relation_images=[]
for j in range(8):
    ans=free.element([[sc(0)]*free.dimension])
    for i in range(8):
        if D1[i][j]!=zero:ans=ans+gens[i].act_by(D1[i][j])
    relation_images.append(ans)
relation=free.subrepresentation_inclusion(relation_images)
projection=relation.cokernel_projection()
M=projection.range
assert M.dimension==384
report('module',dimension=M.dimension,top=M.top().dimension,socle=M.socle().dimension,layers=M.radical_series())

# A lift of the source's twelve basis words in each summand gives 48
# coefficient generators. Their 8 coefficient multiples must be a basis.
gwords=[(0,one),(1,one),(0,g1),(0,g2),(0,g3),(0,g4),(0,g5),
        (1,g1),(1,g3),(1,g5),(0,g1*g4),(0,g2*g5)]
bgens=[one,v,x,y,z,v*x,v*y,v*z]
liftgens=[projection.image(gens[2*s+e].act_by(word)) for s in range(4) for e,word in gwords]
rows=[w.act_by(b).basis_coefficients for w in liftgens for b in bgens]
K=qpa.PathAlgebra(k,qpa.Quiver(['k'],[]))
space=K.module_from_matrices([384],[])
change=space.homomorphism_to(space,[rows])
assert change.is_isomorphism
report('coefficient_freeness',B_rank=48,change_rank=change.image_module().dimension)

cert={'schema':'js-four-shift-square-v1','engine':version('qpa-rust'),'field':'Q',
      'alpha':str(alpha),'beta':str(beta),'variables':names,
      'R_dimension':96,'R_layers':regular.radical_series(),'R_socle':regular.socle().dimension,
      **encoded,
      'D0_D1_zero':True,'D1_D2_zero':True,
      'M_dimension':384,'M_top':M.top().dimension,'M_socle':M.socle().dimension,
      'M_layers':M.radical_series(),'B_rank':48,'B_basis_change_rank':384}
if expected:
    for key,value in cert.items():
        if key!='engine' and expected[key]!=value:raise ValueError(f'certificate mismatch: {key}')
    report('verified',scope='Q, alpha=beta=2; native square and B-free module')
else:
    output=args.generate or Path(__file__).with_name('output.json')
    output.write_text(json.dumps(cert,separators=(',',':'))+'\n')
    report('saved',path=str(output))
