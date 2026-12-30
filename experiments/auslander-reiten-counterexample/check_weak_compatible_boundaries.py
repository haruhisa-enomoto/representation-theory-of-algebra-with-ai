"""Check the finite stable-endomorphism input for all compatible quotients."""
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

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.module_linear_algebra_qpa import module_span_rank
import sympy as sp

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
ap=a.indecomposable_projectives()
j=restrict(ap[4])
end=j.hom_basis_to(j)
projective=j.hom_factoring_through_projectives_to(j)
assert len(end)==5 and len(projective)==4
assert j.dimension_vector==[2,6,8,2]
assert j.top().dimension_vector==j.socle().dimension_vector==[0,0,1,0]
report('J endomorphisms',len(end),'factoring through projectives',len(projective))
gq=inc.cokernel_projection().range
gr=restrict(gq)
pm=ap[2];pg=pm.minimal_generating_set()[0]
q=pm.subrepresentation_inclusion([pg.act_by_quotient_element(a.generator('a12'))]).cokernel()
l=restrict(q)
hom_a=q.hom_basis_to(gq);hom_r=l.hom_basis_to(gr)
assert len(hom_a)==len(hom_r)==26
assert l.dimension_vector==[14,10,16,6]
assert gq.socle().dimension_vector[4]==0
# The unique outgoing arrow at q is injective on G_q e_q.
q_vectors=[v for v in gq.basis_elements() if v.support_vertices==[5]]
q_images=[v.act_by_quotient_element(a.generator('a14')) for v in q_vectors]
q_rank=module_span_rank(gq, q_images)
assert q_rank==len(q_vectors)==6
report('Hom dimensions',len(hom_a),len(hom_r),'outgoing-arrow rank',q_rank)
c=sp.Matrix([[20,12,16,6],[12,20,16,2],[16,16,24,8],[6,2,8,6]])
f=sp.Matrix([[496,528,832,320],[528,496,832,352],[832,832,1344,528],[320,352,528,188]])
pvec=c[:,2];jvec=sp.Matrix(j.dimension_vector);lvec=sp.Matrix(l.dimension_vector)
d=pvec*jvec.T+jvec*pvec.T-jvec*jvec.T
bar=f-d
multiplicities=c.inv()*(bar-jvec*lvec.T)
expected=sp.Matrix([[2,2,2,0],[2,2,2,2],[14,10,24,12],[20,28,32,8]])
assert multiplicities==expected and sum(d)==1980 and sum(bar)==7328
assert sp.Matrix(gr.dimension_vector)==2*lvec
output={
    'date':datetime.now().astimezone().isoformat(),'agent':'/root',
    'backend':{'qpa-rust':importlib.metadata.version('qpa-rust'),'python':platform.python_version()},
    'field':'Q','input_sha256':hashlib.sha256(Path('data/auslander-reiten-counterexample/arc-7708-quotient.json').read_bytes()).hexdigest(),
    'J_dimension_vector':j.dimension_vector,'J_endomorphism_dimension':len(end),
    'J_projective_factoring_dimension':len(projective),'J_stable_endomorphism_dimension':len(end)-len(projective),
    'L_dimension_vector':l.dimension_vector,'Gq_restricted_dimension_vector':gr.dimension_vector,
    'Hom_A_Q_Gq_dimension':len(hom_a),'Hom_R_L_Gqh_dimension':len(hom_r),
    'Gq_outgoing_q_arrow_rank':q_rank,
    'quotient_corner_matrix':[[int(v) for v in row] for row in bar.tolist()],
    'left_projective_multiplicities':[[int(v) for v in row] for row in multiplicities.tolist()],
    'left_J_multiplicities':l.dimension_vector,'seconds':round(time.monotonic()-start,3)}
Path('data/auslander-reiten-counterexample/weak-compatible-boundaries.json').write_text(json.dumps(output,indent=2)+'\n')
report('passed')
