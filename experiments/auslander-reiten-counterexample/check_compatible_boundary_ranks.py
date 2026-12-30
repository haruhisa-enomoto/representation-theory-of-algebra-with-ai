"""Check boundary-map ranks for the strong compatible ARC quotient lifts."""
from fractions import Fraction
from pathlib import Path
import json
import time
import hashlib
import importlib.metadata
import platform
from datetime import datetime
import qpa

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
epi=inc.cokernel_projection();gq=epi.range
pm=a.indecomposable_projectives()[2];pg=pm.minimal_generating_set()[0]
cut=pm.subrepresentation_inclusion([pg.act_by_quotient_element(a.generator('a12'))]);qp=cut.cokernel_projection();q=qp.range
qh=restrict(q);si=qh.socle_inclusion()
report('Q',q.dimension_vector,'Qh socle',si.source.dimension_vector)
z=word(a,['a12','a14','a9','a4','a1','a2','a7'])
assert q.dimension_vector == [14,10,16,6,3]
assert si.source.dimension_vector == [1,0,1,0]
assert all(v.act_by_quotient_element(z).is_zero for v in g.basis_elements())
assert all(v.act_by_quotient_element(z).is_zero for v in gq.basis_elements())
records=[]
for label,indices in [('none',[]),('kill0',[0]),('killm',[2]),('killboth',[0,2])]:
    sv=[si.image(v) for v in si.source.basis_elements() if any(v.support_vertices==[j+1] for j in indices)]
    av=[q.element(v.external_representation+[[sc(0) for _ in range(q.dimension_vector[4])]]) for v in sv]
    if av:
        cp=q.subrepresentation_inclusion(av).cokernel_projection();proj=qp.compose(cp);small=cp.range
    else:proj=qp;small=q
    hs=small.hom_basis_to(gq);report(label,'quotient',small.dimension_vector,'Hom',len(hs))
    active=[]
    for index,f in enumerate(hs):
        pre=epi.preimage_representative(proj.compose(f).image(pg));assert pre is not None
        value=pre.act_by_quotient_element(z)
        if not value.is_zero:
            im=proj.compose(f).image_module()
            active.append({'index':index,'image_vector':im.dimension_vector})
    report(label,'nonzero compatibility',[x for x in active])
    records.append({'label':label,'hom_dimension':len(hs),'compatible_maps':active})
assert [r['hom_dimension'] for r in records] == [26,25,25,25]
assert records[0]['compatible_maps']
assert all(not r['compatible_maps'] for r in records[1:])
output={'date':datetime.now().astimezone().isoformat(),'agent':'/root',
        'engine':'Python QPA','qpa_version':importlib.metadata.version('qpa-rust'),
        'python_version':platform.python_version(),'field':'Q',
        'input':'data/auslander-reiten-counterexample/arc-7708-quotient.json',
        'input_sha256':hashlib.sha256(Path('data/auslander-reiten-counterexample/arc-7708-quotient.json').read_bytes()).hexdigest(),
        'Q_dimension_vector':q.dimension_vector,'Qh_socle':si.source.dimension_vector,
        'calculations':records,'elapsed_seconds':time.monotonic()-start}
Path('data/auslander-reiten-counterexample/compatible-boundary-ranks.json').write_text(json.dumps(output,indent=2)+'\n')
report('PASS: every strong compatible boundary map is injective on the retained corner')
