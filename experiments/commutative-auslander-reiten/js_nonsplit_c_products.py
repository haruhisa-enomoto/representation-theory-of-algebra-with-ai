"""Exact nine-by-nine Yoneda products over the nonsplit JS A-direction ring."""
import argparse,json,time
from fractions import Fraction
from pathlib import Path
from importlib.metadata import version
import qpa

ap=argparse.ArgumentParser(description=__doc__)
mode=ap.add_mutually_exclusive_group()
mode.add_argument('--generate',type=Path)
mode.add_argument('--verify',type=Path)
args=ap.parse_args();expected=json.loads(args.verify.read_text()) if args.verify else None
start=time.monotonic()
def report(stage,**kw):print(json.dumps(dict(stage=stage,seconds=round(time.monotonic()-start,3),**kw)),flush=True)
k=qpa.Field.rational();sc=lambda a:k.element(Fraction(a).numerator,Fraction(a).denominator)
K=qpa.PathAlgebra(k,qpa.Quiver(['k'],[]));spaces={}
def vec(n):
    if n not in spaces:spaces[n]=K.module_from_matrices([n],[])
    return spaces[n]
def linear(rows,n):return vec(len(rows)).homomorphism_to(vec(n),[rows])
names=['u','v','w','z','t','eps']
P=qpa.PathAlgebra(k,qpa.Quiver(['p'],[('p','p',name) for name in names]))
u,v,w,z,t,e=xs=[P.generator(n) for n in names]
relations=[u*u,v*v,w*z,(u*w).scale_left(sc(2))+v*w,u*z+v*z,
           w*w+(u*t).scale_left(sc(2))-v*t-e*w,z*z+u*t-v*t,w*t,z*t,t*t,e*e]
relations += [xs[j]*xs[i]-xs[i]*xs[j] for i in range(6) for j in range(i+1,6)]
R=P.quotient(relations);assert R.dimension()=='24'
u,v,w,z,t,e=xs=[R.generator(name) for name in names]
zero=R.zero();one=R.one()
def D(c):return [[u,w.scale_left(sc(c))],[z,v]]
def mm(a,b):return [[a[i][0]*b[0][j]+a[i][1]*b[1][j] for j in range(2)] for i in range(2)]
def add(a,b):return [[a[i][j]+b[i][j] for j in range(2)] for i in range(2)]
regular=R.indecomposable_projectives()[0]
free=qpa.MatrixModule.direct_sum([regular,regular]);g=regular.minimal_generating_set()[0]
gens=[inc.image(g) for inc in free.direct_sum_inclusions()]
rel=free.subrepresentation_inclusion([gens[0].act_by(u)+gens[1].act_by(z),gens[0].act_by(w)+gens[1].act_by(v)])
projection=rel.cokernel_projection();M=projection.range;assert M.dimension==24
def image_column(column):return projection.image(gens[0].act_by(column[0])+gens[1].act_by(column[1]))
def cochain(mat):return image_column([mat[0][0],mat[1][0]]).basis_coefficients+image_column([mat[0][1],mat[1][1]]).basis_coefficients
fiberwords=[(0,one),(1,one),(0,u),(0,v),(0,w),(0,z),(0,t),(1,u),(1,w),(1,t),(0,u*z),(0,v*t)]
fibdeg=[0,0]+[1]*8+[2]*2
lift=[projection.image(gens[s].act_by(word)) for s,word in fiberwords]
mbasis=lift+[x.act_by(e) for x in lift];mdeg=fibdeg+[d+1 for d in fibdeg]
change=linear([x.basis_coefficients for x in mbasis],24);assert change.is_isomorphism
def hom_d(c,row):
    h1=M.element([row[:24]]);h2=M.element([row[24:]])
    return (h1.act_by(u)+h2.act_by(z)).basis_coefficients+(h1.act_by(w).scale_left(sc(c))+h2.act_by(v)).basis_coefficients
def hom_basis(degree):
    rows=[]
    for side in [0,1]:
        for elt,d in zip(mbasis,mdeg):
            if d==degree:rows.append(([sc(0)]*24 if side else elt.basis_coefficients)+(elt.basis_coefficients if side else [sc(0)]*24))
    return rows
hb={d:hom_basis(d) for d in [0,1,2,3]}
assert [len(hb[d]) for d in range(4)]==[4,20,20,4]

