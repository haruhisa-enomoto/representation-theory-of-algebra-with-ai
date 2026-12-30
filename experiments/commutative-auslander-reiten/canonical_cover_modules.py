"""Generate or source-independently replay the exact l=e1 R58 certificate."""
from pathlib import Path
import argparse
import hashlib
import importlib.metadata
import json
import re
import time
from types import SimpleNamespace
import qpa

parser=argparse.ArgumentParser(description=__doc__)
mode=parser.add_mutually_exclusive_group(required=True)
mode.add_argument('--generate',type=Path,metavar='OUTPUT')
mode.add_argument('--verify',type=Path,metavar='CERTIFICATE')
parser.add_argument('--source',type=Path,default=Path('references/items/arxiv/2608.09701v1/source/Mainfilenew_revised_1_.tex'))
args=parser.parse_args()
EXPECTED=json.loads(args.verify.read_text()) if args.verify else None
START = time.monotonic()
def report(stage, **data):
    print(json.dumps(dict(stage=stage, seconds=round(time.monotonic()-START, 3), **data)), flush=True)

def check_equal(label,actual,expected):
    if actual != expected:
        raise ValueError(f'certificate mismatch: {label}')

SCHEMA='commutative-arc-r58-changed-modules-v1'
if EXPECTED is not None:
    check_equal('schema',EXPECTED['schema'],SCHEMA)
    check_equal('field',EXPECTED['field'],'GF(2)')
    supports=EXPECTED['source_inputs']['quadratic_supports']
    columns=EXPECTED['source_inputs']['module_columns']
    src=EXPECTED['source']
    source_sha256=EXPECTED['source_sha256']
    report('source_independent_replay',certificate=str(args.verify),engine=importlib.metadata.version('qpa-rust'))
else:
    src=args.source
    source=src.read_text()
    source_sha256=hashlib.sha256(src.read_bytes()).hexdigest()
    supports=eval('['+re.search(r'supports := \[(.*?)\n\];', source, re.S).group(1)+']', {'__builtins__': {}}, {})
    columns={label:[int(i) for i in raw.split(',')] for label,raw in re.findall(r'\b([ab][123]) := lin\(\[([0-9,]+)\]\);', source)}
assert len(supports) == 91
assert set(columns)=={'a1','a2','a3','b1','b2','b3'}
assert all(type(i) is int and 1<=i<=14 for row in supports for i in row)
assert all(type(i) is int and 1<=i<=14 for row in columns.values() for i in row)
k = qpa.Field.prime(2)
names = [f'x{i}' for i in range(1, 15)]
P = qpa.PathAlgebra(k, qpa.Quiver(['v'], [('v', 'v', n) for n in names]))
x = [P.generator(n) for n in names]
relations = [x[j]*x[i]-x[i]*x[j] for i in range(13) for j in range(i+1, 14)]
for (i, j), support in zip([(i,j) for i in range(1,14) for j in range(i,14)], supports, strict=True):
    linear = P.zero()
    for a in support:
        linear = linear+x[a-1]
    relations.append(x[i]*x[j]+x[0]*linear)
A = P.quotient(relations)
assert A.dimension() == '30'
x = [A.generator(n) for n in names]
rawbasis = A.canonical_basis()
quadratics = [a for a in rawbasis if len(a.external_representation[0][0]) == 2]
cubics = [a for a in rawbasis if len(a.external_representation[0][0]) == 3]
assert len(quadratics) == 14 and len(cubics) == 1
sigma = cubics[0]
abasis = [A.one()]+x+quadratics+[sigma]
awords = [tuple(a.external_representation[0][0]) for a in abasis]
assert len(set(awords)) == 30
wordindex = {w:i for i,w in enumerate(awords)}
def coords(a):
    out = [0]*30
    for w, c in a.external_representation:
        out[wordindex[tuple(w)]] = c.representative
    return out
def ae(row):
    ans = A.zero()
    for a, c in zip(abasis, row, strict=True):
        if not (c.is_zero if isinstance(c, qpa.Scalar) else c == 0):
            ans = ans+a
    return ans

