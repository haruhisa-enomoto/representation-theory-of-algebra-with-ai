"""Exact finite action/restriction diagnostics for the positive-gap input at a=1.

Generate or verify the local certificate. This does not assert all-degree
regular-target vanishing at the rational specialization.
"""
import argparse
import json
from importlib.metadata import version
from pathlib import Path

parser=argparse.ArgumentParser(description=__doc__)
mode=parser.add_mutually_exclusive_group(required=True)
mode.add_argument('--generate',type=Path)
mode.add_argument('--verify',type=Path)
args=parser.parse_args()
expected=json.loads(args.verify.read_text()) if args.verify else None
payload={'schema':'initial-gap-action-restrictions-a1-v1','field':'Q','a':'1',
         'engine':version('qpa-rust'),
         'conventions':'column B presentation; native right modules; endomorphism products apply left factor first'}

def encode_poly(b):
    return [[list(word),str(c)] for word,c in b.external_representation]

def sparse(matrix):
    return [[i,j,str(c)] for i,row in enumerate(matrix) for j,c in enumerate(row) if not c.is_zero]

from fractions import Fraction
import time
import qpa

started = time.monotonic()
def report(*args, **kwargs):
    print(round(time.monotonic()-started, 2), *args, kwargs, flush=True)

k=qpa.Field.rational()
def sc(a):
    a=Fraction(a)
    return k.element(a.numerator,a.denominator)
P=qpa.PathAlgebra(k,qpa.Quiver(['p'],[('p','p',n) for n in ['v','x','y','z']]))
v,x,y,z=ar=[P.generator(n) for n in ['v','x','y','z']]
rels=[v*v,z*z,x*y,v*x+(x*z).scale_left(sc(2)),v*y+y*z,v*x+y*y,v*y-x*x]
rels +=[ar[j]*ar[i]-ar[i]*ar[j] for i in range(4) for j in range(i+1,4)]
B=P.quotient(rels)
v,x,y,z=[B.generator(n) for n in ['v','x','y','z']]
zero=B.zero()
mat=[[v,-x,y],[-y.scale_left(sc(2)),v+z.scale_left(sc(3)),x],[-x.scale_left(sc(Fraction(12,7))),y,v+z.scale_left(sc(5))],[v*x,zero,zero]]
reg=B.indecomposable_projectives()[0]
gen=reg.minimal_generating_set()[0]
free=qpa.MatrixModule.direct_sum([reg]*4)
fg=[f.image(gen) for f in free.direct_sum_inclusions()]
images=[]
for j in range(3):
    im=free.element([[sc(0)]*free.dimension])
    for i in range(4):
        im=im+fg[i].act_by(mat[i][j])
    images.append(im)
relation=free.subrepresentation_inclusion(images)
proj=relation.cokernel_projection()
N=proj.range
ng=[proj.image(g) for g in fg]
report('N',N.dimension,N.radical_series())
payload['input']={'B_arrows':['v','x','y','z'],
    'B_relations':[encode_poly(p) for p in rels],
    'N_presentation':[[encode_poly(p) for p in row] for row in mat],
    'generator_degrees':[0,0,0,-1]}
payload['N']={'dimension':N.dimension,'radical_layers':N.radical_series(),
    'B_action_matrices':[sparse(m) for m in N.arrow_matrices]}

dualrows=[[x.scale_left(sc(6)),zero,v-z.scale_left(sc(5))],[-x.scale_left(sc(2)),y,zero],[y.scale_left(sc(228)),(v-z.scale_left(sc(3))).scale_left(sc(45)),x.scale_left(sc(-77))],[-v.scale_left(sc(6)),x.scale_left(sc(10)),y]]
fprojs=free.direct_sum_projections()
hmaps=[]
for row in dualrows:
    images=[ng[3].act_by(b) for b in row]+[N.zero_element()]
    pg=[w.hom_from_projective() for w in images]
    out=[]
    for b in N.basis_elements():
        lift=proj.preimage_representative(b)
        im=N.zero_element()
        for j in range(4):
            if pg[j] is not None:
                im=im+pg[j].image(fprojs[j].image(lift))
        out.append(im)
    hmaps.append(N.homomorphism_from_images(N,out))
