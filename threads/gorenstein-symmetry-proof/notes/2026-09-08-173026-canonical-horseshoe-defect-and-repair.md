# The unavoidable defect of the canonical horseshoe map

Date: 2026-09-08T17:30:26+09:00
Agent: codex; proof by /root/gsc_n2, independently audited by /root
Status: proved/agent; publication novelty not checked.

All modules are finite-dimensional right modules over a finite-dimensional
algebra A over an arbitrary field k. Put Z_0=A, I^j=E(Z_j), and
Z_(j+1)=I^j/Z_j. Projective covers are denoted p_j:P_j->Z_j;
U_j=Omega Z_j is their kernel. No finite injective-dimension assumption
is needed until explicitly stated.

## 1. Exact defect in every degree

For j>=2, choose a lift of P_j->Z_j through I^(j-1)->Z_j.
The horseshoe construction gives a projective presentation

    P_(j-1) direct-sum P_j -> I^(j-1)

whose kernel E_j is isomorphic to Omega I^(j-1) direct-sum Q_j for a
projective Q_j. Projection to P_j induces an exact sequence

    0 -> U_(j-1) -> E_j --q_j--> U_j -> 0.                 (1)

**Proposition.** For every right module M and j>=2 there is an
isomorphism of k-vector spaces

    Coker Hom_A(Omega M,q_j) = Ext_A^j(M,A).                (2)

It is natural with respect to maps of M and their induced stable syzygy
maps. No assertion that every endomorphism of Omega M lifts to M is used;
in particular (2) does not assert an a priori End(Omega M)-action on the
right side.

**Proof.** Pull back I^(j-2)->Z_(j-1) along p_(j-1). The resulting
sequence onto P_(j-1) splits, giving an exact row

    0 -> U_(j-1) -> Z_(j-2) direct-sum P_(j-1)
      -> I^(j-2) -> 0.                                    (3)

Choose the splitting so that the map to Z_(j-1) of the middle term
is p_(j-1) on its second summand. The horseshoe row is

    0 -> E_j -> P_(j-1) direct-sum P_j
      -> I^(j-1) -> 0.                                    (4)

The coresolution differential I^(j-2)->I^(j-1) gives a morphism of
(3) into (4). Its middle map is

    beta(z,p)=(p,0).

Its kernel map is exactly the first map in (1). Both rightmost terms
are injective. Thus applying Ext_A^2(M,-) identifies the map

    Ext^2(M,U_(j-1)) -> Ext^2(M,E_j)

with Ext^2(M,beta). Its kernel is precisely Ext^2(M,Z_(j-2)), because
beta is zero on Z_(j-2) and the identity inclusion on P_(j-1).

The long exact sequence of Hom(Omega M,-) applied to (1), together with
dimension shifting in the first variable, identifies its Hom cokernel
with this kernel. Finally the preceding injective coresolution sequences
give Ext^2(M,Z_(j-2))=Ext^j(M,A). This proves (2). QED.

The proof allows every choice of the lift in the horseshoe construction;
the zero/identity middle map exists for each such choice.

## 2. The critical map always fails; the later maps are approximations

Put T=D(A)_A and suppose pd(T)=2. Let S=Omega T and G=A direct-sum S.
Then pd(S)<=1 and every E_j belongs to add(G).

**Corollary.** The map q_2 is never a right add(S)-approximation, and
in particular never splits. On the other hand q_j is a right
add(G)-approximation for every j>=3.

**Proof.** Formula (2) gives Coker Hom(S,q_j)=Ext^j(T,A). For j>=3
this group is zero. Hom(A,q_j) is onto because q_j is onto, proving
the approximation assertion for G.

Since pd(T)=2, Ext^2(T,A) is nonzero. Indeed, in a minimal projective
resolution ending in a nonzero P_2, choose an indecomposable summand P
of P_2 and a split embedding P->A. The map P_2->A given by projection
onto P and that embedding cannot extend over P_1: such an extension,
followed by the retraction A->P, would make P->P_1 split, contradicting
minimality. Its class is a nonzero member of Ext^2(T,A). Consequently
Hom(S,q_2) is not onto. A split epimorphism would induce a surjection
on Hom(S,-), so q_2 does not split. QED.

This strengthens the previously recorded fixed-algebra failure to every
algebra with pd(D(A)_A)=2. It does not obstruct splitting an enlarged map.

Applying H=Hom_A(G,-), with its right action by precomposition over
Gamma=End_A(G), gives a right-infinite exact sequence of projective
Gamma-modules

    0 -> H(U_2) -> H(E_3) -> H(E_4) -> H(E_5) -> ... .      (5)

Its successive cokernels are H(U_3),H(U_4),... . Thus H(U_2) belongs
to the category of modules admitting arbitrarily many successive
embeddings into projectives. Total acyclicity is not asserted: the
exactness after applying Hom_Gamma(-,Gamma) remains uncontrolled.

## 3. Repairing q_2 and the exact new obstruction

