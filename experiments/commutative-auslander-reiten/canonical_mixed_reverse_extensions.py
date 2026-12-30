"""Exact evaluation kernel and reverse extensions for a mixed canonical module."""
import argparse,json
from pathlib import Path
from importlib.metadata import version
parser=argparse.ArgumentParser(description=__doc__)
mode=parser.add_mutually_exclusive_group(required=True)
mode.add_argument('--generate',type=Path)
mode.add_argument('--verify',type=Path)
args=parser.parse_args()
def sparse(matrix):return [[i,j,str(c)] for i,row in enumerate(matrix) for j,c in enumerate(row) if not c.is_zero]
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
scalar=sc;zero=sc(0)
T=B.as_quiver_algebra().trivial_extension()
tr=T.indecomposable_projectives()[0];tg=tr.minimal_generating_set()[0]
newnames=[a[2] for a in T.quiver.arrows if a[2] not in names]
ii=tr.subrepresentation_inclusion([tg.act_by(T.generator(n)) for n in newnames])
I=B.module_from_matrices([ii.source.dimension],list(zip(names,ii.source.arrow_matrices[:4])))
ij=[I.element([ii.preimage_representative(tg.act_by(T.generator(n))).basis_coefficients]) for n in newnames]
reg=B.indecomposable_projectives()[0];rg=reg.minimal_generating_set()[0]
b,x,y,s=[B.generator(n) for n in names];words=[B.one(),b,x,y,s,b*x,b*y,b*s]
VA=qpa.PathAlgebra(k,qpa.Quiver(['p'],[]));V8=VA.module_from_matrices([8],[])
change=V8.homomorphism_to(V8,[[rg.act_by(w).basis_coefficients for w in words]])
def polynomial(v):
 row=change.preimage_representative(V8.element([v.basis_coefficients])).basis_coefficients
 value=B.zero()
 for c,w in zip(row,words):value=value+w.scale_left(c)
 return value
hb=N.hom_basis_to(reg);phi=max(hb,key=lambda h:h.image_module().dimension)
mu=[N.homomorphism_to(I,[[i.act_by(polynomial(phi.image(v))).basis_coefficients for v in N.basis_elements()]]) for i in ij]
XX=qpa.MatrixModule.direct_sum([N,I]);acts=list(zip(names,XX.arrow_matrices))
for name,h in zip(newnames,mu):
 matrix=[[zero]*28 for _ in range(28)]
 for i,row in enumerate(h.underlying_linear_matrix()):matrix[i][20:]=row
 acts.append((name,matrix))
X=T.module_from_matrices([28],acts)
xe=X.ext1_dimension(X);print('canonical mixed module',X.dimension,'phi rank',phi.image_module().dimension,'Ext1',xe,flush=True)
K=phi.kernel_inclusion();im=I.subrepresentation_inclusion([h.image(v) for h in mu for v in N.basis_elements()]);wp=im.cokernel_projection();W=wp.range
soc=K.source.socle_inclusion();kappa=K.image(soc.image(soc.source.basis_elements()[0]))
simple=B.simple_modules()[0];intoN=simple.homomorphism_to(N,[[kappa.basis_coefficients]])
f=wp.compose(W.hom_basis_to(simple)[0]).compose(intoN)
lambda0=I.hom_basis_to(simple)[0]
psi=[f.scale(lambda0.image(i).basis_coefficients[0]) for i in ij]
assert any(not h.is_zero for h in psi)
la=[]
for name,a in zip(names+newnames,X.arrow_matrices):
 dm=[[zero]*28 for _ in range(28)]
 if name in newnames:
  ps=psi[newnames.index(name)].underlying_linear_matrix()
  for i,row in enumerate(ps):dm[20+i][:20]=row
 la.append((name,[row+dr for row,dr in zip(a,dm)]+[[zero]*28+row for row in a]))
L=T.module_from_matrices([56],la)
ed=X.hom_dimension_to(X);eh=X.hom_dimension_to(L)
print('reverse extension',ed,eh,'split threshold',2*ed,'K,W',K.source.dimension,W.dimension,flush=True)
assert eh<2*ed

forward=[]
for name,a in zip(names+newnames,X.arrow_matrices):
 dm=[[zero]*28 for _ in range(28)]
 if name in newnames:
  ps=psi[newnames.index(name)].underlying_linear_matrix()
  for i,row in enumerate(ps):dm[20+i][:20]=row
 forward.append((name,[[v+w for v,w in zip(ar,dr)] for ar,dr in zip(a,dm)]))
X1=T.module_from_matrices([28],forward)
x1e=X1.ext1_dimension(X1);print('bidirectional module Ext1',x1e,flush=True)