# Find the exact A2 element dual to x1 through the Gorenstein pairing.
K = qpa.PathAlgebra(k, qpa.Quiver(['k'], []))
K14 = K.module_from_matrices([14], [])
pairing = [[coords(w*z)[29] for z in x] for w in quadratics]
dualmap = K14.homomorphism_to(K14, [pairing])
assert dualmap.is_isomorphism
uv = dualmap.preimage_representative(K14.element([[k.element(1)]+[k.element(0)]*13]))
assert uv is not None
ucoords = [c.representative for c in uv.basis_coefficients]
u = ae([0]*15+ucoords+[0])
assert [coords(z*u)[29] for z in x] == [1]+[0]*13

regular = A.indecomposable_projectives()[0]
free = qpa.MatrixModule.direct_sum([regular, regular])
gen = regular.minimal_generating_set()[0]
gens = [inc.image(gen) for inc in free.direct_sum_inclusions()]
def linear(indices):
    row = [0]*30
    for i in indices:
        row[i] ^= 1
    return ae(row)
images = [gens[0].act_by(linear(columns[f'a{i}']))+gens[1].act_by(linear(columns[f'b{i}'])) for i in range(1,4)]
U = free.subrepresentation_inclusion(images).cokernel()
assert U.dimension == 31 and U.radical_series() == [[2],[25],[4]]
ubasis = U.basis_elements()
assert all(z.act_by(sigma).is_zero for z in ubasis)
umatrix = [z.act_by(u).basis_coefficients for z in ubasis]
umap = U.homomorphism_to(U, [umatrix])
report('A_U', A_dimension=30, U_dimension=31, u_coordinates=ucoords, rank_u=umap.image_module().dimension)

# C basis: 1, x_i+delta_i1 epsilon, A2, sigma, epsilon*m_A.
zero = A.zero()
cbasis = [(A.one(), zero)]+[(a, A.one() if i == 0 else zero) for i,a in enumerate(x)]+[(a,zero) for a in quadratics]+[(sigma,zero)]+[(zero,a) for a in abasis[1:]]
assert len(cbasis) == 59
def ccoords(pair):
    a,b = pair
    ar,br = coords(a),coords(b)
    assert br[0] == ar[1]
    return ar+br[1:]
def cpair(row):
    a = ae(row[:30])
    b = ae([row[1]]+list(row[30:]))
    return a,b
def multiply_pair(p,q):
    return p[0]*q[0], p[0]*q[1]+p[1]*q[0]
