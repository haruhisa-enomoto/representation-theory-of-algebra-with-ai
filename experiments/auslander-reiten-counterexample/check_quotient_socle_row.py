"""Verify the mixed socle row and finite product obstructions for ARC 7708."""
import argparse
from fractions import Fraction
from pathlib import Path
import json
import time
import hashlib
import importlib.metadata
import platform
from datetime import datetime
import qpa
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from lib.module_linear_algebra_qpa import module_span_rank

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',type=Path,default=Path('data/auslander-reiten-counterexample/quotient-socle-row.json'))
args=parser.parse_args()
qpa_version=importlib.metadata.version('qpa-rust')
start=time.monotonic();k=qpa.Field.rational()
data=json.loads(Path('data/auslander-reiten-counterexample/arc-7708-quotient.json').read_text())
rec=data['full_basic'];checks=data['checks']
def sc(x):
    x=Fraction(x);return k.element(x.numerator,x.denominator)
def word(a,names):
    z=a.generator(names[0])
    for name in names[1:]:z*=a.generator(name)
    return z
p=qpa.PathAlgebra(k,qpa.Quiver(rec['vertices'],[tuple(a) for a in rec['arrows']]))
rels=[]
for terms in rec['relations']:
    z=p.zero()
    for names,c in terms:z+=word(p,names).scale_left(sc(c))
    rels.append(z)
a=p.quotient(rels);qa=qpa.QuiverAlgebra.from_quotient_algebra(a)
def module(record):
    dims=record['dimension_vector'];actions=[]
    for (s,t,n),entries in zip(a.quiver.arrows,record['arrow_actions'],strict=True):
        i,j=a.quiver.vertices.index(s),a.quiver.vertices.index(t)
        if not dims[i] or not dims[j]:continue
        matrix=[[sc(0) for _ in range(dims[j])] for _ in range(dims[i])]
        for r,c,v in entries:matrix[r][c]=sc(v)
        actions.append((n,matrix))
    return qa.right_module_over_path_algebra_with_dimensions(dims,actions)
g=module(checks['recovered_row']);h=module(checks['extension'])
inc=g.homomorphism_to(h,[[[sc(c) for c in row] for row in m] for m in checks['row_inclusion']])
assert inc.is_injective
cr=data['corner']
cp=qpa.PathAlgebra(k,qpa.Quiver(cr['vertices'],[tuple(x) for x in cr['arrows']]))
crels=[]
for terms in cr['relations']:
    z=cp.zero()
    for names,c in terms:z+=word(cp,names).scale_left(sc(c))
    crels.append(z)
r=cp.quotient(crels);rqa=qpa.QuiverAlgebra.from_quotient_algebra(r)
matching=[next(n for n,im in enumerate(rec['arrow_images']) if im==value) for value in cr['arrow_images']]
def restrict(mod):
    acts=[]
    for (s,t,name),n in zip(r.quiver.arrows,matching,strict=True):
        i,j=r.quiver.vertices.index(s),r.quiver.vertices.index(t)
        if not mod.dimension_vector[i] or not mod.dimension_vector[j]:continue
        vs=[v for v in mod.basis_elements() if v.support_vertices==[i+1]]
        acts.append((name,[v.act_by_quotient_element(a.generator(f'a{n}')).external_representation[j] for v in vs]))
    return rqa.right_module_over_path_algebra_with_dimensions(mod.dimension_vector[:4],acts)

def report(*x):print(*x,'seconds',round(time.monotonic()-start,2),flush=True)

ap=a.indecomposable_projectives();j=restrict(ap[4]);hr=restrict(h)
kk=qa.right_module_over_path_algebra_with_dimensions([0,0,1,0,1],[('a14',[[sc(1)]])])
ext=kk.ext1(h);report('Ext1(K,H)',ext.dimension)
# Restriction of the certified projective socle copy: Hh contains one P_m.
z=word(a,['a12','a14','a9','a4','a1','a2','a7'])
chosen=next(v for v in h.basis_elements() if v.support_vertices==[3] and not v.act_by_quotient_element(z).is_zero)
rv=hr.element(chosen.external_representation[:4]);embedding=rv.hom_from_projective();assert embedding.is_injective and embedding.source.dimension==64
l=j.injective_envelope().cokernel()
report('J/L',j.dimension_vector,l.dimension_vector)
indices=list(range(ext.dimension))
sy=qpa.MatrixModule.direct_sum([ext.syzygy_inclusion.source]*len(indices))
pp=qpa.MatrixModule.direct_sum([ext.syzygy_inclusion.range]*len(indices))
projs=sy.direct_sum_projections();incs=pp.direct_sum_inclusions()
inc=sy.zero_map_to(pp);f=sy.zero_map_to(h)
for t,i in enumerate(indices):
    inc+=projs[t].compose(ext.syzygy_inclusion).compose(incs[t]);f+=projs[t].compose(ext.basis[i])
po=inc.push_out_with(f);assert po is not None
w=po[0].range;assert w==po[1].range
hi=next(v for v in po if v.source.dimension_vector==h.dimension_vector)
hi=h.homomorphism_to(w,hi.vertex_matrices);assert hi.is_injective
wr=restrict(w);hir=hr.homomorphism_to(wr,hi.vertex_matrices[:4])
into=embedding.compose(hir);assert into.is_injective
bar=into.cokernel();report('universal restricted quotient',bar.dimension_vector,'socle',bar.socle().dimension_vector)
assert bar.dimension_vector==[28,20,40,18]
assert bar.socle().dimension_vector==[1,0,4,2]

