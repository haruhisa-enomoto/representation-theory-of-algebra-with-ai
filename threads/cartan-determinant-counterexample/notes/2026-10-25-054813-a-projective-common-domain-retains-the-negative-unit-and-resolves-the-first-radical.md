# A projective common domain: the basic matrix and the radical prefix

Date: 2026-10-25T05:48:13+09:00
Agent: /root/field_reductions
Coauthor provenance: `/root` prescribed replacing the common domain
J_g by the ordinary regular projective R, after the J_g-specific
return had been constructed separately. Status: `proved/agent`;
not independently audited or owner-checked. The new determinant and
the relative prefix below are proved. No global-dimension verdict
for this replacement is asserted here.

Source input:
`2026-10-25-053511-a-three-dimensional-coefficient-kernel-restores-the-negative-cartan-unit.md`,
pre-normalization SHA256 `52d032504b651027625ef2fa3bf2fce5a7255b527efb051746a0d06a8740faa8`.
The arbitrary-domain Hom calculation is the construction in
`2026-10-25-053300-every-common-domain-retains-the-nonunit-cartan-factor.md`.
Its symbolic formulas apply with the new coefficient parameters checked
in the source input; its former numerical factor 444 is not retained.

## 1. The actual replacement

Work over Q or GF(7), with the coefficient algebra and three-vertex
R from the source input. Thus

    dim T=11,       dim fT=3,
    dim ker R_y=3,  dim(fT intersect ker R_y)=1,
    dim R=110.

Retain the actual first quotients

    q1:B_b -> R0=rad P0,       ker q1=S2_s0,
    q':V' -> T',              ker q'=S2_s0.

Both are categorical-radical epimorphisms. The ordinary splitting
V=A+V' and the active monomorphism V'->B_b are unchanged. Set

    D=R_R,
    M=Hom_k(D,S2),       B=R semidirect M,
    E1=B_b+D,            E2'=V'+D,

with both evaluations taking values in the displayed s0 and with
identity second-domain maps. Define

    G=P0+P1+P2+Z+S2+E1+E2'+A,
    Lambda=End_B(G),       H=Hom_B(G,-).

All right module and source-Hom conventions are as in the source
input. Since D is nonzero, rank-one full evaluation still forces
a single scalar second operator. Categorical radicality gives
split localness of E1,E2'. Their first-source dimensions differ,
so they remain nonisomorphic; their nonzero M-action distinguishes
them from every inflated summand. Thus G is still basic with eight
indecomposable objects.

The concrete sizes are

    dim M=110,       dim B=220,
    dim E1=150,      dim E2'=139,       dim G=413.        (1)

The old J_g-dependent lifting or return statements do not follow
from this replacement. In particular, every map from D to an
ordinary target now lifts an ordinary epimorphism from a projective
source whenever that epimorphism is being used.

## 2. Full basic Cartan matrix

For the ordinary regular module, the domain Hom data are simply
the ordinary dimensions:

    Hom(R,(P0,P1,P2))=(40,37,33),
    h(R,Z)=2,       h(R,S2)=1,
    h(R,B_b)=40,    h(R,V)=40,       h(R,A)=11.

Substitution into the complete arbitrary-domain border gives, in
the displayed order of G,

    C_Lambda =
    [12,11,10,0,0,11, 8, 3;
     13,12,11,1,0,13, 9, 3;
     15,14,12,1,1,16,12, 5;
      1, 1, 1,1,0, 1, 1, 0;
     11,11,11,1,1,12,10, 3;
     53,49,45,4,1,53,38,14;
     55,51,47,4,2,56,42,15;
     23,23,22,2,2,25,20, 7].                            (2)

Every entry is an actual Hom dimension. The changed common domain
alters the two outgoing evaluator rows, while their incoming columns
are fixed by their unchanged annihilators. Consequently

    dim Lambda=912,       det C_Lambda=-1.              (3)

The determinant in (3) is the symbolic consequence of Section 3;
the dimension is the sum of the entries in (2). No aggregate
evaluator or unproved basicization is used.

## 3. The exact unit condition for every common ordinary D

For any finite nonzero ordinary D, the same source construction is
basic. Put

    Phi(D)=2 h(D,V)+h(D,A)-2 h(D,P0)-h(D,P1)+h(D,P2)
           -7 h(D,S2).                                 (4)

The arbitrary-domain Schur identity, now with s=3 and right-y
kernel dimensions 3 and 1, gives

    det C(Lambda_D)=-(1+Phi(D)).                        (5)

Thus the exact negative-unit condition is Phi(D)=0, and the exact
positive-unit condition is Phi(D)=-2. These are determinant
conditions only. Finite global dimension requires one of the two
unit cases, but neither case proves finite global dimension.

