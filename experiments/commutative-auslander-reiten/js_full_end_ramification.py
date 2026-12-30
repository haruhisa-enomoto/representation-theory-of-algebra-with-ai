"""Exact commuting action and nonzero coefficient obstruction at a ramification point."""
import argparse,json,time
from pathlib import Path
from fractions import Fraction
from importlib.metadata import version
import qpa
ap=argparse.ArgumentParser(description=__doc__);m=ap.add_mutually_exclusive_group();m.add_argument('--generate',type=Path);m.add_argument('--verify',type=Path)
args=ap.parse_args();expected=json.loads(args.verify.read_text()) if args.verify else None
start=time.monotonic()
def report(stage,**kw):print(json.dumps(dict(stage=stage,seconds=round(time.monotonic()-start,3),**kw)),flush=True)
k=qpa.Field.rational();sc=lambda x:k.element(Fraction(str(x)).numerator,Fraction(str(x)).denominator)
Q=qpa.PathAlgebra(k,qpa.Quiver(['k'],[]));spaces={}
def space(n):
    if n not in spaces:spaces[n]=Q.module_from_matrices([n],[])
    return spaces[n]
def lin(rows,n):return space(len(rows)).homomorphism_to(space(n),[rows])
def scale(f,n):return f.scale(sc(n))
def plus(*fs):
    out=fs[0]
    for f in fs[1:]:out=out.add(f)
    return out
Crows=[[0,1,0,0],[0,0,1,0],[0,0,0,1],[1,Fraction(-3,2),0,0]]
C=lin(Crows,4);I=lin([[int(i==j) for j in range(4)] for i in range(4)],4)
C2=C.compose(C);C3=C2.compose(C);C4=C3.compose(C)
assert plus(C4,scale(C,Fraction(3,2)),scale(I,-1)).image_module().dimension==0
Ppoly=plus(scale(I,2),scale(C,-1),scale(C2,-1))
Qpoly=plus(I,scale(C,2),scale(C2,-2));Rpoly=scale(C,2)
columns=[[scale(Ppoly,2),scale(Qpoly,2),scale(Rpoly,2)],
 [plus(scale(I,2),scale(C,-2)),plus(scale(I,2),scale(C2,-2)),scale(C,2)],
 [plus(scale(C,-2),scale(I,-1)),plus(scale(I,2),scale(C,-4)),scale(I,2)]]
parameter=[scale(C,-1),scale(C2,-2),scale(C,2)]
def block_rows(entries):return [[c for f in entries for c in f.vertex_matrices[0][i]] for i in range(4)]
Jrows=[row for col in columns for row in block_rows(col)];J=lin(Jrows,12)
Drows=block_rows(parameter);D=lin(Drows,12)
rank=J.image_module().dimension;aug_rank=lin(Jrows+Drows,12).image_module().dimension
assert (rank,aug_rank)==(8,12)
ell=[plus(scale(C2,2),scale(C,-1)),plus(C3,scale(C2,-1)),plus(C4,scale(C3,-1),C2,scale(C,-2),I)]
ellmap=lin([row for f in ell for row in f.vertex_matrices[0]],4)
assert J.compose(ellmap).image_module().dimension==0
assert D.compose(ellmap).image_module().dimension==4
report('obstruction',Jacobian_rank=rank,augmented_rank=aug_rank,cokernel_dimension=4,parameter_obstruction_rank=4)

P=qpa.PathAlgebra(k,qpa.Quiver(['p'],[('p','p',n) for n in ['v','x','y','z']]))
v,x,y,z=xs=[P.generator(n) for n in ['v','x','y','z']]
rels=[v*v,z*z,x*y,v*x+(x*z).scale_left(sc(2)),v*y+y*z,v*x+y*y,v*y-x*x]
rels += [xs[j]*xs[i]-xs[i]*xs[j] for i in range(4) for j in range(i+1,4)]
B=P.quotient(rels);assert B.dimension()=='8'
v,x,y,z=[B.generator(n) for n in ['v','x','y','z']]
regular=B.indecomposable_projectives()[0];g=regular.minimal_generating_set()[0]
free=qpa.MatrixModule.direct_sum([regular,regular]);inc=free.direct_sum_inclusions();fg=[f.image(g) for f in inc]
projection=free.subrepresentation_inclusion([fg[0].act_by(v)+fg[1].act_by(x).scale_left(sc(2)),fg[0].act_by(y)+fg[1].act_by(z)]).cokernel_projection()
L=projection.range;assert L.dimension==8
lg=[projection.image(f) for f in fg];fp=free.direct_sum_projections()
Fimages=[]
for b in L.basis_elements():
    lift=projection.preimage_representative(b)
    Fimages.append(fp[0].image(lift).act_by(v+x)+fp[1].image(lift).act_by(y+z))
