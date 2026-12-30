"""Certify the rational 51-dimensional mixed-character seed obstruction.

Host arithmetic assembles the tensor/skew-group presentation. Python QPA
computes products in C, spans and coordinates, the quotient, and resolutions.
Only the distinguished simple and the stated finite degrees are checked.
"""
import argparse
from datetime import datetime
from importlib.metadata import version
from pathlib import Path
import platform
import itertools, json, time
from fractions import Fraction
import qpa

start=time.monotonic()
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',type=Path,required=True)
args=parser.parse_args()
rational=True;sign=-1
k=qpa.Field.rational()
def val(c):
    return Fraction(int(c.numerator),int(c.denominator))
def norm(c):return c
def sc(c):return k.element(c.numerator,c.denominator) if isinstance(c,Fraction) else k.element(c)
half=Fraction(1,2)
p=qpa.PathAlgebra(k,qpa.Quiver(['e','f'],[('e','e','x'),('e','f','u'),('f','e','t')]))
x,u,t=[p.generator(a) for a in ['x','u','t']]
c=p.quotient([x*x,u*t*u-(x*u).scale_left(sc(3)),t*u*t-(t*x).scale_left(sc(6))])
cb=c.canonical_basis_object();bv=cb.basis_vectors
assert len(bv)==10
table=[[{i:val(z) for i,z in enumerate(cb.coefficients(a*b)) if not z.is_zero} for b in bv] for a in bv]
labels=list(itertools.product(range(10),range(10),range(2)))
def mul(a,b):
    result={}
    for (i,j,g),r in a.items():
        for (u,v,h),s in b.items():
            if g:u,v=v,u
            for w,ww in table[i][u].items():
                for z,zz in table[j][v].items():
                    key=(w,z,g^h);result[key]=norm(result.get(key,0)+r*s*ww*zz)
    return {key:v for key,v in result.items() if v}
def vec(a):return [sc(a.get(key,0)) for key in labels]
assert bv[0]==c.generator('e') and bv[1]==c.generator('f')
idempotents=[{(0,0,0):half,(0,0,1):sign*half},{(0,1,0):1},{(1,1,0):half,(1,1,1):half}]
for a in idempotents:assert mul(a,a)=={key:norm(v) for key,v in a.items()}
linear_algebra=qpa.PathAlgebra(k,qpa.Quiver(['V'],[]))
ambient=linear_algebra.module_from_integer_matrices([200],[])
basis=[];corner_dims=[];ends=[];ids=[]
for i,a in enumerate(idempotents):
    row=[]
    for j,b in enumerate(idempotents):
        block=[]
        for key in labels:
            value=mul(mul(a,{key:1}),b)
            if not value:continue
            if not block:
                block.append(value);continue
            source=linear_algebra.module_from_integer_matrices([len(block)],[])
            f=source.homomorphism_to(ambient,[[vec(v) for v in block]])
            if f.preimage_representative(ambient.element([vec(value)])) is None:block.append(value)
        row.append(len(block))
        if i==j:ids.append(len(basis))
        basis+=block;ends.extend([(i,j)]*len(block))
    corner_dims.append(row)
print('basis',len(basis),corner_dims,'seconds',time.monotonic()-start,flush=True)
assert len(basis)==51
assert corner_dims==[[10,8,1],[8,12,4],[1,4,3]]
source=linear_algebra.module_from_integer_matrices([len(basis)],[])
f=source.homomorphism_to(ambient,[[vec(v) for v in basis]])
products=[]
for a in basis:
    row=[]
    for b in basis:
        pre=f.preimage_representative(ambient.element([vec(mul(a,b))]))
        assert pre is not None
        row.append(pre.basis_coefficients)
    products.append(row)
aa=qpa.StructureConstantsAlgebra(k,products)
print('table complete',time.monotonic()-start,flush=True)
vector_space=linear_algebra.module_from_integer_matrices([len(basis)],[])
# The positive-degree basis is the radical, since the displayed degree-zero
# quotient is k^3. QPA computes the product span and its complement.
radical=[n for n in range(len(basis)) if n not in ids]
square_rows=[products[i][j] for i in radical for j in radical if any(not c.is_zero for c in products[i][j])]
square_map=linear_algebra.module_from_integer_matrices([len(square_rows)],[]).homomorphism_to(vector_space,[square_rows])
span=square_map.image_inclusion().vertex_matrices[0]
chosen=[]
for n in radical:
    linear=linear_algebra.module_from_integer_matrices([len(span)],[]).homomorphism_to(vector_space,[span])
    v=aa.basis_elements[n].coordinates
    if linear.preimage_representative(vector_space.element([v])) is None:chosen.append(n);span.append(v)