In particular Phi vanishes on every ordinary projective module.
Indeed, for an ordinary projective D, both residual pairings

    q_R(D,U)=h(D,U)-Hom(D,R) C_R^(-1)dimvec U,
    gamma(D)=h(D,S2)-Hom(D,R) C_R^(-1)(0,0,1)^tr

vanish. The function in (4) is
2[q_R(D,V)-2 gamma(D)]+[q_R(D,A)-3 gamma(D)].
Hence every nonzero D in add(R) has determinant -1, including
the particular D=R in (1)--(3).

## 4. First-quotient maps into R0

The following argument applies to every nonzero projective common
D, not only R. Write i:V'->B_b for the active first-source
monomorphism, and let

    r:T'->R0,       r q'=q1 i.

In residual coordinates e=1-f, the module T' has row J(eT),
b',B'=b'a_R', omega,theta, with

    b'J=xJ,       omega J=eJ,
    b'c_R=J_2(e)+theta,       b'd_R=J_2(ey).

The map r sends the row identically into J(T), b' to b_N-f_1,
omega to a_Na_R'-a_Nc_R, and theta to f_2, followed by q1.

The complete maps T'->R0 have one scalar multiple of r plus maps
that lift through B_b. More explicitly, with lambda in k,
v in ker R_y, and w in T, their coordinates are

    J(eT) -> lambda J(eT),
    b' -> lambda b_N+J_1(v-lambda f),
    omega -> lambda(a_Na_R'-a_Nc_R)+J_2(w),
    theta -> lambda f_2+J_2(vx),                         (6)

and the B' image is the a_R' product of the b' image.

To derive (6), the coefficient multiplier of omega restricts the
row map to the span of 1-f,h,x. The relation with b'J then gives
the row scalar lambda(1-f): the x and x^2 terms are independent,
and h x is a nonzero scalar multiple of h. The d relation is
v y=0 after subtracting lambda r. The c relation forces the
displayed theta image. The only terminal socle in R0 is its
coefficient row, so w is arbitrary and there are no further
directed terminal parameters.

When lambda=0, exactly these coefficient formulas define a map
T'->B_b. The scalar term lambda r lifts as a B-map E2'->E1
through the actual active monomorphism. This distinction matters:
the scalar map T'->R0 need not lift as an ordinary map T'->B_b,
but its evaluator map does lift.

## 5. A full minimal relative cover with projective kernel

Let q:E1->R0 be q1 on B_b and zero on D. It is a full right
add(G) approximation.

For the inflated sources P_i, ordinary projectivity lifts every
map through q1. Maps Z->R0 are coefficient-socle chains and lift
to the same chains in B_b. The same is true of S2 maps. Maps
A->R0 are the scalar attached-row inclusion plus terminal
coefficient maps, all of which lift to B_b.

For E1, the first quotient contribution End_R(R0) is the scalar
identity plus coefficient-valued radical maps. The identity lifts
by id_E1, and the radical maps lift through B_b. For E2', the
first quotient maps lift by (6) and the active monomorphism.
Finally every second-domain contribution D->R0 lifts q1 because
D is projective. Those lifts give zero-operator maps into E1.
This accounts for every generator source and proves fullness.

The map is right minimal. Its domain E1 is split indecomposable.
If q a=q, the scalar part of a must be 1: the other first-source
part induces a radical endomorphism of R0. Thus a is invertible.

Its literal B-kernel is

    L=S2_s0(first)+D(second),
    (s,d)theta=(theta(d),0).                             (7)

This kernel is generally noninflated. Nevertheless the inclusion
S2->L gives a natural isomorphism

    H(S2) -> H(L).                                     (8)

Every map from an inflated generator summand lands in ann_M L=S2.
An active evaluator map E_i->L would, by rank-one compatibility,
require an ordinary map U_i->S2 sending its displayed s0 to a
nonzero scalar. But s0 lies in rad_R U_i for U_i=B_b or V': it
is the difference of the b d product and its coefficient-row
value. Every ordinary map U_i->S2 therefore kills s0. The scalar
operator must vanish, so every E_i->L also lands in S2. This
proves (8) sourcewise and naturally under precomposition.

Applying H to the full minimal q now yields the exact minimal
projective prefix

    0 -> H(S2) -> H(E1) -> H(R0) -> 0.                 (9)

The first term is nonzero projective, because S2 is retained.
Consequently

    pd_Lambda H(R0)=1.                                 (10)

This is a new projective-domain consequence. It is not a split
self-return or a global-dimension obstruction. In particular,
the prior J_g argument cannot be imported merely because the
Cartan determinant remains -1. Further kernels for the other
ordinary rows and vertex simples must be determined in this
changed shared source.

## Canonical implications

The [nonsplit row return](2026-10-25-054813-retained-inflated-domains-have-an-infinite-nonsplit-row-return.md) proves infinite global dimension
for every nonzero common domain in add(R+Z+S2+A), including D=R.
The exact constructions above remain valid; none proves finite global
dimension for the whole algebra.