base=embedding.cokernel()
report('Hh/Pm',base.dimension_vector,'socle',base.socle().dimension_vector)
record={'base_vector':base.dimension_vector,'base_socle':base.socle().dimension_vector,'universal_vector':bar.dimension_vector,'universal_socle':bar.socle().dimension_vector,'projective_socle_ranks':[]}
for i,p in enumerate(r.indecomposable_projectives()):
    si=p.socle_inclusion();hs=p.hom_basis_to(bar)
    rank=module_span_rank(bar,[f.image(si.image(v)) for f in hs for v in si.source.basis_elements()])
    record['projective_socle_ranks'].append(rank)
    report('projective',i,'Hom',len(hs),'socle image rank',rank)
# The induced injection base -> bar has semisimple quotient S_m^2.
# Compare socle dimensions to see whether the universal restricted class splits.
row=bar.socle().dimension_vector
column=base.socle().dimension_vector
record['socle_difference']=[x-y for x,y in zip(row,column,strict=True)]
assert record['socle_difference']==[0,0,2,0]
assert record['projective_socle_ranks']==[0,0,0,0]
assert base.dimension_vector==[28,20,38,18]
record['shifts']=[]
by_shift={0:j,-1:l}
for shift in [1,2,-2,3,-3,4,-4,5,-5]:
    previous=by_shift[shift-1 if shift>0 else shift+1]
    n=previous.first_syzygy() if shift>0 else previous.injective_envelope().cokernel()
    by_shift[shift]=n
    report('constructed shift',shift,n.dimension_vector)
for shift in sorted(by_shift):
    n=by_shift[shift]
    si=n.socle_inclusion();soc=[si.image(v) for v in si.source.basis_elements()]
    ri=n.radical_inclusion()
    in_rad=all(ri.preimage_representative(v) is not None for v in soc)
    out={'shift':shift,'dimension_vector':n.dimension_vector,'dimension':n.dimension,
         'socle':si.source.dimension_vector,'top':n.top().dimension_vector,
         'socle_in_radical':in_rad}
    assert in_rad and out['top'][2]>0
    if n.dimension<=106:
        hs=n.hom_basis_to(bar)
        rank=module_span_rank(bar,[f.image(v) for f in hs for v in soc])
        out.update({'Hom_dimension':len(hs),'socle_image_rank':rank})
        assert rank==0
    report('shift obstruction',out)
    record['shifts'].append(out)
# A separate, non-product ideal: all algebra and submodule operations are native.
rq=word(r,['a8','a3'])-word(r,['a9','a7'])-word(r,['a11','a12'])
ps=r.indecomposable_projectives();regular=qpa.MatrixModule.direct_sum(ps)
gens=[v.minimal_generating_set()[0] for v in ps];inclusions=regular.direct_sum_inclusions()
ideal_generators=[]
for b in r.canonical_basis_object().basis_vectors:
    poly=b*rq
    if poly.is_zero:continue
    path=b.representative.terms[0][0]
    i=r.quiver.vertices.index(path.source)
    ideal_generators.append(inclusions[i].image(gens[i].act_by_quotient_element(poly)))
ii=regular.subrepresentation_inclusion(ideal_generators);ideal=ii.source
record['deleted_vertex_ideal']={'dimension_vector':ideal.dimension_vector,
    'dimension':ideal.dimension,'top':ideal.top().dimension_vector,
    'socle':ideal.socle().dimension_vector}
assert ideal.dimension_vector==[11,22,30,10]
assert record['deleted_vertex_ideal']['socle']==[1,1,1,1]
assert record['deleted_vertex_ideal']['top']==[0,0,8,0]
radical=regular.radical_inclusion()
assert all(radical.preimage_representative(v) is not None for v in ideal_generators)
def dump(module):
    return {'dimension_vector':module.dimension_vector,
        'arrow_actions':[[[i,j,str(v)] for i,row in enumerate(mat)
            for j,v in enumerate(row) if not v.is_zero] for mat in module.arrow_matrices]}
record.update({'date':datetime.now().astimezone().isoformat(),'agent':'/root',
    'backend':'Python QPA','qpa_version':importlib.metadata.version('qpa-rust'),
    'python_version':platform.python_version(),'field':'Q','parameter':'2',
    'conventions':'Right modules; traversal-order paths.',
    'scope':'Universal restriction splitting, projective socle tests, eleven shifts of J, and one generated ideal. No final ARC pair.',
    'input':'data/auslander-reiten-counterexample/arc-7708-quotient.json',
    'input_sha256':hashlib.sha256(Path('data/auslander-reiten-counterexample/arc-7708-quotient.json').read_bytes()).hexdigest(),
    'test_module':dump(bar),'base_module':dump(base),
    'elapsed_seconds':time.monotonic()-start})
args.output.parent.mkdir(parents=True,exist_ok=True)
args.output.write_text(json.dumps(record,indent=2)+'\n')
report('PASS: socle-row splitting and stated finite obstructions')
