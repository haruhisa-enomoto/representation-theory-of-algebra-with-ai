# Radical translations and the complete commuting-loop extension problem

Date: 2026-11-12T00:12:03+09:00
Agent: Codex, constructing agent
Status: proved/agent; not independently audited or owner-checked. No novelty claim.

## What is established

The critical pencil found previously in A(4,4,2) is the whole extension
problem for powers of its length-15 quotient, after elementary radical
operations. There are no additional lengths hidden in the unused
extension coordinate.

More precisely, let C=A(4,4,2), I=kα³, S the simple at the α-vertex, and
Q the fixed quotient of length 15 in
[the critical-pencil note](2026-11-11-235310-socle-choice-and-critical-pencils.md),
Section 1. All C-modules with M/IM≅Q^r, for varying r, have a
description by ordinary two-arrow matrices, with the same isomorphism
classes and indecomposability. An object with source dimension r and
target dimension t has actual length 15r+t. The indecomposable lengths
in this entire subcategory are exactly

    16n−1, 16n, 16n+1       (n≥1).

This strengthens the earlier observation about a selected pencil: it
now controls every extension with that canonical quotient. Changing
quotient types is necessary to fill the remaining lengths in this example.

The argument also proves a general elimination rule for the subspace
realization of Claim 33. It does not give a universal extraction theorem
or resolve the full no-gap campaign.

## 1. An elementary elimination rule

Let R be a finite-dimensional local k-algebra acting faithfully on a
finite-dimensional vector space F. Let H⊂F be a nonzero invariant
subspace. Suppose R contains every linear map F→F which annihilates H
and has image in H. These maps form the square-zero ideal

    T=Hom_k(F/H,H) ⊂ R.

Put R_H=im(R→End_k(H)). For each r consider subspaces U⊂F^r with
U+H^r=F^r, with changes of basis from GL_r(R).

**Elimination lemma.** These objects are classified by arbitrary
subspaces K⊂H^r under GL_r(R_H). The stabilizer algebras correspond
by a surjection with nilpotent kernel. In particular locality, and
hence indecomposability in the subspace problem, is preserved and
reflected. The codimension is unchanged:

    dim(F^r/U)=dim(H^r/K).

Choose a vector-space complement F=H⊕V. For any allowed U put
K=U∩H^r. Surjectivity onto V^r writes U as the sum of K and the graph
of a map V^r→H^r, after choosing a linear lift. The group 1+M_r(T)
contains every translation from V^r to H^r, so it carries U to

    U_K=K⊕V^r.

Every element of R is block upper triangular for H⊕V. Subtracting its
off-diagonal block, which belongs to T, leaves a block-diagonal element
of R. Therefore restriction of the stabilizer of U_K onto H^r maps
onto

    {A∈M_r(R_H):AK⊂K}.

Its kernel lies in M_r(ker(R→R_H)). Since R is local and H≠0, that
proper ideal of R is nilpotent. This proves the assertion about local
algebras. An isomorphism U_K→U_L restricts to an invertible R_H-matrix
carrying K to L. Conversely such a matrix lifts to an invertible
R-matrix, because the action kernel is nilpotent, and removal of its
off-diagonal block gives a block-diagonal lift carrying U_K to U_L.
This proves the orbit assertion.

The same restriction works for rectangular morphism matrices between
different multiplicities: it is full, and its kernel ideal is nilpotent
with the same uniform nilpotence bound. Thus this is also a full
reduction of the normalized subspace categories, not just an orbit count.
It is elementary elimination by a unipotent group, not an application
of a representation-embedding or covering theorem.

In Claim 33 the algebra R is the effective End(Q)-action on F(Q), and
H=H(Q). When the lemma applies, the formula l(M)=r l(Q)+dim(F^r/U)
is preserved exactly. In particular removal of a coordinate does not
permit changing its contribution to composition length arbitrarily.

## 2. The length-15 quotient and its projective cover

Use ordinary composition for the left-module presentation

    α⁴=γ⁴=0,       βα=γβ,       βα²=0.

The source part of Q has homogeneous basis

    degree 2: x₁,x₂;
    degree 3: u₁,u₂,s;
    degree 4: w₁,w₂,

with αx_i=u_i, αu_i=w_i, αs=−w₁−w₂, and αw_i=0.
Its target part and β are those in the cited graded family: βx_i is
the corresponding H-coordinate in target degree 2, βu_i is the
corresponding coordinate in target degree 3, and βs=βw_i=0.
The target arm remains unchanged.

Set v=s+u₁+u₂. Then αv=0, and the source corner of Q decomposes as

    k[α]x₁ ⊕ k[α]x₂ ⊕ kv ≅ L₃⊕L₃⊕L₁.

This is a decomposition over the source local corner only; it is not
a decomposition of Q as a C-module. The graded calculation in the
cited note proves End_gr(Q)=k and ordinary indecomposability.

A minimal projective cover has three source projectives, with generators
p₁,p₂,p₃ mapping to x₁,x₂,v, and two target projectives. Its source
corner is the sum of three copies of k[α]/α⁴. The source part of its
kernel K is generated, as a k[α]-module, by

    k₁=α³p₁,       k₂=α³p₂,       k₃=αp₃,

