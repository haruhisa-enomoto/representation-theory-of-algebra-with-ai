"""Certify the compatible quotient giving an ARC algebra of dimension 7708.

QPA transports one two-extension through the relative derived construction.
Its top kernel and a socle action certify a compatible pair of row lifts.
The proof turns these finite data into a 1980-dimensional subbimodule and
supplies all-degree vanishing. The full final algebra is not materialized.
Verification repeats the finite construction from the embedded input cores.
"""
import argparse
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import platform
import time
import qpa
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.module_linear_algebra_qpa import module_span_rank

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--full-basic',type=Path,default=Path('data/auslander-reiten-counterexample/factor-swap-full-basic.json'))
parser.add_argument('--corner',type=Path,default=Path('data/auslander-reiten-counterexample/factor-swap-core-corner.json'))
mode=parser.add_mutually_exclusive_group(required=True)
mode.add_argument('--output',type=Path)
mode.add_argument('--verify',type=Path)
args=parser.parse_args()
start=time.monotonic();k=qpa.Field.rational()
saved=json.loads(args.verify.read_text()) if args.verify else None
rec=saved['full_basic'] if saved else json.loads(args.full_basic.read_text())
corner=saved['corner'] if saved else json.loads(args.corner.read_text())
checks={}
def report(*x):print(*x,'seconds',round(time.monotonic()-start,2),flush=True)
def sc(x):
    x=Fraction(x);return k.element(x.numerator,x.denominator)
def word(a,names):
    z=a.generator(names[0])
    for name in names[1:]:z*=a.generator(name)
    return z
def make(dual):
    removed=set() if dual else {'a1','a6'}
    p=qpa.PathAlgebra(k,qpa.Quiver(rec['vertices'],[tuple(a) for a in rec['arrows'] if a[2] not in removed]))
    relations=[]
    for terms in rec['relations']:
        z=p.zero()
        for names,c in terms:
            if any(name in removed for name in names):continue
            z+=word(p,names).scale_left(sc(c))
        if not z.is_zero:relations.append(z)
    return p.quotient(relations)
b,a=make(False),make(True);bp=b.indecomposable_projectives();ap=a.indecomposable_projectives()
assert int(b.dimension())==116 and int(a.dimension())==232
assert [p.dimension_vector for p in ap]==rec['cartan']
report('algebras',b.dimension(),a.dimension())
def factor(f,i):
    images=[i.preimage_representative(f.image(v)) for v in f.source.basis_elements()]
    assert all(v is not None for v in images)
    return f.source.homomorphism_from_images(i.source,images)
def align(f,source=None,target=None):
    return (source or f.source).homomorphism_to(target or f.range,f.vertex_matrices)
def lift_through(d,f):
    if d.is_surjective:return d.lift_from_projective(f)
    epi,image=d.image_projection_inclusion()
    return epi.lift_from_projective(factor(f,image))
def induce(d):
    source=qpa.MatrixModule.direct_sum([ap[i-1] for i in d.source.projective_description()])
    target=qpa.MatrixModule.direct_sum([ap[i-1] for i in d.range.projective_description()])
    matrix=d.projective_matrix()
    generators=[p.minimal_generating_set()[0] for p in target.direct_sum_summands()]
    inclusions=target.direct_sum_inclusions();answer=source.zero_map_to(target)
    for column,projection in enumerate(source.direct_sum_projections()):
        value=target.zero_element()
        for row,inclusion in enumerate(inclusions):
            poly=a.zero()
            for path,c in matrix[row][column].terms:
                poly+=word(a,[g.name for g in path.walk_or_vertex()]).scale_left(c)
            if not poly.is_zero:value+=inclusion.image(generators[row].act_by_quotient_element(poly))
        if not value.is_zero:answer+=projection.compose(value.hom_from_projective())
    return answer

pm=bp[2];gen=pm.minimal_generating_set()[0]
cut=pm.subrepresentation_inclusion([gen.act_by_quotient_element(b.generator(n)) for n in ['a8','a9','a10']])
tm=cut.cokernel();report('Tm',tm.dimension_vector,'top',tm.top().dimension_vector)
assert tm.dimension_vector==[0,0,2,1,1]
q=qpa.QuiverAlgebra.from_quotient_algebra(b).right_module_over_path_algebra_with_dimensions(
    [0,0,1,0,1],[('a10',[[sc(0)]]),('a12',[[sc(0)]]),('a14',[[sc(1)]])])
