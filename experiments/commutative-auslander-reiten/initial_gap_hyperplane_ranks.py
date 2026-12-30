"""Certify the missing quadratic-image rank for every hyperplane in Hom(C,B)_1.

QPA constructs B over Q and extracts its multiplication tensor. SymPy then
checks four scalar polynomial minor ideals over Q(a), one for each
projective chart. This is not an all-degree Ext computation or a specialization
of the transcendental input module.
"""
import argparse
from importlib.metadata import version
import itertools
import json
from pathlib import Path
import time

import qpa
import sympy as s
from sympy.polys.matrices import DomainMatrix

parser=argparse.ArgumentParser(description=__doc__)
mode=parser.add_mutually_exclusive_group(required=True)
mode.add_argument('--generate',type=Path)
mode.add_argument('--verify',type=Path)
args=parser.parse_args()
start=time.monotonic()
def report(stage,**kw):
    print(json.dumps({'stage':stage,'seconds':round(time.monotonic()-start,3),**kw}),flush=True)

field=qpa.Field.rational()
P=qpa.PathAlgebra(field,qpa.Quiver(['p'],[('p','p',n) for n in ['v','x','y','z']]))
v,x,y,z=ar=[P.generator(n) for n in ['v','x','y','z']]
relations=[v*v,z*z,x*y,v*x+(x*z).scale_left(field.element(2)),v*y+y*z,v*x+y*y,v*y-x*x]
relations += [ar[j]*ar[i]-ar[i]*ar[j] for i in range(4) for j in range(i+1,4)]
B=P.quotient(relations)
assert B.dimension()=='8'
v,x,y,z=ar=[B.generator(n) for n in ['v','x','y','z']]
regular=B.indecomposable_projectives()[0]
generator=regular.minimal_generating_set()[0]
linear=qpa.PathAlgebra(field,qpa.Quiver(['k'],[]))
V3=linear.module_from_matrices([3],[])
V8=linear.module_from_matrices([8],[])
socle_basis=V3.homomorphism_to(V8,[[generator.act_by(b).basis_coefficients for b in [v*x,v*y,v*z]]])
assert socle_basis.is_injective
multiplication=[]
for b in ar:
    row=[]
    for c in ar:
        value=socle_basis.preimage_representative(V8.element([generator.act_by(b*c).basis_coefficients]))
        assert value is not None
        row.append([s.Rational(str(co)) for co in value.basis_coefficients])
    multiplication.append(row)
report('native_multiplication',dimension=8,engine=version('qpa-rust'))

a,h0,h1,h2=s.symbols('a h0 h1 h2')
parameters=[h0,h1,h2]
coefficient_field=s.QQ.frac_field(a)
# Coefficients in the order v,x,y,z of the four established dual rows.
phi=[[[0,6,0,0],[0,0,0,0],[1,0,0,-5]],
     [[0,-2,0,0],[0,0,1,0],[0,0,0,0]],
     [[0,0,228,0],[21+24*a,0,0,-3*(21+24*a)],[0,7*(5-16*a),0,0]],
     [[-6,0,0,0],[0,2*(a+4),0,0],[0,0,2-a,0]]]
charts=[]
for omitted in range(4):
    indices=[j for j in range(4) if j!=omitted]
    rows=[[[phi[ii][j][b]+h*phi[omitted][j][b] for b in range(4)] for j in range(3)]
          for ii,h in zip(indices,parameters)]
    products=[[[[s.expand(sum(row[j][c]*multiplication[b][c][d] for c in range(4)))
                  for d in range(3)] for j in range(3)] for b in range(4)] for row in rows]
    # The columns are the twelve products b*phi, regarded as maps V -> D.
    image=s.Matrix([[products[i][b][j][d] for i in range(3) for b in range(4)]
                    for j in range(3) for d in range(3)])
    # On C_1 one may eliminate the v*u_j via the presentation; x,y,z give a basis.
    stack=s.Matrix([[products[i][b][j][d] for j in range(3) for b in [1,2,3]]
                    for i in range(3) for d in range(3)])
    if omitted==1:
        # The supplied rank-nine residual really occurs. Check this finite
        # calibration natively; it makes no all-degree claim at a=1.
        substitution={a:1,h0:0,h1:0,h2:0}
        V9=linear.module_from_matrices([9],[])
        V12=linear.module_from_matrices([12],[])
        def native_entries(matrix):
            return [[field.element(int(v.p),int(v.q)) for v in row]
                    for row in matrix.subs(substitution).tolist()]
        image_map=V9.homomorphism_to(V12,[native_entries(image)])
        stack_map=V9.homomorphism_to(V9,[native_entries(stack)])
        assert image_map.image_module().dimension==9
        assert stack_map.is_isomorphism
        report('native_rank_nine_calibration',parameter='a=1',omitted=2)
    minors=[]
    nonzero=0
    unique={}
    for columns in itertools.combinations(range(12),9):
        determinant=DomainMatrix.from_Matrix(image[:,columns]).det().as_expr()
        if determinant==0:
            continue
        nonzero+=1
        polynomial=s.Poly(determinant,*parameters,domain=coefficient_field).monic().as_expr()
        key=str(polynomial)
        if key not in unique:
            unique[key]=list(columns)
            minors.append(polynomial)
    report('chart_minors',omitted=omitted+1,nonzero=nonzero,distinct=len(minors))
    basis=s.groebner(minors,*parameters,domain=coefficient_field)
    stack_det=s.factor(DomainMatrix.from_Matrix(stack).det().as_expr())
    assert stack_det!=0
    remainder=s.factor(basis.reduce(stack_det)[1])
    report('chart_remainder',omitted=omitted+1,basis=[str(v) for v in basis],stack_remainder=str(remainder))
    if remainder!=0:
        raise AssertionError(f'stack determinant not in the minor ideal in chart {omitted+1}')
    charts.append({'omitted_phi':omitted+1,'basis_phi':[i+1 for i in indices],
                   'image_matrix':[[str(v) for v in row] for row in image.tolist()],
                   'distinct_minors':[{'columns':unique[str(poly)],'monic_polynomial':str(poly)} for poly in minors],
                   'nonzero_minor_count':nonzero,'groebner_basis':[str(v) for v in basis],
                   'stack_remainder':str(remainder),
                   'stack_determinant':str(stack_det)})
    report('chart_implication',omitted=omitted+1)

result={'schema':'initial-gap-hyperplane-ranks-v1','engine':version('qpa-rust'),
        'sympy_version':s.__version__,'native_field':'Q','polynomial_field':'Q(a)',
        'parameter_status':'a transcendental; h0,h1,h2 unrestricted over field extensions',
        'basis_B1':['v','x','y','z'],'basis_B2':['vx','vy','vz'],
        'multiplication_tensor':[[[str(v) for v in entry] for entry in row] for row in multiplication],
        'dual_rows':[[[str(v) for v in entry] for entry in row] for row in phi],
        'charts':charts,'conclusion':'If the stacked evaluation has rank 9, B1 times the hyperplane spans Hom(V,D) of dimension 9'}
if args.verify:
    expected=json.loads(args.verify.read_text())
    for key in result:
        if key not in ['engine','sympy_version'] and result[key]!=expected.get(key):
            raise AssertionError('certificate mismatch: '+key)
    if set(result)!=set(expected):
        raise AssertionError('certificate key mismatch')
    report('verified',charts=4)
else:
    args.generate.parent.mkdir(parents=True,exist_ok=True)
    args.generate.write_text(json.dumps(result,indent=2)+'\n')
    report('saved',path=str(args.generate),charts=4)
