# Two finite tests on the vertices of an algebra of finite global dimension

Date: 2026-12-16T14:10:33+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let Γ be a basic finite-dimensional algebra of finite global
dimension over any field k. Use finite left modules and write
P_i,S_i,I_i for the projective, simple and injective at vertex i.
Mark a nonempty set J of vertices, put e=Σ_{j∈J}e_j and let K
be its complement. Put R=eΓe. Consider the two tests

    (I)  All terms in the minimal injective resolutions of P_j, j∈J,
         are sums of I_l with l∈J.

    (P)  All terms in the minimal projective resolutions of I_j, j∈J,
         are sums of P_l with l∈J.

**Theorem.** If (I) holds, then

    id(_R R) = max_{j∈J} id(_Γ P_j),
    id(R_R) < ∞   ⇔   (P).

There is a dual statement starting with (P). In particular
the two finite tests give a sufficient condition for an asymmetric
corner, using only finite resolutions over Γ. Their common
ambient explanation is that the subcategory supported on K
is stable under the Serre functor in one or both directions.

For every field there are connected split basic Γ for which (I)
holds and (P) fails. One can take |K|=17. More precisely the
five-level examples of [the gluing theorem](2026-12-16-140631-gluing-along-the-singularity-category-recovers-an-ordinary-endomorphism-algebra.md)
have such an ordinary Γ. One has A≃Γ/ΓeΓ for the original directed
algebra, and for every module X over this quotient

    Ext^l_Γ(X,Γ) = 0 for l≠d,          D Ext^d_Γ(X,Γ) ≃ F X,            (1)

naturally as left Γ-modules, where D is field duality. Every
nonzero such X has projective dimension exactly d. The output
is again a module supported on K. Thus the original embedding
is recovered on this whole Serre subcategory by the usual
higher translate formula. Its matrix on classes occurs as
literal multiplicities in the minimal injective resolution of Γ.
In (P) **every** omitted projective occurs in some degree.

Changing the ordinary tilting object keeps R, A and F fixed
and can delay that failure by any prescribed number a of
degrees, while preserving the entire forward test. We give the
exact degree and global dimension formulas in §3.

## 1. Forward and backward invariance

Set 𝓒=Dᵇ(Γ-mod)=per Γ, with Serre equivalence S=DΓ⊗ᴸ_Γ−.
Set 𝓤=thick(Γe)≃per R and let 𝓦 be the complexes supported on K
in cohomology. We have

    𝓦=𝓤^⊥,           𝓤=⊥𝓦.

Indeed one can test the first equality on maps from Γe, and the
second by mapping a minimal bounded projective complex to each
S_i for i∈K. Minimality makes the differential on the resulting
Hom complex zero. Dually, the right orthogonal of 𝓦 is
thick(⊕_{j∈J} I_j)=S𝓤. Hence

    (I) ⇔ 𝓤 ⊂ S𝓤 ⇔ S⁻¹𝓤 ⊂ 𝓤 ⇔ S𝓦 ⊂ 𝓦,
    (P) ⇔ S𝓤 ⊂ 𝓤 ⇔ S⁻¹𝓦 ⊂ 𝓦.                                    (2)

For example the first inclusion means that all the marked
projectives have bounded complexes of the marked injectives as
resolutions. Minimal resolutions use only these injectives,
also by testing from the omitted simples. The equivalences for
𝓦 follow by taking orthogonals and using both equalities above.

Restriction by e takes marked projectives and marked injectives
to the corresponding projectives and injectives over R. On
each of these two additive categories it is an equivalence,
by the corner formula and its dual. Thus restriction in (I)
gives a minimal injective resolution over R, proving the length
formula. Likewise (P) implies the right dimension is finite.

For necessity, (I) makes S⁻¹|𝓤 the left Serre functor of per R.
If both regular dimensions are finite, the Nakayama equivalence
from perfects to the bounded complexes of injectives is an
autoequivalence of per R, giving right Serre duality. Its inverse
is left Serre, so the inclusion S⁻¹𝓤⊂𝓤 is an equality, proving
(P). This also proves the statement in the opposite direction
by passing to Γᵒᵖ.