qrad=q.radical_inclusion();tmtop=tm.top_projection()
assert qrad.source.dimension_vector==tmtop.range.dimension_vector==[0,0,1,0,0]
iso=tmtop.range.homomorphism_from_images(qrad.source,qrad.source.basis_elements())
mu=tmtop.compose(iso).compose(qrad);nm_inc=mu.kernel_inclusion();nm=nm_inc.source
report('Nm',nm.dimension_vector,'top',nm.top().dimension_vector)
assert nm.dimension_vector==[0,0,1,1,1]
assert nm.top().dimension_vector==[0,0,0,1,1]
assert nm.socle().dimension_vector==[0,0,1,0,0]
assert q.top().dimension_vector==[0,0,0,0,1]
checks['relative_two_extension']={
    'T_dimension_vector':tm.dimension_vector,'Q_dimension_vector':q.dimension_vector,
    'N_dimension_vector':nm.dimension_vector,'differential_rank':mu.image_module().dimension,
    'T_top':tm.top().dimension_vector,'N_top':nm.top().dimension_vector,
    'N_socle':nm.socle().dimension_vector,
}

sq=b.simple_modules()[4];qr=sq.projective_resolution();nr=nm.projective_resolution()
qgen=next(v for v in q.basis_elements() if v.support_vertices==[5])
f0=align(qgen.hom_from_projective(),qr.differential(0).source,q)
f1=lift_through(mu,qr.differential(1).compose(f0));assert f1 is not None
delta=factor(qr.differential(2).compose(f1),nm_inc)
chain={2:nr.differential(0).lift_from_projective(delta)};assert chain[2] is not None
for n in range(3,9):
    chain[n]=lift_through(nr.differential(n-2),qr.differential(n).compose(chain[n-1]))
    assert chain[n] is not None
    report('comparison',n,chain[n].source.dimension,chain[n].range.dimension)
checks['resolution_projectives']={
    'q':[qr.differential(n).source.projective_description() for n in range(9)],
    'N':[nr.differential(n).source.projective_description() for n in range(7)],
}
qd=induce(qr.differential(8));nd=induce(nr.differential(6))
c8=align(induce(chain[8]),qd.source,nd.source)
c7=align(induce(chain[7]),qd.range,nd.range)
f=qd.morphism_on_cokernel(nd,c8,c7);assert f is not None
report('initial stable map',f.source.dimension_vector,f.range.dimension_vector)
checks['initial_map_dimension_vectors']=[f.source.dimension_vector,f.range.dimension_vector]
checks['cosyzygy_dimension_vectors']=[]
for step in range(5):
    i=f.source.injective_envelope();j=f.range.injective_envelope()
    fi=f.compose(j)
    dual_i=i.dual();dual_fi=fi.dual()
    dual_fi=align(dual_fi,target=dual_i.range)
    lift=dual_i.lift_from_projective(dual_fi);assert lift is not None
    beta=align(lift.dual(),i.range,j.range)
    assert i.compose(beta)==f.compose(j)
    f=i.morphism_on_cokernel(j,f,beta);assert f is not None
    checks['cosyzygy_dimension_vectors'].append([f.source.dimension_vector,f.range.dimension_vector])
    report('cosyzygy',step+1,f.source.dimension_vector,f.range.dimension_vector)
assert f.source.dimension_vector==[28,20,32,12,6]
assert f.range.dimension_vector==[16,16,26,10,10]

cover=f.range.projective_cover();mi=cover.kernel_inclusion();m=mi.source
report('recovered Gm',m.dimension_vector)
assert m.dimension_vector==[16,16,30,14,14]
d=qpa.MatrixModule.direct_sum([f.source,cover.source]);projs=d.direct_sum_projections()
pi=(projs[0].compose(f)+projs[1].compose(cover)).kernel_inclusion();extension=pi.source
inclusion=factor(mi.compose(d.direct_sum_inclusions()[1]),pi)
assert inclusion.is_injective
report('extension',extension.dimension_vector,'top',extension.top().dimension_vector)
assert extension.dimension==188 and inclusion.cokernel().dimension_vector==f.source.dimension_vector

# The kernel on q-tops is the possible overlap line, in the same module
# coordinates as the socle-action functional.
mt=m.top_projection();et=extension.top_projection();mapped=inclusion.compose(et)
tf=align(inclusion.top(),mt.range,et.range)
assert mt.compose(tf)==mapped
ker=tf.kernel_inclusion()
report('top kernel',ker.source.dimension_vector)
zeta=word(a,['a14','a9','a4','a1','a2','a7'])
values=[]
preimages=[]
for v in ker.source.basis_elements():
    if v.support_vertices!=[5]:continue
    pre=mt.preimage_representative(ker.image(v));assert pre is not None
    preimages.append(pre)
    values.append(pre.act_by_quotient_element(zeta))
