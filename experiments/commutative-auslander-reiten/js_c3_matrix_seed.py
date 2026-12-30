"""Native graded End/Ext of the C3 self-extension over the nonsplit JS ring."""
import argparse,json,time
from fractions import Fraction
from pathlib import Path
from importlib.metadata import version
import qpa
ap=argparse.ArgumentParser(description=__doc__)
mode=ap.add_mutually_exclusive_group();mode.add_argument('--generate',type=Path);mode.add_argument('--verify',type=Path)
args=ap.parse_args();expected=json.loads(args.verify.read_text()) if args.verify else None
start=time.monotonic()
def report(stage,**kw):print(json.dumps(dict(stage=stage,seconds=round(time.monotonic()-start,3),**kw)),flush=True)
k=qpa.Field.rational();sc=lambda a:k.element(Fraction(a).numerator,Fraction(a).denominator)
K=qpa.PathAlgebra(k,qpa.Quiver(['k'],[]));spaces={}
def vec(n):
    if n not in spaces:spaces[n]=K.module_from_matrices([n],[])
    return spaces[n]
def linear(rows,n):return vec(len(rows)).homomorphism_to(vec(n),[rows])
names=['u','v','w','z','t','eps']
P=qpa.PathAlgebra(k,qpa.Quiver(['p'],[('p','p',name) for name in names]))
u,v,w,z,t,e=xs=[P.generator(n) for n in names]
relations=[u*u,v*v,w*z,(u*w).scale_left(sc(2))+v*w,u*z+v*z,w*w+(u*t).scale_left(sc(2))-v*t-e*w,z*z+u*t-v*t,w*t,z*t,t*t,e*e]
relations += [xs[j]*xs[i]-xs[i]*xs[j] for i in range(6) for j in range(i+1,6)]
R=P.quotient(relations);assert R.dimension()=='24'
u,v,w,z,t,e=xs=[R.generator(name) for name in names];zero=R.zero();one=R.one()
def zeros(r,c):return [[zero for j in range(c)] for i in range(r)]
def add(a,b):return [[x+y for x,y in zip(ar,br)] for ar,br in zip(a,b)]
def mm(a,b):
    out=zeros(len(a),len(b[0]))
    for i in range(len(a)):
        for h in range(len(b)):
            for j in range(len(b[0])):out[i][j]=out[i][j]+a[i][h]*b[h][j]
    return out
def kron(a,b):return [[a[i][j]*b[h][l] for j in range(len(a[0])) for l in range(len(b[0]))] for i in range(len(a)) for h in range(len(b))]
def d(n):
    mat=kron([[u,w.scale_left(sc(2**(n-1)))],[z,v]],[[one,zero],[zero,one]])
    mat[0][1]=mat[0][1]+t.scale_left(sc((-1)**(n-1)))
    return mat
ds=[d(n) for n in [1,2,3]]
assert all(x==zero for a,b in zip(ds,ds[1:]) for row in mm(a,b) for x in row)
def encode(x):return [[list(word),str(c)] for word,c in x.external_representation]
encoded=[[[encode(x) for x in row] for row in mat] for mat in ds]
if expected and expected['differentials']!=encoded:raise ValueError('certificate mismatch: differentials')
regular=R.indecomposable_projectives()[0];free=qpa.MatrixModule.direct_sum([regular]*4)
g=regular.minimal_generating_set()[0];gens=[inc.image(g) for inc in free.direct_sum_inclusions()]
relations=[]
for j in range(4):
    value=gens[0].scale_left(sc(0))
    for i in range(4):value=value+gens[i].act_by(ds[0][i][j])
    relations.append(value)
projection=free.subrepresentation_inclusion(relations).cokernel_projection();E=projection.range
assert E.dimension==48
epsilon_rank=linear([b.act_by(e).basis_coefficients for b in E.basis_elements()],48).image_module().dimension
assert epsilon_rank==24
fiberwords=[(0,one),(1,one),(0,u),(0,v),(0,w),(0,z),(0,t),(1,u),(1,w),(1,t),(0,u*z),(0,v*t)]
fiberdegrees=[0,0]+[1]*8+[2]*2
basis=[];degrees=[]
for copy in range(2):
    for (side,word),degree in zip(fiberwords,fiberdegrees):
        value=projection.image(gens[2*side+copy].act_by(word))
        basis.append(value);degrees.append(degree)
        basis.append(value.act_by(e));degrees.append(degree+1)