products = [[[k.element(t) for t in ccoords(multiply_pair(a,b))] for b in cbasis] for a in cbasis]
Csc = qpa.StructureConstantsAlgebra(k, products)
cv = ccoords((sigma,u))
csc = Csc.element([k.element(t) for t in cv])
assert all(all(z.is_zero for z in (csc*b).coordinates) for b in Csc.basis_elements[1:])
Rquot = Csc.quotient_by_ideal_basis([[k.element(t) for t in cv]])
Rsc = Rquot.algebra
assert Rsc.dimension == 58
report('structure_constants', C_dimension=Csc.dimension, R_dimension=Rsc.dimension)
def compact_quiver_presentation(sc):
    """Generate a finite border presentation; all linear solves use QPA.

    QPA's direct conversion enumerates every path up to the Loewy length.
    Here a native image-space test chooses monomials forming a basis, and
    native quotient operations certify the resulting smaller presentation.
    """
    series=sc.radical_series
    n=sc.dimension
    m2quot=sc.quotient_by_ideal_basis(series[2])
    target=K.module_from_matrices([m2quot.algebra.dimension],[])
    generator_rows=[]
    projected=[]
    spanmap=None
    for row in series[1]:
        prow=m2quot.project(sc.element(row)).coordinates
        vector=target.element([prow])
        if vector.is_zero or (spanmap is not None and spanmap.preimage_representative(vector) is not None):
            continue
        generator_rows.append(row)
        projected.append(prow)
        spanmap=K.module_from_matrices([len(projected)],[]).homomorphism_to(target,[projected])
    generator_names=[f'g{i}' for i in range(len(generator_rows))]
    path=qpa.PathAlgebra(k,qpa.Quiver(['v'],[('v','v',name) for name in generator_names]))
    pgenerators=[path.generator(name) for name in generator_names]
    sgenerators=[sc.element(row) for row in generator_rows]
    target=K.module_from_matrices([n],[])
    identity=sc.find_multiplicative_identity()
    basis_sc=[identity]
    basis_paths=[path.one()]
    basis_rows=[identity.coordinates]
    spanmap=K.module_from_matrices([1],[]).homomorphism_to(target,[basis_rows])
    rels=[]
    index=0
    while index<len(basis_sc):
        for g,pg in zip(sgenerators,pgenerators,strict=True):
            product=basis_sc[index]*g
            word=basis_paths[index]*pg
            preimage=spanmap.preimage_representative(target.element([product.coordinates]))
            if preimage is None:
                basis_sc.append(product)
                basis_paths.append(word)
                basis_rows.append(product.coordinates)
                spanmap=K.module_from_matrices([len(basis_rows)],[]).homomorphism_to(target,[basis_rows])
            else:
                rel=word
                for coefficient,pword in zip(preimage.basis_coefficients,basis_paths,strict=True):
                    if not coefficient.is_zero:
                        rel=rel-pword
                rels.append(rel)
        index+=1
    assert len(basis_sc)==n
    algebra=path.quotient(rels)
    assert algebra.dimension()==str(n)
    assert algebra.is_admissible
    report('border_presentation',dimension=n,arrows=len(generator_names),relations=len(rels))
    return SimpleNamespace(algebra=algebra.as_quiver_algebra(),generator_images=[identity.coordinates]+generator_rows,loewy_length=len(series)-1)

Cconversion = compact_quiver_presentation(Csc)
C = Cconversion.algebra
report('C_conversion', arrows=len(C.quiver.arrows), loewy=Cconversion.loewy_length)
Rconversion = compact_quiver_presentation(Rsc)
R = Rconversion.algebra
Rregular = R.indecomposable_projectives()[0]
assert Rregular.dimension == 58 and Rregular.socle().dimension == 1
report('R_conversion', arrows=len(R.quiver.arrows), radical_layers=Rregular.radical_series(), socle=Rregular.socle().dimension)

def pairmatrix(pair):
    a,b = pair
    am = [z.act_by(a).basis_coefficients for z in ubasis]
    bm = [z.act_by(b).basis_coefficients for z in ubasis]
    return [ar+br for ar,br in zip(am,bm,strict=True)]+[[0]*31+ar for ar in am]
assert len(Cconversion.generator_images) == 1+len(C.quiver.arrows)
cmatrices = [(arrow[2], pairmatrix(cpair(row))) for arrow,row in zip(C.quiver.arrows,Cconversion.generator_images[1:],strict=True)]
V = C.module_from_matrices([62], cmatrices)
cmap = V.homomorphism_to(V, [pairmatrix((sigma,u))])
assert cmap.compose(cmap).is_zero
rank_c = cmap.image_module().dimension
Yinc = cmap.kernel_inclusion()
Yc = Yinc.source
Xp = cmap.cokernel_projection()
Xc = Xp.range
report('C_modules', V_dimension=V.dimension, c_rank=rank_c, X_dimension=Xc.dimension, Y_dimension=Yc.dimension)

# Descend the checked C modules through C/(c). All induced matrices are
# constructed using native QPA maps and preimages, then relation-checked by R.
r_pairs = [cpair(Rquot.lift(Rsc.element(row)).coordinates) for row in Rconversion.generator_images[1:]]
def act_v(z,pair):
    row = z.basis_coefficients
    first = U.element([row[:31]])
    second = U.element([row[31:]])
    a,b = pair
    return V.element([first.act_by(a).basis_coefficients+(first.act_by(b)+second.act_by(a)).basis_coefficients])
