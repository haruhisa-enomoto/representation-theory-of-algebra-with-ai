"""Verify the obstruction to using (C tensor C)^{S_2} as a smaller seed.

All products in C and the invariant structure-constants algebra, linear solves,
quotient reductions and projective resolutions use Python QPA. Host arithmetic
only forms the usual tensor-product structure constants and orbit sums.
"""

import argparse
from datetime import datetime
from importlib.metadata import version
import json
import platform
import qpa
from pathlib import Path
from fractions import Fraction
from itertools import combinations_with_replacement
field=qpa.Field.rational(); scalar=field.element
P=qpa.PathAlgebra(field,qpa.Quiver(['e','f'],[('e','e','x'),('e','f','u'),('f','e','t')]))
x,u,t=[P.generator(a) for a in ('x','u','t')]
C=P.quotient([x*x,u*t*u-(x*u).scale_left(scalar(3)),t*u*t-(t*x).scale_left(scalar(6))])
cb=C.canonical_basis_object(); basis=cb.basis_vectors
assert len(basis)==10
assert [basis[i] for i in [0,1,2,3,4]]==[C.generator(a) for a in ['e','f','x','u','t']]
assert basis[8]==C.generator('t')*C.generator('u')

products=[[[(k,Fraction(int(c.numerator),int(c.denominator))) for k,c in enumerate(cb.coefficients(a*b)) if c!=scalar(0)] for b in basis] for a in basis]
pairs=list(combinations_with_replacement(range(10),2)); lookup={v:i for i,v in enumerate(pairs)}
def terms(pair):
    a,b=pair
    return [(a,b)] if a==b else [(a,b),(b,a)]
table=[]
for left in pairs:
    plane=[]
    for right in pairs:
        coefficients={}
        for a,b in terms(left):
            for c,d in terms(right):
                for p,r in products[a][c]:
                    for q,s in products[b][d]:
                        coefficients[p,q]=coefficients.get((p,q),0)+r*s
        assert all(coefficients.get((p,q),0)==coefficients.get((q,p),0) for p,q in pairs)
        plane.append([scalar(Fraction(coefficients.get((p,q),0)).numerator,Fraction(coefficients.get((p,q),0)).denominator) for p,q in pairs])
    table.append(plane)
A=qpa.StructureConstantsAlgebra(field,table)


# Construct the presentation from seven natural invariant arrows. Each linear
# dependence, coefficient solve and quotient calculation is performed by QPA.
vertices=['ee','m','ff']
arrows=[('ee','ee','a'),('ee','m','u'),('m','ee','t'),('m','m','b'),('m','ff','v'),('ff','m','w'),('m','m','c')]
paths=qpa.PathAlgebra(field,qpa.Quiver(vertices,arrows))
vector_algebra=qpa.PathAlgebra(field,qpa.Quiver(['V'],[]))
ambient=vector_algebra.module_from_integer_matrices([55],[])
images={name:A.basis_elements[lookup[pair]] for name,pair in zip(vertices+['a','u','t','b','v','w','c'],[(0,0),(0,1),(1,1),(0,2),(0,3),(0,4),(1,2),(1,3),(1,4),(0,8)])}
path_basis=[paths.generator(v) for v in vertices]
value_basis=[images[v] for v in vertices]
ends=vertices.copy(); relations=[]
index=0
while index < len(path_basis):
    for source,target,name in arrows:
        if ends[index]!=source:continue
        candidate=path_basis[index]*paths.generator(name)
        value=value_basis[index]*images[name]
        source_module=vector_algebra.module_from_integer_matrices([len(value_basis)],[])
        linear=source_module.homomorphism_to(ambient,[[x.coordinates for x in value_basis]])
        preimage=linear.preimage_representative(ambient.element([value.coordinates]))
        if preimage is None:
            path_basis.append(candidate); value_basis.append(value); ends.append(target)
        else:
            relation=candidate
            for coefficient,basis_path in zip(preimage.basis_coefficients,path_basis):
                if not coefficient.is_zero:relation=relation-basis_path.scale_left(coefficient)
            relations.append(relation)
    index+=1


assert len(path_basis)==55
Q=paths.quotient(relations)

assert Q.dimension()=='55'

ps=Q.indecomposable_projectives()
assert [p.dimension_vector for p in ps]==[[10,8,3],[8,12,4],[3,4,3]]
simple=Q.simple_modules()[2]
resolution=simple.projective_resolution()
projective_descriptions=[resolution.object(n).projective_description() for n in range(4)]
projective_dimensions=[resolution.object(n).dimension for n in range(4)]
assert projective_descriptions==[[3],[2],[2,2],[2,2,2,3]]
assert projective_dimensions==[10,24,48,82]
# The engine builds the minimal resolution, so the multiplicity of P_ff
# computes Ext to the ff-simple without an additional cohomology algorithm.
ext_dimensions=[description.count(3) for description in projective_descriptions]
assert ext_dimensions==[1,0,0,1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',type=Path,required=True)
args=parser.parse_args()
certificate={
    'date':datetime.now().astimezone().isoformat(), 'agent':'/root',
    'engine':'Python QPA', 'qpa_version':version('qpa-rust'),
    'python_version':platform.python_version(), 'field':'Q',
    'conventions':'QPA right modules; traversal-order paths; vertices ee, m, ff',
    'dimension':55, 'vertices':vertices, 'arrows':arrows,
    'relations':[str(r) for r in relations],
    'invariant_basis':[[str(basis[a]),str(basis[b])] for a,b in pairs],
    'generator_images':{name:[str(Fraction(int(v.numerator),int(v.denominator)))
                              for v in image.coordinates]
                        for name,image in images.items()},
    'path_basis':[str(p) for p in path_basis],
    'cartan':[p.dimension_vector for p in ps],
    'projective_descriptions':projective_descriptions,
    'projective_dimensions':projective_dimensions,
    'simple_self_ext_dimensions_degrees_0_to_3':ext_dimensions,
}
args.output.parent.mkdir(parents=True,exist_ok=True)
args.output.write_text(json.dumps(certificate,indent=2)+'\n')
print(json.dumps({'dimension':55, 'projective_dimensions':projective_dimensions,
                  'self_ext_dimensions_degrees_0_to_3':ext_dimensions}))
