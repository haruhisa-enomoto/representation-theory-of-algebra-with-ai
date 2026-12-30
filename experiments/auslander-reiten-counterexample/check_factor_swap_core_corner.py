"""Certify the 190-dimensional factor-swap core corner and an 18-dimensional module.

QPA computes the T20 multiplication table, every span and coordinate, the
corner presentation, and the module calculations. Host arithmetic encodes
tensor and skew-group products. The final ARC algebra is not constructed.
The optional degree bound describes only a finite self-Ext calculation.
With --full-basic, retain all five vertices and induce the previously
certified mixed coefficient row; the two input certificates are recorded.
"""
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import argparse
import itertools
import json
import time
from datetime import datetime
from importlib.metadata import version
import platform
from hashlib import sha256
import qpa

parser=argparse.ArgumentParser()
parser.add_argument('--output',type=Path,required=True)
parser.add_argument('--degrees',type=int,default=6)
parser.add_argument('--full-basic',action='store_true',help='Keep the deleted character and construct the induced mixed coefficient row.')
parser.add_argument('--core-input',type=Path,default=Path('data/auslander-reiten-counterexample/tensor-first-core.json'))
parser.add_argument('--coefficient-input',type=Path,default=Path('data/auslander-reiten-counterexample/periodic-quotient-arc.json'))
args=parser.parse_args()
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

p=qpa.PathAlgebra(k,qpa.Quiver(['e','f'],[('e','e','x'),('e','f','u'),('f','e','t'),('e','e','w')]))
x,u,t,w=[p.generator(a) for a in ['x','u','t','w']]
small=p.quotient([x*x,w*w,w*x+(x*w).scale_left(sc(2)),
                 u*t*u-(x*u).scale_left(sc(3)),t*u*t-(t*x).scale_left(sc(6)),
                 u*t*w+(w*u*t).scale_left(sc(2))+(x*w).scale_left(sc(6))])
cb=small.canonical_basis_object();bv=cb.basis_vectors
assert len(bv)==20
def walk(path):return [a.name for a in path.walk_or_vertex()]
degrees=[walk(b.representative.terms[0][0]).count('w') for b in bv]
table=[[{z:rat(c) for z,c in enumerate(cb.coefficients(a*b)) if not c.is_zero} for b in bv] for a in bv]
labels=[(i,j,g) for i,j,g in itertools.product(range(20),range(20),range(2)) if degrees[i]==degrees[j]]
assert len(labels)==400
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
assert cartan==[[20,12,16,6,2],[12,20,16,2,6],[16,16,24,8,8],[6,2,8,6,2],[2,6,8,2,6]]

retained=list(range(5 if args.full_basic else 4))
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
report('corner arrows',[(i,j,n) for i,j,n,v in chosen])
vertices=[f'v{i}' for i in retained]
arrows=[(vertices[i],vertices[j],f'a{n}') for n,(i,j,b,v) in enumerate(chosen)]
paths=qpa.PathAlgebra(k,qpa.Quiver(vertices,arrows))
path_basis=[paths.generator(v) for v in vertices]
value_basis=ids[:len(retained)].copy()
ends=[(i,i) for i in retained]
span_by_corner=defaultdict(list)
for i in retained:span_by_corner[i,i].append(i)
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
expected_dim=232 if args.full_basic else 190
assert len(path_basis)==expected_dim
report('BFS presentation',len(path_basis),len(relations))
a=paths.quotient(relations)
assert a.dimension()==str(expected_dim)
projectives=a.indecomposable_projectives()
assert [p.dimension_vector for p in projectives]==[row[:len(retained)] for row in cartan[:len(retained)]]
report('QPA quotient',a.dimension(),[p.dimension for p in projectives])

