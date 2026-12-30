# Formal gluing in one direction characterizes closure under inverse Serre

Date: 2026-12-16T19:05:54+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let 𝓒 be a small idempotent-complete proper enhanced k-linear
triangulated category with a Serre equivalence Σ. Here k is a
field, proper means finite-total graded Hom, and Λ=Σ⁻¹. Let 𝓤
be any thick full subcategory. Its formal neighborhood and punctured
formal neighborhood in the orientation of **right** modules are

    𝓕(𝓤) = Funᵉˣ(𝓤ᵒᵖ,per k),       ∂𝓤 = (𝓕(𝓤)/𝓤)^idem,

using Yoneda to include 𝓤. All functors, mapping complexes, limits
and quotients use enhancements. The open category is
𝓧=(𝓒/𝓤)^idem. Write rX=𝓒(−,X)|𝓤 and q for the quotient.

**Formal gluing criterion.** The comparison with the homotopy
pullback in

    𝓒  ──q──→  𝓧
    │           │
    r           │
    ↓           ↓
    𝓕(𝓤) ───→  ∂𝓤

is an equivalence if and only if Λ𝓤⊂𝓤. Even full faithfulness
of the comparison is equivalent to this condition. On passing to
opposites the criterion is Σ𝓤⊂𝓤.

