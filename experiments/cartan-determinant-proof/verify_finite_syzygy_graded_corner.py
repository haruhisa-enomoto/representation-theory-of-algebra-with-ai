"""Exact finite-syzygy radical-grading obstruction; QPA owns module operations.

Run from the repository root with:
  uv run python experiments/cartan-determinant-proof/verify_finite_syzygy_graded_corner.py --field GF2
The Q option is a separate diagnostic; no completed rational certificate is claimed.

QPA uses right modules and traversal-order path multiplication. Its basic
endomorphism presentation has arrows X -> Y for maps X -> Y, hence is the
opposite of the endomorphism ring in standard function-composition notation.
Transposing all matrices translates to the repository's left-module convention;
the determinant and global-dimension assertions are unaffected.
"""
from __future__ import annotations
import argparse
from importlib.metadata import version
import json
from pathlib import Path
import time
import qpa
import sympy as sp

p=argparse.ArgumentParser()
p.add_argument('--field',choices=['GF2','Q'],default='GF2')
p.add_argument('--output-dir', type=Path, default=Path('data/cartan-determinant-proof/finite-syzygy-graded-corner'))
args=p.parse_args()
out=args.output_dir
out.mkdir(parents=True, exist_ok=True)
f=qpa.Field.rational() if args.field=='Q' else qpa.Field.prime(2)
q=qpa.Quiver(['v'],[('v','v','x'),('v','v','y')])
path=qpa.PathAlgebra(f,q)
x=path.generator('x'); y=path.generator('y')
R=path.quotient([x*x,y*y*y,y*x-x*y*y])
assert R.dimension()=='6' and R.loewy_length==4
adr=R.adr_algebra()
assert adr.is_finite_global_dimension_algebra
A=adr.algebra
P=A.indecomposable_projectives(); S=A.simple_modules()
K=[s.first_syzygy() for s in S]
mods=[*P,S[0],S[1],K[1],S[2],K[2],S[3],K[3]]
names=['P0','P1','P2','P3','S0','S1','K1','S2','K2','S3','K3']
assert len({tuple(m.dimension_vector) for m in mods})==len(mods)
residue_dims=[]
for m in mods:
 E=m.endomorphism_algebra()
 residue_dims.append(E.dimension-len(E.radical_basis_matrices))
assert residue_dims==[1]*11  # absolutely indecomposable pairwise nonisomorphic
pd=[s.projective_dimension(5) for s in S]
assert pd==[1,2,3,4]
# Exact isomorphism checks establish closure under all simple syzygies.
expected=[P[1],K[1],K[2],K[3],P[1],qpa.MatrixModule.direct_sum([P[2],K[1]]),qpa.MatrixModule.direct_sum([P[3],K[2]])]
source=[*S,K[1],K[2],K[3]]
closure=[]
for m,n in zip(source,expected):
 syz=m.first_syzygy()
 iso=syz.isomorphism_to(n)
 assert iso is not None and iso.is_isomorphism
 closure.append({'source':m.dimension_vector,'syzygy':syz.dimension_vector,'cover_top':m.projective_cover().source.top().dimension_vector})
print('Verified A global dimension 4 and the 11-object syzygy closure.',flush=True)
end_dim=sum(m.hom_dimension_to(n) for m in mods for n in mods)
assert end_dim==174
start=time.monotonic()
end=qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(mods)
assert not end.relations_may_be_incomplete
G=end.algebra
presentation={'search_bound':end.search_bound,'final_length':end.final_search_length,'incomplete':end.relations_may_be_incomplete,'source':'Recomputed from the eleven specified modules.'}
(out/f'Gamma-{args.field}.txt').write_text(G.qpa_text(),encoding='utf-8')
assert sum(sum(row) for row in G.cartan_matrix())==174
print(f'Obtained complete endomorphism presentation in {time.monotonic()-start:.2f}s.',flush=True)
t=sp.Symbol('t')
layers=[Q.radical_series() for Q in G.indecomposable_projectives()[:4]]
H=sp.Matrix([[sum(layer[j]*t**r for r,layer in enumerate(ls)) for j in range(11)] for ls in layers])
C=H[:,:4]
assert C.subs(t,1)==sp.Matrix(A.cartan_matrix()).T
D=sp.expand(C.det())
assert D==1-t**4+t**5
# The covers preceding K2 have compatible Hilbert-vector identities.
e=[sp.eye(4)[:,i] for i in range(4)]
assert sp.simplify(C[:,0]-t*C[:,1]-e[0])==sp.zeros(4,1)
assert sp.simplify(C[:,1]-t*H[:,6]-e[1])==sp.zeros(4,1)
assert sp.simplify(t*(C[:,0]+C[:,2])-t**2*C[:,1]-H[:,6])==sp.zeros(4,1)
assert sp.simplify(C[:,2]-t*H[:,8]-e[2])==sp.zeros(4,1)
# A strict cover of K2 by P0+P1+P3 must shift each summand by 1.
induced=sp.expand(t)*(C[:,0]+C[:,1]+C[:,3])-H[:,8]
induced=induced.applyfunc(sp.expand)
assert induced[2]==2*t**3+2*t**8+2*t**9
assert induced[3]==t**5+t**6
# Omega K2 = P2 + K1. The degree-3 coefficient in component 2 forces
# shifts 3 and 2, whose component-3 Hilbert polynomial is 2t^5.
proposed=t**3*C[:,2]+t**2*H[:,6]
assert sp.expand(proposed[3])==2*t**5
assert sp.expand(proposed[3]-induced[3])==t**5-t**6
payload={
 'engine':f'qpa-rust {version("qpa-rust")}', 'field':args.field,
 'base':{'relations':['x^2','y^3','yx-xy^2'],'dimension':6,'Loewy_length':4},
 'A_Cartan':A.cartan_matrix(),'simple_projective_dimensions':pd,
 'objects':[{'name':n,'dimension_vector':m.dimension_vector} for n,m in zip(names,mods)],
 'endomorphism_residue_dimensions':residue_dims,'syzygy_closure':closure,
 'Gamma_dimension':end_dim,'Gamma_Cartan':G.cartan_matrix(),
 'Gamma_presentation':presentation,
 'Gamma_first_four_projective_radical_layers':layers,
 'H':[[str(a) for a in row] for row in H.tolist()],
 'B_graded_Cartan':[[str(a) for a in row] for row in C.tolist()],
 'B_graded_determinant':str(D),
 'K2_induced_kernel_Hilbert_vector':[str(a) for a in induced],
 'K2_shifted_summand_Hilbert_vector':[str(sp.expand(a)) for a in proposed],
 'conclusion':'B is singular; all simple syzygies are in add(M), but its categorical radical grading does not transport the finite resolutions with uniform shifts.'}
(out/f'certificate-{args.field}.json').write_text(json.dumps(payload,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'field':args.field,'gldim_A':max(pd),'Gamma_dim':end_dim,'graded_corner_determinant':str(D),'verified':True}),flush=True)
