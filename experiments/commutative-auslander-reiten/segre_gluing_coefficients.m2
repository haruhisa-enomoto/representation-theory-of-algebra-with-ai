-- Exact positive-dimensional commutative calculation over QQ.
-- Run through segre_gluing_coefficients.py to preserve the certificate.
needsPackage "Depth";
needsPackage "AnalyzeSheafOnP1";
emit = (key,value) -> print("CERT "|key|"="|toString value);

P=QQ[a,b,c,d,e,f];
J=ideal(a*e-b*d,a*f-c*d,b*f-c*e,
    a^3+b^3+c^3,a^2*d+b^2*e+c^2*f,
    a*d^2+b*e^2+c*f^2,d^3+e^3+f^3);
S=P/J;
assert(dim S==3);
assert(depth S==2);
assert(isRegularSequence({a,e},S));
emit("source_relations",J);
emit("source_dimension",dim S);
emit("source_depth",depth S);
emit("source_hilbert_series",hilbertSeries S);
emit("conductor_regular_sequence",true);
I=ideal(a,e);
m=ideal vars S;
assert(m*(I:m)==m*I);
emit("conductor_is_non_burch",true);
T=S/I;
assert(dim T==1);
assert(depth T==0);
assert(c*f!=0_T);
assert(annihilator ideal(c*f)==ideal(b,c,d,f));
emit("quotient_dimension",dim T);
emit("quotient_depth",depth T);
emit("coefficient_is_nonzero_socle_element",true);

use S;
N=coker map(S^{-1,-1,0},S^{-2},{{-e},{a},{c*f}});
assert(depth N==1);
evraw=doubleDualMap N;
H=prune target evraw;
ev=evraw // H.cache.pruningMap;
assert(H.cache.pruningMap*ev==evraw);
assert(kernel ev==0);
assert(degrees H=={{0},{1},{1},{1},{1},{1},{1}});
assert(depth H==2);
emit("coefficient_presentation",presentation N);
emit("coefficient_depth",depth N);
emit("hull_generator_degrees",degrees H);
emit("hull_depth",depth H);
emit("evaluation",ev);
emit("evaluation_injective",true);

Eraw=Hom(H,H);
E=prune Eraw;
assert(degrees E==join({{0},{0}},toList(12: {1})));
assert(hilbertFunction(0,E)==2);
Bzero=basis(0,Eraw);
eps=homomorphism(Bzero_{0});
one=homomorphism(Bzero_{1});
assert(one==id_H);
assert(eps!=0);
assert(eps*eps==0);
emit("endomorphism_generator_degrees",degrees E);
emit("endomorphism_degree_zero_dimension",hilbertFunction(0,E));
emit("endomorphism_degree_one_dimension",hilbertFunction(1,E));
emit("endomorphism_degree_zero_nilpotent",eps);
emit("degree_zero_basis_is_identity_and_square_zero",true);

C=coker ev;
assert(annihilator C==ideal(a,e,c*f));
assert(I*C==0);
q=map(C,H,1);
preserves=apply(numgens Eraw,j->q*homomorphism(Eraw_{j})*ev==0);
assert(any(preserves,x->not x));
emit("hull_quotient_annihilator",annihilator C);
emit("hull_quotient_hilbert_series",hilbertSeries C);
emit("conductor_annihilates_hull_quotient",true);
emit("endomorphism_generators_preserve_coefficient",preserves);

-- Cross maps control arbitrary mixtures with free and conductor coefficients.
HS=Hom(H,S^1);
SH=Hom(S^1,H);
assert(degrees prune HS=={{0},{1},{1},{1},{1},{1},{1}});
assert(hilbertFunction(0,HS)==1);
assert(hilbertFunction(0,SH)==1);
projectHull=homomorphism((basis(0,HS))_{0});
inc=homomorphism((basis(0,SH))_{0});
assert(projectHull*inc==0);
assert(inc*projectHull==eps);
assert(q*inc==0);
assert(entries(projectHull*ev)==entries matrix{{a,e,0}});
emit("dual_hull_generator_degrees",degrees prune HS);
emit("degree_zero_hull_to_free",projectHull);
emit("degree_zero_free_to_hull",inc);
emit("cross_composition_free_is_zero",true);
emit("cross_composition_hull_is_epsilon",true);
emit("hull_to_free_restricted_image_is_conductor",true);
emit("free_to_hull_image_lies_in_coefficient",true);

