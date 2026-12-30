"""Universal first self-extensions for all allowable JS commuting lines.

Exact native QPA checks on the 462-point degree-five simplex grid certify
polynomial identities, not a random sample. The accompanying note supplies
nontriviality on c*f != 0 and the upper-semicontinuity argument elsewhere.
"""
import argparse,json
from pathlib import Path
from importlib.metadata import version
parser=argparse.ArgumentParser(description=__doc__)
mode=parser.add_mutually_exclusive_group(required=True)
mode.add_argument('--generate',type=Path)
mode.add_argument('--verify',type=Path)
args=parser.parse_args()
def sparse(matrix):
 return [[i,j,str(c)] for i,row in enumerate(matrix) for j,c in enumerate(row) if not c.is_zero]
def poly(value):return [[list(word),str(c)] for word,c in value.external_representation]
from fractions import Fraction
import qpa
k=qpa.Field.rational()
def sc(x):
 x=Fraction(x);return k.element(x.numerator,x.denominator)
names=['u','v','w','z','t'];P=qpa.PathAlgebra(k,qpa.Quiver(['p'],[('p','p',n) for n in names]));u,v,w,z,t=vs=[P.generator(n) for n in names]
rels=[u*u,v*v,u*v,w*z,(u*w).scale_left(sc(2))+v*w,u*z+v*z,w*w+(u*t).scale_left(sc(2))-v*t,z*z+u*t-v*t,w*t,z*t,t*t]+[vs[j]*vs[i]-vs[i]*vs[j] for i in range(5) for j in range(i+1,5)]
c_relations=list(rels)
C=P.quotient(rels);u,v,w,z,t=[C.generator(n) for n in names];reg=C.indecomposable_projectives()[0];free=qpa.MatrixModule.direct_sum([reg]*2);fg=[f.image(reg.minimal_generating_set()[0]) for f in free.direct_sum_inclusions()]
rel=[fg[0].act_by(u)+fg[1].act_by(z),fg[0].act_by(w)+fg[1].act_by(v)]
proj=free.subrepresentation_inclusion(rel).cokernel_projection();U=proj.range;p,q=[proj.image(g) for g in fg]
slots=[p,q]+[p.act_by(a) for a in [v,w,z,t]]+[q.act_by(a) for a in [u,w,z,t]]+[p.act_by(u*z),p.act_by(v*t)]
V=qpa.PathAlgebra(k,qpa.Quiver(['p'],[]));UV=V.module_from_matrices([12],[]);change=UV.homomorphism_to(UV,[[b.basis_coefficients for b in slots]])
X=U.ext1(U);cover=X.syzygy_inclusion.range.homomorphism_to(U,U.projective_cover().vertex_matrices);assert X.syzygy_inclusion.compose(cover).is_zero;lift=proj.lift_from_projective(cover);assert lift.is_isomorphism
kr=[X.syzygy_inclusion.preimage_representative(lift.preimage_representative(r)) for r in rel]