Let r=dim_k Ext^2(T,A)=dim_k Ext^1(S,A)>0. Choose maps
a_1,...,a_r:S->U_2 representing a k-basis of Coker Hom(S,q_2).
Then

    q'=(q_2,a_1,...,a_r): E_2 direct-sum S^r -> U_2

is a right add(G)-approximation. If L=ker(q'), the projection to S^r
gives an exact sequence

    0 -> U_1 -> L -> S^r -> 0.                            (6)

Both U_1 and S have projective dimension at most one, so pd(L)<=1.
Here U_1=Omega I^0 direct-sum Q_0 with Q_0 projective, by the
projective pullback used in (3) for j=2. Thus the repaired map and a
finite-projective-dimension kernel are constructed without GSC.

There is a useful precise description of the extension class. In (3)
for j=2 write the middle term as A direct-sum P_1. Pushing out (6)
along U_1 -> A direct-sum P_1 gives a middle term B direct-sum P_1,
where

    0 -> A -> B -> S^r -> 0                              (7)

is a universal extension: its r components form a k-basis of
Ext^1(S,A). In particular there is an exact sequence

    0 -> L -> B direct-sum P_1 -> I^0 -> 0.               (8)

To see this, the isomorphisms in the proof of (2), shifted in the first
variable, identify the extension classes represented by the a_i with
the kernel of Ext^1(S,beta). In the coordinates A direct-sum P_1 this
kernel is Ext^1(S,A) direct-sum 0. Thus the pushed-out extension has
zero P_1 component and the claimed A component. The pushout diagram
has common cokernel I^0 and gives (8).

The calculation exposes, rather than solves, the remaining problem.
Because pd(S)<=1 and (7) is universal, its long exact sequence yields

    Ext^1(S,B) = Ext^1(S,S)^r.                            (9)

Indeed universality makes Hom(S,S^r)->Ext^1(S,A) onto, and
Ext^2(S,A)=0. Thus the correction kills the initial obstruction but
leaves exactly r copies of the self-extension space of S.

One can also apply the same injective-quotient argument to (8): since
S is a first syzygy and I^0 is injective, the map on Ext^1(S,-) from
L to B direct-sum P_1 is an isomorphism. Hence

    Ext^1(S,L) = Ext^1(S,S)^r direct-sum Ext^1(S,P_1).     (10)

These are k-vector-space isomorphisms. They show explicitly why merely
adding the inevitable defect maps does not put the new kernel in
S^{perp 1} or force the repaired epimorphism to split.

## 4. Limits and relevance

The canonical test in claim 25 remains open. It is enough to show
U_2 belongs to add(A direct-sum S): the canonical pullback then gives
an extension of an injective by a module Ext^1-orthogonal to
B_0={N:Ext^{>0}(T,N)=0}, hence Ext^1(Z_1,B_0)=0 and GSC by the
previously established approximation criterion. GSC then strengthens
this membership to U_2 in add(S).

No argument above forces that membership. The advance is the uniform
formula (2), the automatic exact tail (5), and the explicit repair
(6)--(10). In particular one must address the self-extension terms in
(9), or a different consequence of the canonical tail, rather than
hope the uncorrected critical map is already an approximation.

## 5. Hand check on the smallest directed example

Use A=k(1 --a--> 2 --b--> 3)/(ab), with travel-order paths, and write
its vertex projectives as V_1,V_2,V_3 to distinguish them from P_j above.
Then

    T=S_1 direct-sum V_1 direct-sum V_2,
    S=Omega T=S_2,
    Z_1=S_2, Z_2=S_1, Z_3=0,
    U_1=V_3, U_2=S_2.

These follow by embedding V_3 into the socle of V_2, whereas V_1,V_2
are injective. The horseshoe map q_2 is exactly the projective cover
V_2->S_2. Its Hom(S_2,-) cokernel is k, since Hom(S_2,V_2)=0.
The minimal resolution V_3->V_2->V_1->S_1 gives
Ext^2(T,A)=k as predicted. Adding id_(S_2) makes the map split, with
kernel V_2. The extension 0->A->B->S_2->0 has
B=V_1 direct-sum V_2^2=I^0. This directly verifies (6)--(10) in a
case where the correction succeeds. It is a hand calculation over
every field, not a new QPA computation.

## Canonical implications

The old fixed-algebra failure of the critical comparison map holds for
every algebra in the n=2 case: its exact defect is Ext^2(DA,A), which
cannot vanish. The later horseshoe maps are already approximations.
Repairing the first map leaves the displayed self-extension terms;
none of this proves the canonical membership needed for GSC.

The repaired kernel L has projective dimension at most one. In contrast,
the canonical U_2=Omega Z_2 is known here only to have projective dimension
at most two. Confusing these bounds would add an unproved step.

The proof was checked against the algebra k(1->2->3)/(the length-two
path): S=S_2, Z_1=S_2, Z_2=S_1, and q_2 is P_2->S_2. Its Hom(S_2,-)
defect is k, and adjoining id(S_2) gives a split map with projective
kernel P_2. This is a hand check, not a computational certificate.