-- These full Hom modules supply the quadratic-action tangent bound.
EN=Hom(N,N);
assert(hilbertFunction(1,EN)==18);
assert(hilbertFunction(2,Eraw)==72);
assert(apply({1,2,3},d->hilbertFunction(d,S))=={6,18,36});
assert(degrees prune EN==join({{0},{0}},toList(6:{1}),toList(11:{2})));
assert(hilbertFunction(0,EN)==2);
tt=(degreesRing S)_0;
assert(poincare S==(1-tt)^6+6*tt*(1-tt)^3);
assert(poincare Eraw==4*poincare S-2*(1-tt)^6);
assert(poincare EN==poincare Eraw-6*tt*(1-tt)^5-tt^2*(1-tt)^6);
emit("coefficient_endomorphism_generator_degrees",degrees prune EN);
emit("coefficient_endomorphism_degree_one_dimension",hilbertFunction(1,EN));
emit("hull_endomorphism_degree_two_dimension",hilbertFunction(2,Eraw));
emit("source_hilbert_dimensions_one_two_three",apply({1,2,3},d->hilbertFunction(d,S)));
emit("coefficient_endomorphism_hilbert_series",hilbertSeries EN);
emit("hull_endomorphism_hilbert_series",hilbertSeries Eraw);
emit("quadratic_tangent_hilbert_identities",true);

-- This choice is pinned further by the explicit coefficient matrices below.
F=homomorphism(Eraw_{5});
assert(degree F=={1});
assert(q*F*ev!=0);
A=(a*F*ev) // ev;
B=(e*F*ev) // ev;
assert(ev*A==a*F*ev);
assert(ev*B==e*F*ev);
assert(entries A==entries matrix{{0,-d^2,-f},{a*b,0,0},{0,0,-b*e}});
assert(entries B==entries matrix{{0,0,0},{b*e,-d^2,-f},{0,-d*f^2,d^2}});
assert(e*A==a*B);
emit("coupling_hull_endomorphism",F);
emit("coupling_a_matrix",A);
emit("coupling_e_matrix",B);
emit("coupling_does_not_preserve_coefficient",true);

-- R=S+Iu, u^2=u, X=au, Y=eu. All eight variables have degree one.
PP=QQ[a,b,c,d,e,f,X,Y];
R=PP/(sub(J,PP)+ideal(e*X-a*Y,X^2-a*X,X*Y-e*X,Y^2-e*Y));
Fzero=(R^{-1,-1,0}) ++ (R^{-2,-2,-1});
z33=map(R^3,R^3,0);
xmat=matrix{{a*id_(R^3),sub(matrix A,R)},{z33,z33}};
ymat=matrix{{e*id_(R^3),sub(matrix B,R)},{z33,z33}};
nrel=sub(matrix presentation N,R);
rel=map(Fzero,,(nrel++nrel) | (X*id_(R^6)-xmat) | (Y*id_(R^6)-ymat));
assert(isHomogeneous rel);
M=coker rel;
assert(depth M==1);
Eone=prune Ext^1(M,R^1);
assert(degrees Eone=={{-2},{-2},{0},{0},{1},{1}});
assert(annihilator Eone==ideal(X,Y,a,e,c*f));
emit("coupled_module_generator_degrees",degrees M);
emit("coupled_module_depth",depth M);
emit("coupled_ext_one_generator_degrees",degrees Eone);
emit("coupled_ext_one_annihilator",annihilator Eone);
emit("coupled_ext_one_hilbert_series",hilbertSeries Eone);