The terminology is from [Efimov, Categorical formal punctured
neighborhood of infinity, I](https://arxiv.org/abs/1711.00756v1),
local source arxiv-source.tex lines 853–889. When 𝓒 is smooth
as well, his theorem identifies ∂𝓤 with the categorical punctured
neighborhood at infinity intrinsic to 𝓧, with the functor from 𝓧
(up to the indicated shift). The criterion here concerns
**recovering 𝓒** from this diagram. It works also without
smoothness. The roof argument extends the one in the
[ordinary endomorphism algebra calculation](2026-12-16-140631-gluing-along-the-singularity-category-recovers-an-ordinary-endomorphism-algebra.md).

## 1. Maps into the closed part

All maps from U∈𝓤 to X are preserved by r, by Yoneda. In the
other order, consider the condition

    𝓒(X,U) → RHom_𝓤(rX,rU)       is invertible for all X,U.           (1)

Full faithfulness of the comparison forces (1) because qU=0.
If Λ𝓤⊂𝓤, then rU is the dual of the covariant representable
𝓤(ΛU,−). Hence the right side of (1) is D(rX)(ΛU), meaning
the dual of the value rX(ΛU). The comparison is the Serre
pairing, proving (1).

Conversely suppose (1). On arbitrary right modules over 𝓒
it gives

    RHom_𝓒(M,U) ≃ RHom_𝓤(M|𝓤,rU).

Indeed restriction commutes with colimits and both Hom functors
turn colimits in the first variable into limits. Serre duality
likewise extends to RHom_𝓒(M,U)≃D M(ΛU). Consequently ΛU is
left orthogonal to every module vanishing on 𝓤. The latter are
the local objects for the localization by 𝓤. Thus ΛU belongs
to the localizing closure of 𝓤. Being compact, it is in 𝓤.
This proves the necessity without any double-orthogonal
assumption on the small category.

## 2. Maps and objects in the pullback

Assume (1). For any X,Y the fibre of 𝓒(X,Y)→𝓧(qX,qY)
is the derived composition

    𝓒(−,Y)|𝓤 ⊗ᴸ_𝓤 𝓒(X,−)|𝓤.

For example, induce the restriction of Y back to right modules
over 𝓒 and map out of X. The cone of the evaluation to Y is
local and the induced module lies in the localizing closure.
Compact localization computes the maps in 𝓧 by this triangle.
Apply the same calculation to 𝓕(𝓤) and ∂𝓤. The map on fibres
is invertible by Yoneda and (1). Thus the square of maps is
cartesian, which proves full faithfulness.

For essential surjectivity take a triple (b,M,α) in the pullback,
so α identifies the image of b with that of M in ∂𝓤.
After adding its shift by one we may assume b=qX. Indeed any
summand b of a quotient object occurs together with its shift
as the cone of the complementary projector, a map in the
uncompleted quotient. We can remove the extra summand at the end
by full faithfulness and idempotent completeness. Represent α by

    rX ← Z → M

in 𝓕(𝓤) with both cones representable by objects of 𝓤. The roof
exists because adding summands to a quotient does not change
maps between old objects. Lift the map from rX to the first cone
using (1) and take the fibre. Its restriction is Z. Lift the
map from the shifted second cone to Z by Yoneda and take its
cone. Its restriction is M, with the specified comparison via
the roof. Both changes leave b unchanged up to the displayed
identifications. Realizing the roof in the homotopy category
suffices since equality there gives a path of identifications.
This proves the criterion.

## 3. A geometric equivalent for every algebra of finite left dimension

Take any finite-dimensional algebra R over k with id(_R R)<∞,
use left modules, and let 𝓟=per R, 𝓑=Dᵇ(R-mod). Write λ for
the fully faithful left Serre functor on 𝓟, N=DR⊗ᴸ_R−. Use
the [ordinary duality calculation](2026-12-16-105550-the-two-directions-of-vanishing-in-a-singularity-category.md#2-duality-between-the-tests).
Form the increasing union

    𝓒_λ = colim (𝓟 ─λ→ 𝓟 ─λ→ ⋯).

It is proper and idempotent complete since every finite diagram
occurs at a common stage and all inclusions are fully faithful.
It has Serre equivalence Σ inverse to the translation by λ.
Indeed the left Serre pairing is compatible with λ. For the trace
on maps λX→X one has tr_{λX}(λf)=tr_X(f) by naturality of
the pairing applied to f:λX→X. Equivalently the trace on the
identity paired with f at X equals that on the identity paired
with λf at λX. This is a natural comparison of the pairings
on complexes and transports them to the union. The first
stage 𝓟 satisfies Λ𝓟=λ𝓟⊂𝓟, and

    𝓒_λ = ⋃_{m≥0} Σ^m 𝓟,       𝓕(𝓟)=𝓑,       ∂𝓟=D_sg(R)^idem.

The middle identification is evaluation on the regular module.
Explicitly r(Σ^m X)=N^m X for X perfect, by iterated adjunction
between λ and N tested on perfects. The criterion proves

    𝓒_λ ≃ (𝓒_λ/𝓟)^idem ×_{D_sg(R)^idem} 𝓑.                         (2)

On passing to the opposite pair (𝓒_λᵒᵖ,𝓟ᵒᵖ) the analogous
square is a pullback exactly when id(R_R)<∞. Indeed it requires
Σ𝓟⊂𝓟, or λ𝓟=𝓟, the other regular finiteness condition.
This gives an equivalent formulation of symmetry under the
starting hypothesis. It uses only R, even if no finite smooth
ambient presentation is known.

When symmetry fails, (2) has a further feature. Its open part
has no classical generator. Before completion it is the increasing
union of Σ^m 𝓟/𝓟 ≃ 𝓟/λ^m 𝓟. Their embeddings are full by
calculus of roofs, since the denominator cones lie in 𝓟.
Even their thick closures in the completion are strictly
increasing. An object of Σ^{m+1}𝓟 outside Σ^m 𝓟 remains
nonzero on quotienting by Σ^m 𝓟. Every finite set in the
completion consists of summands from some bounded stage.

## 4. The four finite tests

In the construction with [marked projectives](2026-12-16-141033-two-finite-tests-on-the-vertices-of-an-algebra-of-finite-global-dimension.md)
take 𝓒=per Γ, 𝓤=thick(Γe) and 𝓦 the subcategory supported
on the omitted vertices. The injective resolution test (I)
there is precisely formal gluing for 𝓤, and also formal gluing
for 𝓦ᵒᵖ in 𝓒ᵒᵖ. The projective resolution test (P) is
formal gluing for 𝓤ᵒᵖ, and also formal gluing for 𝓦.
This follows from the two ambient inclusions of that calculation.
In particular there are smooth proper 𝓒 with a thick 𝓤 for
which formal gluing holds on just one side, over every field.
