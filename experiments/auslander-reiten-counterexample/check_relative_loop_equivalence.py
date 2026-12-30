"""Certify the two square-zero relative loops and their extension classes.

The two classes span the same one-dimensional Ext group. The mathematical
note extends this finite check to all free dual-number embeddings in
eCe and explains the scope of the resulting obstruction to size reduction.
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
mode=parser.add_mutually_exclusive_group(required=True)
mode.add_argument('--output',type=Path)
mode.add_argument('--verify',type=Path)
args=parser.parse_args()
start=time.monotonic();k=qpa.Field.rational()
saved=json.loads(args.verify.read_text()) if args.verify else None
input_path=Path('data/auslander-reiten-counterexample/arc-7708-quotient.json')
rec=saved['full_basic'] if saved else json.loads(input_path.read_text())['full_basic']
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
b=make(False);bp=b.indecomposable_projectives()
assert int(b.dimension())==116
report('base',b.dimension())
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
qa=qpa.QuiverAlgebra.from_quotient_algebra(b)
kk=qa.right_module_over_path_algebra_with_dimensions([0,0,1,0,1],[('a14',[[sc(1)]])])
pm=bp[2];gen=pm.minimal_generating_set()[0]
y=word(b,['a11','a13'])-word(b,['a12','a14'])-b.generator('a10').scale_left(sc(2))
assert (y*y).is_zero
sq=b.simple_modules()[4];cover0=sq.projective_cover();wi=cover0.kernel_inclusion();cover1=wi.source.projective_cover()
f0=align(next(v for v in kk.basis_elements() if v.support_vertices==[5]).hom_from_projective(),cover0.source,kk)
answer=[];oldn=None
for label,z in [('x',b.generator('a10')),('y',y)]:
 cut=pm.subrepresentation_inclusion([gen.act_by_quotient_element(v) for v in [b.generator('a8'),b.generator('a9'),z]])
 t=cut.cokernel();tt=t.top_projection();kr=kk.radical_inclusion()
 iso=tt.range.isomorphism_to(kr.source);assert iso is not None
 mu=tt.compose(iso).compose(kr);ni=mu.kernel_inclusion();n=ni.source
 assert t.dimension_vector==[0,0,2,1,1]
 assert n.dimension_vector==[0,0,1,1,1]
 assert n.top().dimension_vector==[0,0,0,1,1]
 assert n.socle().dimension_vector==[0,0,1,0,0]
 if oldn is None:oldn=n
 iso=n.isomorphism_to(oldn);assert iso is not None
 ex=wi.source.ext1(oldn)
 f1=lift_through(mu,cover1.compose(wi).compose(f0));assert f1 is not None
 fi=align(ex.syzygy_inclusion,target=f1.source)
 delta=factor(fi.compose(f1),ni).compose(iso)
 coeff=ex.coefficients(delta);assert coeff is not None
 out={'loop':label,'T_dimension_vector':t.dimension_vector,
      'N_dimension_vector':n.dimension_vector,
      'Ext2_dimension':ex.dimension,'class_coordinates':[str(v) for v in coeff]}
 answer.append(out);report(out)

assert [v['Ext2_dimension'] for v in answer]==[1,1]
assert [v['class_coordinates'] for v in answer]==[['1'],['-2']]
# Check freeness of the two loop embeddings on both C sides.
cp=qpa.PathAlgebra(k,qpa.Quiver(['e','f'],[('e','e','x'),('e','f','u'),('f','e','t')]))
x,u,t=[cp.generator(name) for name in ['x','u','t']]
c=cp.quotient([x*x,u*t*u-(x*u).scale_left(sc(3)),t*u*t-(t*x).scale_left(sc(6))])
x,u,t=[c.generator(name) for name in ['x','u','t']]
y=u*t-x.scale_left(sc(2));z=y*x
assert (x*x).is_zero and (y*y).is_zero and x*y==z.scale_left(sc(2))
assert z*z==c.zero() and not z.is_zero
freeness=[]
for opposite in [False,True]:
    cc=c.opposite() if opposite else c
    reg=qpa.MatrixModule.direct_sum(cc.indecomposable_projectives())
    vectors=[v for v in reg.basis_elements() if v.support_vertices==[1]]
    assert len(vectors)==6
    loops=[poly.opposite() if opposite else poly for poly in [x,y,z]]
    ranks=[module_span_rank(reg,[v.act_by_quotient_element(poly) for v in vectors]) for poly in loops]
    assert ranks==[3,3,1]
    freeness.append({'side':'left' if opposite else 'right','dimension':6,'ranks_x_y_yx':ranks})
# Scalar Cartan arithmetic is separate from all module operations above.
import sympy
cartan_det=int(sympy.Matrix(rec['cartan']).det())
assert cartan_det!=0
result={'extension_classes':answer,'freeness':freeness,'full_basic_Cartan_determinant':cartan_det}
if saved:
    assert saved['checks']==result
    report('Verified relative-loop certificate')
else:
    certificate={'date':datetime.now().astimezone().isoformat(),'agent':'/root',
        'backend':'Python QPA','qpa_version':version('qpa-rust'),'python_version':platform.python_version(),
        'field':'Q','conventions':'Right modules; traversal-order paths.',
        'scope':'Two derived two-extension classes over B0; freeness ranks for x, y and yx on both seed sides; Cartan determinant. No final ARC pair.',
        'input':str(input_path),'input_sha256':sha256(input_path.read_bytes()).hexdigest(),
        'full_basic':rec,'checks':result,'elapsed_seconds':time.monotonic()-start}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(certificate,indent=2)+'\n')
    report('Wrote',args.output)
