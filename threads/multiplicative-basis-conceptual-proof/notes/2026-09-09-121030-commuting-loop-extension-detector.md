Date: 2026-09-09T12:10:30+09:00
Agent: Codex /root

# A detector with two commuting loop actions

Proved/agent; independently audited. Work over an algebraically closed field k, in arbitrary
characteristic, with finite-dimensional right modules and traversal-order
paths. Let A(p,q,m) have vertices 1,2, loops a,c respectively, an arrow
b:1→2, and relations

a^p=c^q=0,  ab=bc,  a^m b=0,

where p,q≥m≥1. Its diagonal corners are R_p=k[t]/t^p and R_q=k[t]/t^q;
its bridge is L_m=k[t]/t^m with both loop actions multiplication by t.
Equivalently this is the triangular algebra with those diagonal blocks
and that bridge. Thus dim A=p+q+m and every corner is uniserial as an
endpoint bimodule. The ideal-component lattice argument proves that A
is distributive.

We exhibit a corrected detector when p,q≥4 and m≥3. It suffices first
to work with A=A(4,4,3). All larger allowed presentations surject onto
this one; inflation preserves the stable-submodule detection property.
No minimal representation-infinite assertion is made.

Put R=k[t]/t^4 and write L_i=R/t^i for i≤4. Take

U=(L_2,0),

and let V be the injective R-linear map

f:X=L_3 x⊕L_1 z → Y=L_4 y⊕L_2 w,
  f(x)=ty+w,  f(z)=tw.

The four images f(x),f(tx),f(t²x),f(z) are independent: they span
ty+w, t²y, t³y, tw. Hence f is injective. Its source is killed by t³,
so f t³=0, and V satisfies all A-relations. Its length is 4+6=10;
U has length two. Since a morphism U→V is an R-map into ker f,
Hom_A(U,V)=0. End(U)=k[t]/t².

## The actual endomorphism ring of V

Every endomorphism of V is uniquely the restriction of an R-endomorphism
β of Y preserving f(X), because f is injective. Write

β(y)=P(t)y+Q(t)w,  β(w)=t²H(t)y+S(t)w,

with P∈R_4 and Q,H,S∈R_2. Put P=P_0+P_1t+P_2t²+P_3t³ and
similarly for the shorter polynomials. Preservation of
f(X)=span(ty+w,t²y,t³y,tw) is equivalent to the single equation
P_0=S_0. The images of t²y,t³y,tw always lie in that span; the image
of ty+w lies there exactly when its ty and w coefficients agree.

The residue algebra of End_R(Y), with Y=L_4⊕L_2, is k×k, given by
(P_0,S_0). Its kernel is the radical: the diagonal entries are radical
maps, and maps between the two nonisomorphic indecomposables are in the
categorical radical. Thus the subalgebra preserving f(X) is the inverse
image of the diagonal k. It is local of dimension 9, with radical the
eight-dimensional kernel P_0=S_0=0. This proves that V is indecomposable.

The induced map α on X is explicitly

α(x)=λx+A tx+B t²x+C z,  α(z)=D t²x+λz,

where λ=P_0=S_0, A=P_1+H_0, B=P_2+H_1,
C=Q_0+S_1−P_1−H_0, and D=H_0. In particular every radical
endomorphism of V has λ=0. These formulas do not divide by 2 and
remain valid in characteristic two.

## Ext and its two endpoint actions

For any A-module M and any R-module N inflated at vertex 1,
Hom_A(M,(N,0))=Hom_R(M_1,N). Evaluation at vertex 1 is exact and
takes the two indecomposable A-projectives to R and 0. Therefore an
A-projective resolution evaluates to an R-projective resolution, giving
the natural isomorphism

Ext_A¹(V,U)≅Ext_R¹(X,L_2).

Use the free R-cover R x⊕R z→L_3 x⊕L_1 z. Its kernel has generators
ξ=t³x and η=tz, with ξ generating L_1 and η generating L_3.
Writing L_2=k u⊕k tu, the extension space has basis e_1,e_2 represented by

e_1(ξ)=tu, e_1(η)=0;  e_2(ξ)=0, e_2(η)=u.

Indeed, a map on ξ must land in k tu. A map on η is arbitrary in L_2,
but restrictions from the free cover kill exactly its k tu component.
This proves dimension two. Multiplication by t on U kills both classes:
it kills e_1 literally and makes e_2 a restriction from the cover.

Lift the displayed α to the free cover using the same formulas. On the
kernel it acts by

ξ↦λξ+C t²η,  η↦D ξ+λη.

The A and B terms in the first image vanish in R because t⁴=0. Pullback
of e_1 has value λtu on ξ and Dtu on η; the latter is a restriction
from the cover. Pullback of e_2 has value C t²u=0 on ξ and λu on η.
Thus α acts on both Ext classes by the scalar λ. Every radical
endomorphism of V acts by zero, as does the radical of End(U).

Hence the entire E=Ext_A¹(V,U) is a two-dimensional semisimple endpoint
bimodule and is nonuniserial. The corrected criterion supplies an exact
faithful representation embedding rep K_2→mod A and affine families of
pairwise nonisomorphic indecomposables of length 12r for every r≥1.
Inflation supplies the same endpoints and a stable two-dimensional
radical-annihilated subbimodule for every p,q≥4,m≥3 with p,q≥m.
The full ambient Ext in those larger algebras is not asserted to remain
two-dimensional.

## The common socle quotient in the basic example

For A(4,4,3), I=k a³ is a one-dimensional socle ideal, and UI=VI=0.
The quotient B=A/I has source ring R_3, target ring R_4, and bridge L_3.
The same evaluation argument gives

Ext_B¹(V,U)≅Ext_R3¹(L_3⊕L_1,L_2),

which is one-dimensional: the L_3 summand is projective, and the L_1
summand contributes one class. Its inflated image is k e_2; the class
e_1 is new. Indeed top_1 V has generators x,z, soc_1 U=k tu, and the
a³-activation of e_1 sends x↦tu,z↦0. The activation of e_2 is zero.
This follows directly from the pushout free-cover model for e_1: the lift
of x has t³x=tu, while the lift of z has t³z=0.

Thus this detector does have endpoints in a common proper quotient. Both
the old part and new quotient have dimension one and scalar endpoint
actions, while the entire Ext is their two-dimensional direct sum. No
representation-finiteness or minimality assertion about B or A is used.

## Scope

The proof is a direct symbolic module calculation, not a computer search.
It uses only projective covers, elementary local endomorphism rings, and
the previously audited stable-Ext embedding and inflation theorem. No
classification, normalization, ray-covering, no-gap, BT, or characteristic
restriction is used. This is a new positive family of distributive algebras;
it does not prove universal detection in the minimal-infinite class.

Embedding input: [Stable extension subbimodules and exact fully faithful transport](2026-09-09-094028-extension-subbimodules-and-ambient-radical-loss.md).