assert linear([b.basis_coefficients for b in basis],48).is_isomorphism
hilbert=[degrees.count(m) for m in range(4)]
report('module',ring_dimension=24,dimension=48,hilbert=hilbert,epsilon_rank=epsilon_rank,layers=E.radical_series())
hb={}
for m in range(4):
    rows=[]
    for side in range(4):
        for b,degree in zip(basis,degrees):
            if degree==m:
                row=[sc(0)]*192;row[side*48:(side+1)*48]=b.basis_coefficients;rows.append(row)
    hb[m]=rows

def apply(mat,row):
    values=[E.element([row[i*48:(i+1)*48]]) for i in range(4)]
    result=[]
    for j in range(4):
        value=values[0].scale_left(sc(0))
        for i in range(4):value=value+values[i].act_by(mat[i][j])
        result.extend(value.basis_coefficients)
    return result

def epsilon(row):return [c for i in range(4) for c in E.element([row[i*48:(i+1)*48]]).act_by(e).basis_coefficients]
ranks={}
for n in [1,2,3]:
    ranks[str(n)]={str(m):linear([apply(ds[n-1],row) for row in hb[m]],192).image_module().dimension for m in range(4)}
report('graded_Hom_ranks',ranks=ranks)

# Each cohomology object stores native maps and representative rows, allowing
# epsilon to be measured on the quotient rather than only on cocycles.
objects={};profile={};epsilon_matrices={};epsilon_ranks={};basis_cert={}
for n in [0,1,2]:
    profile[str(n)]={};objects[n]={};basis_cert[str(n)]={}
    for m in range(4):
        degree_map=linear(hb[m],192)
        differential=linear([apply(ds[n],row) for row in hb[m]],192)
        cycles=differential.kernel_inclusion()
        boundaries=[]
        if n>0 and m>0:
            for row in hb[m-1]:
                image=vec(192).element([apply(ds[n-1],row)])
                homogeneous=degree_map.preimage_representative(image);assert homogeneous is not None
                pre=cycles.preimage_representative(homogeneous);assert pre is not None
                boundaries.append(pre)
        quotient=cycles.source.subrepresentation_inclusion(boundaries).cokernel_projection()
        reps=[degree_map.image(cycles.image(quotient.preimage_representative(b))).basis_coefficients for b in quotient.range.basis_elements()]
        objects[n][m]=(degree_map,cycles,quotient,reps)
        profile[str(n)][str(m-n)]=len(reps)
        basis_cert[str(n)][str(m-n)]=[[[i,str(c)] for i,c in enumerate(row) if not c.is_zero] for row in reps]
    epsilon_matrices[str(n)]={};epsilon_ranks[str(n)]={}
    for m in range(3):
        source=objects[n][m];target=objects[n][m+1];rows=[]
        for rep in source[3]:
            homogeneous=target[0].preimage_representative(vec(192).element([epsilon(rep)]));assert homogeneous is not None
            cycle=target[1].preimage_representative(homogeneous);assert cycle is not None
            rows.append(target[2].image(cycle).basis_coefficients)
        rank=linear(rows,target[2].range.dimension).image_module().dimension if rows and target[2].range.dimension else 0
        epsilon_matrices[str(n)][str(m-n)]=[[str(c) for c in row] for row in rows]
        epsilon_ranks[str(n)][str(m-n)]=rank
    report('graded_cohomology',degree=n,profile=profile[str(n)],epsilon_ranks=epsilon_ranks[str(n)],total_dimension=sum(profile[str(n)].values()),total_epsilon_rank=sum(epsilon_ranks[str(n)].values()))
