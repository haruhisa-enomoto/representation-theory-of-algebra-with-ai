"""Native rational calibration of End_B(L) for the JS nonreflexive module."""
from pathlib import Path
from fractions import Fraction
from importlib.metadata import version
import argparse
import json
import time
import qpa

parser=argparse.ArgumentParser(description=__doc__)
mode=parser.add_mutually_exclusive_group(required=True)
mode.add_argument('--generate',type=Path)
mode.add_argument('--verify',type=Path)
args=parser.parse_args()
expected=json.loads(args.verify.read_text()) if args.verify else None
alpha=Fraction(expected['alpha']) if expected else Fraction(2)
assert alpha==2, 'This finite certificate has exactly the Q, alpha=2 scope.'
start=time.monotonic()
def report(stage,**kw):
    print(json.dumps(dict(stage=stage,seconds=round(time.monotonic()-start,3),**kw)),flush=True)
k=qpa.Field.rational()
names=['v','x','y','z']
P=qpa.PathAlgebra(k,qpa.Quiver(['v0'],[('v0','v0',n) for n in names]))
v,x,y,z=[P.generator(n) for n in names]
av=k.element(alpha.numerator,alpha.denominator)
relations=[v*v,z*z,x*y,v*x+(x*z).scale_left(av),v*y+y*z,v*x+y*y,v*y-x*x]
generators=[v,x,y,z]
relations += [generators[j]*generators[i]-generators[i]*generators[j] for i in range(4) for j in range(i+1,4)]
B=P.quotient(relations)
assert B.dimension()=='8'
regular=B.indecomposable_projectives()[0]
assert regular.radical_series()==[[1],[4],[3]]

# Basis e1,e2,xe1,ze1,ve2,xe2,ye2,ze2.
rho={name:[[0]*8 for _ in range(8)] for name in names}
rho['v'][0][5]=-alpha;rho['v'][1][4]=1
rho['x'][0][2]=1;rho['x'][1][5]=1
rho['y'][0][7]=-1;rho['y'][1][6]=1
rho['z'][0][3]=1;rho['z'][1][7]=1
L=B.module_from_matrices([8],list(rho.items()))
assert L.radical_series()==[[2],[6]] and L.socle().dimension==6
free=qpa.MatrixModule.direct_sum([regular,regular])
generator=regular.minimal_generating_set()[0]
g1,g2=[inc.image(generator) for inc in free.direct_sum_inclusions()]
v,x,y,z=[B.generator(n) for n in names]
rels=[g1.act_by(v)+g2.act_by(x).scale_left(av),g1.act_by(y)+g2.act_by(z)]
cokernel=free.subrepresentation_inclusion(rels).cokernel()
assert cokernel.dimension==8 and cokernel.isomorphic_to(L)

hom=L.hom_basis_with_coefficients_to(L)
assert hom.dimension==13
identity=L.identity()
radical=[]
for a in range(2):
    for b in range(2,8):
        matrix=[[0]*8 for _ in range(8)];matrix[a][b]=1
        radical.append(L.homomorphism_to(L,[matrix]))
maps=[identity]+radical
K=qpa.PathAlgebra(k,qpa.Quiver(['k'],[]))
space=K.module_from_matrices([13],[])
coordinates=space.homomorphism_to(space,[[hom.coefficients(f) for f in maps]])
assert coordinates.is_isomorphism
for f in radical:
    assert f.compose(identity)==f and identity.compose(f)==f
    for g in radical:assert f.compose(g).is_zero
end=L.endomorphism_algebra()
assert len(end.radical_basis_matrices)==12
center=end.structure_constants_algebra().center().algebra.dimension
assert center==13
report('endomorphisms',dimension=13,radical_dimension=12,radical_square_zero=True,center_dimension=center)

# Graded degree-zero maps are Hom for the four-arrow Kronecker representation.
Q=qpa.PathAlgebra(k,qpa.Quiver(['top','rad'],[('top','rad',n) for n in names]))
graded=Q.module_from_matrices([2,6],[(n,[row[2:] for row in rho[n][:2]]) for n in names])
assert graded.hom_dimension_to(graded)==1
assert graded.ext1_dimension(graded)==9
omega=L.first_syzygy()
ext1=L.ext1_dimension(L)
ext2=omega.ext1_dimension(L)
regular_ext1=L.ext1_dimension(regular)
regular_ext2=omega.ext1_dimension(regular)
assert [ext1,ext2,regular_ext1,regular_ext2]==[9,8,0,0]
report('Ext',self_ext1=ext1,self_ext2=ext2,regular_ext1=regular_ext1,regular_ext2=regular_ext2)

def scalar_rows(rows):return [[str(c) for c in row] for row in rows]
cert={
 'schema':'js-nonreflexive-end-v1','field':'Q','alpha':str(alpha),'engine':version('qpa-rust'),
 'source':'arxiv:math-0410257v2','module_side':'right; original column presentation transposed into relation images',
 'basis':['e1','e2','x*e1','z*e1','v*e2','x*e2','y*e2','z*e2'],
 'B_dimension':8,'B_radical_layers':regular.radical_series(),
 'L_dimension':8,'L_radical_layers':L.radical_series(),'L_socle_dimension':6,
 'L_action_matrices':{n:[[str(c) for c in row] for row in rho[n]] for n in names},
 'endomorphism_basis':[scalar_rows(f.vertex_matrices[0]) for f in maps],
 'endomorphism_dimension':13,'radical_dimension':12,'radical_square_zero':True,'center_dimension':center,
 'graded_End_weight0':1,'graded_Kronecker_Ext1':9,
 'self_Ext_dimensions':[ext1,ext2],'regular_Ext_dimensions':[regular_ext1,regular_ext2]}
if expected:
    for key,val in cert.items():
        if key!='engine' and val!=expected[key]:raise ValueError(f'certificate mismatch: {key}')
    report('verified',scope='Q, alpha=2; exact End and Ext degrees1,2')
else:
    args.generate.parent.mkdir(parents=True,exist_ok=True)
    args.generate.write_text(json.dumps(cert,separators=(',',':'))+'\n')
    report('generated',path=str(args.generate))
