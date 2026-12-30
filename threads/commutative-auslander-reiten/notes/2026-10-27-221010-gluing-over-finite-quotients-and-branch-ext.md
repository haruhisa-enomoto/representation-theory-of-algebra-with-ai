# Gluing over a finite quotient: long self-Ext gaps and an early regular Ext

Date: 2026-10-27 22:10:10 JST
Agent: /root
Status: proved/agent; not independently audited or owner-checked. Novelty unassessed.

## Construction and result

Let (S,n) be a complete commutative Noetherian local ring of depth t≥2,
and let I be a proper n-primary ideal. Put T=S/I and

    R=S×_T S={(a,b)∈S² : a−b∈I}.

Let A and B denote S as R-modules through the first and second projections,
respectively. This is a finite ring gluing, followed by passage to its
two quotient modules. No characteristic assumption is needed.

R is complete Noetherian local, dim R=dim S and depth R=1. The branch
module A is nonfree and satisfies

    Ext_R^i(A,A)=0 for 1≤i≤t,
    Ext_R^{t+1}(A,A)≅Hom_S(I,Ext_S^t(T,S))≠0.

For the cross terms,

    Ext_R^i(B,A)=0 for 0≤i<t,
    Ext_R^t(B,A)≅Ext_S^t(T,S)≠0.

The same statements hold after exchanging A and B. Despite its long
self-Ext gap, A already fails the regular-target condition in degree two:

    Ext_R¹(A,R)=0,
    0≠Hom_S(I,T) ↪ Ext_R²(A,R).

If t≥3, the latter injection is an isomorphism. Thus increasing the
depth of the input ring increases the self-Ext gap without improving
the first positive regular-target obstruction.

## 1. The ring and elementary first Ext groups

As an S-module through the diagonal embedding, R≅S⊕I. Hence it is
finite and Noetherian. A pair in R is a unit exactly when its common
residue in S/n is nonzero, so R is local. Finiteness over the complete
ring S gives completeness. The finite integral diagonal inclusion
gives dim R=dim S.

There is an exact sequence

    0 → R → A⊕B → T → 0,

where the last map takes the difference modulo I. Both branch modules
have depth t over R, while T is nonzero of finite length. The depth
lemma gives depth R=1.

Let J=0×I and K=I×0. They are the kernels of R→A and R→B, respectively.
Since I contains an S-nonzerodivisor, Ann_R(J)=K and Ann_R(K)=J. Also

    Hom_S(I,S)=S,

because Hom_S(T,S)=Ext_S¹(T,S)=0. It follows that End_S(I)=S: an
endomorphism of I is a map to S and every scalar preserves I.

The exact sequence 0→J→R→A→0 gives Ext_R¹(A,A)=0, since
Hom_R(J,A)=0. It also gives Ext_R¹(A,B)=0, since
Hom_R(J,B)=Hom_S(I,S)=S and scalar multiplication supplies every such
map. Exchanging the branches proves the other two degree-one
vanishings. Cross Hom groups vanish because I contains a nonzerodivisor.

Finally Hom_R(J,R)=Hom_S(I,I)=S, with image in J. Restriction from
Hom_R(R,R) is surjective through the second projection, so
Ext_R¹(A,R)=0. The module A is nonfree because its nonzero annihilator
J could not annihilate a nonzero free R-module.

## 2. Exact location of the first self-extension

Write E_q=Ext_R^q(A,A) and F_q=Ext_R^q(B,A). Thus E₀=S, F₀=0, and
E₁=F₁=0. For i≥2 the two kernel sequences give

    E_i=Ext_R^{i−1}(I_B,A),
    F_i=Ext_R^{i−1}(I_A,A),

where I_B and I_A denote I acted on through the indicated branch.
For a finite S-module N, restriction along R→A and R→B gives the
first-quadrant change-of-rings spectral sequences

    Ext_S^p(N,E_q)  ⇒ Ext_R^{p+q}(N_A,A),
    Ext_S^p(N,F_q)  ⇒ Ext_R^{p+q}(N_B,A).

These follow by composing Hom over S with the right adjoint
Hom_R(A,−), respectively Hom_R(B,−), to restriction. The usual
injective-resolution construction gives the required acyclicity.

