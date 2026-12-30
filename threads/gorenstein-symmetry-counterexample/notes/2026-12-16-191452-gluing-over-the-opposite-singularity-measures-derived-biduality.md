# The other gluing measures derived biduality and recovers both proper subcategories

Date: 2026-12-16T19:14:52+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

In the [large-shift examples](2026-12-16-120921-one-ordinary-module-remembers-the-self-embedding.md) use

    𝓒 = per Γ,        𝓤 = per R,           𝓦=𝓤^⊥,
    𝓑 = Dᵇ(R-mod),    𝓘 = Kᵇ(inj R),       𝓟 = per R,
    𝓣 = per T,        𝓦 ≃ D_fd(T),           H=Θ_T⊗ᴸ_T−.

Here 𝓤 is the embedded copy of 𝓟, T is the smooth connective
tensor algebra, Σ is Serre on 𝓒 and Λ=Σ⁻¹. Use left modules,
D for k-duality, derived operations, enhancements and completed
quotients in gluing diagrams. Write

    r:𝓒→𝓑,       q:𝓒→𝓣,       rΣ≃Nr,       qΛ≃Hq,

where N=DR⊗ᴸ_R−. The maps r,q are quotients by 𝓦,𝓤 respectively.
We identify 𝓦 with its image by q and 𝓤 with its image by r.
We have

    𝓟⊂𝓘,          𝓦⊂H𝓦,
    𝒮=𝓑/𝓟 ≃ 𝓣/𝓦,       𝒮′=𝓑/𝓘 ≃ 𝓣/H𝓦.

