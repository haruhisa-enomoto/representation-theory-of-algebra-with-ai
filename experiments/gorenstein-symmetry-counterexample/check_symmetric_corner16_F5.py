"""Cut the symmetric source at p; QPA owns all module/algebra operations."""
import json,re,time,resource
from fractions import Fraction
from pathlib import Path
import qpa
resource.setrlimit(resource.RLIMIT_AS,(16*1024**3,16*1024**3))
import argparse
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output-directory',type=Path,default=Path('data/gorenstein-symmetry-counterexample'))
args=parser.parse_args()
OUT=args.output_directory
OUT.mkdir(parents=True,exist_ok=True)
def scalar_string(value):
    return str(value.representative)
def parse(field,x):
    f=Fraction(x);return field.element(f.numerator,f.denominator)
def module_record(m):
    return {'dimension_vector':m.dimension_vector,'arrow_matrices':[[[scalar_string(x) for x in row] for row in mat] for mat in m.arrow_matrices]}
def algebra_record(a):
    return {'vertices':a.quiver.vertices,'arrows':a.quiver.arrows,'relations':[[[scalar_string(c),[g.name for g in path.walk_or_vertex()]] for path,c in r.terms] for r in a.relations]}
def make_algebra(field, source, include_dual):
    arrows = source["arrows"] if include_dual else source["arrows"][:-1]
    paths = qpa.PathAlgebra(field, qpa.Quiver(source["vertices"], [tuple(a) for a in arrows]))

    def relation(expression):
        terms = re.findall(r"\((-?\d+)\)\*([A-Za-z0-9_*^]+)", expression)
        assert "+".join(f"({c})*{w}" for c, w in terms) == expression
        value = paths.zero()
        for coefficient, word in terms:
            term = None
            for factor in word.split("*"):
                name, separator, exponent = factor.partition("^")
                for _ in range(int(exponent) if separator else 1):
                    term = paths.generator(name) if term is None else term * paths.generator(name)
            value = value + term.scale_left(field.element(int(coefficient)))
        return value

    relations = source["relations"] if include_dual else source["relations"][:21]
    return paths.quotient([relation(s) for s in relations])



