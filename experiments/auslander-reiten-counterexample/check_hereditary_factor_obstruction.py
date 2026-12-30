"""Certify the degree-zero obstruction for the C tensor A2 seed.

Exact QPA construction and finite Hom calculations only. The mathematical note
explains why these inputs obstruct the specified two-branch construction.
"""
from fractions import Fraction
from pathlib import Path
import json,time,argparse,platform
from datetime import datetime
from importlib.metadata import version
import qpa

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',type=Path,required=True)
args=parser.parse_args()
start=time.monotonic();k=qpa.Field.rational()
def report(*x):print(*x,'seconds',round(time.monotonic()-start,2),flush=True)
def sc(x):
    x=Fraction(x);return k.element(x.numerator,x.denominator)
def word(a,names):
    out=a.generator(names[0])
    for name in names[1:]:out*=a.generator(name)
    return out
# Use descriptive arrows so the sign automorphism is explicit.
vertices=['ea','fa','eb','fb']
arrows=[('e'+i,'e'+i,'x'+i) for i in 'ab']+[(s+i,t+i,n+i) for i in 'ab' for s,t,n in [('e','f','u'),('f','e','t')]]+[('ea','eb','he'),('fa','fb','hf')]
p=qpa.PathAlgebra(k,qpa.Quiver(vertices,arrows));rels=[]
for i in 'ab':
    x,u,t=[p.generator(n+i) for n in 'xut']
    rels += [x*x,u*t*u-(x*u).scale_left(sc(3)),t*u*t-(t*x).scale_left(sc(6))]
for src,tgt,n in [('e','e','x'),('e','f','u'),('f','e','t')]:
    rels.append(p.generator(n+'a')*p.generator('h'+tgt)-p.generator('h'+src)*p.generator(n+'b'))
b=p.quotient(rels);assert int(b.dimension())==30
report('B',b.dimension(),'Cartan',[m.dimension_vector for m in b.indecomposable_projectives()])
# Construct the twisted extension as the equal-dual-degree subalgebra of
# the tensor of two small certified Frobenius extensions.
sp=qpa.PathAlgebra(k,qpa.Quiver(['e','f'],[('e','e','x'),('e','f','u'),('f','e','t'),('e','e','w')]))
x,u,t,w=[sp.generator(n) for n in ['x','u','t','w']]
st=sp.quotient([x*x,w*w,w*x+(x*w).scale_left(sc(2)),u*t*u-(x*u).scale_left(sc(3)),t*u*t-(t*x).scale_left(sc(6)),u*t*w+(w*u*t).scale_left(sc(2))+(x*w).scale_left(sc(6))])
assert int(st.dimension())==20
hp=qpa.PathAlgebra(k,qpa.Quiver(['a','b'],[('a','b','h'),('b','a','k')]))
h,back=hp.generator('h'),hp.generator('k')
ht=hp.quotient([h*back*h,back*h*back]);assert int(ht.dimension())==6
tensor=qpa.QuiverAlgebra.from_quotient_algebra(st).tensor_product(qpa.QuiverAlgebra.from_quotient_algebra(ht)).quotient
assert int(tensor.dimension())==120
images={v:tensor.generator(v[0]+'_'+v[1]) for v in vertices}
for i in 'ab':
    for n in 'xut':images[n+i]=tensor.generator(n+'_'+i)
for v in 'ef':images['h'+v]=tensor.generator(v+'_h')
images['dual']=tensor.generator('w_b')*tensor.generator('e_k')
earrows=arrows+[('eb','ea','dual')]
ep=qpa.PathAlgebra(k,qpa.Quiver(vertices,earrows))
cb=tensor.canonical_basis_object();bigbasis=cb.basis_vectors
lin=qpa.PathAlgebra(k,qpa.Quiver(['scalar'],[]));spaces={}
def space(n):
    if n not in spaces:spaces[n]=lin.module_from_integer_matrices([n],[])
    return spaces[n]
ambient=space(120)
paths=[ep.generator(v) for v in vertices];values=[images[v] for v in vertices];ends=[(v,v) for v in vertices]
indices={(i,j):([vertices.index(i)] if i==j else []) for i in vertices for j in vertices};maps={}
def update(i,j):
    maps[i,j]=space(len(indices[i,j])).homomorphism_to(ambient,[[cb.coefficients(values[n]) for n in indices[i,j]]])
for i in vertices:update(i,i)
erels=[];position=0
while position<len(paths):
    i,mid=ends[position]
    for src,j,name in earrows:
        if src!=mid:continue
        path=paths[position]*ep.generator(name);value=values[position]*images[name]
        if value.is_zero:
            erels.append(path);continue
        vector=ambient.element([cb.coefficients(value)])
        pre=maps[i,j].preimage_representative(vector) if (i,j) in maps else None
        if pre is None:
            indices[i,j].append(len(paths));paths.append(path);values.append(value);ends.append((i,j));update(i,j)
        else:
            relation=path
            for coefficient,n in zip(pre.basis_coefficients,indices[i,j],strict=True):
                if not coefficient.is_zero:relation-=paths[n].scale_left(coefficient)
            erels.append(relation)
    position+=1