names=['v','x','y','z','s1','s2','s3','s4']
P0=qpa.PathAlgebra(k,qpa.Quiver(['p'],[('p','p',n) for n in names]))
v,x,y,z,s1,s2,s3,s4=ar=[P0.generator(n) for n in names]
rrels=[v*v,z*z,x*y,v*x+(x*z).scale_left(sc(2)),v*y+y*z,v*x+y*y,v*y-x*x]
rrels +=[ar[j]*ar[i]-ar[i]*ar[j] for i in range(8) for j in range(i+1,8)]
rrels +=[ar[i]*ar[j] for i in range(4,8) for j in range(i,8)]
R=P0.quotient(rrels)
assert R.dimension()=='40'
actions=list(zip(names,N.arrow_matrices+[h.vertex_matrices[0] for h in hmaps]))
M=R.module_from_matrices([20],actions)
degree_zero_end=M.hom_basis_with_coefficients_to(M).dimension
assert degree_zero_end==21
report('R action',M.radical_series(),degree_zero_end)
X=M.ext1(M)
report('Ext1',X.dimension)
XB=N.ext1(N)
pR=M.projective_cover()
pB=N.projective_cover()
def restrict(W):
    return B.module_from_matrices([W.dimension],list(zip(names[:4],W.arrow_matrices[:4])))
PRB=restrict(pR.source)
KR=X.syzygy_inclusion.source
KRB=restrict(KR)
pRB=PRB.homomorphism_to(N,pR.vertex_matrices)
jRB=KRB.homomorphism_to(PRB,X.syzygy_inclusion.vertex_matrices)
lift=pRB.lift_from_projective(pB)
assert lift is not None
assert lift.compose(pRB)==pB
through=XB.syzygy_inclusion.compose(lift)
images=[jRB.preimage_representative(through.image(b)) for b in through.source.basis_elements()]
assert all(b is not None for b in images)
comparison=through.source.homomorphism_from_images(KRB,images)
rows=[]
for fR in X.basis:
    fB=KRB.homomorphism_to(N,fR.vertex_matrices)
    rows.append(XB.coefficients(comparison.compose(fB)))
Q=qpa.PathAlgebra(k,qpa.Quiver(['q'],[]))
source=Q.module_from_matrices([len(rows)],[])
target=Q.module_from_matrices([XB.dimension],[])
restriction=source.homomorphism_to(target,[rows])
report('restriction',XB.dimension,restriction.image_module().dimension)

assert (X.dimension,XB.dimension,restriction.image_module().dimension)==(46,19,15)
payload['degree_zero']={'ring_dimension':40,'End_dimension':degree_zero_end,
    'Ext1_dimension':X.dimension,'coefficient_Ext1_dimension':XB.dimension,
    'restriction_rank':restriction.image_module().dimension,
    'H_actions':[sparse(h.vertex_matrices[0]) for h in hmaps],
    'restriction_matrix':[[str(c) for c in row] for row in rows]}
E=N.endomorphism_algebra()
EC=E.structure_constants_algebra()
tensor=EC.multiplication_tensor
report('E',E.dimension)
names=[f'g{i}' for i in range(E.dimension)]
P0=qpa.PathAlgebra(k,qpa.Quiver(['p'],[('p','p',name) for name in names]))
# Both modules factor through the native structure-constants algebra E.
# Hom and kernels may therefore be computed over this free presentation.
# Projectivity below is that of the regular E-module, not of the free algebra.
regular=P0.module_from_matrices([E.dimension],[(name,[tensor[i][j] for i in range(E.dimension)]) for j,name in enumerate(names)])
evaluated=P0.module_from_matrices([N.dimension],list(zip(names,E.basis_matrices)))
maps=[N.homomorphism_to(N,[m]) for m in E.basis_matrices]
evaluation=regular.homomorphism_to(evaluated,[[f.image(ng[3]).basis_coefficients for f in maps]])
assert evaluation.is_surjective
kernel=evaluation.kernel_inclusion()
report('evaluation',kernel.source.dimension)
en=evaluated.hom_basis_with_coefficients_to(evaluated)
report('double_centralizer',en.dimension)
hm=kernel.source.hom_basis_with_coefficients_to(evaluated)
report('Hom_kernel',hm.dimension,'Ext_E1',hm.dimension-N.dimension+en.dimension)
central=[]
for action in N.arrow_matrices:
    coeffs=E.coefficients(action)
    assert coeffs is not None
    p=P0.zero()
    for name,c in zip(names,coeffs):
        p=p+P0.generator(name).scale_left(c)
    central.append(p)
