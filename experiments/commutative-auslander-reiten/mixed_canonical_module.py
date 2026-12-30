"""Source-independent native replay of the coupled X61 lift and graded Hom."""
from pathlib import Path
import argparse
import hashlib
import importlib.metadata
import json
import time
from types import SimpleNamespace
import qpa
parser=argparse.ArgumentParser(description=__doc__)
mode=parser.add_mutually_exclusive_group(required=True)
mode.add_argument('--verify',type=Path)
mode.add_argument('--generate',type=Path)
parser.add_argument('--ring-input',type=Path,default=Path('data/commutative-auslander-reiten/mixed-canonical-input.json'))
parser.add_argument('--module-input',type=Path,default=Path('data/commutative-auslander-reiten/canonical-cover-modules.json'))
args=parser.parse_args()
EXPECTED=json.loads(args.verify.read_text()) if args.verify else None
if EXPECTED is not None:
    coupled=EXPECTED['ring_input']
    columns=EXPECTED['module_columns']
    input_hash=EXPECTED['input_sha256']
else:
    coupled=json.loads(args.ring_input.read_text())
    columns=json.loads(args.module_input.read_text())['source_inputs']['module_columns']
    input_hash=hashlib.sha256(args.ring_input.read_bytes()).hexdigest()
supports=coupled['source_supports']
START=time.monotonic()
def report(stage=None,**data):
    print(json.dumps(dict(stage=stage,seconds=round(time.monotonic()-START,3),**data)),flush=True)
def check_equal(label,actual,expected):
    if actual!=expected:raise ValueError(f'certificate mismatch: {label}')
if EXPECTED is not None:
    check_equal('schema',EXPECTED['schema'],'bm58-x61-coupled-cubic-lift-v1')
    check_equal('field',EXPECTED['field'],'GF(2)')
report('source_independent_replay' if EXPECTED is not None else 'generation',engine=importlib.metadata.version('qpa-rust'))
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
Urelation = free.subrepresentation_inclusion(images)
Uprojection = Urelation.cokernel_projection()
U = Uprojection.range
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
def klinear(rows,n):
    return K.module_from_matrices([len(rows)],[]).homomorphism_to(K.module_from_matrices([n],[]),[rows])
def image_rows(rows,n):
    return klinear(rows,n).image_inclusion().vertex_matrices[0]

# Obtain an actual homogeneous basis through native graded-piece image maps.
udegree={}
for d in range(3):
    images=[]
    for z in abasis:
        word=z.external_representation[0][0]
        degree=0 if word==[1] else len(word)
        if degree==d:
            images.extend(Uprojection.image(g.act_by(z)).basis_coefficients for g in gens)
    udegree[d]=image_rows(images,31)
assert [len(udegree[d]) for d in range(3)]==[2,25,4]
xdegree={}
for d in range(4):
    vv=[]
    if d in udegree:
        vv.extend(V.element([row+[k.element(0)]*31]) for row in udegree[d])
    if d-1 in udegree:
        vv.extend(V.element([[k.element(0)]*31+row]) for row in udegree[d-1])
    xdegree[d]=image_rows([Xp.image(z).basis_coefficients for z in vv],61)
xhilbert=[len(xdegree[d]) for d in range(4)]
assert xhilbert==[2,27,29,3]
xweights=[d for d in range(4) for _ in xdegree[d]]
change_rows=[row for d in range(4) for row in xdegree[d]]
change=klinear(change_rows,61)
assert change.is_isomorphism
change_inv=change.inverse()
xlifts_hom=[Xp.preimage_representative(Xc.element([row])) for row in change_rows]
assert all(z is not None for z in xlifts_hom)
report('homogeneous_X',hilbert=xhilbert)

# Map S basis sections and the dual basis to the native tensor-pair model.
def word_a(word):
    z=A.one()
    for i in word:z=z*x[i]
    return z
swords=coupled['S_basis_words']
sbasis=[word_a(w) for w in swords]
canonical_pairs=[]
for w,a in zip(swords,sbasis,strict=True):
    derivative=A.zero()
    for pos,i in enumerate(w):
        if i==0:derivative=derivative+word_a(w[:pos]+w[pos+1:])
    canonical_pairs.append((a,derivative))
duality=klinear([[coords(s*b)[29] for s in sbasis] for b in abasis[1:]],29)
assert duality.is_isomorphism
for d in range(29):
    row=[k.element(int(i==d)) for i in range(29)]
    pre=duality.preimage_representative(duality.range.element([row]))
    assert pre is not None
    canonical_pairs.append((A.zero(),ae([0]+pre.basis_coefficients)))
rho=[]
for pair in canonical_pairs:
    rows=[]
    for z in xlifts_hom:
        old=Xp.image(act_v(z,pair)).basis_coefficients
        new=change_inv.image(change_inv.source.element([old])).basis_coefficients
        rows.append([v.representative for v in new])
    rho.append(rows)
if EXPECTED is not None:
    check_equal('canonical_actions',rho,EXPECTED['canonical_actions'])
rweights=coupled['weights']
assert all(not rho[r][a][b] or xweights[b]==xweights[a]+rweights[r]
           for r in range(58) for a in range(61) for b in range(61))
