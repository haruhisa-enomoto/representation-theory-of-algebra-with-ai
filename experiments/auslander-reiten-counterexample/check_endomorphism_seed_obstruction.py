"""Certify the obstruction for a 30-dimensional endomorphism seed over Q.

Construct B=End_C(P_e+P_f+Omega S_f+I_f) in QPA's row convention and
its 60-dimensional symmetric trivial extension. Verify the finite resolution
and evaluated-induction groups stated in the accompanying result. This does
not construct an ARC counterexample or assert an unrestricted Ext pattern.
"""
import argparse
from collections import defaultdict
from datetime import datetime
from fractions import Fraction
from importlib.metadata import version
from pathlib import Path
import itertools
import json
import platform
import sys
import time
import qpa

parser=argparse.ArgumentParser()
mode=parser.add_mutually_exclusive_group(required=True)
mode.add_argument('--output',type=Path)
mode.add_argument('--verify',type=Path)
args=parser.parse_args()
start=time.monotonic()
def log(*items):print(round(time.monotonic()-start,2),*items,flush=True)
k=qpa.Field.rational()

if args.verify is not None:
    # Check the saved finite objects directly, without reconstructing the
    # endomorphism algebra or searching for a presentation.
    record=json.loads(args.verify.read_text())
    assert record['field']=='Q' and record['parameter']=='2'
    def scalar(value):
        value=Fraction(value);return k.element(value.numerator,value.denominator)
    def load_algebra(data):
        paths=qpa.PathAlgebra(k,qpa.Quiver(data['vertices'],[tuple(a) for a in data['arrows']]))
        relations=[]
        for terms in data['relations']:
            relation=paths.zero()
            for word,co in terms:
                assert word
                term=paths.generator(word[0])
                for name in word[1:]:term=term*paths.generator(name)
                relation+=term.scale_left(scalar(co))
            relations.append(relation)
        algebra=paths.quotient(relations)
        assert algebra.dimension()==str(data['dimension'])
        assert [p.dimension_vector for p in algebra.indecomposable_projectives()]==data['cartan']
        return algebra
    def load_module(algebra,data):
        vertices=algebra.quiver.vertices
        arrows=algebra.quiver.arrows;dv=data['dimension_vector']
        actions=[(name,[[scalar(v) for v in row] for row in matrix])
                 for (src,dst,name),matrix in zip(arrows,data['arrow_matrices'],strict=True)
                 if dv[vertices.index(src)] and dv[vertices.index(dst)]]
        return qpa.QuiverAlgebra.from_quotient_algebra(algebra).right_module_over_path_algebra_with_dimensions(dv,actions)
    seed=load_algebra(record['seed']);core=load_algebra(record['extension'])
    x_seed=seed.simple_modules()[2]
    assert x_seed.first_syzygy().first_syzygy().dimension_vector==[0,0,0,1]
    g=load_module(seed,record['seed']['Omega4_X'])
    assert g.ext1(g).dimension==1
    for entry in record['extension']['distinguished_simples']:
        res=core.simple_modules()[entry['vertex_index']].projective_resolution()
        rows=[res.object(d).projective_description() for d in range(10)]
        assert rows==entry['projectives_0_to_9']
    y=load_module(core,record['coefficient']['cosyzygy_chain'][-1])
    x=core.simple_modules()[2]
    for entry in record['coefficient']['stable_Hom_from_X']:
        a=entry['degree'];m=y
        for _ in range(abs(a)):m=m.first_syzygy() if a<0 else m.injective_envelope().cokernel()
        assert m.dimension_vector==entry['target']['dimension_vector']
        hom=len(x.hom_basis_to(m));fact=len(x.hom_factoring_through_projectives_to(m))
        assert hom==entry['Hom_dimension'] and fact==entry['projective_factoring_dimension']
        assert hom-fact==int(a in [-1,0])
    log('saved presentations, syzygy self-Ext, core resolution prefixes and coefficient groups verified',str(args.verify))
    sys.exit(0)