Here is an additional numerical observation. In (I) write
n=id(_R R). With the empty maximum omitted,

    gl.dim Γ = max(n, max_{i∈K} id_Γ S_i).                             (3)

In fact the global dimension g is the largest degree of a
nonzero Ext^g_Γ(X,Γ) for simple X, by the last term of a minimal
projective resolution. If g>n, then H^{−g}(SX) is nonzero and
supported on K since its components are dual to the extensions
into the corresponding projectives. This is the bottom cohomology
of SX. A simple subobject S_i of it gives a nonzero map S_i[g]→SX
by truncation. Serre duality gives Ext^g_Γ(X,S_i)≠0. The reverse
inequality in (3) is immediate.

## 2. The higher translate on the omitted vertices

Take the [module M of the reconstruction](2026-12-16-120921-one-ordinary-module-remembers-the-self-embedding.md),
projective-free and basic. Put Γ=End_R(R⊕M)ᵒᵖ, marking R.
It has finite global dimension by [gluing](2026-12-16-140631-gluing-along-the-singularity-category-recovers-an-ordinary-endomorphism-algebra.md).
It is connected because R is connected and there are nonzero
maps from R to every indecomposable summand of M. It is split
basic by the stable endomorphism calculation and the fact that
the maps through projectives on a projective-free module lie
in the radical. The quotient by ΓeΓ is the opposite stable
endomorphism ring A of M.

