"""Find and test exceptional parameters in the mixed quotient-module family.

QPA constructs all algebras, modules, kernels, extensions and Hom spaces.
SymPy factors one scalar matrix-pencil determinant and checks an explicit
rational-matrix identity; it does not perform the module computations.
The recorded claims concern only the displayed finite modules and maps.
"""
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
import sympy as sp

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',type=Path,required=True)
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
candidates=[]
pm=ap[2];pg=pm.minimal_generating_set()[0]
loop=a.generator('a8')*a.generator('a3')+a.generator('a9')*a.generator('a7')
ecycle=a.generator('a11')*a.generator('a13')-a.generator('a12')*a.generator('a14')
for name,first in [('infinity',ecycle)]:
    n=pm.subrepresentation_inclusion([pg.act_by_quotient_element(first),pg.act_by_quotient_element(loop)]).cokernel()
    candidates.append((name,restrict(n)))
for name,n in candidates:report('candidate',name,n.dimension_vector,'socle',n.socle().dimension_vector)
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
# Express the full-algebra loops in the retained corner, with a QPA linear solve.
scalar=qpa.PathAlgebra(k,qpa.Quiver(['s'],[]));spaces={}
def vs(d):
    if d not in spaces:spaces[d]=scalar.module_from_integer_matrices([d],[])
    return spaces[d]
rb=r.canonical_basis_object();ab=a.canonical_basis_object()
rwords=[v.representative.terms[0][0] for v in rb.basis_vectors]
mm=[i for i,w in enumerate(rwords) if w.source==r.quiver.vertices[2] and w.target==r.quiver.vertices[2]]
aimages=[]
for i in mm:
    w=rwords[i];value=None
    for item in w.walk_or_vertex():
        if item.name in r.quiver.vertices:im=a.generator(a.quiver.vertices[r.quiver.vertices.index(item.name)])
        else:im=a.generator('a'+str(matching[[name for _,_,name in r.quiver.arrows].index(item.name)]))
        value=im if value is None else value*im
    aimages.append(value)
embed=vs(len(mm)).homomorphism_to(vs(len(ab.basis_vectors)),[[ab.coefficients(v) for v in aimages]])
def to_r(poly):
    coeff=embed.preimage_representative(vs(len(ab.basis_vectors)).element([ab.coefficients(poly)]))
    assert coeff is not None
    ans=r.zero()
    for c,i in zip(coeff.basis_coefficients,mm,strict=True):ans+=rb.basis_vectors[i].scale_left(c)
    return ans
xr,nr,er=[to_r(z) for z in [a.generator('a10'),loop,ecycle]]
m=2;d=bar.dimension_vector[m]
bv=[v for v in bar.basis_elements() if v.support_vertices==[m+1]]
def action(z):return vs(d).homomorphism_to(vs(d),[[v.act_by_quotient_element(z).external_representation[m] for v in bv]])
nk=action(nr).kernel_inclusion();nd=nk.source.dimension
zrows=[]
for row in nk.vertex_matrices[0]:
    coords=[[sc(0)]*dim for dim in bar.dimension_vector];coords[m]=row;zrows.append(bar.element(coords))
def vm(z):return [[v.act_by_quotient_element(z).external_representation[m] for v in zrows]]
xx=vs(nd).homomorphism_to(vs(d),vm(xr));ee=vs(nd).homomorphism_to(vs(d),vm(er))
def rat(z):return sp.Rational(z.numerator,z.denominator)
X=sp.Matrix([[rat(z) for z in row] for row in xx.vertex_matrices[0]])
E=sp.Matrix([[rat(z) for z in row] for row in ee.vertex_matrices[0]])
la=sp.Symbol('lambda');A=X+la*E
# Scalar arithmetic only selects potential exceptional parameters; module maps
# at those parameters are checked with QPA below.
row_ids=list((X+E).T.rref()[1]);col_ids=list((X+E)[row_ids,:].rref()[1]);M=A.extract(row_ids,col_ids)
det=sp.factor(M.det(method='domain-ge'));report('pencil','kernel(n)',nd,'generic test rank',len(row_ids),'minor determinant',str(det))
roots=list(sp.polys.polytools.ground_roots(det,la));report('rational exceptional parameters',list(map(str,roots)))
# One fixed word spanning the socle in the lambda=1 source.
pmr=r.indecomposable_projectives()[m];gen=pmr.minimal_generating_set()[0]
rel=pmr.subrepresentation_inclusion([gen.act_by_quotient_element(xr+er),gen.act_by_quotient_element(nr)])
onto=rel.cokernel_projection();one=onto.range;og=onto.image(gen);soc=one.socle_inclusion()
windex=next(i for i in mm if not og.act_by_quotient_element(rb.basis_vectors[i]).is_zero and soc.preimage_representative(og.act_by_quotient_element(rb.basis_vectors[i])) is not None)
ww=rb.basis_vectors[windex];report('socle test word',str(ww.representative),'source',one.dimension_vector,'socle',soc.source.dimension_vector)
W=sp.Matrix([[rat(z) for z in row] for row in vm(ww)[0]])
coefs=M.inv()*W[row_ids,:]
identity=(A[:,col_ids]*coefs-W).applyfunc(sp.cancel)
report('generic output vanishes',identity.is_zero_matrix)
assert nd==22 and len(row_ids)==9
assert identity.is_zero_matrix is True
assert set(roots)=={sp.Rational(0),sp.Rational(1,6),sp.Rational(-1,3),sp.Rational(-1,6)}