table=[[[0]*58 for _ in range(58)] for _ in range(58)]
mu=[[[0]*58 for _ in range(58)] for _ in range(58)]
for i,j,h,c in coupled['multiplication']:table[i][j][h]=c
for i,j,h,c in coupled['mu']:mu[i][j][h]=c
assert all(not c or rweights[h]==rweights[i]+rweights[j]
           for i,j,h,c in coupled['multiplication'])
assert all(not c or rweights[h]==rweights[i]+rweights[j]+1
           for i,j,h,c in coupled['mu'])
assert all(not c for plane in [mu[0]] for row in plane for c in row)
assert all(not c for plane in mu for c in plane[0])
def native_sc(table):
    return qpa.StructureConstantsAlgebra(k,[[[k.element(c) for c in row] for row in plane] for plane in table])
def module_from_basis_actions(conversion,actions):
    matrices=[]
    for arrow,coefficients in zip(conversion.algebra.quiver.arrows,conversion.generator_images[1:],strict=True):
        matrix=[[0]*61 for _ in range(61)]
        for r,c in enumerate(coefficients):
            if not c.is_zero:
                for a in range(61):
                    for b in range(61):matrix[a][b]^=actions[r][a][b]
        matrices.append((arrow[2],matrix))
    return conversion.algebra.module_from_matrices([61],matrices)
base_conversion=compact_quiver_presentation(native_sc(table))
M0=module_from_basis_actions(base_conversion,rho)
assert M0.radical_series()==[[3],[27],[28],[3]]
report('canonical_actions_checked',dimension=M0.dimension,top=M0.top().dimension,socle=M0.socle().dimension)

# The entire weight+1 deformation problem: gamma(1)=0 and
# gamma_i rho_j+rho_i gamma_j+gamma_(ij)=rho_(mu(i,j)).
xb={d:[a for a,w in enumerate(xweights) if w==d] for d in range(4)}
rb={d:[r for r,w in enumerate(rweights) if w==d] for d in range(5)}
variables=[(r,a,b) for r in range(1,58) for a in range(61)
           for b in xb.get(xweights[a]+rweights[r]+1,[])]
vindex={v:i for i,v in enumerate(variables)}
equations=[(i,j,a,b) for i in rb[1] for j in rb[1] for a in xb[0] for b in xb[3]]
assert len(variables)==2114 and len(equations)==1176
linear_rows=[[0]*len(equations) for _ in variables]
rhs=[]
for e,(i,j,a,b) in enumerate(equations):
    for c in xb[2]:
        if rho[j][c][b]:linear_rows[vindex[(i,a,c)]][e]^=1
    for c in xb[1]:
        if rho[i][a][c]:linear_rows[vindex[(j,c,b)]][e]^=1
    for r in rb[2]:
        if table[i][j][r]:linear_rows[vindex[(r,a,b)]][e]^=1
    rhs.append(sum(mu[i][j][r]*rho[r][a][b] for r in rb[3])%2)
boundary=klinear(linear_rows,len(equations))
rank=boundary.image_module().dimension
rhs_element=boundary.range.element([[k.element(c) for c in rhs]])
solution=(boundary.source.element([[k.element(c) for c in EXPECTED['solution']]])
          if EXPECTED is not None else boundary.preimage_representative(rhs_element))
certificate={
    'schema':'bm58-x61-coupled-cubic-lift-v1','field':'GF(2)',
    'engine':importlib.metadata.version('qpa-rust'),
    'input_sha256':input_hash,
    'X_weights':xweights,'R_weights':rweights,'X_hilbert':xhilbert,
    'canonical_actions':rho,'variables':[list(v) for v in variables],
    'equations':[list(e) for e in equations],'boundary_rows':linear_rows,'rhs':rhs,
    'rank':rank,'nullity':len(variables)-rank,'lift_exists':solution is not None,
    'ring_input':coupled,'module_columns':columns}
report('lift_solve',variables=len(variables),equations=len(equations),rank=rank,
       nullity=len(variables)-rank,lift_exists=solution is not None)
if solution is None:
    augmented_rank=klinear(linear_rows+[rhs],len(equations)).image_module().dimension
    certificate['augmented_rank']=augmented_rank
    assert augmented_rank==rank+1
    report('no_lift',augmented_rank=augmented_rank)
    raise SystemExit(0)
solution_ints=[c.representative for c in solution.basis_coefficients]
assert boundary.image(solution)==rhs_element
gamma=[[[0]*61 for _ in range(61)] for _ in range(58)]
for (r,a,b),c in zip(variables,solution_ints,strict=True):gamma[r][a][b]=c
assert all(not gamma[r][a][b] or xweights[b]==xweights[a]+rweights[r]+1
           for r in range(58) for a in range(61) for b in range(61))