F=L.homomorphism_from_images(regular,Fimages)
G1=lg[0].hom_from_projective();G2=lg[1].hom_from_projective()
assert G1 is not None and G2 is not None
N=qpa.MatrixModule.direct_sum([regular]*4+[L]*4);ni=N.direct_sum_inclusions();np=N.direct_sum_projections();nb=N.basis_elements()
Timages=[];Simages=[]
for b in nb:
    tv=b.scale_left(sc(0));sv=b.scale_left(sc(0))
    for j in range(4):
        rb=np[j].image(b);lb=np[j+4].image(b)
        tv=tv+ni[j].image(F.image(lb))+ni[j+4].image(G1.image(rb))
        for h in range(4):
            coeff=sc(Crows[j][h])
            tv=tv+ni[h+4].image(G2.image(rb)).scale_left(coeff)
            sv=sv+ni[h].image(rb).scale_left(coeff)+ni[h+4].image(lb).scale_left(coeff)
    Timages.append(tv);Simages.append(sv)
T=N.homomorphism_from_images(N,Timages);S=N.homomorphism_from_images(N,Simages)
Id=N.homomorphism_from_images(N,nb);S2=S.compose(S);S3=S2.compose(S);S4=S3.compose(S)
assert plus(S4,scale(S,Fraction(3,2)),scale(Id,-1)).image_module().dimension==0
assert plus(S.compose(T),scale(T.compose(S),-1)).image_module().dimension==0
Mp=N.homomorphism_from_images(N,[b.act_by(v*x) for b in nb]);Mq=N.homomorphism_from_images(N,[b.act_by(v*y) for b in nb]);Mr=N.homomorphism_from_images(N,[b.act_by(v*z) for b in nb])
beta=plus(Mp.compose(plus(scale(Id,2),scale(S,-1),scale(S2,-1))),Mq.compose(plus(Id,scale(S,2),scale(S2,-2))),Mr.compose(scale(S,2)))
T2=T.compose(T);T4=T2.compose(T2)
assert plus(T4,scale(beta,-1)).image_module().dimension==0
assert T4.compose(T4).image_module().dimension==0
report('actual_action',coefficient_ring_dimension=8,module_dimension=N.dimension,L_dimension=L.dimension,T_rank=T.image_module().dimension,T2_rank=T2.image_module().dimension,T4_rank=T4.image_module().dimension,commuting=True,quartic_relation=True)
# Full coefficient deformation map: 48 arrow deformations modulo39 gauges.
wb=[lg[0].act_by(x),lg[0].act_by(z),lg[1].act_by(v),lg[1].act_by(x),lg[1].act_by(y),lg[1].act_by(z)]
radchange=lin([w.basis_coefficients for w in wb],8)
socpolys=[v*x,v*y,v*z]
socchange=lin([g.act_by(a).basis_coefficients for a in socpolys],8)
def soccoords(a):
    pre=socchange.preimage_representative(space(8).element([g.act_by(a).basis_coefficients]));assert pre is not None
    return pre.basis_coefficients
def socvaluecoords(value):
    pre=socchange.preimage_representative(space(8).element([value.basis_coefficients]));assert pre is not None
    return pre.basis_coefficients
arrows=[v,x,y,z]
A=[]
for arrow in arrows:
    block=[]
    for top in lg:
        pre=radchange.preimage_representative(space(8).element([top.act_by(arrow).basis_coefficients]));assert pre is not None
        block.append(pre.basis_coefficients)
    A.append(block)
Frad=[socvaluecoords(F.image(w)) for w in wb]
ZI=scale(I,0)
def fieldzero():return [ZI for _ in range(27)]
def btimes(a):
    c0=soccoords((v+x)*a);c1=soccoords((y+z)*a)
    return [plus(scale(I,c0[i]),scale(C,c1[i])) for i in range(3)]
correction=[]
for top in range(2):
    for variable in arrows:
        out=fieldzero()
        for arrowno,arrow in enumerate(arrows):
            coeff=soccoords(variable*arrow)
            for j in range(3):out[6*arrowno+3*top+j]=scale(I,-coeff[j])
        quad=[scale(h,2) for h in btimes(variable)]
        if top==1:quad=[h.compose(C) for h in quad]
        out[24:27]=quad;correction.extend(block_rows(out))
for rad in range(6):
    for soc in range(3):
        out=fieldzero()
        for arrowno in range(4):
            for top in range(2):out[6*arrowno+3*top+soc]=scale(I,A[arrowno][top][rad])
        correction.extend(block_rows(out))
for top in [v+x,y+z]:
    out=fieldzero();out[24:27]=[scale(h,2) for h in btimes(top)];correction.extend(block_rows(out))