import json,itertools,time
started=time.monotonic()
assert X.dimension==5
eta=[]
for f in X.basis:eta.append([change.preimage_representative(UV.element([f.image(r).basis_coefficients])).basis_coefficients for r in kr])
base=[]
for arrow in [u,v,w,z,t]:base.append([change.preimage_representative(UV.element([b.act_by(arrow).basis_coefficients])).basis_coefficients for b in slots])
basemaps=[UV.homomorphism_to(UV,[ma]) for ma in base]
# Normalize five actual C-self-extensions in the same twelve-vector basis.
enames=['e']+names;EP=qpa.PathAlgebra(k,qpa.Quiver(['p'],[('p','p',n) for n in enames]));ep,eu,ev,ew,ez,et=ear=[EP.generator(n) for n in enames]
erels=[ep*ep,eu*eu,ev*ev,eu*ev,ew*ez,(eu*ew).scale_left(sc(2))+ev*ew,eu*ez+ev*ez,ew*ew+(eu*et).scale_left(sc(2))-ev*et,ez*ez+eu*et-ev*et,ew*et,ez*et,et*et]+[ear[j]*ear[i]-ear[i]*ear[j] for i in range(6) for j in range(i+1,6)]
CE=EP.quotient(erels);ep,eu,ev,ew,ez,et=[CE.generator(n) for n in enames];cr=CE.indecomposable_projectives()[0];cf=qpa.MatrixModule.direct_sum([cr]*2);cp,cq=[f.image(cr.minimal_generating_set()[0]) for f in cf.direct_sum_inclusions()]
fslots=[cp,cq]+[cp.act_by(a) for a in [ev,ew,ez,et]]+[cq.act_by(a) for a in [eu,ew,ez,et]]+[cp.act_by(eu*ez),cp.act_by(ev*et)]
UV24=V.module_from_matrices([24],[])
deltas=[]
for index in range(5):
 rels=[]
 for rel,row in zip([cp.act_by(eu)+cq.act_by(ez),cp.act_by(ew)+cq.act_by(ev)],eta[index]):
  correction=cf.zero_element()
  for b,c in zip(fslots,row):correction=correction+b.act_by(ep.scale_left(c))
  rels.append(rel-correction)
 sur=cf.subrepresentation_inclusion(rels).cokernel_projection();L=sur.range;assert L.dimension==24
 ls=[sur.image(b) for b in fslots];ls+=[b.act_by(ep) for b in ls]
 coord=UV24.homomorphism_to(UV24,[[b.basis_coefficients for b in ls]]);assert coord.is_isomorphism
 mats=[]
 for indexa,arrow in enumerate([eu,ev,ew,ez,et]):
  ma=[coord.preimage_representative(UV24.element([b.act_by(arrow).basis_coefficients])).basis_coefficients for b in ls]
  assert [row[:12] for row in ma[:12]]==base[indexa] and [row[12:] for row in ma[12:]]==base[indexa]
  assert all(c.is_zero for row in ma[12:] for c in row[:12])
  mats.append([row[12:] for row in ma[:12]])
 deltas.append(mats)
polys=[[[[0, 2, 3, 5], '12']], [[[0, 0, 3, 3], '4'], [[0, 1, 2, 3], '-2'], [[2, 2, 2, 3], '6'], [[2, 2, 3, 5], '12']], [[[0, 1, 2, 5], '-6'], [[2, 2, 2, 5], '6']], [], [[[2, 2, 3, 5], '-12']], [], [[[0, 2, 2, 3], '-8'], [[1, 2, 2, 2], '4']], [[[0, 0, 2, 3], '-8'], [[0, 1, 2, 2], '4'], [[2, 2, 2, 5], '-12']], [[[0, 0, 3, 5], '4'], [[0, 1, 2, 5], '-2'], [[2, 2, 2, 5], '6'], [[2, 2, 5, 5], '-6']], [[[0, 2, 3, 5], '2'], [[1, 2, 2, 5], '-4'], [[2, 2, 4, 5], '3']], [[[0, 2, 5, 5], '-6']], [], [[[0, 2, 3, 5], '-4'], [[1, 2, 2, 5], '8'], [[2, 2, 4, 5], '-6']], [], [[[0, 0, 3, 5], '-4'], [[0, 1, 2, 5], '8'], [[0, 2, 4, 5], '-6'], [[2, 2, 5, 5], '6']], []]
def poly_value(terms,params):
 value=sc(0)
 for monomial,coeff in terms:
  product=Fraction(coeff)
  for i in monomial:product*=params[i]
  value=value+sc(product)
 return value

