"""Exact lifting obstruction for the rigid JS operator on the rational M240.

Native QPA only. The finite scope is the fixed a=1/6859 coefficient
module and C=1+g1, J=H4, K=g2 parameters; there is no parameter search.
"""
import argparse,json
from importlib.metadata import version
from pathlib import Path
parser=argparse.ArgumentParser(description=__doc__)
mode=parser.add_mutually_exclusive_group(required=True)
mode.add_argument('--generate',type=Path)
mode.add_argument('--verify',type=Path)
args=parser.parse_args()
def sparse(matrix):
 return [[i,j,str(c)] for i,row in enumerate(matrix) for j,c in enumerate(row) if not c.is_zero]
def poly(value):return [[list(w),str(c)] for w,c in value.external_representation]
from fractions import Fraction
import qpa,time
start=time.monotonic();k=qpa.Field.rational()
def sc(x):
 x=Fraction(x);return k.element(x.numerator,x.denominator)
names=['b','x','y','s'];P=qpa.PathAlgebra(k,qpa.Quiver(['p'],[('p','p',x) for x in names]));b,x,y,s=vs=[P.generator(x) for x in names]
rels=[b*b,s*s,x*y,b*x+(x*s).scale_left(sc(2)),b*y+y*s,b*x+y*y,b*y-x*x]+[vs[j]*vs[i]-vs[i]*vs[j] for i in range(4) for j in range(i+1,4)]
B=P.quotient(rels);b,x,y,s=[B.generator(n) for n in names];a=Fraction(1,6859)
mat=[[b,-x,y.scale_left(sc(a))],[-y.scale_left(sc(2)),b+s.scale_left(sc(3)),x],[-x.scale_left(sc(Fraction(12,7))),y,b+s.scale_left(sc(5))],[b*x,B.zero(),B.zero()]]
reg=B.indecomposable_projectives()[0];rg=reg.minimal_generating_set()[0];free=qpa.MatrixModule.direct_sum([reg]*4);fg=[h.image(rg) for h in free.direct_sum_inclusions()]
ri=[]
for j in range(3):
 value=free.zero_element()
 for i in range(4):value=value+fg[i].act_by(mat[i][j])
 ri.append(value)
p=free.subrepresentation_inclusion(ri).cokernel_projection();N=p.range;ng=[p.image(v) for v in fg];f=ng[3]
E=N.endomorphism_algebra();Q=qpa.PathAlgebra(k,qpa.Quiver(['p'],[]));V=Q.module_from_matrices([60],[]);Z=Q.module_from_matrices([80],[])
homs=[N.homomorphism_to(N,[ma]) for ma in E.basis_matrices]
ev=V.homomorphism_to(Z,[[[c for gen in ng for c in h.image(gen).basis_coefficients] for h in homs]])
def end(images):
 pre=ev.preimage_representative(Z.element([[c for im in images for c in im.basis_coefficients]]));assert pre is not None
 return N.homomorphism_to(N,[E.matrix_from_coefficients(pre.basis_coefficients)])