Thus 𝒮 is the left singularity category, 𝒮′ the opposite of the
right. The orientation is fixed by the [two quotient maps](2026-12-16-120921-one-ordinary-module-remembers-the-self-embedding.md#1-killing-the-two-subcategories-in-either-order).
The category 𝓒 is the pullback of 𝓑 and 𝓣 over 𝒮. Form the
other pullback

    𝓓 = 𝓑 ×_{𝒮′} 𝓣,           F:𝓒→𝓓,      F X = (N rX, qX).           (1)

For a bounded finite R-complex Z put Z*=RHom_R(Z,R) and
W_Z=fib(Z→Z**), allowing unbounded complexes for the bidual.
Let 𝓖⊂𝓒 consist of X such that W_{rX}=0. Equivalently rX
is Gorenstein-projective up to shift and perfect cones, by the
[biduality calculation](2026-12-16-120843-a-comparison-triangle-for-opposite-tails-of-singular-maps.md).

**Theorem.** The comparison F generates 𝓓 up to thick closure
and induces isomorphisms on all localizing invariants. The category
𝓓 is neither proper nor smooth. For every X,Y there is a natural
formula for the change of maps

    J(X,Y) = cofib[𝓒(X,Y) → 𝓓(FX,FY)]
           ≃ (rX)* ⊗ᴸ_R W_{rY}[1],
    D J(X,Y) ≃ RHom_R(W_{rY}, W_{NrX})[−1].                            (2)

Here J has square zero under derived composition over 𝓒. A
proper target in 𝓓 means an object Z for which all 𝓓(−,Z)
have finite-total cohomology, tested one object at a time.
Define proper sources by reversing the arguments. Then

    F : 𝓖  ≃ proper targets in 𝓓,
    F : Λ𝓖 ≃ proper sources in 𝓓.                                     (3)

In particular in the [CM-free cases](2026-12-16-144210-a-contraction-for-complete-resolutions-and-cm-free-counterexamples.md) the proper targets
are exactly 𝓘⊕𝓦 and the proper sources are 𝓟⊕H𝓦, via the
two coordinates in (1). In general the quotient of the proper
targets by 𝓘⊕𝓦 is the stable category of finite Gorenstein-projectives,
up to summands. All subcategories in the formulas are full.

## 1. One square in two orientations

Consider the formal gluing of 𝓤ᵒᵖ in 𝓒ᵒᵖ and then take
opposites to write its comparison covariantly. On 𝓤 the formal
component of X is the dual of 𝓒(X,−)|𝓤, i.e. rΣX=NrX,
and the open component is qX. The representables of 𝓤ᵒᵖ
become 𝓘, by Nakayama duality. The map to the common quotient
is thus precisely the one in (1). By the
[replacement theorem](2026-12-16-191334-the-square-zero-change-in-maps-under-formal-gluing.md) F generates, preserves all
localizing invariants, and J has tensor square zero. Properness
of 𝓓 would imply a left Serre functor for 𝓤ᵒᵖ, contrary
to id(R_R)=∞. Smoothness is excluded by the same theorem.
More concretely choose Y with NrY the sum S of the simples,
possible by the [bounded quotient](2026-12-16-115823-two-complementary-quotients-and-nakayama-on-the-bounded-category.md). For u the object
corresponding to R in 𝓤, one has

    𝓓(Fu,FY) ≃ RHom_R(DR,S),

nonzero in arbitrarily high degrees by minimality of a projective
resolution.

The same pullback is also the formal gluing for 𝓦 in 𝓒.
Indeed right finite-valued modules on 𝓦 are identified with
𝓣 by Z↦D RHom_T(Z,−)|𝓦, by [Koszul duality](2026-12-16-115823-two-complementary-quotients-and-nakayama-on-the-bounded-category.md#2-dualizing-the-quotient-of-a-smooth-proper-category).
Its representables are H𝓦 by perfect duality. For X in 𝓒,
restriction to 𝓦 is represented in these coordinates by qΛX,
since 𝓒(W,X)=D 𝓒(ΛX,W)=D RHom_T(qΛX,W). The comparison
is (rX,HqX)=FΛX, compatibly with the other quotient map to 𝒮′.

## 2. The two defect complexes

Use the fibres for the maps to 𝓣 in the old and new pullbacks.
On the old side one composes through 𝓤, on the new through 𝓘.
On maps into this kernel the comparison is the equivalence

    RHom_R(rX,R) → RHom_R(NrX,DR) ≃ D NrX,

by perfect Nakayama duality in the second variable. The other
factor in the comparison is

    rY → RHom_R(DR,NrY) = (rY)**.

The equality is the usual adjunction by duality over the field,
using N Z≃D Z*. The map is the unit for N ⊣ R′=RHom_R(DR,−),
since on maps from the regular module it applies N. Equivalently
it is biduality. This proves the first formula of (2), using
derived composition over R.

On the ordinary unbounded derived category N R′≃1. Indeed take
right adjoints of the unit equivalence 1≃N L where L is the
left adjoint of N from [ordinary duality](2026-12-16-184613-nakayama-localization-for-every-algebra-of-finite-left-regular-dimension.md#1-two-categories-of-modules).
Thus W_Z∈ker N. Dualizing the tensor in (2) gives
RHom_R(W_{rY},NrX)[−1]. Every map from ker N into an R′-image
vanishes in all degrees, so the target can be replaced by
W_{NrX}. This proves the second formula, with no finiteness
assumption on the defect complexes.

For fixed Y the comparison on all sources is invertible exactly
when W_{rY}=0. One can test X=u. For fixed X the test on
all targets similarly says W_{NrX}=0. Take rY=NrX and use
the identity in the second formula. By properness of 𝓒 and
generation by F this shows that the right sides of (3)
contain the fully faithful images of the indicated subcategories.

## 3. Every proper object is captured this way

Suppose Z=(b,t) is a proper target. The right module
𝓓(F−,Z) on 𝓒 is represented by some Y since 𝓒 is smooth
proper. The identity gives FY→Z inducing that representation
by composition with F. For every U∈𝓤 and W∈𝓦 the sources
FΛU and FΛW lie in FΛ𝓖, so comparison from the old maps
is invertible by §2. Hence the map FY→Z induces isomorphisms
on maps from these sources. In the two coordinates they are

    FΛU=(U,0),           FΛW=(0,HW).

The first detects the b-component by taking the regular module.
The second detects the t-component since for perfect L over T,

    RHom_T(HW,L) ≃ D RHom_T(L,W),

and the finite objects detect perfects by the highest nonvanishing
cohomology and a simple quotient. Consequently FY→Z is invertible.
Since its composite with the comparison represents the module,
the comparison itself is invertible on all old sources. Thus Y∈𝓖.

For a proper source Z represent the left module 𝓓(Z,F−) by X.
The resulting Z→FX is detected on maps to FU=(NU,0)
and FW=(0,W). These are in F𝓖, and detect both coordinates by
the injective cogenerator and the same simple quotient argument.
Thus Z→FX is invertible and the comparison from X is invertible
on all old targets. This says X∈Λ𝓖 and proves (3).

Finally r identifies the quotient of 𝓖 by 𝓦 with the full
subcategory of bounded finite complexes satisfying biduality.
Indeed r is onto, and roofs between its objects stay in the
subcategory since the kernel is contained in it. Quotienting
also by 𝓤 gives the Gorenstein-projective subcategory in 𝒮,
by the same argument. Its enhanced triangulated description by
stable finite Gorenstein-projectives follows from the complete
resolution, as in [the biduality test](2026-12-16-120843-a-comparison-triangle-for-opposite-tails-of-singular-maps.md#intrinsic-detection).
When this subcategory is zero, 𝓖=𝓤⊕𝓦. In fact rX perfect
gives a map U→X inducing an isomorphism after r by Yoneda,
and its cone belongs to 𝓦. The two subcategories are mutually
orthogonal since Λ𝓤⊂𝓤, so the triangle splits. Formula (3)
now gives exactly the stated direct sums.
