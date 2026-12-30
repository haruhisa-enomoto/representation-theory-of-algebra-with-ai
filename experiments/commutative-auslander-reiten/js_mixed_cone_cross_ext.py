"""Native cross Ext for the unchanged and changed96 pure-cone summands."""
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
def qdim(j):return 3 if j==0 else 2
def offsets(n):
    out=[];at=0
    for j in range(n+1):out.append(at);at+=2*qdim(j)
    return out
def da(i):return [[u,w.scale_left(sc(2**(i-1)))],[z,v]]
def h(i):return [[-w,t.scale_left(sc(2**i))],[zero,zero]]
def tau(i):return [[zero,w.scale_left(sc(2**i))],[zero,zero]]
def sb(j):
    out=zeros(qdim(j),qdim(j));out[1 if j==0 else 0][1 if j==0 else 0]=V+Z;return out
def db(j):
    out=[[V,Y],[X.scale_left(sc(2**j)),Z]]
    return [[zero,zero]]+out if j==1 else out
def eta(j):
    out=[[zero,zero],[X.scale_left(sc(2**(j-1))),zero]]
    return [[zero,zero]]+out if j==1 else out
def put(out,block,row,col,scale=1):
    for i,br in enumerate(block):
        for j,x in enumerate(br):out[row+i][col+j]=out[row+i][col+j]+x.scale_left(sc(scale))
def components(n):
    out=[zeros(6+4*(n-1),6+4*n) for _ in range(3)]
    src=offsets(n);dst=offsets(n-1)
    for j in range(n+1):
        i=n-j
        if i>=1:
            put(out[0],kron(da(i),ident(qdim(j))),dst[j],src[j])
            put(out[1],kron(tau(i-1),sb(j)),dst[j],src[j])
        if j>=1:
            put(out[0],kron(ident(2),db(j)),dst[j-1],src[j],(-1)**i)
            put(out[1],kron(h(i),eta(j)),dst[j-1],src[j],(-1)**i)
            put(out[2],kron(mm(h(i),h(i)),eta(j)),dst[j-1],src[j],Fraction((-1)**i,2))
    return out
all_components=[components(n) for n in [1,2,3]]
for a,b in zip(all_components,all_components[1:]):
    for degree in range(5):
        product=zeros(len(a[0]),len(b[0][0]))
        for i in range(3):
            j=degree-i
            if 0<=j<3:product=add(product,mm(a[i],b[j]))
        assert all(x==zero for row in product for x in row)
ds=[add(add(parts[0],parts[1]),parts[2]) for parts in all_components]
free_indices=[0,3];other_rows=[1,2,4,5];other_cols=[1,2,4,5,6,7,8,9]
assert [[ds[0][i][j] for j in free_indices] for i in free_indices]==da(1)
assert all(ds[0][i][j]==zero for i in free_indices for j in other_cols)
assert all(ds[0][i][j]==zero for i in other_rows for j in free_indices)
def encode(x):return [[list(word),str(c)] for word,c in x.external_representation]
encoded_components=[[[[encode(x) for x in row] for row in mat] for mat in parts] for parts in all_components]
if expected and expected['differential_components']!=encoded_components:
    raise ValueError('certificate mismatch: differential_components')
report('ring_and_complex',ring_dimension=96,first_three_ranks=[6,10,14,18],all_polynomial_products_zero=True)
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
    return projection.range, [projection.image(g) for g in gens]

N,ngens=cokernel([[ds[0][i][j] for j in other_cols] for i in other_rows])
A,agens=cokernel(da(1));assert A.dimension==N.dimension==96
report('modules',A_dimension=A.dimension,N_dimension=N.dimension,A_layers=A.radical_series(),N_layers=N.radical_series())
K=qpa.PathAlgebra(k,qpa.Quiver(['k'],[]));spaces={}
def space(n):
    if n not in spaces:spaces[n]=K.module_from_matrices([n],[])
    return spaces[n]
def nd(n):
    rows=[i for i in range(6+4*(n-1)) if i not in free_indices]
    cols=[i for i in range(6+4*n) if i not in free_indices]
    return [[ds[n-1][i][j] for j in cols] for i in rows]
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
result={};maps={};matrix_rows={}
for label,target,diff in [('A_to_N',N,da),('N_to_A',A,nd)]:
    ranks=[];dims=[];matrix_rows[label]=[];maps[label]=[]
    for n in [1,2,3]:
        rows=homrows(diff(n),target);f=linmap(rows)
        value=f.image_module().dimension
        dims.append(len(rows));ranks.append(value);maps[label].append(f);matrix_rows[label].append(rows)
        report('cross_Hom_rank',direction=label,differential=n,source_dimension=len(rows),target_dimension=len(rows[0]),rank=value)
    dims.append(len(rows[0]))
    result[label]={'Hom_dimensions':dims,'Hom_ranks':ranks,'Ext1':dims[1]-ranks[0]-ranks[1],'Ext2':dims[2]-ranks[1]-ranks[2]}
    report('cross_Ext',direction=label,**result[label])