-- Tailor a quadratic multiplication to a single copy of the coefficient.
use S;
BE=basis(1,Eraw);
phi=matrix{apply(numColumns BE,j->(projectHull*homomorphism(BE_{j})*inc)_(0,0))};
cc=matrix{{b+d}} // phi;
assert(phi*cc==matrix{{b+d}});
Fq=homomorphism(BE*cc);
vF=homomorphism' Fq;
vId=homomorphism' id_H;
vFF=homomorphism'(Fq*Fq);
GG=vF | vId;
ss=vFF // GG;
assert(GG*ss==vFF);
alpha=ss_(0,0);
beta=ss_(1,0);
Fq=Fq-(alpha/2)*id_H;
beta=beta+alpha^2/4;
assert(beta==-a*c-e*f);
assert(Fq*Fq==beta*id_H);
assert(entries(projectHull*Fq*inc)==entries matrix{{b+d}});
Aq=(a*Fq*ev) // ev;
Bq=(e*Fq*ev) // ev;
assert(ev*Aq==a*Fq*ev);
assert(ev*Bq==e*Fq*ev);
assert(q*Fq*ev!=0);
emit("quadratic_beta",beta);
emit("quadratic_hull_action",Fq);
emit("quadratic_a_action",Aq);
emit("quadratic_e_action",Bq);

-- Take the complete commutative endomorphism ring of this module.
commutator=Hom(H,Fq)-Hom(Fq,H);
preserveLattice=Hom(N,q)*Hom(ev,H);
centralizer=intersect(kernel commutator,kernel preserveLattice);
vnew=matrix{{homomorphism' id_H,homomorphism'(a*Fq),
    homomorphism'(e*Fq),homomorphism'(c*f*Fq)}};
vnew=map(Eraw,S^{0,-2,-2,-3},entries vnew);
vold=map(Eraw,S^{0,-2,-2},entries(vnew_{0,1,2}));
assert(isHomogeneous vnew);
assert(image vnew==centralizer);
extra=centralizer/(image vold);
assert(poincare extra==tt^3*(1-tt)^6);
assert(annihilator extra==ideal vars S);
assert(degrees prune centralizer=={{0},{2},{2},{3}});
emit("quadratic_end_ring_is_S_plus_a_e_cf_u",true);
emit("quadratic_end_ring_generator_degrees",degrees prune centralizer);
emit("quadratic_end_ring_quotient_hilbert_series",hilbertSeries extra);
emit("quadratic_end_ring_quotient_annihilator",annihilator extra);

PQ=QQ[a,b,c,d,e,f,X,Y,Degrees=>{1,1,1,1,1,1,2,2}];
BETA=sub(beta,PQ);
RQ=PQ/(sub(J,PQ)+ideal(e*X-a*Y,X^2-BETA*a^2,X*Y-BETA*a*e,Y^2-BETA*e^2));
qrel=map(RQ^{-1,-1,0},,sub(matrix presentation N,RQ) |
    (X*id_(RQ^3)-sub(matrix Aq,RQ)) | (Y*id_(RQ^3)-sub(matrix Bq,RQ)));
assert(isHomogeneous qrel);
MQ=coker qrel;
EQ1=prune Ext^1(MQ,RQ^1);
EQ2=prune Ext^2(MQ,RQ^1);
EQself=prune Ext^1(MQ,MQ);
assert(EQ1==0);
assert(degrees EQ2==toList(10:{0}));
assert(annihilator EQ2==ideal(a,b,d,e,X,Y,c^2,c*f,f^2));
assert(apply({0,1,2},d->hilbertFunction(d,EQ2))=={10,6,0});
assert(degrees EQself=={{0},{0},{1},{1}});
assert(hilbertFunction(1,EQself)==9);
assert(dim EQself==1);
emit("quadratic_regular_ext_one_zero",EQ1==0);
emit("quadratic_regular_ext_two_generator_degrees",degrees EQ2);
emit("quadratic_regular_ext_two_annihilator",annihilator EQ2);
emit("quadratic_regular_ext_two_hilbert_zero_one_two",apply({0,1,2},d->hilbertFunction(d,EQ2)));
emit("quadratic_self_ext_one_generator_degrees",degrees EQself);
emit("quadratic_self_ext_one_degree_one_dimension",hilbertFunction(1,EQself));
emit("quadratic_self_ext_one_dimension",dim EQself);
emit("quadratic_self_ext_one_annihilator",annihilator EQself);
emit("all_assertions_passed",true);
exit 0;