z=N.zero_element();g1=end([z,z,z,ng[0]]);g2=end([z,z,z,ng[1]])
H=end([f.act_by(b.scale_left(sc(-6))),f.act_by(x.scale_left(sc(2*(a+4)))),f.act_by(y.scale_left(sc(2-a))),z])
C=N.identity()+g1;J=H;K=g2
assert (C.compose(J)+J.compose(C).scale(sc(-1))).image_module().dimension==7
print('N and parameters',N.dimension,'commutator rank',(C.compose(J)+J.compose(C).scale(sc(-1))).image_module().dimension,'time',time.monotonic()-start,flush=True)
rnames=names+['u','v','w','z','t'];RP=qpa.PathAlgebra(k,qpa.Quiver(['p'],[('p','p',n) for n in rnames]));b,x,y,s,u,v,w,z,t=vs=[RP.generator(n) for n in rnames]
rr=[b*b,s*s,x*y,b*x+(x*s).scale_left(sc(2)),b*y+y*s,b*x+y*y,b*y-x*x,u*u,v*v,w*z,(u*w).scale_left(sc(2))+v*w,u*z+v*z,w*w+(u*t).scale_left(sc(2))-v*t-b*w,z*z+u*t-v*t,w*t,z*t,t*t]
rr +=[vs[j]*vs[i]-vs[i]*vs[j] for i in range(9) for j in range(i+1,9)]
R=RP.quotient(rr);print('ring',R.dimension(),flush=True)
def build(W,C,J,K):
 n=W.dimension;zero=sc(0);identity=W.identity().underlying_linear_matrix()
 e=W.homomorphism_to(W,[W.arrow_matrices[0]]);ec=e.compose(C).underlying_linear_matrix()
 cc=C.underlying_linear_matrix();jj=J.underlying_linear_matrix();kk=K.underlying_linear_matrix();ee=e.underlying_linear_matrix()
 def blocks(terms):
  out=[[zero for _ in range(12*n)] for _ in range(12*n)]
  for src,dst,coef,ma in terms:
   coef=sc(coef)
   for i,row in enumerate(ma):
    for j,val in enumerate(row):
     if not val.is_zero:out[src*n+i][dst*n+j]=out[src*n+i][dst*n+j]+coef*val
  return out
 acts=[(name,blocks([(i,i,1,ma) for i in range(12)])) for name,ma in zip(names,W.arrow_matrices)]
 terms={
 'u':[(0,8,-1,identity),(0,5,-1,jj),(1,6,1,identity),(2,11,-1,jj),(4,10,1,identity),(7,11,Fraction(1,2),cc),(7,3,Fraction(1,2),ec),(9,10,1,identity)],
 'v':[(0,2,1,identity),(1,3,-1,cc),(1,9,-1,kk),(4,10,-1,identity),(5,11,1,identity),(6,10,-1,kk),(7,11,-1,cc),(7,3,-1,ec)],
 'w':[(0,3,1,identity),(1,7,1,identity),(3,11,1,identity),(3,3,1,ee),(6,11,Fraction(1,2),cc),(6,3,Fraction(1,2),ec),(7,10,-2,identity),(7,7,1,ee)],
 'z':[(0,4,1,identity),(1,8,1,identity),(2,10,-1,identity),(4,11,1,identity),(8,10,-1,identity)],
 't':[(0,5,1,identity),(1,9,1,identity),(2,11,1,identity),(6,10,1,identity)]}
 acts +=[(name,blocks(terms[name])) for name in rnames[4:]]
 print('matrix encoding ready',12*n,time.monotonic()-start,flush=True)
 return R.module_from_matrices([12*n],acts)
M=build(N,C,J,K);print('actual coupled M',M.dimension,'time',time.monotonic()-start,flush=True)


rad=N.radical_inclusion()
ns=N.subrepresentation_inclusion(ng[:3]+[rad.image(b) for b in rad.source.basis_elements()]).cokernel_projection()
assert ns.range.dimension==1
# Identify this quotient with N/(rad End_B(N))N, so every B-linear
# endomorphism on every power preserves the block kernel.
jn_images=[]
for coords in E.structure_constants_algebra().radical_series[1]:
 endmap=N.homomorphism_to(N,[E.matrix_from_coefficients(coords)])
 jn_images.extend(endmap.image(g) for g in ng)
jn=N.subrepresentation_inclusion(jn_images)
assert jn.source.dimension==19 and jn.compose(ns).is_zero
simple=B.simple_modules()[0]
U=build(simple,simple.identity(),simple.zero_map_to(simple),simple.zero_map_to(simple))
pmat=[[sc(0) for _ in range(12)] for _ in range(240)]
for slot in range(12):
 for i in range(20):pmat[20*slot+i][slot]=ns.vertex_matrices[0][i][0]