if args.full_basic:
    import re
    data=json.loads(args.core_input.read_text())
    ep=qpa.PathAlgebra(k,qpa.Quiver(data['vertices'],[tuple(arr) for arr in data['arrows']]))
    def parse(expression):
        value=ep.zero()
        for coeff,word in re.findall(r'\((-?\d+)\)\*([A-Za-z0-9_*^]+)',expression):
            term=None
            for factor in word.split('*'):
                name,_,exponent=factor.partition('^')
                for _ in range(int(exponent or '1')):term=ep.generator(name) if term is None else term*ep.generator(name)
            value+=term.scale_left(sc(int(coeff)))
        return value
    e=ep.quotient([parse(r) for r in data['relations']])
    rec=json.loads(args.coefficient_input.read_text())['rows'][1]
    dims=rec['dimension_vector'];acts=[]
    for (src,tgt,name),entries in zip(data['arrows'],rec['arrow_actions'],strict=True):
        rows=[[sc(0) for _ in range(dims[data['vertices'].index(tgt)])] for _ in range(dims[data['vertices'].index(src)])]
        for i,j,z in entries:rows[i][j]=sc(z)
        acts.append((name,rows))
    g=qpa.QuiverAlgebra.from_quotient_algebra(e).right_module_over_path_algebra_with_dimensions(dims,acts)
    assert g is not None and g.dimension==60
    # Every recorded basis image is a single pure tensor.
    tensor_elements={}
    for expr,entries in zip(data['normal_basis'],data['basis_image_sparse_coordinates'],strict=True):
        assert len(entries)==1
        label,coeff=entries[0]
        tensor_elements[label//20,label%20]=e.element(parse(expr)).scale_left(sc(1/Fraction(coeff)))
    gbasis=[[v for v in g.basis_elements() if v.support_vertices==[i+1]] for i in range(4)]
    induced_basis=[]
    for vertex in retained:
        if vertex==2:
            induced_basis.append([(v,g.zero_element()) for v in gbasis[1]]+[(g.zero_element(),v) for v in gbasis[2]])
        else:
            original=0 if vertex<2 else 3
            sign=1 if vertex in [0,3] else -1
            induced_basis.append([(v,v.scale_right(sc(sign))) for v in gbasis[original]])
    gm_dims=[len(vs) for vs in induced_basis]
    gm_acts=[]
    for n,(i,j,b,arrowval) in enumerate(chosen):
        rows=[]
        for vectors in induced_basis[i]:
            out=[g.zero_element(),g.zero_element()]
            for parity,vector in enumerate(vectors):
                if vector.is_zero:continue
                for (s,t,flip),coeff in arrowval.items():
                    pair=(t,s) if parity else (s,t)
                    out[parity^flip]+=vector.act_by_quotient_element(tensor_elements[pair]).scale_right(sc(coeff))
            if j==2:
                assert out[0].is_zero or out[0].support_vertices==[2]
                assert out[1].is_zero or out[1].support_vertices==[3]
                row=out[0].external_representation[1]+out[1].external_representation[2]
            else:
                original=0 if j<2 else 3
                sign=1 if j in [0,3] else -1
                assert out[1]==out[0].scale_right(sc(sign))
                row=out[0].external_representation[original]
            rows.append(row)
        gm_acts.append((f'a{n}',rows))
    gm=qpa.QuiverAlgebra.from_quotient_algebra(a).right_module_over_path_algebra_with_dimensions(gm_dims,gm_acts)
    assert gm is not None and gm.dimension_vector==[16,16,30,14,14]
    report('G_m',gm.dimension_vector,'top',gm.top().dimension_vector,'socle',gm.socle().dimension_vector)
    certificate={
        'field':'Q','vertices':vertices,'arrows':arrows,
        'relations':[[[walk(path),str(rat(c))] for path,c in r.terms] for r in relations],
        'cartan':cartan,'dimension':expected_dim,
        'arrow_images':[[[list(key),str(c)] for key,c in v.items()] for _,_,_,v in chosen],
        'path_basis':[walk(v.terms[0][0]) for v in path_basis],
        'gm_dimension_vector':gm_dims,
        'gm_arrow_matrices':[(name,[[str(rat(c)) for c in row] for row in rows]) for name,rows in gm_acts],
        'gm_top':gm.top().dimension_vector,'gm_socle':gm.socle().dimension_vector,
    }
    certificate['path_basis_images']=[[[list(key),str(c)] for key,c in v.items()] for v in value_basis]
    certificate.update({
        'date':datetime.now().astimezone().isoformat(),'agent':'/root',
        'backend':'Python QPA','qpa_version':version('qpa-rust'),'python_version':platform.python_version(),
        'conventions':'Right modules, traversal-order paths, ordinary factor swap.',
        'scope':'The 232-dimensional full basic skew core and the mixed coefficient row induced from the certified 60-dimensional row; no final bimodule matrices.',
        'final_arc_pair_materialized':False,
        'inputs':[{'path':str(p),'sha256':sha256(p.read_bytes()).hexdigest()} for p in [args.core_input,args.coefficient_input]],
        'elapsed_seconds':time.monotonic()-start,
    })
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(certificate,indent=2)+'\n')
    report('done',str(args.output))
    raise SystemExit


