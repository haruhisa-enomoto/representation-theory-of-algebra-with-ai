"""Full-module Euler obstruction and a commuting-operator quotient diagnostic.

The exact input is N(1/6859), C=1+g1, J=H4, K=g2. Native QPA over Q
checks the nontrivial Euler extension, low Ext over three rings, and which
scalar translations survive the faithful operator-image quotient.
"""
import argparse,json
from importlib.metadata import version
from pathlib import Path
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


# Every displayed relation of R is homogeneous quadratic. Twisting the
# action by the Euler derivation gives the following ordinary R-extension.
actions=[(name,[row+row for row in ma]+[[sc(0)]*240+row for row in ma]) for name,ma in zip(rnames,M.arrow_matrices)]
EL=R.module_from_matrices([480],actions)
ed=M.hom_dimension_to(M);eh=M.hom_dimension_to(EL)
assert (ed,eh)==(973,1941)
eimat=[[sc(0)]*480 for _ in range(240)];epmat=[[sc(0)]*240 for _ in range(480)]
for i in range(240):eimat[i][240+i]=sc(1);epmat[i][i]=sc(1)
ei=M.homomorphism_to(EL,[eimat]);ep=EL.homomorphism_to(M,[epmat])
assert ei.is_injective and ep.is_surjective and ei.compose(ep).is_zero
assert ep.kernel().dimension==240
print('Euler',ed,eh,'split threshold',2*ed,'time',time.monotonic()-start,flush=True)
base_ext=M.ext1_dimensions([M,R.indecomposable_projectives()[0]])
assert base_ext==[805,0]
print('original first Ext',base_ext,'time',time.monotonic()-start,flush=True)

# The additional operator a2 sends p to zp-tq and q to zero.
snames=rnames+['h'];SP=qpa.PathAlgebra(k,qpa.Quiver(['p'],[('p','p',n) for n in snames]));b,x,y,s,u,v,w,z,t,h=vs=[SP.generator(n) for n in snames]
sr=[b*b,s*s,x*y,b*x+(x*s).scale_left(sc(2)),b*y+y*s,b*x+y*y,b*y-x*x,u*u,v*v,w*z,(u*w).scale_left(sc(2))+v*w,u*z+v*z,w*w+(u*t).scale_left(sc(2))-v*t-b*w,z*z+u*t-v*t,w*t,z*t,t*t,u*h,w*h,v*h+u*z,z*h-v*t,t*h,h*h-v*t]
sr +=[vs[j]*vs[i]-vs[i]*vs[j] for i in range(10) for j in range(i+1,10)]
S=SP.quotient(sr);assert S.dimension()=='96'
hm=[[sc(0)]*240 for _ in range(240)]
for src,dst,coef in [(0,4,1),(0,9,-1),(2,10,-1),(4,11,1)]:
 for i in range(20):hm[20*src+i][20*dst+i]=sc(coef)
MS=S.module_from_matrices([240],list(zip(rnames,M.arrow_matrices))+[('h',hm)])
end_s=MS.hom_dimension_to(MS);assert end_s==828
s_ext=MS.ext1_dimensions([MS,S.indecomposable_projectives()[0]])
assert s_ext==[622,186]
print('operator ring first Ext',s_ext,'time',time.monotonic()-start,flush=True)
ann=MS.annihilator();ann_rels=[r.quotient_element.representative for r in ann]
assert len(ann)==3
assert all(len(word)==4 for r in ann_rels for word,c in r.external_representation)
print('annihilator polynomials',[str(r) for r in ann_rels],flush=True)
A=SP.quotient(sr+ann_rels);assert A.dimension()=='93'
MA=A.module_from_matrices([240],list(zip(snames,MS.arrow_matrices)))
a_ext=MA.ext1_dimensions([MA,A.indecomposable_projectives()[0]])
assert a_ext==[620,213]
print('faithful first Ext',a_ext,'time',time.monotonic()-start,flush=True)