quot=M.homomorphism_to(U,[pmat]);assert quot.is_surjective
kernel=quot.kernel_inclusion();kd=M.hom_dimension_to(kernel.source);ed=M.hom_dimension_to(M)
assert (ed,kd,ed-kd)==(973,957,16)
print('End quotient image',ed,kd,ed-kd,'time',time.monotonic()-start,flush=True)
ub=U.basis_elements();up=ub[4]+ub[6]-ub[9];uq=ub[5].act_by(R.one().scale_left(sc(Fraction(-1,2))))
ru,rv,rw,rz,rt=[R.generator(n) for n in ['u','v','w','z','t']]
himages=[up,uq]+[up.act_by(a) for a in [rv,rw,rz,rt]]+[uq.act_by(a) for a in [ru,rw,rz,rt]]+[U.zero_element()]*2
h=U.homomorphism_from_images(U,himages)
loops=[('m','m','m'+n) for n in rnames]+[('q','q','q'+n) for n in rnames]
arrows=loops+[('m','q','pi')]+[('x','q',f's{i}') for i in range(12)]
Pdiag=qpa.PathAlgebra(k,qpa.Quiver(['m','q','x'],arrows))
common=[('m'+n,ma) for n,ma in zip(rnames,M.arrow_matrices)]+[('q'+n,ma) for n,ma in zip(rnames,U.arrow_matrices)]+[('pi',pmat)]
source=Pdiag.module_from_matrices([240,12,1],common+[(f's{i}',[[sc(int(i==j)) for j in range(12)]]) for i in range(12)])
target=Pdiag.module_from_matrices([240,12,1],common+[(f's{i}',[row]) for i,row in enumerate(h.vertex_matrices[0])])
dim=source.hom_dimension_to(target)
assert dim==kd
rigid_dim=dim
print('rigidifying H lift',dim,kd,'exists',dim==kd+1,'time',time.monotonic()-start,flush=True)

zero=U.zero_element()
half_tp=ub[5].act_by(R.one().scale_left(sc(Fraction(-1,2))))
generator_images=[(ub[5],zero),(-ub[8],zero),(ub[4]-ub[9],zero),(ub[3]-ub[6]-ub[6],zero),(ub[2],zero),(ub[6],half_tp),(zero,ub[2]-ub[8])]
lift_dimensions=[]
for index,(hp,hq) in enumerate(generator_images):
 himages=[hp,hq]+[hp.act_by(a) for a in [rv,rw,rz,rt]]+[hq.act_by(a) for a in [ru,rw,rz,rt]]+[zero]*2
 hh=U.homomorphism_from_images(U,himages)
 target=Pdiag.module_from_matrices([240,12,1],common+[(f's{i}',[row]) for i,row in enumerate(hh.vertex_matrices[0])])
 dim=source.hom_dimension_to(target)
 lift_dimensions.append(dim)
 assert dim==kd+int(index!=5)
 print('complement lift',index,'exists',dim==kd+1,'time',time.monotonic()-start,flush=True)