p=qpa.PathAlgebra(k,qpa.Quiver(['e','f'],[('e','e','x'),('e','f','u'),('f','e','t')]))
x,u,t=[p.generator(a) for a in ['x','u','t']]
c=p.quotient([x*x,u*t*u-(x*u).scale_left(k.element(3)),t*u*t-(t*x).scale_left(k.element(6))])
ps=c.indecomposable_projectives();ins=c.indecomposable_injectives();sf=c.simple_modules()[1]
omega=sf.first_syzygy()
summands=ps+[omega,ins[1]]
log('summands',[(m.dimension_vector,m.top().dimension_vector,m.socle().dimension_vector) for m in summands])
assert all(not summands[i].isomorphic_to(summands[j]) for i in range(len(summands)) for j in range(i))
homdims=[[len(m.hom_basis_to(n)) for n in summands] for m in summands]
total=sum(map(sum,homdims));log('Hom matrix',homdims,'total',total)
result=qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(summands)
assert result is not None
a=result.quotient_algebra
assert a is not None and a.dimension()==str(total)
log('algebra',a.dimension(),'arrows',result.quiver.arrows,'incomplete relations',result.relations_may_be_incomplete)
assert not result.relations_may_be_incomplete
projectives=a.indecomposable_projectives()
log('Cartan',[m.dimension_vector for m in projectives])
hom_regular=[[len(s.hom_basis_to(p)) for p in projectives] for s in a.simple_modules()]
assert hom_regular==[[1,0,1,1],[0,0,0,0],[0,0,0,0],[0,1,0,0]]
def rat(c):return Fraction(int(c.numerator),int(c.denominator))
def sc(z):
    z=Fraction(z);return k.element(z.numerator,z.denominator)
b=a
bb=b.canonical_basis_object();bv=bb.basis_vectors
n=len(bv);vertices=result.quiver.vertices;nv=len(vertices)
assert n==30 and all(bv[i]==b.generator(v) for i,v in enumerate(vertices))
bends=[(vertices.index(v.representative.terms[0][0].source),vertices.index(v.representative.terms[0][0].target)) for v in bv]
ends=bends+[(j,i) for i,j in bends]
bt=[[{l:rat(c) for l,c in enumerate(bb.coefficients(x*y)) if not c.is_zero} for y in bv] for x in bv]
# Encode B+DB using the dual-action formula on QPA's exact multiplication
# table. Every subsequent product is evaluated in QPA's structure algebra.
table=[]
for i,j in itertools.product(range(2*n),repeat=2):
    if i<n and j<n:val=bt[i][j]
    elif i<n:val={n+l:bt[l][i][j-n] for l in range(n) if j-n in bt[l][i]}
    elif j<n:val={n+l:bt[j][l][i-n] for l in range(n) if i-n in bt[j][l]}
    else:val={}
    table.append(val)
structure=qpa.StructureConstantsAlgebra(k,[[[sc(table[2*n*i+j].get(l,0)) for l in range(2*n)] for j in range(2*n)] for i in range(2*n)])
assert structure.dimension==60
def multiply(x,y):
    xx=structure.element([sc(x.get(i,0)) for i in range(2*n)])
    yy=structure.element([sc(y.get(i,0)) for i in range(2*n)])
    return {i:rat(c) for i,c in enumerate((xx*yy).coordinates) if not c.is_zero}
lin=qpa.PathAlgebra(k,qpa.Quiver(['V'],[]));spaces={}
def space(n):
    if n not in spaces:spaces[n]=lin.module_from_integer_matrices([n],[])
    return spaces[n]
def linear(rows,n):return space(len(rows)).homomorphism_to(space(n),[[[sc(c) for c in row] for row in rows]])
def preimage(f,v,n):
    pre=f.preimage_representative(space(n).element([[sc(c) for c in v]]))
    return None if pre is None else [rat(c) for c in pre.basis_coefficients]
blocks={(i,j):[u for u,(s,t) in enumerate(ends) if (s,t)==(i,j)] for i,j in itertools.product(range(nv),repeat=2)}
chosen=[]
for (i,j),indices in blocks.items():
    rows=[]
    for u,v in itertools.product(range(nv,2*n),repeat=2):
        if ends[u][0]!=i or ends[v][1]!=j or ends[u][1]!=ends[v][0]:continue
        val=table[2*n*u+v]
        if val:rows.append([val.get(l,0) for l in indices])
    span=[] if not rows else [[rat(c) for c in row] for row in linear(rows,len(indices)).image_inclusion().vertex_matrices[0]]
    f=linear(span,len(indices)) if span else None
    for pos,u in enumerate(indices):
        if u<nv:continue
        row=[int(jj==pos) for jj in range(len(indices))]
        if not span or preimage(f,row,len(indices)) is None:
            chosen.append(u);span.append(row);f=linear(span,len(indices))
arrows=[(vertices[ends[u][0]],vertices[ends[u][1]],f'z{ii}') for ii,u in enumerate(chosen)]
log('minimal trivial arrows',arrows)
tp=qpa.PathAlgebra(k,qpa.Quiver(vertices,arrows))
pb=[tp.generator(v) for v in vertices];values=[{i:Fraction(1)} for i in range(nv)];pends=[(i,i) for i in range(nv)]
span_indices=defaultdict(list);maps={}
def update(i,j):
    inds=blocks[i,j];maps[i,j]=linear([[values[pos].get(u,0) for u in inds] for pos in span_indices[i,j]],len(inds))
