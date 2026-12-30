"""Native finite resolution prefix and self-Ext of the corrected adjacent cone."""
import argparse,json,time
from fractions import Fraction
from pathlib import Path
from importlib.metadata import version
import qpa

ap=argparse.ArgumentParser(description=__doc__)
mode=ap.add_mutually_exclusive_group()
mode.add_argument('--generate',type=Path);mode.add_argument('--verify',type=Path)
args=ap.parse_args();expected=json.loads(args.verify.read_text()) if args.verify else None
start=time.monotonic()
def report(stage,**kw):print(json.dumps(dict(stage=stage,seconds=round(time.monotonic()-start,3),**kw)),flush=True)
k=qpa.Field.rational();sc=lambda a:k.element(Fraction(a).numerator,Fraction(a).denominator)
names=['uA','vA','wA','zA','tA','vB','xB','yB','zB']
P=qpa.PathAlgebra(k,qpa.Quiver(['p'],[('p','p',name) for name in names]))
u,v,w,z,t,V,X,Y,Z=xs=[P.generator(name) for name in names]
relations=[u*u,v*v,w*z,(u*w).scale_left(sc(2))+v*w,u*z+v*z,
           w*w+(u*t).scale_left(sc(2))-v*t-V*w,z*z+u*t-v*t,w*t,z*t,t*t,
           V*V,Z*Z,X*Y,V*X+(X*Z).scale_left(sc(2)),V*Y+Y*Z,V*X+Y*Y,V*Y-X*X]
relations += [xs[j]*xs[i]-xs[i]*xs[j] for i in range(9) for j in range(i+1,9)]
def encode(x):return [[list(word),str(c)] for word,c in x.external_representation]
encoded_relations=[encode(x) for x in relations]
R=P.quotient(relations);assert R.dimension()=='96'
u,v,w,z,t,V,X,Y,Z=[R.generator(name) for name in names];zero=R.zero();one=R.one()
def zeros(r,c):return [[zero for _ in range(c)] for _ in range(r)]
def ident(n):return [[one if i==j else zero for j in range(n)] for i in range(n)]
def mm(a,b):
    out=zeros(len(a),len(b[0]))
    for i in range(len(a)):
        for h in range(len(b)):
            if a[i][h]==zero:continue
            for j in range(len(b[0])):
                if b[h][j]!=zero:out[i][j]=out[i][j]+a[i][h]*b[h][j]
    return out
