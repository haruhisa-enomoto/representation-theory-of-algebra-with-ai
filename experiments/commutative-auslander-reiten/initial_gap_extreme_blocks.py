"""Exact mixed-degree extension diagnostic for the positive-gap input at a=1.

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
payload={'schema':'initial-gap-extreme-block-extension-a1-v1','field':'Q','a':'1',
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

Q=qpa.PathAlgebra(k,qpa.Quiver(['q'],[]))
spaces={}
def space(n):
    if n not in spaces:
        spaces[n]=Q.module_from_matrices([n],[])
    return spaces[n]
def lin(rows,n):
    return space(len(rows)).homomorphism_to(space(n),[rows])
words=[B.one(),v,x,y,z,v*x,v*y,v*z]
chosen=[ng[3].act_by(w) for w in words]+ng[:3]
chosen +=[u.act_by(w) for u in ng[:3] for w in [x,y,z]]
change=lin([b.basis_coefficients for b in chosen],20)
assert change.is_isomorphism
def coordinates(element):
    return change.preimage_representative(space(20).element([element.basis_coefficients])).basis_coefficients
fixed_actions=[(name,[coordinates(b.act_by(w)) for b in chosen]) for name,w in zip(['v','x','y','z'],[v,x,y,z])]
N0=B.module_from_matrices([20],fixed_actions)
zero20=[[sc(0)]*20 for _ in range(20)]
def block(a,b,c,d):
    return [row+other for row,other in zip(a,b)]+[row+other for row,other in zip(c,d)]
def diagonal(a):
    n=len(a)
    zero=[[sc(0)]*n for _ in range(n)]
    return block(a,zero,zero,a)
phi=[[x.scale_left(sc(6)),zero,v-z.scale_left(sc(5))],[-x.scale_left(sc(2)),y,zero],[y.scale_left(sc(228)),(v-z.scale_left(sc(3))).scale_left(sc(45)),x.scale_left(sc(-77))],[-v.scale_left(sc(6)),x.scale_left(sc(10)),y]]
phi_prime=[[zero]*3,[zero]*3,[zero,(v-z.scale_left(sc(3))).scale_left(sc(24)),x.scale_left(sc(-112))],[zero,x.scale_left(sc(2)),-y]]
def row_action(row):
    images=[N.zero_element() for _ in range(8)]
    images +=[ng[3].act_by(w) for w in row]
    images +=[ng[3].act_by(row[j]*w) for j in range(3) for w in [x,y,z]]
    return [coordinates(b) for b in images]
H=[row_action(row) for row in phi]
beta=[row_action(row) for row in phi_prime]
for h in H:
    N0.homomorphism_to(N0,[h])
d=[[sc(0)]*20 for _ in range(20)]
d[10][12]=sc(-1)  # d_v(u3)=-y*u1; all other chosen basis vectors map to zero.
derivative=[d,zero20,zero20,zero20]
W=B.module_from_matrices([40],[(name,block(action,dd,zero20,action)) for (name,action),dd in zip(fixed_actions,derivative)])
left=[]
right=[]
for h,b in zip(H,beta):
    left.append(W.homomorphism_to(W,[block(zero20,b,zero20,h)]))
    right.append(W.homomorphism_to(W,[block(h,zero20,zero20,zero20)]))
for u in left+right:
    for w in left+right:
        assert u.compose(w).is_zero
identity=N0.identity().vertex_matrices[0]
sub=N0.homomorphism_to(W,[[[sc(0)]*20+row for row in identity]])
hom=W.hom_basis_with_coefficients_to(N0)
flat=lambda f:[c for row in f.vertex_matrices[0] for c in row]
restrictions=[flat(sub.compose(f)) for f in hom.basis]
rank=lin(restrictions,400).image_module().dimension
aug=lin(restrictions+[flat(N0.identity())],400).image_module().dimension
assert (rank,aug)==(59,60)
report('coefficient_extension',dimension=W.dimension,restriction_rank=rank,augmented_rank=aug)

# A mixed-degree action on N(1) direct_sum N. The t-action has a genuine
# degree-one off-diagonal entry; its t^4 relation is checked by QPA.
p_images=[ng[0].act_by(w) for w in words]+[N.zero_element() for _ in range(12)]
Pmatrix=[coordinates(b) for b in p_images]
N0.homomorphism_to(N0,[Pmatrix])
T=block(H[1],Pmatrix,zero20,H[2])
names=['v','x','y','z','t']
PR=qpa.PathAlgebra(k,qpa.Quiver(['p'],[('p','p',name) for name in names]))
vr,xr,yr,zr,tr=ar=[PR.generator(name) for name in names]
rrels=[vr*vr,zr*zr,xr*yr,vr*xr+(xr*zr).scale_left(sc(2)),vr*yr+yr*zr,vr*xr+yr*yr,vr*yr-xr*xr,tr.pow(4)]
rrels +=[ar[j]*ar[i]-ar[i]*ar[j] for i in range(5) for j in range(i+1,5)]
R=PR.quotient(rrels)
assert R.dimension()=='32'
M_actions=[diagonal(action) for _,action in fixed_actions]+[T]
M=R.module_from_matrices([40],list(zip(names,M_actions)))
corrections=[block(zero20,dd,zero20,zero20) for dd in derivative]
corrections.append(block(zero20,beta[2],zero20,zero20))
zero40=[[sc(0)]*40 for _ in range(40)]
lifted_actions=[block(action,correction,zero40,action) for action,correction in zip(M_actions,corrections)]
lifted=R.module_from_matrices([80],list(zip(names,lifted_actions)))
Midentity=M.identity().vertex_matrices[0]
inc=M.homomorphism_to(lifted,[[[sc(0)]*40+row for row in Midentity]])
projection=lifted.homomorphism_to(M,[Midentity+zero40])
assert inc.is_injective and projection.is_surjective
assert inc.compose(projection).is_zero
report('mixed_action_extension',ring_dimension=32,module_dimension=M.dimension,middle_dimension=lifted.dimension)
payload['fixed_basis']={'description':'Bf in order 1,v,x,y,z,vx,vy,vz; u1,u2,u3; xuj,yuj,zuj for j=1,2,3',
    'B_actions':[sparse(action) for _,action in fixed_actions]}
payload['coefficient_extension']={'derivative':[sparse(a) for a in derivative],
    'H_actions':[sparse(a) for a in H],'H_corrections':[sparse(a) for a in beta],
    'independent_left_right_H_actions':True,'restriction_rank':rank,'augmented_rank':aug}
payload['mixed_action']={'R_dimension':32,'M_dimension':40,'extension_dimension':80,
    't_action':sparse(T),'t_correction':sparse(corrections[-1]),
    'extension_actions':[sparse(a) for a in lifted_actions],
    'sequence_exact':True,'B_extension_nonsplit':True}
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