# Scalar parameter translations. The B-direct sum gives the coefficient
# square-zero parameter, with the second summand as the submodule.
W=qpa.MatrixModule.direct_sum([N,N]);inc=W.direct_sum_inclusions();pr=W.direct_sum_projections()
def doubled(T):return pr[0].compose(T).compose(inc[0])+pr[1].compose(T).compose(inc[1])
eps=pr[0].compose(inc[1]);parameters=[doubled(C),doubled(J),doubled(K)]
h480=[[sc(0)]*480 for _ in range(480)]
for src,dst,coef in [(0,4,1),(0,9,-1),(2,10,-1),(4,11,1)]:
 for i in range(40):h480[40*src+i][40*dst+i]=sc(coef)
translations=[]
for direction in range(3):
 vals=list(parameters);vals[direction]=vals[direction]+eps
 L=build(W,*vals);LS=S.module_from_matrices([480],list(zip(rnames,L.arrow_matrices))+[('h',h480)])
 violations=[]
 for index,r in enumerate(ann):
  for i,basis_vector in enumerate(LS.basis_elements()):
   value=basis_vector.act_by(r)
   if not value.is_zero:
    violations.append({'relation_index':index,'basis_index':i,'image':sparse([value.basis_coefficients])});break
 entry={'direction':['C','J','K'][direction],'factors_faithful_image':not violations,'violations':violations}
 if not violations:
  LA=A.module_from_matrices([480],list(zip(snames,LS.arrow_matrices)))
  imat=[[sc(0)]*480 for _ in range(240)];pmat=[[sc(0)]*240 for _ in range(480)]
  for slot in range(12):
   for i in range(20):imat[20*slot+i][40*slot+20+i]=sc(1);pmat[40*slot+i][20*slot+i]=sc(1)
  inj=MA.homomorphism_to(LA,[imat]);sur=LA.homomorphism_to(MA,[pmat])
  assert inj.is_injective and sur.is_surjective and inj.compose(sur).is_zero
  assert sur.kernel().dimension==240
  entry['exact_sequence_dimensions']=[240,480,240]
 translations.append(entry)
 print('translation',entry['direction'],'factors',not violations,'time',time.monotonic()-start,flush=True)
assert [t['factors_faithful_image'] for t in translations]==[True,False,False]
payload={'schema':'js-coupled-euler-obstruction-v1','field':'Q','a':'1/6859','engine':version('qpa-rust'),
 'conventions':'commutative quotients; right row modules; Euler extension lower block is submodule',
 'input':{'B_arrows':names,'B_relations':[poly(r) for r in rels],
          'N_presentation':[[poly(c) for c in row] for row in mat],
          'R_arrows':rnames,'R_relations':[poly(r) for r in rr],
          'C':sparse(C.vertex_matrices[0]),'J':sparse(J.vertex_matrices[0]),'K':sparse(K.vertex_matrices[0])},
 'M':{'dimension':240,'actions':[sparse(ma) for ma in M.arrow_matrices],
      'End_dimension':ed,'first_Ext_self_and_regular':base_ext},
 'Euler':{'middle_dimension':480,'Hom_to_middle_dimension':eh,'split_Hom_dimension':2*ed,
          'connecting_image_dimension':2*ed-eh,'injection_and_kernel_dimension':240,
          'surjection_rank':240,'composite_zero':True,'split':False},
 'operator':{'matrix':sparse(hm),'S_relations':[poly(r) for r in sr],
             'S_dimension':96,'End_dimension':end_s,'first_Ext_self_and_regular':s_ext,
             'annihilator':[poly(r) for r in ann_rels],'annihilator_homogeneous_degree':4,
             'faithful_dimension':93,'faithful_first_Ext_self_and_regular':a_ext},
 'translations':translations}
if args.verify:
 expected=json.loads(args.verify.read_text());assert expected.keys()==payload.keys()
 for key in payload:
  if key!='engine':assert expected[key]==payload[key],key
 print('Verified',args.verify)
else:
 args.generate.parent.mkdir(parents=True,exist_ok=True)
 args.generate.write_text(json.dumps(payload,separators=(',',':'))+'\n')
 print('Saved',args.generate)