# Jr=q (E semidirect C2) h, a right E'-module of dimension eighteen.
dimvec=[corners[4,j].dim for j in retained]
arrow_matrices=[]
for n,(i,j,b,arrowval) in enumerate(chosen):
    rows=[corners[4,j].coords(mul(v,arrowval)) for v in corners[4,i].basis]
    arrow_matrices.append((f'a{n}',[[sc(c) for c in row] for row in rows]))
qa=qpa.QuiverAlgebra.from_quotient_algebra(a)
jmod=qa.right_module_over_path_algebra_with_dimensions(dimvec,arrow_matrices)
assert jmod is not None and jmod.dimension==18
report('J module',jmod.dimension_vector,'top',jmod.top().dimension_vector,'socle',jmod.socle().dimension_vector)
certificate={
    'date':datetime.now().astimezone().isoformat(),'agent':'/root',
    'backend':'Python QPA','qpa_version':version('qpa-rust'),'python_version':platform.python_version(),
    'conventions':'Right modules, traversal-order paths, ordinary factor swap.',
    'scope':'The 190-dimensional core corner and its deleted-vertex module only; the final ARC pair is not materialized.',
    'final_arc_pair_materialized':False,
    'field':'Q','parameter':'2','vertices':vertices,'arrows':arrows,
    'relations':[[[walk(path),str(rat(c))] for path,c in r.terms] for r in relations],
    'basic_skew_cartan':cartan,'cartan':[row[:4] for row in cartan[:4]],'dimension':190,
    'arrow_images':[[[list(key),str(c)] for key,c in v.items()] for _,_,_,v in chosen],
    'path_basis':[walk(v.terms[0][0]) for v in path_basis],
    'path_basis_images':[[[list(key),str(c)] for key,c in v.items()] for v in value_basis],
    'idempotent_images':[[[list(key),str(c)] for key,c in v.items()] for v in ids[:4]],
    'tensor_factor_basis':[str(v) for v in bv],
    'border_relation_count':len(relations),

    'j_dimension_vector':dimvec,
    'j_arrow_matrices':[(name,[[str(rat(c)) for c in row] for row in rows]) for name,rows in arrow_matrices],
    'j_top':jmod.top().dimension_vector,'j_socle':jmod.socle().dimension_vector,
    'projective_socles':[p.socle().dimension_vector for p in projectives],
    'j_ext_self':[],
}
assert len(arrows)==13 and len(relations)==508
assert certificate['projective_socles']==[[int(i==j) for j in range(4)] for i in range(4)]
assert certificate['j_top']==certificate['j_socle']==[0,0,1,0]
assert not jmod.is_projective
args.output.parent.mkdir(parents=True,exist_ok=True)
def save():args.output.write_text(json.dumps(certificate,indent=2)+'\n')
save()
syz=jmod
for degree in range(1,args.degrees+1):
    ext=syz.ext1(jmod).dimension
    certificate['j_ext_self'].append(ext)
    report('Ext',degree,ext,'source syzygy dim',syz.dimension)
    save()
    if degree<args.degrees:syz=syz.first_syzygy()
if args.degrees==6:assert certificate['j_ext_self']==[0,0,1,0,0,0]
certificate['elapsed_seconds']=time.monotonic()-start
save()
report('done',str(args.output))