# Evaluation kernel and the coefficient operators used in every ladder.
target=qpa.MatrixModule.direct_sum([reg]*len(hb))
ev=N.homomorphism_to(target,[[[c for h in hb for c in h.underlying_linear_matrix()[i]] for i in range(20)]])
ki=ev.kernel_inclusion()
mi=N.subrepresentation_inclusion([v.act_by(w) for v in N.basis_elements() for w in [b*x,b*y,b*s]])
assert len(hb)==20 and ki.source.dimension==mi.source.dimension==3
assert mi.compose(ev).is_zero
assert all(ki.compose(f).is_zero for f in [g1,g2,H])
assert ki.source.socle().dimension==3 and reg.socle().dimension==3
# The JS multiplicity module has two socle generators.
gnames=['u','v','w','z','t'];GP=qpa.PathAlgebra(k,qpa.Quiver(['p'],[('p','p',n) for n in gnames]))
u,v,w,z,t=gv=[GP.generator(n) for n in gnames]
gr=[u*u,v*v,w*z,(u*w).scale_left(sc(2))+v*w,u*z+v*z,w*w+(u*t).scale_left(sc(2))-v*t,z*z+u*t-v*t,w*t,z*t,t*t]
gr +=[gv[j]*gv[i]-gv[i]*gv[j] for i in range(5) for j in range(i+1,5)]
G=GP.quotient(gr);u,v,w,z,t=[G.generator(n) for n in gnames]
greg=G.indecomposable_projectives()[0];gg=greg.minimal_generating_set()[0]
gfree=qpa.MatrixModule.direct_sum([greg,greg]);p0,p1=[f.image(gg) for f in gfree.direct_sum_inclusions()]
gproj=gfree.subrepresentation_inclusion([p0.act_by(u)+p1.act_by(z),p0.act_by(w)+p1.act_by(v)]).cokernel_projection();U=gproj.range
assert U.dimension==12 and U.socle().dimension==2
# Verify the reverse self-extension as an exact sequence.
imat=[[zero]*56 for _ in range(28)];pmat=[[zero]*28 for _ in range(56)]
for i in range(28):imat[i][28+i]=sc(1);pmat[i][i]=sc(1)
inj=X.homomorphism_to(L,[imat]);sur=L.homomorphism_to(X,[pmat])
assert inj.is_injective and sur.is_surjective and inj.compose(sur).is_zero
assert sur.kernel().dimension==28
assert (xe,ed,eh,x1e)==(275,99,196,271)
assert phi.image_module().dimension==6 and K.source.dimension==14 and W.dimension==3
assert W.radical().dimension==0 and K.source.socle().dimension==9
payload={'schema':'canonical-mixed-reverse-extensions-v1','field':'Q','a':'1/6859','engine':version('qpa-rust'),
 'conventions':'commutative quotients; right row modules; native canonical trivial extension',
 'coefficient':{'arrows':names,'relations':[poly(r) for r in rels],
  'N_presentation':[[poly(c) for c in row] for row in mat],
  'N_dimension':N.dimension,'dual_dimension':len(hb),'dual_maps':[sparse(h.underlying_linear_matrix()) for h in hb],
  'evaluation_kernel':sparse(ki.underlying_linear_matrix()),'evaluation_kernel_dimension':3,
  'kernel_equals_m2N':True,'kernel_killed_by_g1_g2_H4':True,'B_type':3},
 'fiber':{'arrows':gnames,'relations':[poly(r) for r in gr],'U_dimension':12,'U_socle_dimension':2},
 'mixed':{'T_arrows':names+newnames,'T_relations':[poly(r) for r in T.quotient_algebra.relations],
  'T_dimension':tr.dimension,'phi':sparse(phi.underlying_linear_matrix()),'phi_rank':6,
  'X_dimension':28,'X_actions':[sparse(a) for a in X.arrow_matrices],'first_self_Ext':xe,
  'K_dimension':14,'W_dimension':3,'K_socle_dimension':9,'W_semisimple':True,
  'reverse_space_dimension':81,'reverse_maps':[sparse(f.underlying_linear_matrix()) for f in psi],
  'reverse_extension_actions':[sparse(a) for a in L.arrow_matrices],
  'extension_exact_dimensions':[28,56,28],'End_dimension':ed,'Hom_to_reverse_extension':eh,
  'split_Hom_threshold':2*ed,'connecting_image_dimension':2*ed-eh,
  'bidirectional_actions':[sparse(a) for a in X1.arrow_matrices],'bidirectional_first_self_Ext':x1e}}
if args.verify:
 expected=json.loads(args.verify.read_text());assert expected.keys()==payload.keys()
 for key in payload:
  if key!='engine':assert expected[key]==payload[key],key
 print('Verified',args.verify)
else:
 args.generate.parent.mkdir(parents=True,exist_ok=True)
 args.generate.write_text(json.dumps(payload,separators=(',',':'))+'\n')
 print('Saved',args.generate)