start=time.monotonic(); field=qpa.Field.prime(5)
data=json.loads(Path('data/gorenstein-symmetry-counterexample/socle-free-rational-bridge.json').read_text())
E=make_algebra(field,data['E_presentation'],True)
core=E.opposite()
W=qpa.QuiverAlgebra.from_quotient_algebra(core).right_module_over_path_algebra_with_dimensions(data['W']['dimension_vector'],[(a[2],[[parse(field,x) for x in row] for row in mat]) for a,mat in zip(core.quiver.arrows,data['W']['arrow_matrices'],strict=True)])
assert W is not None
a=E.generator('t1_f')*E.generator('u1_f')
b=E.generator('t2_f')*E.generator('u2_f')
c=E.generator('t1_f')*E.generator('t2_e')*E.generator('w')*E.generator('u1_e')*E.generator('u2_f')
assert all(x.pow(2).is_zero for x in [a,b,c])
assert (a*b-b*a).is_zero and (a*c+c*a).is_zero and (b*c+c*b).is_zero
# These eight QPA normal forms are distinct nonzero monomials, so they
# identify the presented8-dimensional algebra with the p corner.
monomials=[E.generator('ff'),a,b,c,a*b,a*c,b*c,a*b*c]
assert all(not x.is_zero and len(x.normalized().representative.terms)==1 for x in monomials)
assert len({str(x.normalized().representative.terms[0][0]) for x in monomials})==8
paths=qpa.PathAlgebra(field,qpa.Quiver(['p'],[('p','p',x) for x in ['a','b','c']]))
aa,bb,cc=[paths.generator(x) for x in ['a','b','c']]
corner=paths.quotient([aa*aa,bb*bb,cc*cc,aa*bb-bb*aa,aa*cc+cc*aa,bb*cc+cc*bb])
assert corner.dimension()=='8'
B=qpa.QuiverAlgebra.from_quotient_algebra(corner)
wbasis=[x for x in W.basis_elements() if x.support_vertices==[4]]
assert len(wbasis)==19
mats=[[x.act_by_quotient_element(g.opposite()).external_representation[3] for x in wbasis] for g in [a,b,c]]
wp=B.right_module_over_path_algebra_with_dimensions([19],list(zip(['a','b','c'],mats,strict=True)))
assert wp is not None and wp.dimension==19
print('corner',B.quotient_algebra.dimension(),'Wp',wp.dimension_vector,'time',time.monotonic()-start,flush=True)
# Explicit trivial extension: the Frobenius Nakayama map of B negates
# a,b and fixes c, so its dual generator d has these commutation rules.
spth=qpa.PathAlgebra(field,qpa.Quiver(['p'],[('p','p',x) for x in ['a','b','c','d']]))
aa,bb,cc,dd=[spth.generator(x) for x in ['a','b','c','d']]
S=spth.quotient([aa*aa,bb*bb,cc*cc,dd*dd,aa*bb-bb*aa,aa*cc+cc*aa,bb*cc+cc*bb,aa*dd+dd*aa,bb*dd+dd*bb,cc*dd-dd*cc])
assert S.dimension()=='16'
SB=qpa.QuiverAlgebra.from_quotient_algebra(S)
zero=[[field.element(0) for _ in range(19)] for _ in range(19)]
infl=SB.right_module_over_path_algebra_with_dimensions([19],list(zip(['a','b','c'],mats,strict=True))+[('d',zero)])
assert infl is not None
simple=S.simple_modules()[0]
reg=S.indecomposable_projectives()[0]
soc=simple.hom_basis_to(reg)
assert len(soc)==1 and soc[0].is_injective
cosyz=soc[0].cokernel()
assert cosyz.dimension==15
parts=infl.decompose()
print('Wparts',[m.dimension for m in parts],'time',time.monotonic()-start,flush=True)
selected=qpa.MatrixModule.make_basic([reg,cosyz]+parts)
print('selected',[m.dimension for m in selected],flush=True)
hom=[[len(x.hom_basis_to(y)) for x in selected] for y in selected]
print('Cartan',hom,'Enddimension',sum(map(sum,hom)),flush=True)
record={'field':'F5','corner':algebra_record(B.quotient_algebra),'symmetric_corner':algebra_record(S),'Wp':module_record(wp),'selected':[module_record(m) for m in selected],'Cartan_rows_targets':hom,'elapsed':time.monotonic()-start}
(OUT/'corner16_F5_modules.json').write_text(json.dumps(record,indent=2)+'\n')
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form as hnf
C=sp.Matrix(hom)
if C.det():
    passes=[all(x.q==1 for x in D.inv()*D.T) for D in [C,C.T]]
else:
    passes=[hnf(D)==hnf(D.row_join(D.T)) for D in [C,C.T]]
print('Cartan lattice tests',passes,flush=True)
record['Cartan_lattice_passes']=passes
(OUT/'corner16_F5_modules.json').write_text(json.dumps(record,indent=2)+'\n')
if not any(passes):
    print('Both regular injective dimensions infinite by Cartan lattice obstruction',flush=True)


# Every nonempty subset is checked; this is not a bounded module search.
import sympy as s
C=s.Matrix(record['Cartan_rows_targets'])
results=[]
for mask in range(1,32):
    ix=[i for i in range(5) if mask>>i&1]
    A=C.extract(ix,ix);det=A.det()
    row={'mask':mask,'indices':ix,'dimension':int(sum(A)),'determinant':int(det),'nonprojective_types':sum(i>0 for i in ix)}
    for key,B in [('columns',A),('rows',A.T)]:
        if det:
            D=B.inv()*B.T
            bad=[(i,j,str(D[i,j])) for i in range(len(ix)) for j in range(len(ix)) if D[i,j].q!=1]
            row[key+'_passes']=not bad;row[key+'_witness']=bad[0] if bad else None
        else:
            row[key+'_passes']=hnf(B)==hnf(B.row_join(B.T));row[key+'_witness']='HNF'
    results.append(row)
assert all(not(r['columns_passes'] or r['rows_passes']) for r in results if r['nonprojective_types']>=2)
assert sum(r['columns_passes'] or r['rows_passes'] for r in results)==9
(OUT/'corner16_F5_subset_lattice.json').write_text(json.dumps({'module_dimensions':[16,15,1,9,9],'results':results},indent=2)+'\n')
print('Exact31-case scope:22 both-side lattice exclusions;9 one-complement/selfinjective GSC cases')
