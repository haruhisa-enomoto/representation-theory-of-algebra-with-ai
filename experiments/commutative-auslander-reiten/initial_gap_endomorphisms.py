"""Native finite End/action certificate for the initial-gap extension at parameter 1."""
import argparse,json,time
from fractions import Fraction
from pathlib import Path
from importlib.metadata import version
import qpa
ap=argparse.ArgumentParser(description=__doc__)
mode=ap.add_mutually_exclusive_group(required=True);mode.add_argument('--generate',type=Path);mode.add_argument('--verify',type=Path)
args=ap.parse_args();expected=json.loads(args.verify.read_text()) if args.verify else None
start=time.monotonic()
def report(stage,**kw):print(json.dumps(dict(stage=stage,seconds=round(time.monotonic()-start,3),**kw)),flush=True)
k=qpa.Field.rational();sc=lambda a:k.element(Fraction(str(a)).numerator,Fraction(str(a)).denominator)
P=qpa.PathAlgebra(k,qpa.Quiver(['p'],[('p','p',n) for n in ['v','x','y','z']]))
v,x,y,z=ar=[P.generator(n) for n in ['v','x','y','z']]
rels=[v*v,z*z,x*y,v*x+(x*z).scale_left(sc(2)),v*y+y*z,v*x+y*y,v*y-x*x]
rels +=[ar[j]*ar[i]-ar[i]*ar[j] for i in range(4) for j in range(i+1,4)]
B=P.quotient(rels);assert B.dimension()=='8'
v,x,y,z=[B.generator(n) for n in ['v','x','y','z']]
a=Fraction(1);zero=B.zero()
mat=[[v,-x,y.scale_left(sc(a))],[-y.scale_left(sc(2)),v+z.scale_left(sc(3)),x],[-x.scale_left(sc(Fraction(12,7))),y,v+z.scale_left(sc(5))],[v*x,zero,zero]]
reg=B.indecomposable_projectives()[0];gen=reg.minimal_generating_set()[0]
free=qpa.MatrixModule.direct_sum([reg]*4);fg=[f.image(gen) for f in free.direct_sum_inclusions()]
images=[]
for j in range(3):
    im=free.element([[sc(0)]*free.dimension])
    for i in range(4):im=im+fg[i].act_by(mat[i][j])
    images.append(im)
relation=free.subrepresentation_inclusion(images);proj=relation.cokernel_projection();N=proj.range;ng=[proj.image(g) for g in fg]
report('module',a=str(a),dimension=N.dimension,layers=N.radical_series(),socle=N.socle().dimension)
Q=qpa.PathAlgebra(k,qpa.Quiver(['k'],[]));spaces={}
def space(n):
    if n not in spaces:spaces[n]=Q.module_from_matrices([n],[])
    return spaces[n]
def lin(rows,n):return space(len(rows)).homomorphism_to(space(n),[rows])
degvectors={-1:[ng[3]],0:ng[:3]+[ng[3].act_by(b) for b in [v,x,y,z]],1:[g.act_by(b) for g in ng[:3] for b in [v,x,y,z]]+[ng[3].act_by(b) for b in [v*x,v*y,v*z]]}
graded={};gradedcoords={}
for degree,vs in degvectors.items():
    inc=lin([v.basis_coefficients for v in vs],20).image_inclusion()
    gradedcoords[degree]=[inc.image(b).basis_coefficients for b in inc.source.basis_elements()]
    graded[degree]=[N.element([row]) for row in gradedcoords[degree]]
assert [len(graded[i]) for i in [-1,0,1]]==[1,7,12]
endo={};endgen={};endchecks={}
for degree in [-2,-1,0,1,2]:
    variables=[(j,w) for j,gd in enumerate([0,0,0,-1]) for w in graded.get(gd+degree,[])]
    if not variables:endo[degree]=[];endgen[degree]=[];continue
    rows=[]
    for j,w in variables:rows.append([c for col in range(3) for c in w.act_by(mat[j][col]).basis_coefficients])
    kernel=lin(rows,60).kernel_inclusion()
    gens=[]
    for b in kernel.source.basis_elements():
        coeffs=kernel.image(b).basis_coefficients;out=[N.element([[sc(0)]*20]) for _ in range(4)]
        for coeff,(j,w) in zip(coeffs,variables):out[j]=out[j]+w.scale_left(coeff)
        gens.append(out)
    endgen[degree]=gens
    # Native maps on all basis vectors, evaluated through the presentation.
    fprojs=free.direct_sum_projections();maps=[]
    for out in gens:
        pg=[w.hom_from_projective() for w in out]
        nimages=[]
        for b in N.basis_elements():
            lift=proj.preimage_representative(b);im=N.element([[sc(0)]*20])
            for j in range(4):
                if pg[j] is not None:im=im+pg[j].image(fprojs[j].image(lift))
            nimages.append(im)
        maps.append(N.homomorphism_from_images(N,nimages))
    endo[degree]=maps
    endchecks[degree]={'variables':len(variables),'rank':len(variables)-kernel.source.dimension,'dimension':kernel.source.dimension}