def compute_fiber_profile():
    names=['u','v','w','z','t']
    P=qpa.PathAlgebra(k,qpa.Quiver(['p'],[('p','p',name) for name in names]))
    u,v,w,z,t=xs=[P.generator(n) for n in names];e=P.zero()
    relations=[u*u,v*v,w*z,(u*w).scale_left(sc(2))+v*w,u*z+v*z,w*w+(u*t).scale_left(sc(2))-v*t-e*w,z*z+u*t-v*t,w*t,z*t,t*t,e*e]
    relations += [xs[j]*xs[i]-xs[i]*xs[j] for i in range(5) for j in range(i+1,5)]
    R=P.quotient(relations);assert R.dimension()=='12'
    u,v,w,z,t=xs=[R.generator(name) for name in names];e=R.zero();zero=R.zero();one=R.one()
    def zeros(r,c):return [[zero for j in range(c)] for i in range(r)]
    def add(a,b):return [[x+y for x,y in zip(ar,br)] for ar,br in zip(a,b)]
    def mm(a,b):
        out=zeros(len(a),len(b[0]))
        for i in range(len(a)):
            for h in range(len(b)):
                for j in range(len(b[0])):out[i][j]=out[i][j]+a[i][h]*b[h][j]
        return out
    def kron(a,b):return [[a[i][j]*b[h][l] for j in range(len(a[0])) for l in range(len(b[0]))] for i in range(len(a)) for h in range(len(b))]
    def d(n):
        mat=kron([[u,w.scale_left(sc(2**(n-1)))],[z,v]],[[one,zero],[zero,one]])
        mat[0][1]=mat[0][1]+t.scale_left(sc((-1)**(n-1)))
        return mat
    ds=[d(n) for n in [1,2,3]]
    assert all(x==zero for a,b in zip(ds,ds[1:]) for row in mm(a,b) for x in row)
    def encode(x):return [[list(word),str(c)] for word,c in x.external_representation]
    encoded=[[[encode(x) for x in row] for row in mat] for mat in ds]
    regular=R.indecomposable_projectives()[0];free=qpa.MatrixModule.direct_sum([regular]*4)
    g=regular.minimal_generating_set()[0];gens=[inc.image(g) for inc in free.direct_sum_inclusions()]
    relations=[]
    for j in range(4):
        value=gens[0].scale_left(sc(0))
        for i in range(4):value=value+gens[i].act_by(ds[0][i][j])
        relations.append(value)
    projection=free.subrepresentation_inclusion(relations).cokernel_projection();E=projection.range
    assert E.dimension==24
    epsilon_rank=0
    fiberwords=[(0,one),(1,one),(0,u),(0,v),(0,w),(0,z),(0,t),(1,u),(1,w),(1,t),(0,u*z),(0,v*t)]
    fiberdegrees=[0,0]+[1]*8+[2]*2
    basis=[];degrees=[]
    for copy in range(2):
        for (side,word),degree in zip(fiberwords,fiberdegrees):
            value=projection.image(gens[2*side+copy].act_by(word))
            basis.append(value);degrees.append(degree)
    assert linear([b.basis_coefficients for b in basis],24).is_isomorphism
    hilbert=[degrees.count(m) for m in range(3)]
    report('fiber_module',ring_dimension=12,dimension=24,hilbert=hilbert,epsilon_rank=epsilon_rank,layers=E.radical_series())
    hb={}
    for m in range(3):
        rows=[]
        for side in range(4):
            for b,degree in zip(basis,degrees):
                if degree==m:
                    row=[sc(0)]*96;row[side*24:(side+1)*24]=b.basis_coefficients;rows.append(row)
        hb[m]=rows

    def apply(mat,row):
        values=[E.element([row[i*24:(i+1)*24]]) for i in range(4)]
        result=[]
        for j in range(4):
            value=values[0].scale_left(sc(0))
            for i in range(4):value=value+values[i].act_by(mat[i][j])
            result.extend(value.basis_coefficients)
        return result

    def epsilon(row):return [c for i in range(4) for c in E.element([row[i*24:(i+1)*24]]).act_by(e).basis_coefficients]
    ranks={}
    for n in [1,2,3]:
        ranks[str(n)]={str(m):linear([apply(ds[n-1],row) for row in hb[m]],96).image_module().dimension for m in range(3)}
    report('fiber_Hom_ranks',ranks=ranks)

    profile={}
    for n in [0,1,2]:
        profile[str(n)]={}
        for m in range(3):
            outgoing=ranks[str(n+1)][str(m)]
            incoming=ranks[str(n)][str(m-1)] if n>0 and m>0 else 0
            profile[str(n)][str(m-n)]=len(hb[m])-incoming-outgoing
    report('fiber_profile',graded_End_Ext=profile)
    return {'variables':names,'ring_dimension':12,'module_dimension':24,'module_hilbert':hilbert,'differentials':encoded,'first_two_products_zero':True,'graded_Hom_ranks':ranks,'graded_End_Ext':profile}

fiber_profile=compute_fiber_profile()
certificate={'schema':'js-C3-graded-seed-v2','engine':version('qpa-rust'),'field':'Q','alpha':'2','copies':2,'variables':names,'ring_dimension':24,'module_dimension':48,'module_hilbert':hilbert,'module_layers':E.radical_series(),'epsilon_on_module_rank':epsilon_rank,'differentials':encoded,'first_two_products_zero':True,'graded_Hom_ranks':ranks,'graded_End_Ext':profile,'epsilon_ranks':epsilon_ranks,'epsilon_matrices':epsilon_matrices,'cohomology_bases':basis_cert,'fiber':fiber_profile}
if expected:
    for key,value in certificate.items():
        if key!='engine' and expected[key]!=value:raise ValueError(f'certificate mismatch: {key}')
    report('verified')
else:
    output=args.generate or Path(__file__).with_name('certificate.json');output.write_text(json.dumps(certificate,separators=(',',':'))+'\n');report('saved',path=str(output))
