"""A derivation-compatible dual-number quotient of End_B(N(1/6859))."""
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
print('N and parameters',N.dimension,'commutator rank',(C.compose(J)+J.compose(C).scale(sc(-1))).image_module().dimension,'time',time.monotonic()-start,flush=True)

slots=[f]+[f.act_by(a) for a in [b,x,y,s]]+[f.act_by(a) for a in [b*x,b*y,b*s]]+ng[:3]+[g.act_by(a) for g in ng[:3] for a in [x,y,s]]
degrees=[-1]+[0]*4+[1]*3+[0]*3+[1]*9
V20=Q.module_from_matrices([20],[]);change=V20.homomorphism_to(V20,[[g.basis_coefficients for g in slots]]);assert change.is_isomorphism
end_degrees=[]
for endmap in homs:
 support=set()
 for i,g in enumerate(slots):
  coord=change.preimage_representative(V20.element([endmap.image(g).basis_coefficients])).basis_coefficients
  support.update(degrees[j]-degrees[i] for j,c in enumerate(coord) if not c.is_zero)
 assert len(support)==1
 end_degrees.append(support.pop())
assert [end_degrees.count(i) for i in range(3)]==[5,43,12]
radicals=E.structure_constants_algebra().radical_series
assert [len(rows) for rows in radicals]==[60,59,37,21,3,0]
one=E.coefficients(E.one)
def functional(constraints,values):
 target=Q.module_from_matrices([len(constraints)],[])
 evaluation=V.homomorphism_to(target,[[[row[i] for row in constraints] for i in range(60)]])
 pre=evaluation.preimage_representative(target.element([values]));assert pre is not None
 return pre.basis_coefficients,evaluation.image_module().dimension
rho,_=functional(radicals[1]+[one],[sc(0)]*59+[sc(1)])
constraints=list(radicals[2])
constraints +=[[sc(int(i==j)) for j in range(60)] for i,d in enumerate(end_degrees) if d!=1]
constraints +=[E.coefficients(ma) for ma in N.arrow_matrices]
constraints +=[E.coefficients(g2.vertex_matrices[0]),E.coefficients(g1.vertex_matrices[0])]
ell,rank=functional(constraints,[sc(0)]*(len(constraints)-1)+[sc(1)])
def value(row,functional):return sum((a*c for a,c in zip(row,functional)),sc(0))
def character(matrix):
 row=E.coefficients(matrix);assert row is not None
 return [value(row,rho),value(row,ell)]
assert value(one,rho)==sc(1) and value(one,ell).is_zero
assert all(value(row,rho).is_zero for row in radicals[1])
assert all(value(row,ell).is_zero for row in radicals[2])
assert all(ell[i].is_zero for i,d in enumerate(end_degrees) if d!=1)
assert all(rho[i].is_zero for i,d in enumerate(end_degrees) if d!=0)
assert all(character(ma)==[sc(0),sc(0)] for ma in N.arrow_matrices)
assert character(g1.vertex_matrices[0])==[sc(0),sc(1)]
assert character(g2.vertex_matrices[0])==[sc(0),sc(0)]
assert character(J.vertex_matrices[0])==[sc(0),sc(0)]
assert character(C.vertex_matrices[0])==[sc(1),sc(1)]
payload={'schema':'initial-gap-euler-character-v1','field':'Q','a':'1/6859','engine':version('qpa-rust'),
 'conventions':'commutative B; right row module; End product applies left factor first',
 'B_arrows':names,'B_relations':[poly(r) for r in rels],
 'N_presentation':[[poly(c) for c in row] for row in mat],
 'N_dimension':20,'N_basis_degrees':degrees,'End_dimension':60,
 'End_basis':[sparse(m) for m in E.basis_matrices],
 'End_basis_degrees':end_degrees,'End_radical_power_dimensions':[len(rows) for rows in radicals],
 'rho':[str(c) for c in rho],'ell':[str(c) for c in ell],
 'ell_constraint_rank':rank,'ell_annihilates_radical_square':True,
 'character_on_coefficient_generators':[[str(c) for c in character(ma)] for ma in N.arrow_matrices],
 'character_on_C_J_K':[[str(c) for c in character(T.vertex_matrices[0])] for T in [C,J,K]],
 'derivation_compatible':True}
if args.verify:
 expected=json.loads(args.verify.read_text());assert expected.keys()==payload.keys()
 for key in payload:
  if key!='engine':assert expected[key]==payload[key],key
 print('Verified',args.verify)
else:
 args.generate.parent.mkdir(parents=True,exist_ok=True)
 args.generate.write_text(json.dumps(payload,separators=(',',':'))+'\n')
 print('Saved',args.generate)
print('End quotient sends C,J,K to 1+epsilon,0,0; constraint rank',rank)