def test(params,measure=False):
 a,b,c,d,e,f=params
 vc=[6*c*c*f,8*a*c*d-4*b*c*c,-4*a*a*d+2*a*b*c-6*c**3+9*c*c*f,6*a*c*f,-6*c*c*f]
 ds=[[[sum((sc(vc[l])*deltas[l][g][i][j] for l in range(5)),sc(0)) for j in range(12)] for i in range(12)] for g in range(5)]
 dmaps=[UV.homomorphism_to(UV,[ma]) for ma in ds]
 hp=UV.element([[sc(x) for x in [0,0,e,d,c,a,-2*d,0,-b,-c,0,0]]]);hq=UV.element([[sc(x) for x in [0,0,f,0,0,0,0,0,-f,0,0,0]]])
 yp=UV.element([[sc(0)]*2+[poly_value(p,params) for p in polys[:8]]+[sc(0)]*2]);yq=UV.element([[sc(0)]*2+[poly_value(p,params) for p in polys[8:]]+[sc(0)]*2])
 hrows=[hp.basis_coefficients,hq.basis_coefficients]+[basemaps[g].image(hp).basis_coefficients for g in [1,2,3,4]]+[basemaps[g].image(hq).basis_coefficients for g in [0,2,3,4]]+[[sc(0)]*12]*2
 yrows=[yp.basis_coefficients,yq.basis_coefficients]+[(basemaps[g].image(yp)+dmaps[g].image(hp)).basis_coefficients for g in [1,2,3,4]]+[(basemaps[g].image(yq)+dmaps[g].image(hq)).basis_coefficients for g in [0,2,3,4]]+[[sc(0)]*12]*2
 anames=names+['h'];AP=qpa.PathAlgebra(k,qpa.Quiver(['p'],[('p','p',n) for n in anames]));ru,rv,rw,rz,rt,rh=ar=[AP.generator(n) for n in anames]
 rels=[ru*ru,rv*rv,ru*rv,rw*rz,(ru*rw).scale_left(sc(2))+rv*rw,ru*rz+rv*rz,rw*rw+(ru*rt).scale_left(sc(2))-rv*rt,rz*rz+ru*rt-rv*rt,rw*rt,rz*rt,rt*rt]
 rels +=[ru*rh,rw*rh,rv*rh+(ru*rz).scale_left(sc(c))-(rv*rt).scale_left(sc(a)),rz*rh-(ru*rz).scale_left(sc(b-e))-(rv*rt).scale_left(sc(c)),rt*rh+(ru*rz).scale_left(sc(2*d))-(rv*rt).scale_left(sc(e))-(ru*rw).scale_left(sc(2*f)),rh*rh-(ru*rz).scale_left(sc(c*b-2*c*e-2*a*d))-(rv*rt).scale_left(sc(2*a*e+c*c-c*f))+(ru*rt).scale_left(sc(c*f))-(ru*rw).scale_left(sc(2*a*f))]
 rels +=[ar[j]*ar[i]-ar[i]*ar[j] for i in range(6) for j in range(i+1,6)]
 A=AP.quotient(rels);assert A.dimension()=='11'
 actions=[]
 for n,ma,da in zip(anames,base+[hrows],ds+[yrows]):
  block=[row+dr for row,dr in zip(ma,da)]+[[sc(0)]*12+row for row in ma]
  actions.append((n,block))
 L=A.module_from_matrices([24],actions)
 assert L.dimension==24
 if measure:
  U0=A.module_from_matrices([12],list(zip(anames,base+[hrows])))
  return {'parameters':params,'Ext1_dimension':U0.ext1_dimension(U0),
          'End_dimension':U0.hom_dimension_to(U0),'restriction_class':vc}
 return vc

def points(length,budget):
 if length==0:yield [];return
 for i in range(budget+1):
  for tail in points(length-1,budget-i):yield [i]+tail
count=0
for params in points(6,5):
 test(params);count+=1
 if count%100==0:print('checked',count,'time',time.monotonic()-started,flush=True)
assert count==462
print('universal degree-five certificate',count,'time',time.monotonic()-started,flush=True)

generic=test([1]*6,measure=True)
assert generic['Ext1_dimension']==1
payload={'schema':'js-allowed-commuting-actions-v1','field':'Q','engine':version('qpa-rust'),
 'conventions':'commutative quotients; right row modules; lower block is submodule',
 'parameters':['a','b','c','d','e','f'],
 'C':{'arrows':names,'relations':[poly(r) for r in c_relations],'dimension':10},
 'U':{'dimension':12,'slot_degrees':[0,0]+[1]*8+[2]*2,
      'actions':[sparse(ma) for ma in base],'self_Ext1_over_C':5,
      'Ext_basis_on_two_relations':[[[str(x) for x in row] for row in et] for et in eta]},
 'C_extension_derivatives':[[sparse(ma) for ma in ds] for ds in deltas],
 'restriction_class':['6*c^2*f','8*a*c*d-4*b*c^2','-4*a^2*d+2*a*b*c-6*c^3+9*c^2*f','6*a*c*f','-6*c^2*f'],
 'h_correction_polynomials':polys,
 'degrees':{'restriction_class':3,'C_derivatives':3,'h_derivative':4,'relation_residual':5},
 'grid':{'kind':'nonnegative integer six-tuples of total degree at most five',
         'points_checked':count,'all_ring_dimensions':11,'all_extension_dimensions':24},
 'generic_check':generic}
if args.verify:
 expected=json.loads(args.verify.read_text());assert expected.keys()==payload.keys()
 for key in payload:
  if key!='engine':assert expected[key]==payload[key],key
 print('Verified',args.verify)
else:
 args.generate.parent.mkdir(parents=True,exist_ok=True)
 args.generate.write_text(json.dumps(payload,separators=(',',':'))+'\n')
 print('Saved',args.generate)