for i in range(nv):span_indices[i,i].append(i);update(i,i)
rels=[];pos=0
while pos<len(pb):
    i,mid=pends[pos]
    for aa,u in enumerate(chosen):
        if ends[u][0]!=mid:continue
        j=ends[u][1];value=multiply(values[pos],{u:1});path=pb[pos]*tp.generator(f'z{aa}')
        coords=preimage(maps[i,j],[value.get(v,0) for v in blocks[i,j]],len(blocks[i,j])) if (i,j) in maps else ([] if not value else None)
        if coords is None:
            ni=len(pb);pb.append(path);values.append(value);pends.append((i,j));span_indices[i,j].append(ni);update(i,j)
        else:
            relation=path
            for c,old in zip(coords,span_indices[i,j]):
                if c:relation-=pb[old].scale_left(sc(c))
            rels.append(relation)
    pos+=1
assert len(pb)==2*n
ta=tp.quotient(rels)
assert ta.dimension()==str(2*n)
log('trivial quotient',ta.dimension(),'relations',len(rels),'Cartan',[p.dimension_vector for p in ta.indecomposable_projectives()])
assert arrows==[('v1','v1','z0'),('v1','v3','z1'),('v1','v4','z2'),('v2','v1','z3'),('v3','v2','z4'),('v4','v1','z5'),('v4','v2','z6')]
assert len(rels)==57
assert [p.dimension_vector for p in ta.indecomposable_projectives()]==[[8,4,4,4],[4,4,3,3],[4,3,4,2],[4,3,2,4]]
assert [p.socle().dimension_vector for p in ta.indecomposable_projectives()]==[[int(i==j) for j in range(4)] for i in range(4)]

def walk(path):return [v.name for v in path.walk_or_vertex()]
def relation_record(relations):
    return [[[walk(path),str(rat(co))] for path,co in rel.terms] for rel in relations]
def module_record(m):
    return {'dimension_vector':m.dimension_vector,'dimension':m.dimension,
            'arrow_matrices':[[[str(rat(v)) for v in row] for row in matrix] for matrix in m.arrow_matrices]}
certificate={
    'date':datetime.now().astimezone().isoformat(),'agent':'/root',
    'backend':'Python QPA','qpa_version':version('qpa-rust'),'python_version':platform.python_version(),
    'field':'Q','parameter':'2',
    'conventions':'Right modules; traversal-order paths; one-based projective labels; zero-based module indices.',
    'scope':'B30 injective dimensions, finite Ext through degree 12, E60 self-Ext through degree 9, and six specified evaluated-induction groups. No ARC counterexample.',
    'seed':{'dimension':30,'vertices':vertices,'arrows':result.quiver.arrows,
            'relations':relation_record(b.relations),'hom_dimensions':homdims,
            'summand_order':['P_e','P_f','Omega S_f','I_f'],
            'summand_matrices':[module_record(m) for m in summands],
            'cartan':[p.dimension_vector for p in projectives],
            'Hom_simples_to_projectives':hom_regular},
    'extension':{'dimension':60,'vertices':vertices,'arrows':arrows,
                 'relations':relation_record(rels),'path_basis':[walk(v.terms[0][0]) for v in pb],
                 'path_basis_images':[[[i,str(co)] for i,co in sorted(v.items())] for v in values],
                 'seed_basis':[str(v) for v in bv],
                 'arrow_basis_indices':chosen,
                 'cartan':[p.dimension_vector for p in ta.indecomposable_projectives()]},
}

# The bound four is certified by termination of every injective resolution
# dual: all injectives on either side have finite projective resolutions.
pd_rows={}
for side,algebra,expected in [('right',b,[0,2,4,0]),('left',b.opposite(),[0,0,2,4])]:
    values_pd=[]
    for injective in algebra.indecomposable_injectives():
        pd=injective.projective_dimension(4);values_pd.append(pd)
    assert values_pd==expected
    pd_rows[side]=values_pd
certificate['seed']['injective_projective_dimensions']=pd_rows

simple_b=b.simple_modules()[2];resolution=simple_b.projective_resolution()
omega_two=simple_b.first_syzygy().first_syzygy()
assert omega_two.dimension_vector==[0,0,0,1]
certificate['seed']['Omega2_X']=module_record(omega_two)
betti=[resolution.object(d).projective_description() for d in range(13)]
assert [r.count(3) for r in betti]==[1]+[0]*12
regular=[];syzygy=simple_b;syzygy_four=None
for d in range(1,13):
    regular.append([syzygy.ext1(p).dimension for p in projectives])
    if d==5:syzygy_four=syzygy
    syzygy=syzygy.first_syzygy()