parameters=[]
for arrowno in range(4):
    for top in range(2):
        for rad in range(6):
            out=fieldzero()
            for soc in range(3):out[6*arrowno+3*top+soc]=scale(I,-Frad[rad][soc])
            parameters.extend(block_rows(out))
Corr=lin(correction,108);Param=lin(parameters,108)
correction_rank=Corr.image_module().dimension
full_rank=lin(correction+parameters,108).image_module().dimension
assert (correction_rank,full_rank)==(104,108)
# Graded changes of the two top and six radical basis vectors.
arrowmaps=[]
for block in A:
    rows=[[sc(0)]*8 for _ in range(8)]
    for i in range(2):rows[i][2:8]=block[i]
    arrowmaps.append(lin(rows,8))
gauges=[]
for lo,hi in [(0,2),(2,8)]:
    for i in range(lo,hi):
        for j in range(lo,hi):
            rows=[[0]*8 for _ in range(8)];rows[i][j]=1;H=lin(rows,8)
            gauge=[]
            for arrowmap in arrowmaps:
                comm=plus(H.compose(arrowmap),scale(arrowmap.compose(H),-1))
                gauge.extend(c for row in comm.vertex_matrices[0][:2] for c in row[2:8])
            gauges.append(gauge)
gauge_rank=lin(gauges,48).image_module().dimension;assert gauge_rank==39
K_gauges=[]
for gauge in gauges:K_gauges.extend(block_rows([scale(I,c) for c in gauge]))
gauge_rhs=lin(K_gauges,192).compose(Param).vertex_matrices[0]
assert lin(correction+gauge_rhs,108).image_module().dimension==104
coefficient_projection=lin(gauges,48).cokernel_projection()
coefficient_reps=[coefficient_projection.preimage_representative(b).basis_coefficients for b in coefficient_projection.range.basis_elements()]
assert len(coefficient_reps)==9
K_reps=[]
for rep in coefficient_reps:K_reps.extend(block_rows([scale(I,c) for c in rep]))
obstruction_projection=Corr.cokernel_projection()
obstruction_map=lin(K_reps,192).compose(Param).compose(obstruction_projection)
assert obstruction_map.image_module().dimension==4
eta=[sc(0)]*48;eta[3]=sc(-1)
eta_coordinates=coefficient_projection.image(space(48).element([eta])).basis_coefficients
K_eta=block_rows([scale(I,c) for c in eta])
assert lin(K_eta,192).compose(Param).compose(obstruction_projection).image_module().dimension==4
full_lifting={'coefficient_arrow_dimension_over_K':48,'coefficient_gauge_dimension_over_K':39,'coefficient_Ext1_dimension_over_K':9,'correction_variables_over_K':28,'equations_over_K':27,'correction_rank_over_Q':correction_rank,'augmented_rank_over_Q':full_rank,'obstruction_rank_over_K':1,'restriction_image_dimension_over_K':8,'all_coefficient_gauges_lift':True}
report('full_coefficient_lifting',**full_lifting)
def sparse(rows):return [[[j,str(c)] for j,c in enumerate(row) if not c.is_zero] for row in rows]
certificate={'schema':'js-full-End-ramification-v1','engine':version('qpa-rust'),'field':'Q','alpha':'2','parameter_polynomial':['-2','3','0','0','2'],'parameter_companion':[[str(sc(c)) for c in row] for row in Crows],'Jacobian_rows':[[str(c) for c in row] for row in J.vertex_matrices[0]],'parameter_rows':[[str(c) for c in row] for row in D.vertex_matrices[0]],'obstruction_functional':[[str(c) for c in row] for row in ellmap.vertex_matrices[0]],'Jacobian_rank':rank,'augmented_rank':aug_rank,'obstruction_rank':4,'coefficient_ring_dimension':8,'L_dimension':8,'module_dimension':N.dimension,'T':sparse(T.vertex_matrices[0]),'S':sparse(S.vertex_matrices[0]),'T_rank':T.image_module().dimension,'T2_rank':T2.image_module().dimension,'T4_rank':T4.image_module().dimension,'commuting':True,'quartic_relation':True,'T8_zero':True,'full_coefficient_lifting':full_lifting,'full_correction_rows':sparse(Corr.vertex_matrices[0]),'full_parameter_rows':sparse(Param.vertex_matrices[0]),'coefficient_Ext1_basis':sparse(coefficient_reps),'Ext1_obstruction_matrix':[[str(c) for c in row] for row in obstruction_map.vertex_matrices[0]],'eta_Ext1_coordinates':[str(c) for c in eta_coordinates]}
if expected:
    for key,value in certificate.items():
        if key!='engine' and expected[key]!=value:raise ValueError(f'certificate mismatch: {key}')
    report('verified')
else:
    output=args.generate or Path(__file__).with_name('certificate.json');output.write_text(json.dumps(certificate,separators=(',',':'))+'\n');report('saved',path=str(output))