assert max(xweights)-min(xweights)==3 and min(rweights[1:])==1
assert all(not c for row in gamma[0] for c in row)
# Each gamma_i*gamma_j and gamma_(mu(i,j)) has weight at least four
# on radical inputs, hence is zero. Unit inputs vanish by normalization.
report('all_order_weight_equations_verified')
certificate['solution']=solution_ints
certificate['gamma_sparse']=[[r,a,b] for (r,a,b),c in zip(variables,solution_ints,strict=True) if c]
table1=[[[c^d for c,d in zip(row,mrow,strict=True)] for row,mrow in zip(plane,mplane,strict=True)] for plane,mplane in zip(table,mu,strict=True)]
rho1=[[[c^d for c,d in zip(row,mrow,strict=True)] for row,mrow in zip(plane,mplane,strict=True)] for plane,mplane in zip(rho,gamma,strict=True)]
conversion1=compact_quiver_presentation(native_sc(table1))
M1=module_from_basis_actions(conversion1,rho1)
regular1=conversion1.algebra.indecomposable_projectives()[0]
certificate['fiber1']={'ring_radical_layers':regular1.radical_series(),'ring_socle':regular1.socle().dimension,
    'module_radical_layers':M1.radical_series(),'module_top':M1.top().dimension,
    'module_socle':M1.socle().dimension,'module_projective':M1.is_projective}
report('fiber1_checked',**certificate['fiber1'])
certificate['fiber1']['ext1_self']=M1.ext1_dimension(M1)
report('fiber1_Ext1',dimension=certificate['fiber1']['ext1_self'])

if EXPECTED is not None:
    for key,value in certificate.items():
        if key!='engine':check_equal(key,value,EXPECTED[key])
report('lift_and_Ext1_verified')
data=certificate
rho=data['canonical_actions']
xweights=data['X_weights'];rweights=data['R_weights']
xb={d:[i for i,w in enumerate(xweights) if w==d] for d in range(4)}
k=qpa.Field.prime(2)
def graded_hom(d):
    lo=min(0,-d);hi=max(3,3-d)
    js=list(range(lo,hi+1))
    vertices=[f'v{j-lo}' for j in js]
    arrows=[];source_actions=[];target_actions=[]
    for r in range(1,58):
        for j in range(lo,hi-rweights[r]+1):
            name=f'a{r}_{j-lo}'
            arrows.append((vertices[j-lo],vertices[j+rweights[r]-lo],name))
            source_rows=xb.get(j,[]);source_cols=xb.get(j+rweights[r],[])
            target_rows=xb.get(j+d,[]);target_cols=xb.get(j+rweights[r]+d,[])
            if source_rows and source_cols:
                source_actions.append((name,[[rho[r][a][b] for b in source_cols] for a in source_rows]))
            if target_rows and target_cols:
                target_actions.append((name,[[rho[r][a][b] for b in target_cols] for a in target_rows]))
    Q=qpa.PathAlgebra(k,qpa.Quiver(vertices,arrows))
    source=Q.module_from_matrices([len(xb.get(j,[])) for j in js],source_actions)
    target=Q.module_from_matrices([len(xb.get(j+d,[])) for j in js],target_actions)
    assert source.dimension==target.dimension==61
    return source.hom_dimension_to(target)
hom={}
for d in range(-3,4):
    hom[d]=graded_hom(d)
    report(weight=d,hom_dimension=hom[d])
variables=[tuple(v) for v in data['variables']]
hvars=[(a,b) for a in range(61) for b in xb.get(xweights[a]+1,[])]
hindex={v:i for i,v in enumerate(hvars)}
assert len(hvars)==924
rows=[[0]*len(variables) for _ in hvars]
for v,(r,a,b) in enumerate(variables):
    for c in xb.get(xweights[a]+1,[]):
        if rho[r][c][b]:rows[hindex[(a,c)]][v]^=1
    for c in xb.get(xweights[b]-1,[]):
        if rho[r][a][c]:rows[hindex[(c,b)]][v]^=1
K=qpa.PathAlgebra(k,qpa.Quiver(['k'],[]))
domain=K.module_from_matrices([924],[])
middle=K.module_from_matrices([2114],[])
target=K.module_from_matrices([1176],[])
gauge=domain.homomorphism_to(middle,[rows])
boundary=middle.homomorphism_to(target,[data['boundary_rows']])
assert gauge.compose(boundary).is_zero
rank=gauge.image_module().dimension
assert rank==924-hom[1]
out={'graded_Hom_dimensions':hom,'gauge_domain_dimension':924,'gauge_rank':rank,
     'boundary_rank':data['rank'],'cocycle_dimension':data['nullity'],
     'Ext1_internal_weight1':data['nullity']-rank,
     'gauge_rows_sparse':[[i for i,c in enumerate(row) if c] for row in rows]}
if EXPECTED is not None:
    check_equal('graded_hom',json.loads(json.dumps(out)),EXPECTED['graded_hom'])
else:
    certificate['graded_hom']=out
    args.generate.parent.mkdir(parents=True,exist_ok=True)
    args.generate.write_text(json.dumps(certificate,separators=(',',':'))+'\n')
report(gauge_rank=rank,Ext1_internal_weight1=out['Ext1_internal_weight1'])

report('verified' if EXPECTED is not None else 'generated',scope='GF(2), one coupled cubic lift, full weight-one constraint and gauge ranks, graded Hom')
