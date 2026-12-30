"""Check the characteristic-two symmetric-square seed at q of order 63.

The field is GF(64); this is only a finite specialization obstruction.
Python QPA owns seed products, linear solves, algebra quotients and resolutions.
Host binary-field arithmetic assembles tensor-product orbit sums.
"""

import argparse
from datetime import datetime
from importlib.metadata import version
from pathlib import Path
import platform
import qpa,itertools,time,json
start=time.monotonic();field=qpa.Field.extension(2,6)
poly=sum(c<<i for i,c in enumerate(field.conway_polynomial))
def bits(c):return sum(v<<i for i,v in enumerate(c.coefficients))
def sc(n):return field.element_from_coefficients([(n>>i)&1 for i in range(6)])
def mul(a,b):
    v=0
    while b:
        if b&1:v^=a
        b>>=1;a<<=1
        if a&64:a^=poly
    return v
q=bits(field.primitive_element())
orbit=[];power=1
while power not in orbit:
    orbit.append(power);power=mul(power,q)
assert len(orbit)==63 and power==1
P=qpa.PathAlgebra(field,qpa.Quiver(['e','f'],[('e','e','x'),('e','f','u'),('f','e','t')]))
x,u,t=[P.generator(a) for a in ['x','u','t']]
C=P.quotient([x*x,u*t*u-(x*u).scale_left(sc(1^q)),t*u*t-(t*x).scale_left(sc(mul(q,1^q)))])
cb=C.canonical_basis_object();basis=cb.basis_vectors
assert len(basis)==10
assert [basis[i] for i in range(5)]==[C.generator(a) for a in ['e','f','x','u','t']]
assert basis[8]==C.generator('t')*C.generator('u')
products=[[[(i,bits(c)) for i,c in enumerate(cb.coefficients(a*b)) if not c.is_zero] for b in basis] for a in basis]
pairs=list(itertools.combinations_with_replacement(range(10),2));lookup={p:i for i,p in enumerate(pairs)}
def terms(pair):
    a,b=pair;return [(a,b)] if a==b else [(a,b),(b,a)]
table=[]
for left in pairs:
    plane=[]
    for right in pairs:
        co={}
        for a,b in terms(left):
            for c,d in terms(right):
                for i,r in products[a][c]:
                    for j,s in products[b][d]:co[i,j]=co.get((i,j),0)^mul(r,s)
        assert all(co.get((i,j),0)==co.get((j,i),0) for i,j in pairs)
        plane.append([sc(co.get(pair,0)) for pair in pairs])
    table.append(plane)
A=qpa.StructureConstantsAlgebra(field,table)
print('structure constants',time.monotonic()-start,flush=True)
vertices=['ee','m','ff']
arrows=[('ee','ee','a'),('ee','m','u'),('m','ee','t'),('m','m','b'),('m','ff','v'),('ff','m','w'),('m','m','c'),('ee','ee','d'),('ee','ff','r'),('ff','ee','s')]
paths=qpa.PathAlgebra(field,qpa.Quiver(vertices,arrows))
vector_algebra=qpa.PathAlgebra(field,qpa.Quiver(['V'],[]))
ambient=vector_algebra.module_from_integer_matrices([55],[])
image_pairs=[(0,0),(0,1),(1,1),(0,2),(0,3),(0,4),(1,2),(1,3),(1,4),(0,8),(2,2),(3,3),(4,4)]
images={name:A.basis_elements[lookup[pair]] for name,pair in zip(vertices+[a[2] for a in arrows],image_pairs)}
path_basis=[paths.generator(v) for v in vertices];value_basis=[images[v] for v in vertices];ends=vertices.copy();relations=[]
index=0
while index<len(path_basis):
    for source,target,name in arrows:
        if ends[index]!=source:continue
        candidate=path_basis[index]*paths.generator(name);value=value_basis[index]*images[name]
        source_module=vector_algebra.module_from_integer_matrices([len(value_basis)],[])
        linear=source_module.homomorphism_to(ambient,[[x.coordinates for x in value_basis]])
        pre=linear.preimage_representative(ambient.element([value.coordinates]))
        if pre is None:path_basis.append(candidate);value_basis.append(value);ends.append(target)
        else:
            relation=candidate
            for c,path in zip(pre.basis_coefficients,path_basis):
                if not c.is_zero:relation-=path.scale_left(c)
            relations.append(relation)
    index+=1
print('generated',len(path_basis),time.monotonic()-start,flush=True)
assert len(path_basis)==55
B=paths.quotient(relations)
assert B.dimension()=='55'
res=B.simple_modules()[2].projective_resolution()
betti=[res.object(i).projective_description() for i in range(4)]
assert betti==[[3],[1,2],[1,1,1,2,2],[1,1,1,1,1,1,2,2,2,2,3,3]]
ext=[row.count(3) for row in betti]
assert ext==[1,0,0,2]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',type=Path,required=True)
args=parser.parse_args()
certificate={
    'date':datetime.now().astimezone().isoformat(),'agent':'/root',
    'engine':'Python QPA','qpa_version':version('qpa-rust'),
    'python_version':platform.python_version(),'field':'GF(2^6)',
    'conway_polynomial':field.conway_polynomial,'parameter_coefficients':field.primitive_element().coefficients,
    'parameter_order':63,'conventions':'Right modules; traversal-order paths',
    'dimension':55,'vertices':vertices,'presentation_arrows':arrows,
    'relations':[str(r) for r in relations],
    'cartan':[p.dimension_vector for p in B.indecomposable_projectives()],
    'minimal_projective_descriptions_degrees_0_to_3':betti,
    'self_ext_dimensions_degrees_0_to_3':ext,
    'scope':'Only this GF(64) specialization; no rational-function-field or all-module assertion.',
    'elapsed_seconds':time.monotonic()-start,
}
args.output.parent.mkdir(parents=True,exist_ok=True)
args.output.write_text(json.dumps(certificate,indent=2)+'\n')
print(json.dumps({'dimension':55,'self_ext':ext,'seconds':time.monotonic()-start}),flush=True)