In the notation of (1) in the gluing theorem, q identifies
𝓦 with D_fd(T), and the supported ordinary Γ-modules with
the ordinary A-modules there. Indeed the unbounded right adjoint
restricts cohomology along H⁰Γ→H⁰T, as one sees by testing on
the projective generator. With the common shift used in that
theorem, the Serre functor of the ambient category on 𝓦 thus
acts by v[d], as in [the ambient calculation](2026-12-16-115823-two-complementary-quotients-and-nakayama-on-the-bounded-category.md#3-serre-duality-descends-to-a-quotient-onto-the-same-category).
The common shift commutes with Serre. On A-mod this gives
S X≃(FX)[d]. As H^{−l}(SX)=D Ext^l_Γ(X,Γ), this proves (1)
and (I). The projective dimension follows from the top regular
Ext test. For the higher translation convention compare
[Herschend–Iyama–Oppermann](https://arxiv.org/abs/1205.1272v1),
local arxiv-source.tex lines 388–399. No global dimension bound
by d or d-representation infiniteness is asserted.

For each i∈K and every projective P_j, the multiplicity of I_i in
degree l of its minimal injective resolution is therefore

    dimₖ Ext^l_Γ(S_i,P_j) = δ_{ld} (T₀)_{ji}    for j∈K,
                          = 0                   for j∈J,

where T₀ is the positive multiplicity matrix of F. The same
formula uses the corresponding power for an iterated construction.
No S_i on K lies in S𝓦 because the shifted functor preserves
the heart and the embedding misses all simples. Hence
S⁻¹ S_i is not supported on K. For some marked j and some l,

    0 ≠ Hom(P_j,S⁻¹ S_i[l]) = Ext^l_Γ(I_j,S_i).

This is exactly the claimed occurrence of P_i in (P).

This also gives a way to use (1) without a dg model. If a
finite-global-dimension algebra satisfies the concentration
and support in (1) for the omitted simples, then S[−d] restricts
to an exact fully faithful endofunctor of the supported module
category by induction on length. If one of the simple images
is not simple, this endofunctor cannot be an equivalence.
Moreover the derived restriction cannot be onto 𝓦: it acts by
that exact faithful functor on cohomology, so a preimage of
a module would have to be a module. Thus (I) holds and (P)
fails. This gives a criterion in terms of a single degree of
regular extensions after the concentration check.

## 3. Sliding the degrees of the reverse test

The following formulas apply whenever M is basic and projective-free,
Ext_R^{>0}(M,R)=0 and Γ₀=End_R(R⊕M)ᵒᵖ has finite global dimension.
Use minimal syzygies and put

    Γ_a = End_R(R⊕Ω^a M)ᵒᵖ                  (a≥0).

These algebras are derived equivalent over the restriction to R.
The marked part always satisfies (I), with the same injective
resolutions after identifying the additive categories of marked
injectives by restriction. Write I_{j,a} for the marked injectives
and S_{i,a} for the omitted simples with labels inherited from M.
Then for all integers l and all i∈K, j∈J,

    Ext^l_{Γ_a}(I_{j,a},S_{i,a}) ≃ Ext^{l−a}_{Γ₀}(I_{j,0},S_{i,0}),    (4)

where negative Ext is zero. If (P) fails, put

    β = max{l : Ext^l_{Γ₀}(I_{j,0},S_{i,0}) ≠ 0 for some j∈J,i∈K}.
    g₀ = gl.dim Γ₀.

For every a≥0 one has

    a+β ≤ gl.dim Γ_a ≤ max(g₀,a+β).                                 (5)

In particular gl.dim Γ_a=a+β for a≥g₀−β. The corresponding
simplewise formula has lower bound a+β_i and upper bound
max(id_{Γ₀} S_{i,0},a+β_i) for id_{Γ_a} S_{i,a}, for each i
with β_i defined by fixing i in the maximum.

To prove these assertions, recall first that no syzygy here has
a projective summand. A projection onto one would extend across
the projective cover by Ext¹ vanishing, contradicting minimality.
The positive regular Ext vanishing persists by dimension shifting.
Stable maps between the syzygies are their singular maps by the
evaluation triangle. Thus the isomorphisms Ω^a M≃M[−a] in 𝒮
preserve all indecomposable labels.

Use the [gluing square](2026-12-16-140631-gluing-along-the-singularity-category-recovers-an-ordinary-endomorphism-algebra.md) for each a. The change of
singular generator precomposes b by the shift [−a] on per T.
Consequently all the perfect categories identify with the one for
Γ₀, keeping restriction to R and the marked projectives fixed,
and shifting the per T coordinate by [−a] for objects coming
from Γ_a. In particular all Γ_a have finite global dimension.
For instance existence of a uniform bound on construction by
cones and summands from a perfect generator transfers across
the equivalence. Alternatively the three conditions of the gluing
theorem including vanishing under b are invariant under this shift.

In this fixed category, write U for the sum of marked projectives,
L_a for the sum of the remaining projectives for Γ_a. The
supported simples are Y_i[−a] where Y_i=S_{i,0}. This follows
from their description by the simple H⁰T-modules in §2, or
directly from the triples (0,S_i[−a],0) in the pullback. The
two map comparisons against U in the gluing square give
Hom(𝓦,U[*])=0, hence (I). The marked injectives are SU_j for
the summands U_j of U, proving (4).

There are triangles

    L_{a+1} → U_a → L_a → L_{a+1}[1]                 (U_a∈add U).

Lift the projective cover of Ω^a M against the marked projectives
and take its fibre. Its coordinates are Ω^{a+1}M and T[−a−1],
with the comparison given by the syzygy isomorphism. We choose
these comparisons successively, which is allowed in identifying
the pullbacks.

For each i the injective dimension of S_{i,a} is the largest l
with a nonzero map from S(U⊕L_a) into Y_i[−a+l], by testing
the last term of a minimal injective resolution via the dual
projective resolution. The contribution from SU is exactly
a+β_i if present. Applying S to the triangle and mapping into
Y_i[−a−1+l], the contribution from SL_{a+1} can be nonzero
only if there is a map from SU_a in the same degree or from
SL_a to Y_i[−a+l]. Thus the upper bound follows by induction,
using the initial injective dimension alone for an absent β_i.
The lower bound is (4). Formula (3) now proves (5).