def save_module(mod):
    return {'dimension_vector':mod.dimension_vector,
            'arrow_actions':[[[i,j,str(c)] for i,row in enumerate(mat)
                              for j,c in enumerate(row) if not c.is_zero]
                             for mat in mod.arrow_matrices]}

def socle_map_rank(source,target):
    inc=source.socle_inclusion();maps=source.hom_basis_to(target)
    rank=module_span_rank(target,[f.image(inc.image(v)) for f in maps
                                  for v in inc.source.basis_elements()])
    return len(maps),rank

x=r.simple_modules()[3]
records=[];first_image=None
for root in roots:
    parameter=Fraction(int(root.p),int(root.q))
    nn=pm.subrepresentation_inclusion([pg.act_by_quotient_element(a.generator('a10')+ecycle.scale_left(sc(parameter))),pg.act_by_quotient_element(loop)]).cokernel();nn=restrict(nn)
    si=nn.socle_inclusion();hs=nn.hom_basis_to(bar)
    rank=module_span_rank(bar,[hh.image(si.image(v)) for hh in hs for v in si.source.basis_elements()])
    record={'parameter':str(parameter),'module':save_module(nn),
            'socle':si.source.dimension_vector,'Hom_dimension':len(hs),
            'socle_image_rank':rank,'mixed_socle_image_modules':[]}
    mixed_soc=[si.image(v) for v in si.source.basis_elements() if v.support_vertices==[3]]
    for index,hh in enumerate(hs):
        if not any(not hh.image(v).is_zero for v in mixed_soc):continue
        ii=hh.image_module()
        left=x.ext1(ii).dimension;right=ii.ext1(x).dimension
        record['mixed_socle_image_modules'].append(
            {'Hom_basis_index':index,'module':save_module(ii),
             'socle':ii.socle().dimension_vector,
             'Ext1_X_image':left,'Ext1_image_X':right})
        if parameter==Fraction(1,6):first_image=ii
        report('image',str(parameter),index,ii.dimension_vector,'Ext1',left,right)
    records.append(record)
    report('exceptional',str(parameter),'dimension',nn.dimension_vector,'socle-image rank',rank)

assert first_image is not None and first_image.dimension==14
ex=x.ext1(first_image);assert ex.dimension==1
po=ex.syzygy_inclusion.push_out_with(ex.basis[0]);assert po is not None
completion=po[0].range;assert completion==po[1].range
assert completion.dimension_vector==[4,4,5,2]
completion_hom,completion_rank=socle_map_rank(completion,bar)
completion_ext={'Ext1_X_N':x.ext1(completion).dimension,
                'Ext1_N_X':completion.ext1(x).dimension,
                'Ext2_X_N':x.first_syzygy().ext1(completion).dimension}
assert completion_ext=={'Ext1_X_N':0,'Ext1_N_X':0,'Ext2_X_N':1}
report('completion',completion.dimension_vector,'socle-image rank',completion_rank,'Ext',completion_ext)
source=x.first_syzygy().socle_inclusion().cokernel()
ex=source.ext1(completion);assert ex.dimension==1
po=ex.syzygy_inclusion.push_out_with(ex.basis[0]);assert po is not None
next_completion=po[0].range;assert next_completion==po[1].range
assert next_completion.dimension_vector==[10,6,13,6]
next_hom,next_rank=socle_map_rank(next_completion,bar)
next_ext={'Ext1_X_N':x.ext1(next_completion).dimension,
          'Ext1_N_X':next_completion.ext1(x).dimension}
assert next_ext=={'Ext1_X_N':0,'Ext1_N_X':1}
assert next_completion.socle().dimension==2 and next_rank==1
infinity=candidates[0][1];infinity_hom,infinity_rank=socle_map_rank(infinity,bar)
assert infinity_rank==0
input_path=Path('data/auslander-reiten-counterexample/arc-7708-quotient.json')
answer={'date':datetime.now().astimezone().isoformat(),'agent':'/root',
        'backend':'Python QPA','qpa_version':qpa_version,'python':platform.python_version(),
        'field':'Q','q':'2','path_convention':'traversal order','modules':'right',
        'input':str(input_path),'input_sha256':hashlib.sha256(input_path.read_bytes()).hexdigest(),
        'scope':'The stated matrix-pencil identity and the displayed finite Hom, socle, image and Ext tests. No all-parameter perpendicularity or new ARC witness is asserted.',
        'test_module':save_module(bar),'test_module_socle':bar.socle().dimension_vector,
        'pencil':{'kernel_n_dimension':nd,'test_rank':len(row_ids),
                  'row_indices':row_ids,'column_indices':col_ids,
                  'minor_determinant':str(det),'socle_test_word':str(ww.representative),
                  'generic_output_identity_zero':bool(identity.is_zero_matrix)},
        'exceptional_parameters':records,
        'infinity':{'module':save_module(infinity),'socle':infinity.socle().dimension_vector,
                    'Hom_dimension':infinity_hom,'socle_image_rank':infinity_rank},
        'first_completion':{'module':save_module(completion),'socle':completion.socle().dimension_vector,
                            'Hom_dimension':completion_hom,'socle_image_rank':completion_rank,**completion_ext},
        'next_completion':{'module':save_module(next_completion),'socle':next_completion.socle().dimension_vector,
                           'Hom_dimension':next_hom,'socle_image_rank':next_rank,**next_ext},
        'elapsed_seconds':time.monotonic()-start}
args.output.parent.mkdir(parents=True,exist_ok=True)
args.output.write_text(json.dumps(answer,indent=2)+'\n')
report('saved',str(args.output))