assert regular==[[0,0,0,int(d==4)] for d in range(1,13)]
assert syzygy_four.dimension_vector==[2,1,1,1]
assert syzygy_four.ext1(syzygy_four).dimension==1
certificate['seed']['X_minimal_projectives_0_to_12']=betti
certificate['seed']['X_regular_Ext_1_to_12']=regular
certificate['seed']['Omega4_X']=module_record(syzygy_four)
certificate['seed']['Omega4_X_self_Ext1']=1

core_betti=[]
for i in [2,3]:
    res=ta.simple_modules()[i].projective_resolution()
    rows=[res.object(d).projective_description() for d in range(10)]
    assert [r.count(i+1) for r in rows]==[1]+[0]*8+[1]
    core_betti.append({'vertex_index':i,'projectives_0_to_9':rows,'self_Ext_0_to_9':[1]+[0]*8+[1]})
certificate['extension']['distinguished_simples']=core_betti
# Express the seed generators in the displayed trivial-extension path basis.
def into_t(element):
    out=ta.zero()
    vector={i:rat(z) for i,z in enumerate(bb.coefficients(element)) if not z.is_zero}
    for (i,j),indices in blocks.items():
        row=[vector.get(v,0) for v in indices]
        if not any(row):continue
        coeff=preimage(maps[i,j],row,len(indices));assert coeff is not None
        for co,pos in zip(coeff,span_indices[i,j]):
            if co:out+=ta.element(pb[pos]).scale_left(sc(co))
    return out
images={name:into_t(b.generator(name)) for name in vertices+[a[2] for a in result.quiver.arrows]}

def induce(d):
    projs=ta.indecomposable_projectives()
    src=qpa.MatrixModule.direct_sum([projs[i-1] for i in d.source.projective_description()])
    dst=qpa.MatrixModule.direct_sum([projs[i-1] for i in d.range.projective_description()])
    gens=[m.minimal_generating_set()[0] for m in dst.direct_sum_summands()]
    destins=dst.direct_sum_inclusions();ans=src.zero_map_to(dst)
    matrix=d.projective_matrix()
    for j,proj in enumerate(src.direct_sum_projections()):
        val=dst.zero_element()
        for i,inc in enumerate(destins):
            elt=ta.zero()
            for path,co in matrix[i][j].terms:
                word=None
                for g in path.walk_or_vertex():word=images[g.name] if word is None else word*images[g.name]
                elt+=word.scale_left(co)
            if not elt.is_zero:val+=inc.image(gens[i].act_by_quotient_element(elt))
        if not val.is_zero:ans+=proj.compose(val.hom_from_projective())
    return ans

res=b.simple_modules()[2].projective_resolution()
d=induce(res.differential(6))
y=d.cokernel();log('induced cokernel',y.dimension_vector)
coefficient_chain=[module_record(y)]
for n in range(4):
    y=y.injective_envelope().cokernel();log('cosyzygy',n+1,y.dimension_vector)
    coefficient_chain.append(module_record(y))
x=ta.simple_modules()[2]
groups=[]
for a in [-2,-1,0,1,3,9]:
    m=y
    for _ in range(abs(a)):m=m.first_syzygy() if a<0 else m.injective_envelope().cokernel()
    hom=len(x.hom_basis_to(m));fact=len(x.hom_factoring_through_projectives_to(m))
    log('W',a,hom-fact,'target dimension',m.dimension_vector)
    assert hom-fact==int(a in [-1,0])
    groups.append({'degree':a,'Hom_dimension':hom,'projective_factoring_dimension':fact,
                   'stable_Hom_dimension':hom-fact,'target':module_record(m)})
assert [m['dimension_vector'] for m in coefficient_chain]==[[4,2,2,2],[4,2,2,2],[8,5,4,6],[4,2,2,2],[8,5,6,4]]
certificate['coefficient']={'construction':'coker(Ind d_6), followed by four minimal cosyzygies; represents (X tensor_B^L E)[-1]',
                            'cosyzygy_chain':coefficient_chain,'stable_Hom_from_X':groups}
certificate['elapsed_seconds']=time.monotonic()-start
args.output.parent.mkdir(parents=True,exist_ok=True)
args.output.write_text(json.dumps(certificate,indent=2)+'\n')
log('certificate saved',str(args.output))