For a nonzero finite-length S-module T, grade(T,S)=depth S=t. Moreover,

    Ext_S^p(I,S)≅Ext_S^{p+1}(T,S)  for p≥1.

Induct on i from 2 through t. If F_q=0 for q<i, the second spectral
sequence gives Ext_R^{i−1}(I_B,A)=0, hence E_i=0. Once the required
lower E_q vanish, the first spectral sequence in total degree i−1
has only its q=0 row, giving

    F_i≅Ext_S^{i−1}(I,S)≅Ext_S^i(T,S).

For i<t this is zero, continuing the induction; at i=t it is nonzero.
The statement for E_t still uses only F_q with q<t, so E_t=0 as well.

In the second spectral sequence in total degree t, the first nonzero
term is at (p,q)=(0,t). It has no incoming differential and every
outgoing differential has target in a vanishing lower-q row. Therefore

    E_{t+1}≅Hom_S(I,F_t)=Hom_S(I,Ext_S^t(T,S)).

The module Ext_S^t(T,S) is nonzero of finite length. A nonzero map
I/nI→soc Ext_S^t(T,S) proves that this Hom is nonzero.

## 3. The regular-target obstruction

Apply Hom_R(A,−) to 0→R→A⊕B→T→0. Section 1 gives
Ext_R¹(A,A⊕B)=0, so the connecting map embeds Ext_R¹(A,T) into
Ext_R²(A,R). Applying Hom_R(−,T) to 0→J→R→A→0 gives

    Ext_R¹(A,T)≅Hom_R(J,T)≅Hom_S(I,T).

The restriction from Hom_R(R,T) is zero because J acts on T through
I, which annihilates T. A map I/nI→soc T proves nonvanishing. If t≥3,
Section 2 also gives Ext_R²(A,A⊕B)=0, making the connecting map an
isomorphism.

## 4. Relation to the small-CM input and the remaining module problem

For dim S=d≥2, the gluing preserves absence of finite maximal
Cohen–Macaulay modules. Suppose M is a finite R-module of depth d.
Since T has finite length, Hom_R(T,M)=Ext_R¹(T,M)=0. Evaluation gives
an isomorphism

    Hom_R(A⊕B,M) → M.

It transports an S×S-action to M extending its R-action. Thus M
splits as M₁⊕M₂, with each summand finite over S and at least one
nonzero. Depth is unchanged by restriction for these finite local
branch maps. Each nonzero summand consequently has depth d over S.
Conversely an MCM S-module on either branch is an MCM R-module.

Assuming the reported OpenAI theorem, take its three-dimensional
normal no-small-CM ring S, which has depth two, and I=n^q. Then
R=S×_{S/n^q}S also has dimension three, depth one, and no finite MCM
module. Its branch A has self-Ext zero in degrees one and two,
nonzero self-Ext in degree three, and nonzero regular-target Ext in
degree two. The source provenance and conditional status of the
small-CM input are in the [conductor note](2026-10-27-214701-finite-colength-subrings-and-ext-freeness.md).

For q=1 the ring is a nontrivial fiber product over the residue field,
a known ARC-positive class. One source explicitly recording this is
S. Nasseh, S. Sather-Wagstaff, R. Takahashi and K. VandeBogert,
*Applications and homological properties of local rings with
decomposable maximal ideals*, [arXiv:1802.00307v2](https://arxiv.org/abs/1802.00307v2),
local `references/items/arxiv/1802.00307v2/source/arxiv-source.tex`,
lines 703–709. Its assertion concerns fiber products over a field;
no extension of that assertion to arbitrary S/n^q is made here.

For q≥2 the finite quotient carries a nontrivial maximal-ideal action,
so the k+I theorem does not apply to this inclusion R⊂S×S. The
calculations above exclude the branch modules and their direct sums
as ARC witnesses. They do not establish ARC for every module over
these gluings. A construction using them must change the module and
control the regular-target degree-two class as well as the subsequent
self-Ext. No all-degree cancellation or novel open case is claimed.

## Canonical implications

The gluing provides an explicit, characteristic-independent way to
produce arbitrarily long initial self-Ext gaps in positive dimension,
with an exact regular-target obstruction. Claim 67 retains this
construction as a diagnostic input. The stronger all-module ARC
criterion for k+I subrings remains separate; neither result resolves
the general campaign.
