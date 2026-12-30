"""Exact finite obstructions for proper corners of the 116-dimensional skew seed.

Python QPA computes bases, all rational spans, presentations, resolutions and
injectives. Host arithmetic forms the explicit tensor/skew product from QPA's
certified ten-dimensional seed multiplication. This is a closed calculation
for the stated corners, not a search for arbitrary ARC counterexamples.
"""
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from datetime import datetime
from hashlib import sha256
from importlib.metadata import version
import argparse
import itertools
import json
import platform
import time
import qpa
import sympy

parser=argparse.ArgumentParser()
parser.add_argument('--output',type=Path)
parser.add_argument('--verify',type=Path)
args=parser.parse_args()
if bool(args.output)==bool(args.verify):parser.error('choose exactly one of --output and --verify')
start=time.monotonic()
def report(*msg):print(round(time.monotonic()-start,2),*msg,flush=True)
k=qpa.Field.rational()
def sc(z):
    z=Fraction(z)
    return k.element(z.numerator,z.denominator)
def rat(z):return Fraction(int(z.numerator),int(z.denominator))
lin=qpa.PathAlgebra(k,qpa.Quiver(['V'],[]))
spaces={}
def space(n):
    if n not in spaces:spaces[n]=lin.module_from_integer_matrices([n],[])
    return spaces[n]
def linear(rows,n):
    assert rows
    return space(len(rows)).homomorphism_to(space(n),[[[sc(z) for z in row] for row in rows]])
def preimage(f,row,n):
    pre=f.preimage_representative(space(n).element([[sc(z) for z in row]]))
    return None if pre is None else [rat(z) for z in pre.basis_coefficients]

p=qpa.PathAlgebra(k,qpa.Quiver(['e','f'],[('e','e','x'),('e','f','u'),('f','e','t')]))
x,u,t=[p.generator(a) for a in ['x','u','t']]
small=p.quotient([x*x,u*t*u-(x*u).scale_left(sc(3)),t*u*t-(t*x).scale_left(sc(6))])
cb=small.canonical_basis_object();bv=cb.basis_vectors
assert len(bv)==10
def walk(path):return [a.name for a in path.walk_or_vertex()]
degrees=[sum(n in ['x','t'] for n in walk(b.representative.terms[0][0])) for b in bv]
weights=[(-1)**n for n in degrees]
table=[[{z:rat(c) for z,c in enumerate(cb.coefficients(a*b)) if not c.is_zero} for b in bv] for a in bv]
assert all(weights[i]*weights[j]==weights[z]
           for i,j in itertools.product(range(10),repeat=2) for z in table[i][j])
labels=[(i,j,g) for i,j,g in itertools.product(range(10),range(10),range(2))]
assert len(labels)==200
assert bv[0]==small.generator('e') and bv[1]==small.generator('f')
def mul(a,b):
    out={}
    for (i,j,g),r in a.items():
        for (u,v,h),s in b.items():
            if g:u,v=v,u
            for z,c in table[i][u].items():
                for zz,cc in table[j][v].items():
                    key=(z,zz,g^h)
                    out[key]=out.get(key,0)+r*s*c*cc
    return {key:c for key,c in out.items() if c}
half=Fraction(1,2)
ids=[{(0,0,0):half,(0,0,1):half},
     {(0,0,0):half,(0,0,1):-half},
     {(0,1,0):Fraction(1)},
     {(1,1,0):half,(1,1,1):half},
     {(1,1,0):half,(1,1,1):-half}]
for e in ids:assert mul(e,e)==e
orbits=defaultdict(list)
for key in labels:orbits[tuple(sorted(key[:2]))].append(key)

class Corner:
    def __init__(self,i,j):
        self.i=i;self.j=j;self.basis=[];self.parts={};self.rad=[]
        for orbit,keys in orbits.items():
            rows=[];selected=[];f=None
            for key in keys:
                v=mul(mul(ids[i],{key:Fraction(1)}),ids[j])
                if not v:continue
                assert set(v)<=set(keys)
                row=[v.get(key,0) for key in keys]
                if not rows or preimage(f,row,len(keys)) is None:
                    rows.append(row);selected.append(v);f=linear(rows,len(keys))
            if rows:
                offset=len(self.basis)
                self.parts[orbit]=(keys,f,offset,len(rows))
                self.basis.extend(selected)
                if max(orbit)>=2:self.rad.extend(range(offset,offset+len(rows)))
        self.dim=len(self.basis)
    def coords(self,v):
        out=[Fraction(0)]*self.dim
        pieces=defaultdict(dict)
        for key,c in v.items():pieces[tuple(sorted(key[:2]))][key]=c
        for orbit,part in pieces.items():
            keys,f,offset,size=self.parts[orbit]
            coeff=preimage(f,[part.get(key,0) for key in keys],len(keys))
            assert coeff is not None
            out[offset:offset+size]=coeff
        return out