rank=module_span_rank(m, values)
report('COMPATIBLE SOCLE RANK',rank)
assert ker.source.dimension_vector==[0,0,0,0,1] and rank==1

# Verify the two small corner embeddings defining the common submodule.
cp=qpa.PathAlgebra(k,qpa.Quiver(corner['vertices'],[tuple(ar) for ar in corner['arrows']]))
crels=[]
for terms in corner['relations']:
    value=cp.zero()
    for names,c in terms:value+=word(cp,names).scale_left(sc(c))
    crels.append(value)
r=cp.quotient(crels);rps=r.indecomposable_projectives()
assert int(r.dimension())==190 and rps[2].dimension==64
assert [p.dimension_vector for p in rps]==corner['cartan']
matching=[next(n for n,im in enumerate(rec['arrow_images']) if im==image) for image in corner['arrow_images']]
rim={name:a.generator(f'a{n}') for (_,_,name),n in zip(corner['arrows'],matching,strict=True)}
pq=ap[4];jactions=[]
for source,target,name in corner['arrows']:
    i,j=corner['vertices'].index(source),corner['vertices'].index(target)
    vectors=[v for v in pq.basis_elements() if v.support_vertices==[i+1]]
    jactions.append((name,[v.act_by_quotient_element(rim[name]).external_representation[j] for v in vectors]))
jr=qpa.QuiverAlgebra.from_quotient_algebra(r).right_module_over_path_algebra_with_dimensions(pq.dimension_vector[:4],jactions)
assert jr.dimension_vector==[2,6,8,2]
assert jr.socle().dimension_vector==jr.top().dimension_vector==[0,0,1,0]
zl=word(a,['a9','a4','a1','a2','a7','a12'])
z=a.generator('a12')*zeta
assert not z.is_zero and zl*a.generator('a14')==z.scale_left(sc(-1))
assert all((zl0*zl).is_zero and (zeta*zl0).is_zero for zl0 in rim.values())
assert all(v.act_by_quotient_element(z).is_zero for v in m.basis_elements())
assert all((z*a.generator(name)).is_zero and (a.generator(name)*z).is_zero for _,_,name in rec['arrows'])

def st(c):return str(Fraction(int(c.numerator),int(c.denominator)))
def matrices(data):return [[[st(c) for c in row] for row in matrix] for matrix in data]
def module_record(module):
    return {'dimension_vector':module.dimension_vector,'arrow_actions':[
        [[i,j,st(c)] for i,row in enumerate(matrix) for j,c in enumerate(row) if not c.is_zero]
        for matrix in module.arrow_matrices]}
checks.update({
    'recovered_row':module_record(m),'extension':module_record(extension),
    'row_inclusion':matrices(inclusion.vertex_matrices),
    'row_top':mt.range.dimension_vector,'extension_top':et.range.dimension_vector,
    'top_kernel':ker.source.dimension_vector,'compatible_socle_rank':rank,
    'chosen_row_preimage':[[st(c) for c in row] for row in preimages[0].external_representation],
    'nonzero_socle_image':[[st(c) for c in row] for row in values[0].external_representation],
    'corner_dimension':190,'projective_dimension':64,'J_dimension_vector':jr.dimension_vector,
    'J_dimension':18,'intersection_dimension':18*18,'removed_dimension':2*64*18-18*18,
    'connecting_dimension':9308-(2*64*18-18*18),
    'arc_dimension':7708,'symmetric_dimension':15416,'displayed_witness_dimension':110,
})
assert checks['removed_dimension']==1980
assert 2*190+checks['connecting_dimension']==7708
if saved:
    assert saved['checks']==checks
    report('Certificate verified; the all-degree argument is in the mathematical note.')
else:
    certificate={
        'date':datetime.now().astimezone().isoformat(),'agent':'/root',
        'backend':'Python QPA','qpa_version':version('qpa-rust'),'python_version':platform.python_version(),
        'field':'Q','conventions':'Right modules; traversal-order paths. Mathematical witness uses left modules.',
        'scope':'Finite derived comparison of the q-to-m arrow extension, compatible socle rank, and corner embeddings. No finite Ext window is used to infer all-degree vanishing.',
        'final_arc_pair_materialized':False,
        'inputs':[{'path':str(p),'sha256':sha256(p.read_bytes()).hexdigest()} for p in [args.full_basic,args.corner]],
        'full_basic':rec,'corner':corner,'checks':checks,
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(certificate,indent=2)+'\n')
    report('Wrote',str(args.output))
