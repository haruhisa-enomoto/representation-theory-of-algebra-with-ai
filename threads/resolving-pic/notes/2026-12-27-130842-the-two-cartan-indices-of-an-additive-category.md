# The two Cartan indices of an additive category

Date: 2026-12-27T13:08:42+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Use the [length hypotheses](2026-12-27-130120-free-exact-grothendieck-groups-in-length-categories.md)
with both approximation directions and finite exact generators.
Let M=mod E denote finitely presented contravariant functors to
abelian groups. It is abelian by weak kernels. Consider the Cartan
map of the additive category,

    C:K₀ˢᵖ(E) → K₀(M),             [X] ↦ [h_X].

Both groups can have infinite rank. Nevertheless the kernel and
cokernel are finitely generated. For the index defined as rank of
kernel minus rank of cokernel one has

    ind C = rank K₀(E) − p,       ind Cᵒᵖ = rank K₀(E) − i.    (1)

Here Cᵒᵖ uses the covariant representables in mod Eᵒᵖ. In particular
the projective minus injective difference depends only on the
underlying additive category and equals ind Cᵒᵖ−ind C. Equality
of the counts is equivalent to equality of these indices. Over
a commutative Artin ring in the dualizing setting they are opposites
by the [rank formula](2026-12-27-115849-artin-presentations-and-the-evaluation-pairing.md).

## Splitting a Serre inclusion

Use the abelian category A of finitely presented right End(P)-modules.
Evaluation at P has kernel S, the Serre subcategory of contravariant
defects. Indeed if a presentation h_Y→h_Z→F has F(P)=0,
a projective deflation onto Z factors through Y. Append that
deflation to Y→Z. The resulting morphism is a deflation with
the same cokernel functor. Conversely every defect vanishes on P.

With J and L as in the linked proof we have an exact sequence

    0 → K₀(S) → K₀(M) → K₀(A) → 0.                           (2)

For injectivity we give a retraction. For F put M_F=F(P) and
use the natural restriction map u_F:F→L_{M_F}. Its kernel and
cokernel are in S. Put

    d(F)=[ker u_F]−[coker u_F]   in K₀(S).

For X⊆Y in A put c(X,Y)=[coker(L_Y→L_{Y/X})] in K₀(S).
It vanishes on split sequences. The flag identity of the
[filtration lemma](2026-12-27-130002-ordered-projective-quotients-and-additive-functions.md)
holds, since for X⊆Y⊆Z the four cokernels fit into an exact sequence

    0 → D(X,Y) → D(X,Z) → D(Y,Z) → D(Y/X,Z/X) → 0,

where D denotes the cokernels defining c. This follows by comparing
the left exact sequences for X⊆Y and X⊆Z, or by evaluating on each
object and lifting representatives. For F'⊆F with quotient F'',
the snake lemma comparing the short exact sequence with the sequence
of their L terms gives

    d(F) = d(F') + d(F'') + c(M_{F'}, M_F).

Explicitly the kernel of u_{F''} is unchanged on restricting its
target to im(L_{M_F}→L_{M_{F''}}), and its cokernel loses D.
The filtration lemma gives b with this same correction c. Thus
d(F)−b(M_F) is additive and restricts to the identity on S.
Modulo the image of K₀(S) we have [F]=[L_{M_F}], and L is
additive there on short exact sequences, proving the rest of (2).

## Comparing with representables

Every defect has a projective resolution of length at most two by
the three representables of its conflation. Its Euler vector gives
an additive map e:K₀(S)→K₀ˢᵖ(E) by the horseshoe argument. Since
C e is the injection of (2), e is injective. Its image consists
precisely of the exact relations, so we have two short exact rows

    0 → K₀(S) → K₀ˢᵖ(E) → K₀(E) → 0
    0 → K₀(S) → K₀(M)   → K₀(A) → 0

with vertical maps the identity, C and projective evaluation.
The kernel and cokernel of C are therefore those of the last map.
Its source and target are free of ranks r and p by the linked
results. This gives (1) upon also using the opposite category.

For the intrinsic dualizing Artin case the same proof uses the
simples in the filtration lemma and the intrinsic presentations.
For finite type the index vanishes in the length setting, since
the source and target of C both have rank the number of
indecomposables by the filtration lemma on the split structure.
In infinite type (1) isolates the remaining index problem of the
[defect comparison](2026-10-20-232959-boundary-radical-and-defects.md).
It proves injectivity for these Serre inclusions without assuming
that subtracting infinite ranks is meaningful.

## Counting when the additive category has kernels and cokernels

For example, in the length setting if E has categorical kernels
and cokernels then p=r=i. Indeed each presented functor has a
projective resolution of length at most two, by taking the kernel
of its presenting map in E. Thus C is invertible with inverse the
projective Euler vector. Apply the same argument on the other side.
These kernels and cokernels need only be internal to E.

More generally, it suffices that each finitely presented functor
in either variance have finite projective dimension, with no
uniform bound. In the dualizing Artin case one variance already
suffices by the rank formula.