def first_order_certificate():
 k=qpa.Field.rational()
 def sc(x):
  x=Fraction(x);return k.element(x.numerator,x.denominator)
 names=['e','u','v','w','z','t'];P=qpa.PathAlgebra(k,qpa.Quiver(['p'],[('p','p',n) for n in names]));e,u,v,w,z,t=vs=[P.generator(n) for n in names]
 rels=[e*e,u*u,v*v,w*z,(u*w).scale_left(sc(2))+v*w,u*z+v*z,w*w+(u*t).scale_left(sc(2))-v*t-e*w,z*z+u*t-v*t,w*t,z*t,t*t]
 rels +=[vs[j]*vs[i]-vs[i]*vs[j] for i in range(6) for j in range(i+1,6)]
 R=P.quotient(rels);e,u,v,w,z,t=[R.generator(n) for n in names]
 reg=R.indecomposable_projectives()[0];free=qpa.MatrixModule.direct_sum([reg]*2);fg=[f.image(reg.minimal_generating_set()[0]) for f in free.direct_sum_inclusions()]
 proj=free.subrepresentation_inclusion([fg[0].act_by(u)+fg[1].act_by(z),fg[0].act_by(w)+fg[1].act_by(v)]).cokernel_projection();M=proj.range;mg=[proj.image(g) for g in fg]
 quot=M.subrepresentation_inclusion([g.act_by(e) for g in mg]).cokernel_projection();U=quot.range;p,q=[quot.image(g) for g in mg]
 EM=M.endomorphism_algebra();EU=U.endomorphism_algebra();assert (R.dimension(),M.dimension,U.dimension,EM.dimension,EU.dimension)==('24',24,12,33,17)
 L=qpa.PathAlgebra(k,qpa.Quiver(['p'],[]));V=L.module_from_matrices([17],[])
 rows=[]
 for ma in EM.basis_matrices:
  f=M.homomorphism_to(M,[ma]);images=[quot.image(f.image(quot.preimage_representative(b))) for b in U.basis_elements()];g=U.homomorphism_from_images(U,images)
  rows.append(V.element([EU.coefficients(g.vertex_matrices[0])]))
 image=V.subrepresentation_inclusion(rows);assert image.source.dimension==16
 evalrows=[]
 for ma in EU.basis_matrices:
  f=U.homomorphism_to(U,[ma]);evalrows.append([c for g in [p,q] for c in f.image(g).basis_coefficients])
 W=L.module_from_matrices([24],[]);ev=V.homomorphism_to(W,[evalrows]);zero=U.zero_element()
 slots=[p,q]+[p.act_by(a) for a in [v,w,z,t]]+[q.act_by(a) for a in [u,w,z,t]]+[p.act_by(u*z),p.act_by(v*t)]
 ug=slots
 hpairs=[(ug[5],zero),(-ug[8],zero),(ug[4]-ug[9],zero),(ug[3]-ug[6]-ug[6],zero),(ug[2],zero),(ug[6],ug[5].act_by(R.one().scale_left(sc(Fraction(-1,2))))),(zero,ug[2]-ug[8])]
 liftability=[]
 complement_coordinates=[]
 for i,(hp,hq) in enumerate(hpairs):
  coord=ev.preimage_representative(W.element([hp.basis_coefficients+hq.basis_coefficients]));assert coord is not None
  complement_coordinates.append(coord)
  lifts=image.preimage_representative(coord) is not None
  assert lifts==(i!=5)
  liftability.append(lifts)
 center_coordinates=[V.element([row]) for row in EU.structure_constants_algebra().center().basis]
 assert len(center_coordinates)==10
 assert V.subrepresentation_inclusion(center_coordinates+complement_coordinates).source.dimension==17
 return {'ring_dimension':24,'module_dimension':24,'fiber_dimension':12,
  'module_End_dimension':33,'fiber_End_dimension':17,'End_reduction_rank':16,
  'complement_basis_lifts':liftability,
  'End_reduction_rows':sparse([r.basis_coefficients for r in rows]),
  'module_actions':[sparse(m) for m in M.arrow_matrices],
  'fiber_projection':sparse(quot.vertex_matrices[0])}

payload={'schema':'js-rigid-operator-lifting-v1','field':'Q','a':'1/6859',
 'engine':version('qpa-rust'),
 'conventions':'commutative quotients; right row modules; prescribed quotient lifts via three-vertex Hom',
 'B':{'arrows':names,'relations':[poly(r) for r in rels],'dimension':8},
 'N':{'dimension':20,'presentation':[[poly(c) for c in row] for row in mat],
      'actions':[sparse(m) for m in N.arrow_matrices],
      'End_dimension':60,'End_radical_image_dimension':19,
      'simple_End_quotient_map':sparse(ns.vertex_matrices[0])},
 'parameters':{'C':sparse(C.vertex_matrices[0]),'J':sparse(J.vertex_matrices[0]),
               'K':sparse(K.vertex_matrices[0]),'C_J_commutator_rank':7},
 'R':{'arrows':rnames,'relations':[poly(r) for r in rr],'dimension':96},
 'M':{'dimension':240,'actions':[sparse(m) for m in M.arrow_matrices],
      'quotient_map':sparse(pmat),'quotient_dimension':12,'quotient_kernel_dimension':228,
      'End_dimension':ed,'Hom_to_quotient_kernel_dimension':kd,
      'End_image_on_quotient_dimension':ed-kd},
 'operators':{'basis_generator_images':[[sparse([hp.basis_coefficients]),sparse([hq.basis_coefficients])] for hp,hq in generator_images],
              'diagram_Hom_dimensions':lift_dimensions,
              'rigidifying_H_diagram_Hom_dimension':rigid_dim,
              'rigidifying_H_lifts':False,
              'image_omits_only_complement_index':5}}
payload['first_order']=first_order_certificate()
if args.verify:
 expected=json.loads(args.verify.read_text());assert expected.keys()==payload.keys()
 for key in payload:
  if key!='engine':assert expected[key]==payload[key],key
 print('Verified',args.verify)
else:
 args.generate.parent.mkdir(parents=True,exist_ok=True)
 args.generate.write_text(json.dumps(payload,separators=(',',':'))+'\n')
 print('Saved',args.generate)