xlifts = [Xp.preimage_representative(z) for z in Xc.basis_elements()]
assert all(z is not None for z in xlifts)
ylifts = [Yinc.image(z) for z in Yc.basis_elements()]
xmatrices = []
ymatrices = []
for arrow,pair in zip(R.quiver.arrows,r_pairs,strict=True):
    xmatrices.append((arrow[2], [Xp.image(act_v(z,pair)).basis_coefficients for z in xlifts]))
    rows=[]
    for z in ylifts:
        preimage=Yinc.preimage_representative(act_v(z,pair))
        assert preimage is not None
        rows.append(preimage.basis_coefficients)
    ymatrices.append((arrow[2],rows))
X=R.module_from_matrices([Xc.dimension],xmatrices)
Y=R.module_from_matrices([Yc.dimension],ymatrices)
hrelations=[]
for z in V.basis_elements():
    preimage=Yinc.preimage_representative(cmap.image(z))
    assert preimage is not None
    hrelations.append(Y.element([preimage.basis_coefficients]))
Hinc=Y.subrepresentation_inclusion(hrelations)
assert Hinc.source.dimension == rank_c
H=Hinc.cokernel()

def ints(rows):
    return [[c.representative if isinstance(c,qpa.Scalar) else c for c in row] for row in rows]
certificate={
    'schema':SCHEMA,
    'source':str(src),'source_sha256':source_sha256,
    'source_inputs':{'quadratic_supports':supports,'module_columns':columns},
    'engine':importlib.metadata.version('qpa-rust'),'field':'GF(2)',
    'conventions':'right modules, row action, l=e1',
    'A_basis_words':[list(w) for w in awords], 'u_coordinates_A2':ucoords,
    'C_multiplication':[[[[i,c.representative] for i,c in enumerate(row) if not c.is_zero] for row in plane] for plane in products],
    'c_C_coordinates':cv,
    'R_quotient_lifts':ints(Rquot.lifts),
    'R_generator_images':ints(Rconversion.generator_images),
    'R_radical_layers':Rregular.radical_series(),
    'rank_c':rank_c, 'modules':{}}
modules=[('X_coker',X),('Y_kernel',Y),('H_middle',H)]
for label,M in modules:
    record={'dimension':M.dimension,'radical_layers':M.radical_series(),'top':M.top().dimension,'socle':M.socle().dimension,'is_projective':M.is_projective,'arrow_matrices':[ints(rows) for rows in M.arrow_matrices]}
    certificate['modules'][label]=record
    report('module',label=label,**{a:b for a,b in record.items() if a!='arrow_matrices'})
    if args.generate:
        args.generate.parent.mkdir(parents=True,exist_ok=True)
        args.generate.write_text(json.dumps(certificate,separators=(',',':'))+'\n')
if EXPECTED is not None:
    for key,value in certificate.items():
        if key not in {'modules','engine'}:
            check_equal(key,value,EXPECTED[key])
    check_equal('module labels',set(certificate['modules']),set(EXPECTED['modules']))
    for label,record in certificate['modules'].items():
        for key,value in record.items():
            check_equal(f'{label}.{key}',value,EXPECTED['modules'][label][key])
    report('inputs_and_modules_verified')
for label,M in modules:
    record=certificate['modules'][label]
    if record['top']>record['socle']:
        # Finite-field vector-space duality identifies Ext1(M,M) with
        # Ext1(DM,DM), over the opposite algebra, reducing cover rank here.
        dual=M.dual()
        assert dual.top().dimension==record['socle']
        record['ext1_self']=dual.ext1_dimension(dual)
        record['ext1_method']='native Ext1 on native vector-space dual'
    else:
        record['ext1_self']=M.ext1_dimension(M)
        record['ext1_method']='native direct'
    report('Ext1',label=label,dimension=record['ext1_self'])
    if EXPECTED is not None:
        check_equal(f'{label}.ext1_self',record['ext1_self'],EXPECTED['modules'][label]['ext1_self'])
    else:
        args.generate.write_text(json.dumps(certificate,separators=(',',':'))+'\n')
report('verified' if EXPECTED is not None else 'generated',scope='GF(2), l=e1, three modules and their first self-Ext only')