def restrict(W):
    actions=[]
    for name,p in zip(['v','x','y','z'],central):
        actions.append((name,[w.act_by(p).basis_coefficients for w in W.basis_elements()]))
    return B.module_from_matrices([W.dimension],actions)
PB=restrict(regular)
KB=restrict(kernel.source)
jB=KB.homomorphism_to(PB,kernel.vertex_matrices)
pB=PB.homomorphism_to(N,evaluation.vertex_matrices)
XB=N.ext1(N)
cover=N.projective_cover()
lift=pB.lift_from_projective(cover)
assert lift is not None and lift.compose(pB)==cover
through=XB.syzygy_inclusion.compose(lift)
images=[jB.preimage_representative(through.image(b)) for b in through.source.basis_elements()]
assert all(b is not None for b in images)
comparison=through.source.homomorphism_from_images(KB,images)
rows=[]
for h in hm.basis:
    hB=KB.homomorphism_to(N,h.vertex_matrices)
    rows.append(XB.coefficients(comparison.compose(hB)))
Q=qpa.PathAlgebra(k,qpa.Quiver(['q'],[]))
source=Q.module_from_matrices([len(rows)],[])
target=Q.module_from_matrices([XB.dimension],[])
restriction=source.homomorphism_to(target,[rows])
report('restriction',XB.dimension,restriction.image_module().dimension)

assert (E.dimension,kernel.source.dimension,en.dimension,hm.dimension)==(60,40,8,60)
assert restriction.image_module().dimension==0
payload['full_end']={'algebra_dimension':E.dimension,
    'evaluation_kernel_dimension':kernel.source.dimension,
    'double_centralizer_dimension':en.dimension,
    'Hom_kernel_dimension':hm.dimension,
    'Ext1_dimension':hm.dimension-N.dimension+en.dimension,
    'coefficient_Ext1_dimension':XB.dimension,
    'restriction_rank':restriction.image_module().dimension,
    'endomorphism_basis':[sparse(m) for m in E.basis_matrices],
    'evaluation_matrix':sparse(evaluation.vertex_matrices[0]),
    'kernel_matrix':sparse(kernel.vertex_matrices[0]),
    'restriction_matrix':[[str(c) for c in row] for row in rows]}

# Check the explicit B-linear section of E -> N. The mathematical note proves
# this formula over Q(a); here the native maps check it only at a=1.
def from_generator_images(target, generator_images):
    pg=[w.hom_from_projective() for w in generator_images]
    images=[]
    projections=free.direct_sum_projections()
    for b in N.basis_elements():
        lift=proj.preimage_representative(b)
        value=target.zero_element()
        for j in range(4):
            if pg[j] is not None:
                value=value+pg[j].image(projections[j].image(lift))
        images.append(value)
    return N.homomorphism_from_images(target,images)

gj=[from_generator_images(N,[N.zero_element()]*3+[ng[j]]) for j in range(3)]
section_images=[PB.element([E.coefficients(g.vertex_matrices[0])]) for g in gj]
section_images.append(PB.element([E.coefficients(E.one)]))
section=from_generator_images(PB,section_images)
assert section.compose(pB)==N.identity()
payload['full_end']['B_section_matrix']=sparse(section.vertex_matrices[0])
payload['full_end']['B_section_verified']=True

hom_regular=regular.hom_basis_with_coefficients_to(evaluated)
assert hom_regular.dimension==20
boundary_rows=[hm.coefficients(kernel.compose(h)) for h in hom_regular.basis]
domain=Q.module_from_matrices([20],[])
codomain=Q.module_from_matrices([hm.dimension],[])
boundary=domain.homomorphism_to(codomain,[boundary_rows])
assert boundary.image_module().dimension==12
assert boundary.compose(restriction).is_zero
payload['full_end']['boundary_rank']=boundary.image_module().dimension
report('B_section_and_boundaries',section=True,boundary_rank=12)

if expected is not None:
    if set(expected)!=set(payload):
        raise ValueError('certificate key mismatch')
    for key,value in payload.items():
        if key!='engine' and expected[key]!=value:
            raise ValueError('certificate mismatch: '+key)
    report('verified',path=str(args.verify))
else:
    args.generate.parent.mkdir(parents=True,exist_ok=True)
    args.generate.write_text(json.dumps(payload,separators=(',',':'))+'\n')
    report('saved',path=str(args.generate))