# Correct the nine source cochains by eps times constant matrices.
initial=[[[v,zero],[zero,zero]],[[w,t.scale_left(sc(-2))],[zero,zero]],
         [[t,zero],[zero,zero]],[[zero,-u],[t,zero]],[[zero,u+v],[zero,zero]],
         [[zero,w],[zero,zero]],[[zero,zero],[zero,u]],[[zero,t],[zero,w]],[[zero,zero],[zero,t]]]
constant_matrices=[]
for i in range(2):
    for j in range(2):
        mat=[[zero,zero],[zero,zero]];mat[i][j]=e;constant_matrices.append(mat)
correction=linear([hom_d(2,cochain(mat)) for mat in constant_matrices],48)
L0=[];correction_coordinates=[]
for mat in initial:
    rhs=vec(48).element([[-c for c in hom_d(2,cochain(mat))]])
    sol=correction.preimage_representative(rhs);assert sol is not None
    coeff=sol.basis_coefficients;correction_coordinates.append([str(c) for c in coeff])
    corrected=mat
    for c,em in zip(coeff,constant_matrices):
        corrected=add(corrected,[[x.scale_left(c) for x in row] for row in em])
    assert all(c.is_zero for c in hom_d(2,cochain(corrected)))
    L0.append(corrected)

# Solve D(1)*L1=L0*D(2) in degree-one free-module maps.
rbasis=R.canonical_basis()
def degree(a):
    path=a.external_representation[0][0]
    return 0 if list(path)==[1] else len(path)
r2=[x for x in rbasis if degree(x)==2]
def polynomial_coords(a,basis):
    pos={tuple(x.external_representation[0][0]):i for i,x in enumerate(basis)}
    out=[sc(0)]*len(basis)
    for word,c in a.external_representation:out[pos[tuple(word)]]=c
    return out
def matrix_coords(mat):return [c for row in mat for x in row for c in polynomial_coords(x,r2)]
unknowns=[]
for i in range(2):
    for j in range(2):
        for x in xs:
            mat=[[zero,zero],[zero,zero]];mat[i][j]=x;unknowns.append(mat)
liftmap=linear([matrix_coords(mm(D(1),mat)) for mat in unknowns],4*len(r2))
L1=[]
for mat in L0:
    sol=liftmap.preimage_representative(vec(4*len(r2)).element([matrix_coords(mm(mat,D(2)))]));assert sol is not None
    ans=[[zero,zero],[zero,zero]]
    for c,unknown in zip(sol.basis_coefficients,unknowns):ans=add(ans,[[x.scale_left(c) for x in row] for row in unknown])
    assert mm(D(1),ans)==mm(mat,D(2))
    L1.append(ans)

def graded_homology(degree,incoming_coefficient,outgoing_coefficient):
    differential=linear([hom_d(outgoing_coefficient,row) for row in hb[degree]],48)
    inc=differential.kernel_inclusion()
    degree_map=linear(hb[degree],48)
    boundaries=[]
    for row in hb[degree-1]:
        coord=degree_map.preimage_representative(vec(48).element([hom_d(incoming_coefficient,row)]));assert coord is not None
        pre=inc.preimage_representative(coord);assert pre is not None
        boundaries.append(pre)
    proj=inc.source.subrepresentation_inclusion(boundaries).cokernel_projection()
    def coordinates(row):
        coord=degree_map.preimage_representative(vec(48).element([row]));assert coord is not None
        pre=inc.preimage_representative(coord);assert pre is not None
        return proj.image(pre).basis_coefficients
    return proj.range.dimension,coordinates
h10dim,h10coords=graded_homology(1,1,2)
assert h10dim==9
assert linear([h10coords(cochain(mat)) for mat in L0],9).is_isomorphism
h11dim,h11coords=graded_homology(2,1,2)
assert h11dim==8
epsilon_C=[cochain([[x*e for x in row] for row in mat]) for mat in L0]
epsilon_action=linear([h11coords(row) for row in epsilon_C],8)
assert epsilon_action.image_module().dimension==8
assert all(c.is_zero for c in h11coords(epsilon_C[5]))
homotopy=[[w,-t],[zero,zero]]
assert hom_d(1,cochain(homotopy))==epsilon_C[5]
report('torsion',Ext1_weight0=h10dim,Ext1_weight1=h11dim,epsilon_rank=8,torsion_direction='C6')