of lengths 1,1,3. An arbitrary map K→S is determined by its values on
these three generators. There are no incoming arrows to the source
vertex to impose further compatibility, and the target space of S is
zero. Maps from the projective cover to S kill its radical, hence kill K.
Consequently

    E=Ext¹_C(Q,S)=kξ₁⊕kξ₂⊕kη,

where ξ₁,ξ₂,η are dual to the three displayed generators. In particular
dim E=3 in every characteristic.

The ideal-action map ρ for I=kα³ reads the values on k₁,k₂. Its value
on the top vector v is zero, since α³p₃=α²k₃ lies in the radical of K.
Thus, in F=E*,

    H=im ρ*=kξ₁*⊕kξ₂*,       V=kη*,

and dim H=2.

## 3. The complete endomorphism action

The effective action of End_C(Q) on F is exactly

    R = { [[λ,0,c₁],[0,λ,c₂],[0,0,λ]] : λ,c₁,c₂∈k }.

Here is an all-characteristic calculation. Endomorphisms decompose
into homogeneous parts. Degree zero acts by a scalar because
End_gr(Q)=k. Every negative-degree endomorphism is zero on the source
corner: x₁,x₂ have nowhere to go; their α-images must then go to zero;
and s can have no image in degree 2 because β is injective on that
degree while βs=0. The remaining source basis vectors are α-images.
Such an endomorphism therefore acts trivially on E.

For a degree-one endomorphism, the image of v is c₁w₁+c₂w₂. Lift it
to the projective cover. On p₃ its source component can be chosen as
c₁α²p₁+c₂α²p₂. Thus k₃ maps to c₁k₁+c₂k₂. On p₁,p₂ a degree-one
lift uses αp₁,αp₂,p₃; therefore k₁,k₂ map into the radical of K.
Pullback on E consequently sends

    ξ₁↦c₁η,       ξ₂↦c₂η,       η↦0.

Degree at least two acts trivially: v has no source image of that
degree, and the images of p₁,p₂ are divisible by α², so multiplying
by α³ gives zero. Target-projective components do not affect maps
from K to S.

Both independent degree-one actions occur. For i=1,2 take the module
endomorphism sending s to w_i and all other displayed source vectors
and all target vectors to zero. It commutes with α,β,γ and sends
v to w_i. Dualizing the preceding action on E proves exactly the
displayed algebra R on F. Its radical is all of Hom_k(V,H), with
square zero, and R_H=k.

This also explains why applying Claim 34 before elimination fails:
its raw data are f=3, h=2, d=3, so f²<4d. The radical stabilizers are
large enough that this dimension test does not recognize the critical
problem. Their exact elimination gives a two-arrow problem instead.

## 4. The full fixed-quotient problem is Kronecker

Apply the elimination lemma to Q^r. Every subspace U⊂F^r transverse
to H^r is equivalent to K⊕V^r, with K⊂H^r=k^r⊕k^r. Taking the
quotient W=H^r/K gives two maps

    k^r ⇉ W,

whose combined map is onto. The reduced stabilizer is exactly the
endomorphism algebra of this Kronecker representation. Claim 33 and
the nilpotent kernels above prove preservation and reflection of
isomorphism classes and indecomposability for all C-modules with
canonical quotient Q^r. No grading restriction on those modules is
being made here.

Writing t=dim W, the length is 15r+t. The indecomposable dimension
pairs of a two-arrow quiver have |r−t|≤1. For this numerical assertion
one does not need the full matrix-pencil classification: reflection
preserves (r−t)², and if |r−t|>1 repeated reflection at the larger
vertex would decrease total dimension indefinitely without reaching
a simple vector. The elementary kernel/cokernel equivalences make
that impossible for an indecomposable.

All pairs (r,r), (r,r+1), (r+1,r) are realized by a single Jordan
block or the usual rectangular identity-and-shift pair; their
endomorphism rings are respectively k[J] or k. Joint surjectivity
excludes only the simple at the target vertex. Hence the exact
length set in the fixed-quotient subcategory is

    {16n−1,16n,16n+1 : n≥1}.

This is an exact reduction and infinite-scope conclusion, not a
bounded enumeration. In particular using all three Ext coordinates,
or arbitrary powers of Q, cannot repair the missing residues.

## Canonical implications

Record the radical-translation elimination rule as a reusable
matrix-problem reduction. The whole length-15 quotient stratum for
C is now resolved, and it is insufficient for full no-gap. The
earlier full C construction remains valid because it changes quotient
configurations through the affine E₇ diagram.

For the general campaign, eliminating radical directions before
applying dimension inequalities is a justified operation when the
stated full-translation hypothesis holds. There is no proof that
all remaining problems admit such reductions, terminate at a useful
hereditary problem, or supply compatible changes of quotient types.
These are the unresolved general steps.

Discovery used disposable QPA 0.2.1 Hom and Ext calculations over GF(5).
The complete Ext and action calculations above replace that finite
probe as evidence and work symbolically in all characteristics. No
computational claim, durable data output, independent audit or
manuscript change is asserted.