corners={(i,j):Corner(i,j) for i,j in itertools.product(range(5),repeat=2)}
cartan=[[corners[i,j].dim for j in range(5)] for i in range(5)]
report('basic skew Cartan',cartan)
assert cartan==[[10,6,8,3,1],[6,10,8,1,3],[8,8,12,4,4],[3,1,4,3,1],[1,3,4,1,3]]


def make_corner(retained):
    chosen=[]
    for i,j in itertools.product(retained,repeat=2):
        corner=corners[i,j]
        square=[]
        for mid in retained:
            left=corners[i,mid];right=corners[mid,j]
            for ii,jj in itertools.product(left.rad,right.rad):
                value=mul(left.basis[ii],right.basis[jj])
                if value:square.append(corner.coords(value))
        span=[] if not square else [[rat(c) for c in row] for row in linear(square,corner.dim).image_inclusion().vertex_matrices[0]]
        f=linear(span,corner.dim) if span else None
        for n in corner.rad:
            row=[int(m==n) for m in range(corner.dim)]
            if not span or preimage(f,row,corner.dim) is None:
                chosen.append((i,j,n,corner.basis[n]))
                span.append(row);f=linear(span,corner.dim)
    vertices=[f'v{i}' for i in retained]
    arrows=[(f'v{i}',f'v{j}',f'a{n}') for n,(i,j,b,v) in enumerate(chosen)]
    paths=qpa.PathAlgebra(k,qpa.Quiver(vertices,arrows))
    path_basis=[paths.generator(v) for v in vertices]
    value_basis=[ids[i] for i in retained]
    ends=[(i,i) for i in retained]
    span_by_corner=defaultdict(list)
    for number,i in enumerate(retained):span_by_corner[i,i].append(number)
    span_maps={}
    def update_span(i,j):
        inds=span_by_corner[i,j]
        span_maps[i,j]=linear([corners[i,j].coords(value_basis[n]) for n in inds],corners[i,j].dim)
    for i in retained:update_span(i,i)
    relations=[];index=0
    while index<len(path_basis):
        i,mid=ends[index]
        for n,(src,j,b,arrowval) in enumerate(chosen):
            if src!=mid:continue
            cand=path_basis[index]*paths.generator(f'a{n}')
            value=mul(value_basis[index],arrowval)
            coeff=preimage(span_maps[i,j],corners[i,j].coords(value),corners[i,j].dim) if (i,j) in span_maps else ([] if not value else None)
            if coeff is None:
                newindex=len(path_basis)
                path_basis.append(cand);value_basis.append(value);ends.append((i,j))
                span_by_corner[i,j].append(newindex);update_span(i,j)
            else:
                rel=cand
                for c,n0 in zip(coeff,span_by_corner[i,j]):
                    if c:rel-=path_basis[n0].scale_left(sc(c))
                relations.append(rel)
        index+=1
    expected_dim=sum(cartan[i][j] for i in retained for j in retained)
    assert len(path_basis)==expected_dim
    a=paths.quotient(relations)
    assert a.dimension()==str(expected_dim)
    projectives=a.indecomposable_projectives()
    assert [p.dimension_vector for p in projectives]==[[cartan[i][j] for j in retained] for i in retained]
    def encoded(poly):
        return [[walk(path),str(coefficient)] for path,coefficient in poly.terms]
    record={'retained':list(retained),'dimension':expected_dim,'vertices':vertices,'arrows':arrows,
            'relations':[encoded(z) for z in relations],
            'cartan':[m.dimension_vector for m in projectives],
            'arrow_images':[[[list(key),str(c)] for key,c in value.items()] for i,j,n,value in chosen]}
    return a,record

trace=[]
for i in range(5):
    row=[]
    for j in range(5):
        total=0
        for value in corners[i,j].basis:
            eigenvalues={weights[u]*weights[v] for u,v,g in value}
            assert len(eigenvalues)==1
            total+=eigenvalues.pop()
        row.append(total)
    trace.append(row)
assert trace==[[2,-2,0,1,-1],[-2,2,0,-1,1],[0,0,0,0,0],[1,-1,0,1,-1],[-1,1,0,-1,1]]
report('weighted trace matrix',trace)
checks={'full_seed_dimension':sum(map(sum,cartan)),'cartan':cartan,'twisted_trace':trace,
        'character_factorizations':[],'self_extension_corners':[]}
# Eight proper corners containing p and omitting q. The displayed vertex
# combination has weighted trace equal to the p-character on that corner.
for size in range(4):
    for optional in itertools.combinations([0,1,2],size):
        retained=tuple(sorted((*optional,3)))
        coefficients={3:2,0:-1} if 0 in retained else ({3:2,1:1} if 1 in retained else {3:1})
        values=[sum(c*trace[i][j] for i,c in coefficients.items()) for j in retained]
        assert values==[int(j==3) for j in retained]
        checks['character_factorizations'].append({'retained':retained,'vertex_coefficients':coefficients,'values':values})