# Native quotient of degree-two cycles by degree-two boundaries.
zmap=linear([hom_d(4,row) for row in hb[2]],48)
zinc=zmap.kernel_inclusion()
degree2map=linear(hb[2],48)
boundaryrows=[hom_d(2,row) for row in hb[1]]
boundaries=[]
for row in boundaryrows:
    homogeneous=degree2map.preimage_representative(vec(48).element([row]));assert homogeneous is not None
    cycle=zinc.preimage_representative(homogeneous);assert cycle is not None
    boundaries.append(cycle)
boundary=zinc.source.subrepresentation_inclusion(boundaries)
hprojection=boundary.cokernel_projection();H=hprojection.range;assert H.dimension==8
def cohomology_coordinates(row):
    homogeneous=degree2map.preimage_representative(vec(48).element([row]));assert homogeneous is not None
    cycle=zinc.preimage_representative(homogeneous);assert cycle is not None
    return hprojection.image(cycle).basis_coefficients
# Target basis: eps times the eight canonical middle cochains for fiber Ext2.
target_matrices=[[[v,zero],[zero,zero]],[[w,t.scale_left(sc(-4))],[zero,zero]],
                 [[t,zero],[zero,zero]],[[zero,-u],[t,zero]],[[zero,u+v],[zero,zero]],
                 [[zero,zero],[zero,u]],[[zero,t],[zero,w]],[[zero,zero],[zero,t]]]
target_matrices=[[[x*e for x in row] for row in mat] for mat in target_matrices]
targetrows=[cochain(mat) for mat in target_matrices]
targetchange=linear([cohomology_coordinates(row) for row in targetrows],8)
assert targetchange.is_isomorphism
targetinverse=targetchange.inverse()
products=[]
for i in range(9):
    row=[]
    for j in range(9):
        prod=cochain(mm(L0[i],L1[j]))
        assert all(c.is_zero for c in hom_d(4,prod))
        native=cohomology_coordinates(prod)
        row.append([str(c) for c in targetinverse.image(vec(8).element([native])).basis_coefficients])
    products.append(row)
prank=linear([[sc(c) for c in row] for block in products for row in block],8).image_module().dimension
nonzero=[(i+1,j+1) for i in range(9) for j in range(9) if any(c!='0' for c in products[i][j])]
report('products',rank=prank,nonzero_pairs=nonzero,epsilon_corrections=correction_coordinates)

def encode(a):return [[list(word),str(c)] for word,c in a.external_representation]
certificate={'schema':'js-A-direction-C-products-v1','engine':version('qpa-rust'),'field':'Q','alpha':'2','module_parameter':'1',
 'ring_dimension':24,'module_dimension':24,'module_layers':M.radical_series(),
 'C_labels':[f'C{i}' for i in range(1,10)],'epsilon_corrections':correction_coordinates,
 'L0':[[[encode(x) for x in row] for row in mat] for mat in L0],
 'L1':[[[encode(x) for x in row] for row in mat] for mat in L1],
 'target_labels':['eps*E2_A2','eps*E2_A3','eps*E2_A5','eps*E2_A8','eps*E2_B2','eps*E2_B6','eps*E2_B7','eps*E2_B8'],
 'target_matrices':[[[encode(x) for x in row] for row in mat] for mat in target_matrices],
 'target_basis_change':[[str(c) for c in row] for row in targetchange.vertex_matrices[0]],
 'Ext1_internal0_dimension':h10dim,'Ext1_internal1_dimension':h11dim,
 'epsilon_on_C':[[str(c) for c in row] for row in epsilon_action.vertex_matrices[0]],
 'epsilon_on_C_rank':8,'epsilon_on_C_kernel':['0']*5+['1']+['0']*3,
 'torsion_nullhomotopy_H0':[[encode(x) for x in row] for row in homotopy],
 'Ext2_internal0_dimension':8,'products':products,'product_span_dimension':prank,
 'degree2_cycle_basis':[list(map(str,zinc.image(x).basis_coefficients)) for x in zinc.source.basis_elements()],
 'cohomology_projection':[list(map(str,row)) for row in hprojection.vertex_matrices[0]],
 'degree2_hom_basis':[list(map(str,row)) for row in hb[2]]}
if expected:
    for key,value in certificate.items():
        if key!='engine' and expected[key]!=value:raise ValueError(f'certificate mismatch: {key}')
    report('verified')
else:
    output=args.generate or Path(__file__).with_name('certificate.json')
    output.write_text(json.dumps(certificate,separators=(',',':'))+'\n')
    report('saved',path=str(output))
