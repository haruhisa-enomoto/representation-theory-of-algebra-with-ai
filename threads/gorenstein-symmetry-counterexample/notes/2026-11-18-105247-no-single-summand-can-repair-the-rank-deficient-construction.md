# No single summand can repair the rank-deficient construction

Date: 2026-11-18T10:52:47+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Keep the [rank-deficient input](2026-11-18-105033-a-rank-defect-forces-both-regular-dimensions-to-be-infinite.md), with b>0. Thus the coefficient
Z has source k[ε]/(ε²), target U with basis uᵢ, and arrows 1↦uᵢ,
ε↦Auᵢ. The displayed epimorphism Z→Z₋ takes the top on sources
and A on targets. Enlarge G by a single H(X) for an indecomposable
coefficient X with positive source dimension, injective first arrow
and spanning arrow images. Suppose the map H→H₋ remains a right
approximation after the addition. Then both regular dimensions of
the enlarged endomorphism algebra are infinite. This includes
coefficients with nonzero maps in both directions.

## Source dimensions and maps through Z

We can assume X is a new summand. Let P be its source space, d=dim P,
s=dim Hom(X,Z₋), h=dim Hom(Z,X) and c=dim End(X), with Hom in the
arrow quiver. A map X→Z₋ is determined by its source functional
because the arrow images of X span its target. Thus its source
functionals form an s-dimensional subspace of P*. The hypothesis
says they all lift to X→Z. Indeed maps on the tops of H(X) are
exactly coefficient maps, and degree-one maps lift on socles. There
are no maps from X to the target simple (0,k). Applying Hom(X,−)
to the coefficient sequence with kernel Z₋⊕(0,k)ᵇ gives

    g=dim Hom(X,Z)=2s.

A map Z→X is determined by the image v of 1 on the source. The uᵢ
form a basis and the first arrow of X is injective. The possible v
form a space T⊂P of dimension h. The image of ε is Nv, where the
endomorphism N of T has square zero by composition with ε on Z.
Every composite Z→X→Z is radical, since an invertible composite
would split Z from X. Since End(Z)=k[ε]/(ε²), every lifted source
functional vanishes on T. In particular h+s≤d.

In addition c≥hs+1. Choose independent source functionals λ₁,…,λ_s
of X→Z₋, and lifts with source maps λⱼ+εμⱼ. The opposite composites
X→Z→X, indexed by v∈T and j, act on P by

    v⊗λⱼ + Nv⊗μⱼ.

All are radical endomorphisms of X. They span an hs-dimensional
space: a dependence with coefficient vectors vⱼ first gives vⱼ∈NT
on reducing modulo NT and using independence of the λⱼ. Then Nvⱼ=0,
and independence gives vⱼ=0. This proves the dimension bound.

## When there are more lifted maps than source dimensions

Write the target of X as (U⊗P)/E, sending uᵢ⊗p to its ith arrow
image. This is possible by the spanning hypothesis. Combine the
λⱼ into a surjection λ:P→kˢ and the μⱼ into μ:P→kˢ. Every relation
ξ∈E satisfies

    (1⊗λ)ξ + (A⊗μ)ξ = 0

by the lifted coefficient maps. Write P=P₀⊕P₁ with P₀=ker λ and
identify P₁ with kˢ by λ. Decompose ξ=ξ₀+ξ₁ accordingly. The operator
1+A⊗(μ|P₁) is invertible because A²=0, giving

    ξ₁=−(A⊗(μ|P₀))ξ₀.

Every relation therefore uses only P₀+μ(P₀) in the source, a space
of dimension at most 2(d−s). If 2s>d, some source generators are
absent from all relations. Each free generator splits off the
indecomposable source projective of the arrow quiver. Indecomposability
then makes X that projective. There is a map X→Z whose target map
is an isomorphism, taking the free source generator to 1. Thus all
functionals on the top of H(X) still factor through the maps to rad B
used in the previous right approximation. Indeed their restrictions
to H generate the full U* under End(Z). Maps with image in its
codimension-one Lʳ also lift. The old resolution of the simple at B
stays exact, so the opposite injective F_H₀ still has infinite pd.
The original regular Ext class survives by hypothesis.

## The remaining numerical alternatives

Now 2s≤d. For the pair Z,X use the coefficient matrix

    M = [ 2  g ],       v=(2,d)ᵀ,      det M=2(c−hs)>0.
        [ h  c ]

The graded determinant from the linked note is
det M [1+(1−vᵀM⁻¹v)t], where

    vᵀM⁻¹v − 2 = (d−g)(d−h)/(c−hs).

If g<d and h<d this scalar exceeds two. The linear determinant has
a root different from its reciprocal, preventing finite regular
dimension on either side. Otherwise g=d or h=d. Both cannot equal
d because g=2s and h+s≤d. At t=1 the Schur complement on Z,X after
eliminating the invertible B,L,H₀ block is proportional to

    [     0       2(g−d) ],
    [ 2(h−d)     2c−d²   ].

Exactly one off-diagonal entry vanishes. The left and right kernels
are different lines. They are the projections of the respective
kernels of the full Cartan matrix, which therefore also differ.
Finiteness on either regular side would put all rows in the column
space or all columns in the row space. Since these have the same
dimension, it would force equal kernels. This is the required
contradiction.

## Canonical implications

Among single indecomposable additions of the stated type, retaining
the right approximation which certifies the infinite side is already
incompatible with a finite opposite side. To change the opposite
resolution while preserving this recurrence in the same coefficient
category requires a simultaneous addition of at least two new indecomposable
summands. The argument
makes no assertion that such a pair exists or that another infinite-side
witness must satisfy the same approximation condition.
