# Identifying the two root images preserves the negative Cartan unit

Date: 2026-10-24T20:16:39+09:00
Agent: /root/geometric_orientation
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No module search or computation is used.

The parent proposed identifying the first root X image with the second
channel's X image in the previously constructed induced quotient W*.
This note constructs that quotient and its complete Cartan border. The
changed approximation kernel is assigned to `/root/graded_realization`;
no old direct-sum kernel argument is presumed to survive the identification.

## 1. Actual source and graph quotient

Use the exterior R, balanced algebra B=R semidirect M, and generator G16
from the canonical 190733 completion. Use the actual W* and its tensor
presentation from the canonical 194142 induced-radical-quotient note,
constructed by the present agent. The source proof is
`2026-10-24-194142-an-induced-radical-quotient-realizes-a-noninflated-negative-unit.md`.
All modules are right modules over Q.

Write R0=rad P0, J0=e0 Jc and J1=e1 Jc, where Jc is the coefficient
ideal of R. Thus J0 and J1 are isomorphic coefficient-row modules
(T,T,T). Let X=rad P2, Z be the length-two a' module, and S2 the
terminal simple. The existing module is R-split:

    W*=R0 direct_sum N*,
    N*=X_root^a plus X_s^a plus X_t^a
       plus Z_b^2 plus S2_b^2 plus X_b.

Its M action has image N*. In that image form the actual R-submodule

    L={(v_root^a,-v_b):v in X}.

Because M annihilates the image, L is a B-submodule. Define

    W_c=W*/L,
    N_c=N*/L=X_0 plus X_s plus X_t plus Z_b^2 plus S2_b^2.       (1)

The two root inclusions have the same image X_0; this fixes the graph
sign. We have W_c=R0 direct_sum N_c as R-modules, W_c M=N_c,
W_c/W_c M=R0, dim N_c=39, and dim W_c=57.

## 2. The coupled action maps

Keep the actual M description

    M=Hom_T(X,A),     A=K_old plus X_root plus X_s plus X_t.

For a value theta_j(1) in A, write its buffer coordinates as (r,s,t),
and let zeta(k) denote the Z^2 plus S2^2 component of the old-kernel
class k modulo I K_old. The old J1 component is removed. The two maps
A->N_c are now

    q_a(k;r,s,t)=(r,s,t,0),
    q_b(k;r,s,t)=(r,0,0,zeta(k)).                 (2)

For theta supported at vertex 1, a theta=q_a(theta_1(1)) and
b theta=q_b(theta_1(1)). At vertex 2,

    aa' theta=q_a(theta_2(1)),
    ac theta=q_a(x theta_2(1)),
    ad theta=q_a(y theta_2(1)),
    ba' theta=q_b(theta_2(1)).                   (3)

These are induced from the existing B-action, so all R compatibilities
and square-zero products hold. The overlap of the two maps in (2) is
precisely their common root X coordinate. It is no longer legitimate
to split the corrected two-generator approximation kernel into the two
old channel modules.

## 3. Exact annihilator and incoming maps

The annihilator remains

    ann_M W_c=J0 direct_sum N_c.                  (4)

Indeed R0/J0 has basis a,b at vertex 1 and aa',ac,ad,ba' at vertex 2.
An evaluation whose value is the old C* kernel vector detects the b
or ba' coefficient through the retained S2_C summand. Evaluation on a
root buffer vector then detects the other coefficients: 1,x,y give
independent root, s-child and t-child coordinates under q_a. This proves
(4), without assuming the two channel images are disjoint.

For each balanced F_i, a B-map F_i->W_c induces an R-map

    X_i=F_i/ann_M F_i -> R0/J0.

As in the actual preceding source, the a' and c equations force every
such R-map to have the form 1->mu b, 1->mu ba', with zero radical
coefficients. Choose theta with value C* on the vertex-1 free T summand
of X. Evaluation compatibility forces the projection of the image of
C*_i in the first U_i to the retained S2_C to be mu. But that projection
is an R-map U_i->S2, and its composite from old
U=(I tensor P0) plus P1 is zero. Since C*_i comes from old U, mu=0.
Thus every incoming balanced map lands in (4). Incoming maps from
inflated modules land there by their zero M action. Inclusion therefore
gives a natural isomorphism

    Hom_B(G16,J0 plus N_c) -> Hom_B(G16,W_c).      (5)