# Distinguished exact two-sided perturbation with F=(xB,zB), G=e1.
t0=[[zero,X,Z],[one,zero,zero],[zero,zero,zero]]
cross=[]
for n in [1,2,3]:
    cm=zeros(6+4*(n-1),6+4*n);put(cm,kron(tau(n-1),t0),0,0);cross.append(cm)
for n in [0,1]:
    assert all(x==zero for row in add(mm(ds[n],cross[n+1]),mm(cross[n],ds[n+1])) for x in row)
    assert all(x==zero for row in mm(cross[n],cross[n+1]) for x in row)
classes={}
for label,tgens,rr,cc in [('A_to_N',ngens,other_rows,free_indices),('N_to_A',agens,free_indices,other_cols)]:
    values=[]
    for j in cc:
        value=tgens[0].scale_left(sc(0))
        for h,i in enumerate(rr):value=value+tgens[h].act_by(cross[0][i][j])
        values.extend(value.basis_coefficients)
    vec=space(len(values)).element([values]);image=maps[label][1].image(vec)
    assert all(c.is_zero for c in image.basis_coefficients)
    augmented=matrix_rows[label][0]+[values]
    rank=linmap(augmented).image_module().dimension
    classes[label]={'cocycle_coordinates':[str(x) for x in values],'boundary_rank':result[label]['Hom_ranks'][0],'augmented_rank':rank,'nonzero_class':rank>result[label]['Hom_ranks'][0]}
    report('distinguished_class',direction=label,boundary_rank=result[label]['Hom_ranks'][0],augmented_rank=rank,nonzero=classes[label]['nonzero_class'])
def sparse(vec):return [[i,str(c)] for i,c in enumerate(vec.basis_coefficients) if not c.is_zero]
cohomology_bases={}
for label in ['A_to_N','N_to_A']:
    cohomology_bases[label]={}
    for degree in [1,2]:
        previous=maps[label][degree-1];following=maps[label][degree]
        if expected:
            saved=expected['cross_cohomology_bases'][label][str(degree)]
            vectors=[]
            for entries in saved:
                row=[sc(0)]*following.source.dimension
                assert len({entry[0] for entry in entries})==len(entries)
                for index,value in entries:
                    assert 0<=index<len(row)
                    row[index]=sc(value)
                vectors.append(row)
            repmap=space(len(vectors)).homomorphism_to(following.source,[vectors])
            assert repmap.compose(following).image_module().dimension==0
            augmented=matrix_rows[label][degree-1]+vectors
            assert linmap(augmented).image_module().dimension==result[label]['Hom_ranks'][degree-1]+len(vectors)
            reps=[following.source.element([row]) for row in vectors]
        else:
            cycles=following.kernel_inclusion()
            boundary_generators=[cycles.preimage_representative(previous.image(b)) for b in previous.source.basis_elements()]
            boundaries=cycles.source.subrepresentation_inclusion(boundary_generators)
            quotient=boundaries.cokernel_projection()
            reps=[cycles.image(quotient.preimage_representative(b)) for b in quotient.range.basis_elements()]
        assert len(reps)==result[label]['Ext'+str(degree)]
        cohomology_bases[label][str(degree)]=[sparse(rep) for rep in reps]
        report('cross_basis',direction=label,degree=degree,dimension=len(reps),nonzero_entries=sum(len(sparse(rep)) for rep in reps))
certificate={'schema':'js-pure-cone-cross-ext-v1','engine':version('qpa-rust'),'field':'Q','alpha_A':'2','alpha_B':'2','specialization':'1','variables':names,'ring_dimension':96,'ring_layers':regular.radical_series(),'differential_components':encoded_components,'A_dimension':96,'N_dimension':96,'A_layers':A.radical_series(),'N_layers':N.radical_series(),'cross_Ext':result,'cross_matrix_components':[[[encode(x) for x in row] for row in cm] for cm in cross],'distinguished_classes':classes,'cross_polynomial_products_zero':True,'cross_cohomology_bases':cohomology_bases}
if expected:
    for key,value in certificate.items():
        if key!='engine' and expected[key]!=value:raise ValueError(f'certificate mismatch: {key}')
    report('verified')
else:
    output=args.generate or Path(__file__).with_name('certificate.json')
    output.write_text(json.dumps(certificate,separators=(',',':'))+'\n');report('saved',path=str(output))