vertices=['a','b','c'];arrows=[(vertices[ends[n][0]],vertices[ends[n][1]],f'r{n}') for n in chosen]
print('minimal arrows',arrows,flush=True)
path=qpa.PathAlgebra(k,qpa.Quiver(vertices,arrows))
path_basis=[path.generator(v) for v in vertices];value_basis=[aa.basis_elements[n] for n in ids];targets=list(range(3));relations=[]
index=0
while index<len(path_basis):
    for n in chosen:
        if ends[n][0]!=targets[index]:continue
        candidate=path_basis[index]*path.generator(f'r{n}');value=value_basis[index]*aa.basis_elements[n]
        linear=linear_algebra.module_from_integer_matrices([len(value_basis)],[]).homomorphism_to(vector_space,[[v.coordinates for v in value_basis]])
        pre=linear.preimage_representative(vector_space.element([value.coordinates]))
        if pre is None:path_basis.append(candidate);value_basis.append(value);targets.append(ends[n][1])
        else:
            relation=candidate
            for cc,bb in zip(pre.basis_coefficients,path_basis):
                if not cc.is_zero:relation-=bb.scale_left(cc)
            relations.append(relation)
    index+=1
assert len(path_basis)==len(basis)
a=path.quotient(relations)
print('minimal presentation',a.dimension(),'relations',len(relations),time.monotonic()-start,flush=True)
assert a is not None
print('dimension',a.dimension(),time.monotonic()-start,flush=True)
ps=a.indecomposable_projectives()
print('cartan',[p.dimension_vector for p in ps],flush=True)
assert [p.dimension_vector for p in ps]==corner_dims
assert len(arrows)==7 and len(relations)==94
target=2
s=a.simple_modules()[target];res=s.projective_resolution()
betti=[res.object(n).projective_description() for n in range(6)]
expected=[[3],[2],[1,2],[1,2,2],[1]+[2]*5,[1]+[2]*10+[3]]
assert betti==expected
self_ext=[b.count(3) for b in betti]
assert self_ext==[1,0,0,0,0,1]
syz=s;regular_ext=[]
for n in range(1,3):
    regular_ext.append([syz.ext1(p).dimension for p in ps])
    syz=syz.first_syzygy()
assert regular_ext==[[0,0,0],[0,1,1]]
certificate={
    'date':datetime.now().astimezone().isoformat(),'agent':'/root',
    'engine':'Python QPA','qpa_version':version('qpa-rust'),
    'python_version':platform.python_version(),'field':'Q','parameter':'2',
    'conventions':'Right modules; traversal-order paths; ordinary factor swap.',
    'corner':'h=((e tensor e)(1-sigma)/2)+(e tensor f)+((f tensor f)(1+sigma)/2)',
    'dimension':51,'vertices':vertices,'arrows':arrows,
    'relations':[str(r) for r in relations],
    'basis_in_skew_tensor':[[[list(key),str(value)] for key,value in vector.items()] for vector in basis],
    'generator_basis_indices':ids+chosen,'cartan':corner_dims,
    'distinguished_vertex':3,
    'minimal_projective_descriptions_degrees_0_to_5':betti,
    'self_ext_dimensions_degrees_0_to_5':self_ext,
    'regular_ext_by_projective_in_degrees_1_to_2':regular_ext,
    'scope':'Only this rational mixed-character corner and its distinguished simple; no all-module assertion.',
    'elapsed_seconds':time.monotonic()-start,
}
args.output.parent.mkdir(parents=True,exist_ok=True)
args.output.write_text(json.dumps(certificate,indent=2)+'\n')
print(json.dumps({'dimension':51,'self_ext':self_ext,'regular_ext':regular_ext,'seconds':time.monotonic()-start}),flush=True)