assert len(paths)==60
e=ep.quotient(erels);assert int(e.dimension())==60
report('twisted extension',e.dimension(),'Cartan',[m.dimension_vector for m in e.indecomposable_projectives()])
bp=b.indecomposable_projectives();eps=e.indecomposable_projectives();simples=e.simple_modules()
def induce(d):
    source=qpa.MatrixModule.direct_sum([eps[i-1] for i in d.source.projective_description()])
    target=qpa.MatrixModule.direct_sum([eps[i-1] for i in d.range.projective_description()])
    matrix=d.projective_matrix()
    generators=[pp.minimal_generating_set()[0] for pp in target.direct_sum_summands()]
    inclusions=target.direct_sum_inclusions();answer=source.zero_map_to(target)
    for column,projection in enumerate(source.direct_sum_projections()):
        value=target.zero_element()
        for row,inclusion in enumerate(inclusions):
            poly=e.zero()
            for path,c in matrix[row][column].terms:
                poly+=word(e,[g.name for g in path.walk_or_vertex()]).scale_left(c)
            if not poly.is_zero:value+=inclusion.image(generators[row].act_by_quotient_element(poly))
        if not value.is_zero:answer+=projection.compose(value.hom_from_projective())
    return answer
def stablehom(source,target):
    return len(source.hom_basis_to(target))-len(source.hom_factoring_through_projectives_to(target))
def st(c):return str(Fraction(int(c.numerator),int(c.denominator)))
def module_record(n):
    return {'dimension_vector':n.dimension_vector,'arrow_actions':[
        [[i,j,st(c)] for i,row in enumerate(matrix) for j,c in enumerate(row) if not c.is_zero]
        for matrix in n.arrow_matrices]}
def presentation(algebra):
    return {'vertices':algebra.quiver.vertices,'arrows':algebra.quiver.arrows,
            'relations':[[([g.name for g in path.walk_or_vertex()],st(c)) for path,c in relation.terms] for relation in algebra.relations]}
rows=[]
for index in [1,3,'arrow']:
    if index=='arrow':
        seed=qpa.QuiverAlgebra.from_quotient_algebra(b).right_module_over_path_algebra_with_dimensions([0,1,0,1],[('hf',[[sc(1)]])])
        x=qpa.QuiverAlgebra.from_quotient_algebra(e).right_module_over_path_algebra_with_dimensions([0,1,0,1],[('hf',[[sc(1)]])])
    else:
        x=simples[index];seed=b.simple_modules()[index]
    assert len(x.hom_basis_to(x))==1 and not x.is_projective
    resolution=seed.projective_resolution()
    v=induce(resolution.differential(6)).cokernel()
    report('initial induction',index,v.dimension_vector)
    history=[v.dimension_vector]
    for step in range(4):
        v=v.injective_envelope().cokernel()
        report('cosyzygy',index,step+1,v.dimension_vector)
        history.append(v.dimension_vector)
    # coker d_6 represents degree -5; four suspensions give I X[-1].
    w0=stablehom(x,v);wm1=stablehom(x,v.first_syzygy())
    report('coefficient',index,'W[-1]',wm1,'W[0]',w0)
    now=x;ext=[];w7=None
    for degree in range(1,13):
        ext.append(now.ext1(x).dimension)
        report('self Ext',index,degree,ext[-1])
        now=now.first_syzygy()
        if degree==7:
            w7=stablehom(now,v);report('W[7]',index,w7)
    assert wm1==w0==1 and w7==0
    assert ext==[0,0,0,0,0,0,1,0,0,1,0,0]
    rows.append({'index':index,'X':module_record(x),'Y':module_record(v),
                 'X_endomorphism_dimension':1,'Y_dimension_vector':v.dimension_vector,
                 'induced_cokernel_and_cosyzygy_vectors':history,
                 'seed_projective_prefix':[resolution.object(n).projective_description() for n in range(7)],
                 'W_minus_one':wm1,'W_zero':w0,'self_Ext':ext,'W_seven':w7})
output={'date':datetime.now().astimezone().isoformat(),'agent':'/root',
        'backend':'Python QPA','qpa_version':version('qpa-rust'),
        'python_version':platform.python_version(),'field':'Q','q':2,
        'conventions':'Right modules; traversal-order paths; [1] is cosyzygy.',
        'scope':'The three tensor modules s_f tensor N for indecomposable Q(a->b)-modules N. Self Ext in degrees 1 through 12; the three specified stable coefficient Hom groups only.',
        'seed':presentation(b),'core':presentation(e),'core_cartan':[m.dimension_vector for m in eps],
        'seed_dimension':30,'core_dimension':60,'ambient_tensor_dimension':120,
        'cases':rows,'seconds':time.monotonic()-start}
args.output.parent.mkdir(parents=True,exist_ok=True)
args.output.write_text(json.dumps(output,indent=2)+'\n')
report('PASS: all three coefficient tests retain the degree-zero obstruction')