Since every summand of N_c belongs to add G16, (5) gives alpha(W_c)=1.
Every outgoing map to an inflated module factors through R0, so the
already constructed radical pairing gives beta(W_c)=1.

## 4. Outgoing operator maps and endomorphisms

The family of old free coefficient-orbit evaluations still acts as zero
on W_c. Each such value is in killed K_old on the a side and killed
J1 modulo I A on the b side. Those same evaluations detect every
vertex-1 and vertex-2 coefficient of X_i in each F_i, since they survive
all directed leaf quotients. Therefore any W_c->F_i has zero induced
operator R0/J0->X_i, has image in ann_M F_i, and kills N_c. This yields

    Hom_B(W_c,F_i)=Hom_R(R0,ann_M F_i),
    Hom_B(W_c,D)=Hom_R(R0,D) for every inflated D.               (6)

The proof is the same family of specified operators as in
`2026-10-24-194142-the-two-negative-unit-adjunctions-together-have-determinant-minus-two.md`; the graph quotient
kills no retained detector in the targets F_i.

All six endomorphisms of R0 lift. The identity lifts by the identity on
both R0 and N_c. Every radical endomorphism has coefficient-valued image
in J0, hence lifts using its displayed R-map on R0 and zero on N_c.
The kernel of End_B(W_c)->End_R(R0) is Hom_R(R0,N_c). Consequently

    dim End_B(W_c)=6+3h(R0,X)+2h(R0,Z)+2h(R0,S2)
                 =6+3*5+2*2=25.                 (7)

This uses actual endomorphism lifts, rather than additivity of dimensions
across an unproved exact Hom sequence.

## 5. Basicness and the complete Cartan border

The M-quotient of W_c is the split indecomposable R0. If W_c decomposed,
one summand would have zero M-quotient and satisfy L=LM, hence L=0 since
M^2=0. The kernel of End_B(W_c)->End_R(R0) is square-zero, and its image
is a unital subalgebra of the split local algebra End_R(R0). Thus W_c
is split indecomposable with residue field Q. It is new: its action is
nonzero, and its dimension 57 differs from every noninflated F_i dimension
56,144,178,182,172.

In the source-row order

    P0,P1,P2,F1,F2,F3,F4,F5,Z,Y,Axy,Z0,S2,S0,J,X,

the complete incoming column and outgoing row are

    u_c=(13,18,20,44,104,126,135,112,6,0,12,4,20,0,14,18),
    v_c=(6,5,5,23,51,58,58,58,2,2,12,6,0,0,5,5).             (8)

For the incoming column the exact formula is

    u_c=u_(J1)+3u_X+2u_Z+2u_(S2),
    u_(J1)=(4,4,4,9,22,29,32,24,1,0,3,1,4,0,3,4).

The outgoing row is (6) and the ordinary radical-map counts established
in `2026-10-24-194142-the-two-negative-unit-adjunctions-together-have-determinant-minus-two.md`. Thus the actual source-row Hom matrix is

    H_c = [ H16  u_c ]
          [ v_c   25 ].                          (9)

Its entry sum is 9097+646+296+25=10064. The corank-one border identity
and the actual pair (1,1) give

    det H_c=-1.

Therefore End_B(G16 plus W_c) is a concrete split basic algebra with
seventeen simples, dimension 10064, and Cartan determinant -1. Formula
(9) specifies its full Cartan matrix up to the harmless common transpose.
The module action (2)--(3), together with the old G16 construction,
specifies the ordinary endomorphism algebra itself.

For the homological continuation, the corrected map
P1^2 plus W_c -> R0 has kernel R-isomorphic to P1^2 plus N_c. After
negating N_c, its two P1 generators act by q_a and q_b from (2).
This is the supplied handoff. Its Hom approximation and any new recurrence
require their own proof; neither the preceding separated-channel theorem
nor the determinant calculation proves finite or infinite global dimension.

## Homological continuation

The [coupled-kernel proof](2026-10-24-201639-the-shared-root-quotient-returns-two-coefficient-rows.md)
constructs the two-copy coefficient-row return and proves infinite global
dimension. The [exact arithmetic record](../../../results/cartan-determinant-counterexample/2026-10-24-coupled-balanced-channel-arithmetic.md) checks the single displayed integer matrix.