# If m is absent, the p-loop already gives a first self-extension.
for optional in [(),(0,),(1,),(0,1)]:
    retained=tuple(sorted((*optional,3,4)))
    algebra,record=make_corner(retained)
    index=retained.index(3);resolution=algebra.simple_modules()[index].projective_resolution()
    betti=[resolution.object(n).top().dimension_vector for n in range(2)]
    assert betti[1][index]>0
    record.update({'first_checked_self_extension':1,'betti':betti,'self_extension_dimension':betti[1][index]})
    checks['self_extension_corners'].append(record)
    report('self-extension corner',retained,record['dimension'],'degree',1,'dimension',betti[1][index])
# The three remaining proper corners retain m,p,q. Only the two 70-dimensional
# cases and the 36-dimensional case remain after the preceding partition.
for retained,first in [((2,3,4),3),((0,2,3,4),3),((1,2,3,4),5)]:
    algebra,record=make_corner(retained)
    index=retained.index(3);resolution=algebra.simple_modules()[index].projective_resolution()
    betti=[resolution.object(n).top().dimension_vector for n in range(first+1)]
    assert all(betti[n][index]==0 for n in range(1,first))
    assert betti[first][index]==1
    record.update({'first_checked_self_extension':first,'betti':betti,'self_extension_dimension':1})
    checks['self_extension_corners'].append(record)
    report('self-extension corner',retained,record['dimension'],'degree',first,'dimension',1)
assert len(checks['character_factorizations'])+len(checks['self_extension_corners'])==15
# The retained 95-dimensional seed illustrates that the trace obstruction is
# not merely a failure of finite injective dimension. Check both orientations.
algebra,record=make_corner((0,1,2,3))
record['injective_resolutions']=[]
for side,aa in [('right',algebra),('left',algebra.opposite())]:
    records=[]
    for index,module in enumerate(aa.indecomposable_injectives()):
        resolution=module.projective_resolution();betti=[]
        for degree in range(6):
            obj=resolution.object(degree);betti.append(obj.top().dimension_vector)
            if obj.dimension==0:break
        assert obj.dimension==0
        assert degree-1 in [0,2,4]
        records.append({'vertex':index,'projective_dimension':degree-1,'betti':betti})
    record['injective_resolutions'].append({'side':side,'modules':records})
    report('95-dimensional seed',side,'injective projective dimensions',[z['projective_dimension'] for z in records])
checks['gorenstein_corner']=record
# A scalar twist on C scales x,t by s and fixes u. The tensor-square twist
# descends to the skew seed. Compute its trace polynomial on the same bases.
s=sympy.Symbol('s')
polynomial_trace=[]
for i in range(4):
    row=[]
    for j in range(4):
        value=0
        for vector in corners[i,j].basis:
            exponents={degrees[u]+degrees[v] for u,v,g in vector}
            assert len(exponents)==1
            value+=s**exponents.pop()
        row.append(sympy.expand(value))
    polynomial_trace.append(row)
twisted=sympy.Matrix(polynomial_trace)
determinant=sympy.factor(twisted.det())
assert determinant==(s+1)**6*(s*s+1)**2
generic=sympy.Matrix([[-s**3/((s+1)**2*(s*s+1)),
                      s*s*(s*s+s+1)/((s+1)**2*(s*s+1)),
                      -s/(s+1),1]])
target=sympy.Matrix([[0,0,0,1]])
assert (generic*twisted-target).applyfunc(sympy.simplify)==sympy.zeros(1,4)
assert sympy.Matrix([[-1,0,0,2]])*twisted.subs(s,-1)==target
quartic=sympy.Matrix([[s,0,-1-s,2]])
assert all(sympy.rem(sympy.expand(value),s*s+1,s)==0 for value in quartic*twisted-target)
checks['scalar_twists_95']={'trace_matrix':[[str(value) for value in row] for row in polynomial_trace],
                           'determinant':str(determinant),
                           'generic_factor':[str(value) for value in generic],
                           'factor_at_minus_one':[-1,0,0,2],
                           'factor_when_s_squared_is_minus_one':[str(value) for value in quartic]}
report('95-dimensional seed scalar twists',determinant,'character factors also at every singular value')
# JSON-normalize tuple and integer dictionary keys before comparison.
checks=json.loads(json.dumps(checks))
if args.verify:
    saved=json.loads(args.verify.read_text())
    assert saved['checks']==checks,'finite certificate differs from the exact reconstruction'
    report('verified',args.verify)
else:
    output={'metadata':{'created':datetime.now().astimezone().isoformat(timespec='seconds'),
                        'agent':'/root','field':'Q','q':2,'qpa_version':version('qpa-rust'),
                        'python':platform.python_version(),'sympy_version':sympy.__version__,
                        'elapsed_seconds':time.monotonic()-start},
            'checks':checks}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(output,indent=2)+'\n')
    report('wrote',args.output,'bytes',args.output.stat().st_size,'sha256',sha256(args.output.read_bytes()).hexdigest())