def add(a,b):return [[x+y for x,y in zip(ar,br)] for ar,br in zip(a,b)]
def kron(a,b):return [[a[i][j]*b[h][l] for j in range(len(a[0])) for l in range(len(b[0]))] for i in range(len(a)) for h in range(len(b))]
def da(i,b=1):return [[u,w.scale_left(sc(b*2**(i-1)))],[z,v]]
def h(i,b=2):return [[-w,t.scale_left(sc(b*2**i))],[zero,zero]]
def tau(i,b=2):return [[zero,w.scale_left(sc(b*2**i))],[zero,zero]]
def an(j):return sum((Fraction(1,2**l) for l in range(1,(j+1)//2+1)),Fraction(0)) if j>=0 else Fraction(0)
def cn(j):return sum((Fraction(l,2**(l+1)) for l in range(1,(j+1)//2+1)),Fraction(0)) if j>=0 else Fraction(0)
def th(j):return [[V.scale_left(sc(an(j))),zero],[zero,Z.scale_left(sc(-an(j-1)))]]
def kh(j):return [[V.scale_left(sc(cn(j))),zero],[zero,Z.scale_left(sc(-cn(j-1)))]]
def db(j):return [[V,Y],[X.scale_left(sc(2**j)),Z]]
def eta(j):return [[zero,zero],[X.scale_left(sc(2**(j-1))),zero]]
def put(out,block,row,col,scale=1):
    for i,br in enumerate(block):
        for j,x in enumerate(br):out[row+i][col+j]=out[row+i][col+j]+x.scale_left(sc(scale))
def components(n):
    out=[zeros(4*n+2,4*n+6) for _ in range(3)]
    put(out[0],da(n),0,0)
    put(out[0],kron(ident(2),[[one],[zero]]),2,0,(-1)**(n-1))
    for j in range(n+1):
        i=n-j;src=2+4*j
        if i>=1:
            put(out[0],kron(da(i,2),ident(2)),2+4*j,src)
            put(out[1],kron(tau(i-1),th(j)),2+4*j,src)
            put(out[2],kron(mm(h(i-1),tau(i-1)),kh(j)),2+4*j,src,-1)
        if j>=1:
            put(out[0],kron(ident(2),db(j)),2+4*(j-1),src,(-1)**i)
            put(out[1],kron(h(i),eta(j)),2+4*(j-1),src,(-1)**i)
    return out
all_components=[components(n) for n in [1,2,3]]
for a,b in zip(all_components,all_components[1:]):
    for degree in range(5):
        product=zeros(len(a[0]),len(b[0][0]))
        for i in range(3):
            j=degree-i
            if 0<=j<3:product=add(product,mm(a[i],b[j]))
        assert all(x==zero for row in product for x in row),degree
encoded_components=[[[[encode(x) for x in row] for row in mat] for mat in parts] for parts in all_components]
if expected:
    if expected['ring_presentation']['relations']!=encoded_relations:raise ValueError('certificate mismatch: ring relations')
    if expected['differential_components']!=encoded_components:raise ValueError('certificate mismatch: differential_components')
ds=[add(add(parts[0],parts[1]),parts[2]) for parts in all_components]
report('complex',ranks=[6,10,14,18],first_two_polynomial_products_zero=True)
regular=R.indecomposable_projectives()[0]
def cokernel(mat):
    free=qpa.MatrixModule.direct_sum([regular]*len(mat))
    gen=regular.minimal_generating_set()[0]
    gens=[inc.image(gen) for inc in free.direct_sum_inclusions()]
    images=[]
    for j in range(len(mat[0])):
        row=free.element([[sc(0)]*free.dimension])
        for i in range(len(mat)):
            if mat[i][j]!=zero:row=row+gens[i].act_by(mat[i][j])
        images.append(row)
    relation=free.subrepresentation_inclusion(images)
    projection=relation.cokernel_projection()
    return projection.range, [projection.image(g) for g in gens], relation.source.dimension

K=qpa.PathAlgebra(k,qpa.Quiver(['k'],[]));spaces={}
def space(n):
    if n not in spaces:spaces[n]=K.module_from_matrices([n],[])
    return spaces[n]
def homrows(mat,target):
    cache={};basis=target.basis_elements()
    def act(a):
        key=tuple((tuple(word),str(c)) for word,c in a.external_representation)
        if key not in cache:cache[key]=[b.act_by(a).basis_coefficients for b in basis]
        return cache[key]
    rows=[]
    for mr in mat:
        blocks=[act(a) for a in mr]
        for b in range(target.dimension):rows.append([c for block in blocks for c in block[b]])
    return rows
def linmap(rows):return space(len(rows)).homomorphism_to(space(len(rows[0])),[rows])
M,mgens,first_free_rank=cokernel(ds[0]);assert M.dimension==192
report('module',dimension=M.dimension,layers=M.radical_series())
free_ranks=[first_free_rank]
report('free_rank',degree=1,source=960,target=576,rank=first_free_rank)
for n,mat in enumerate(ds[1:],2):
    transposed=[[mat[i][j] for i in range(len(mat))] for j in range(len(mat[0]))]
    rows=homrows(transposed,regular)
    rank=linmap(rows).image_module().dimension;free_ranks.append(rank)
    report('free_rank',degree=n,source=len(rows),target=len(rows[0]),rank=rank)
assert free_ranks==[384,576,768]
assert 960-free_ranks[0]==free_ranks[1] and 1344-free_ranks[1]==free_ranks[2]
ranks=[];Hom_dimensions=[]
for n,mat in enumerate(ds,1):
    rows=homrows(mat,M);rank=linmap(rows).image_module().dimension;ranks.append(rank);Hom_dimensions.append(len(rows))
    report('Hom_rank',degree=n,source=len(rows),target=len(rows[0]),rank=rank)
Hom_dimensions.append(len(rows[0]))
result={'End':6*192-ranks[0],'Ext1':10*192-ranks[0]-ranks[1],'Ext2':14*192-ranks[1]-ranks[2]}
report('result',**result)
certificate={'schema':'js-adjacent-corrected-cone-v1','engine':version('qpa-rust'),'field':'Q','parameters':{'alpha_A':'2','alpha_B':'2','source_module_parameter':'1','target_module_parameter':'2','cone_parameter':'1','adjacent_arrow':'e1','adjacent_parameter':'1'},'conventions':{'modules':'native right modules over a commutative quotient','presentation':'column matrices, target free generators by rows','block_order':'source U block, then coefficient-resolution blocks in increasing j; A index outer and coefficient index inner','path_encoding':'identity is [1], variable arrows are indexed2 through10 in variable order'},'ring_presentation':{'vertices':['p'],'variables':names,'relations':encoded_relations},'ring_dimension':96,'ring_layers':regular.radical_series(),'free_resolution_ranks':[6,10,14,18],'free_map_ranks':free_ranks,'finite_exact_at_free_degrees':[1,2],'differential_components':encoded_components,'differential_components_order':['constant','cone_parameter','cone_parameter_squared'],'polynomial_products_degrees':[0,1,2,3,4],'first_two_polynomial_products_zero':True,'module_dimension':M.dimension,'module_layers':M.radical_series(),'Hom_dimensions':Hom_dimensions,'Hom_ranks':ranks,'result':result}
if expected:
    for key,value in certificate.items():
        if key!='engine' and expected[key]!=value:raise ValueError(f'certificate mismatch: {key}')
    report('verified')
else:
    output=args.generate or Path(__file__).with_name('certificate.json');output.write_text(json.dumps(certificate,separators=(',',':'))+'\n');report('saved',path=str(output))