report('graded_End',data=endchecks)
top=N.top_projection();topdim=top.range.dimension;assert topdim==4
topgens=[top.image(g).basis_coefficients for g in ng]
topchange=lin(topgens,4);assert topchange.is_isomorphism
toprows=[]
for degree in endo:
    for mp in endo[degree]:toprows.append([c for g in ng for c in top.image(mp.image(g)).basis_coefficients])
topimage=lin(toprows,16).image_inclusion()
report('top_image',dimension=topimage.source.dimension)
def flat(mp):return [c for row in mp.vertex_matrices[0] for c in row]
allmaps=[mp for deg in [0,1,2] for mp in endo[deg]]
span=lin([flat(mp) for mp in allmaps],400)
def coords(mp):
    pre=span.preimage_representative(space(400).element([flat(mp)]));assert pre is not None
    return pre.basis_coefficients
# The degree-zero algebra and its action on the degree-one layer are small exact outputs.
prods00=[[coords(f.compose(g)) for g in endo[0]] for f in endo[0]]
prods01=[[coords(f.compose(g)) for g in endo[1]] for f in endo[0]]
prods10=[[coords(f.compose(g)) for g in endo[0]] for f in endo[1]]
def enc(rows):return [[str(c) for c in row] for row in rows]
result={'field':'Q','a':str(a),'engine':version('qpa-rust'),'dimension':N.dimension,'radical_layers':N.radical_series(),'socle_dimension':N.socle().dimension,'graded_End':endchecks,'top_image_dimension':topimage.source.dimension,'top_action_basis':enc([topimage.image(b).basis_coefficients for b in topimage.source.basis_elements()]),'graded_N_basis':{str(d):enc(rows) for d,rows in gradedcoords.items()},'generator_images':{str(d):[enc([g.basis_coefficients for g in out]) for out in endgen[d]] for d in endgen},'products_00':[[[str(c) for c in coeffs] for coeffs in row] for row in prods00],'products_01':[[[str(c) for c in coeffs] for coeffs in row] for row in prods01],'products_10':[[[str(c) for c in coeffs] for coeffs in row] for row in prods10]}
# A polynomial four-row basis for Hom_B(C,B)_1, and the exact quotient
# rank testing injectivity of top(C) tensor Hom(C,B)_1 -> Hom(C,C)_1.
dualrows=[[x.scale_left(sc(6)),zero,v-z.scale_left(sc(5))],[-x.scale_left(sc(2)),y,zero],[y.scale_left(sc(228)),(v-z.scale_left(sc(3))).scale_left(sc(21+24*a)),x.scale_left(sc(7*(5-16*a)))],[-v.scale_left(sc(6)),x.scale_left(sc(2*(a+4))),y.scale_left(sc(2-a))]]
for row in dualrows:
    for j in range(3):
        s=B.zero()
        for i in range(3):s=s+row[i]*mat[i][j]
        assert s==zero
linearwords=[v,x,y,z]
linear_inc=lin([gen.act_by(b).basis_coefficients for b in linearwords],8)
def linearcoords(b):
    pre=linear_inc.preimage_representative(space(8).element([gen.act_by(b).basis_coefficients]));assert pre is not None
    return pre.basis_coefficients
# Coordinates: input C generator, output C generator, B-linear coefficient.
crossrows=[]
for h in range(3):
    for row in dualrows:
        out=[sc(0)]*36
        for j in range(3):out[(3*j+h)*4:(3*j+h+1)*4]=linearcoords(row[j])
        crossrows.append(out)
relrows=[]
for j in range(3):
    for column in range(3):
        out=[sc(0)]*36
        for h in range(3):out[(3*j+h)*4:(3*j+h+1)*4]=linearcoords(mat[h][column])
        relrows.append(out)
relrank=lin(relrows,36).image_module().dimension
augrank=lin(relrows+crossrows,36).image_module().dimension
assert (relrank,augrank)==(9,21)
result['cross_composition']={'relation_rank':relrank,'augmented_rank':augrank,'quotient_rank':augrank-relrank,'relation_rows':enc(relrows),'cross_rows':enc(crossrows),'dual_rows':[[[str(c) for c in linearcoords(b)] for b in row] for row in dualrows]}
report('cross_composition',relation_rank=relrank,augmented_rank=augrank,quotient_rank=augrank-relrank)
def encodepoly(b):return [[list(word),str(c)] for word,c in b.external_representation]
result['schema']='initial-gap-End-a1-v1'
result['input']={'convention':'column presentation; native right modules over commutative B','arrows':['v','x','y','z'],'relations':[encodepoly(b) for b in rels],'presentation':[[encodepoly(b) for b in row] for row in mat],'generator_degrees':[0,0,0,-1]}
result=json.loads(json.dumps(result))
if expected is not None:
    if set(expected)!=set(result):raise ValueError('certificate key mismatch')
    for key,value in result.items():
        if key!='engine' and expected[key]!=value:raise ValueError('certificate mismatch: '+key)
    report('verified',End_dimension=len(allmaps))
else:
    out=args.generate;out.write_text(json.dumps(result,separators=(',',':'))+'\n');report('saved',path=str(out),End_dimension=len(allmaps))
