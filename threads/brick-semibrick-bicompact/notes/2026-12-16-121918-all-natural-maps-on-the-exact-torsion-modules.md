# All natural maps on the exact torsion modules

Date: 2026-12-16T12:19:18+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the minimum model over algebraically closed k and assume escape.
Write h=f[1]*t for the finite tilted heart, H=Ind h, 𝒫 for its
ideal of projectively trivial maps on h, and R for the original
interval limit. In left B-modules put

    ℒ = { L∈lim→ t : pd L≤1, Ext¹_B(L,t)=0 }.

This is the torsion part of the
[category of exact functors](2026-12-16-113110-the-minimal-definable-category-of-exact-functors-at-the-cut.md).
For X∈h set G_X(L)=H⁰(DX ⊗ᴸ_B L) with D vector-space duality.
Use the [trace sequence](2026-12-16-071710-inverting-one-countable-presentation-and-taking-the-trace-in-the-large-heart.md)
in H

    0 → Q(X) → X → V_R(X)[1] → 0,        V_R(X)=H⁻¹(R⊗ᴸ_B X).

Here Q(X) is the sum of the images of all maps from a fixed
nonzero L∈ℒ, or equally of all maps in 𝒫 to X. It has no
nonzero map to a shifted R-module. The same notation applies to
X∈H.

## Natural transformations

For X,Y∈h we have canonical isomorphisms

    Nat_ℒ(G_X,G_Y)
       ≅ Hom_H(Q(Y),X)
       ≅ Hom_H(Q(Y),Q(X)).                                         (1)

Composition corresponds to reversed composition in the last
expression. Moreover on **any one** nonzero L in ℒ the value
of these transformations is exactly the set of linear maps
G_X(L)→G_Y(L) commuting with the actions of the finite-rank
B-endomorphisms of L. Evaluation on that L is injective.

For example G_DB(L)=L and G_{B[1]}(L)=Tor₁^B(DB,L). The space
of natural transformations from the first to the second is

    Hom_B(R/B,DB) = D(R/B),                                        (2)

by Q(B[1])=R/B. On the entire definable category of Claim 120
the corresponding space is zero, by Hom_h(B[1],DB)=0 and the
[restricted Yoneda argument](2026-12-16-120516-a-trace-formula-for-evaluation-on-exact-torsion-modules.md).

## Recovering a transformation on the ideal

Fix 0≠L∈ℒ. Dualize a linear map as in the statement using
D G_X(L)=Hom_H(L,X) to get

    β : Hom_H(L,Y) → Hom_H(L,X).

For T∈h define a map 𝒫(T,Y)→Hom_h(T,X) by

    Σ b_i a_i ↦ Σ β(b_i) a_i,         a_i:T→L,   b_i:L→Y.

Every element has this form by
[the factorization theorem](2026-12-16-072257-pure-extensions-between-the-countable-torsion-modules-at-escape.md).
If the sum on the left is zero, precompose with any c:L→T.
The endomorphisms a_i c are finite rank, since maps from T to L
factor through ordinary H⁰T and maps L→H⁰T are ordinary. Thus the
new sum on the right is zero by the commutation property. As
Hom_H(L,−) on h is faithful, the definition is independent of
the expression. It is natural in T. For a natural transformation
on ℒ the answer is also independent of L by taking the direct
sum of two choices and using the inclusions and projections.

Each such natural map out of 𝒫(−,Y) is induced by exactly one
map q:Q(Y)→X. Take a coproduct in H of the sources of all maps
in 𝒫 to Y, using a skeleton, and its epimorphism onto Q(Y).
The proposed images supply a map of this coproduct to X. Its
vanishing on the kernel can be tested on arrows to the kernel
from h. Each such arrow uses a finite subsum by finite presentation,
where vanishing follows by naturality and linearity. This proves
the assertion. The image of 𝒫(−,Y) is automatically in 𝒫(−,X),
by [idempotence](2026-12-16-005006-an-adjoint-pair-and-idempotence-of-the-lifting-ideal.md)
applied before composing with q. Also q factors uniquely through
Q(X) by the trace sequence.

## Recovering the linear map

Conversely use q and for any L∈ℒ send b:L→Y to q composed
with the unique lift L→Q(Y). This prescription is natural in L.
It is the dual of a linear map G_X(L)→G_Y(L). Indeed for any
finite torsion T⊂L the prescription on 𝒫(T,Y) just proved
dualizes to D𝒫(T,X)→D𝒫(T,Y). Take the filtered colimit. We use

    lim→ D𝒫(T,X) ≅ lim→ D Hom_h(T,X) ≅ G_X(L)

as in the [evaluation calculation](2026-12-16-120516-a-trace-formula-for-evaluation-on-exact-torsion-modules.md).
For the first isomorphism every finite T lies in a larger torsion
submodule with inclusion in 𝒫, so the kernels of the maps onto
D𝒫(T,X) die in the colimit. For the second use finite duality
and commutation of the tensor cohomology with filtered colimits.
This gives the desired predual map, natural by faithfulness of
duality. The original β is recovered by restriction along all
such T→L, since L is also the colimit in H. In the reverse
order the maps on 𝒫 are recovered by the factorization formula
through L. This proves (1), including the fixed-L assertion.

## Canonical implications

This computes the natural maps on the torsion test modules
under escape, with no maximality assumption on the base stage.
It does not say that these natural maps preserve pure embeddings
into arbitrary members of the larger definable category.
