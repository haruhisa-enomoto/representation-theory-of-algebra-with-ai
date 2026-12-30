# Nearest torsion quotients make the second pullback injective along an unbounded chain

Date: 2026-11-18T19:29:01+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Use the [internal quotient construction](2026-11-18-192139-kernels-of-proportional-quotients-avoid-every-relative-simple-extension-of-the-fixed-target.md) at a non-functorially
finite torsion class t in the minimum-rank model K over an algebraically
closed field. Fix one of its arbitrarily long t-relative targets D, an
edge ξ:0→F→T→D→0 with F f-relative and T t-relative, and a finite
epimorphism h₀:C₀→D which does not lift to T. Take C₀ t-relative
and sufficiently late in that construction. Write f=t^⊥. A t-relative
object is nonzero in t with all proper submodules in f, and an
f-relative object is nonzero in f with all proper quotients in t.

Repeat shortest ordinary t-relative enlargements to form a chain

    ⋯ → Cₙ₊₁ → Cₙ → ⋯ → C₀ → D.

Let zₙ:Cₙ₊₁→Cₙ be its successive epimorphisms, hₙ the composite
to D, Kₙ=ker zₙ, Lₙ=ker hₙ and Pₙ=Cₙ×_D T. The modules F and
D remain fixed. For every n the second pullback

    zₙ*: Ext¹(Cₙ,Cₙ₊₁) → Ext¹(Cₙ₊₁,Cₙ₊₁)

is injective. Thus in the prospective counterexample ordinary
restriction gives an isomorphism

    Hom(Pₙ,Cₙ₊₁) ≅ Hom(F,Lₙ₊₁) ⊆ Hom(F,Cₙ₊₁),

and the last inclusion has codimension at most one. Both ℓ(Cₙ) and
ℓ(Kₙ) tend to infinity. In particular the entire comparison with a
space of maps on the second kernel in the [two-quotient test](2026-11-18-192444-the-extension-pencil-after-two-quotients-and-singular-maps-on-the-first-pullback.md)
disappears along this chain. One map w:F→Lₙ₊₁ whose composite
to Cₙ₊₁ fails to extend across F→Pₙ suffices for a stable family
of exactly the vector [Cₙ₊₁].

## Restriction at two successive terms

Each Kₙ is f-relative by the [shortest enlargement theorem](2026-11-18-190921-nearest-relative-simple-extensions-and-infinite-simple-quotients-of-a-fixed-finite-object.md).
The positive weights θ[Cₙ] decrease, and the lengths strictly grow.
With C₀ sufficiently late, every Kₙ∈K and the [three-term Hom
calculation](2026-11-18-192139-kernels-of-proportional-quotients-avoid-every-relative-simple-extension-of-the-fixed-target.md#the-extensions-with-three-relative-simple-terms)
applies throughout. If ηₙ denotes the extension of Cₙ by Kₙ, then

    Hom(Kₙ,Cₙ₊₁) = k·inclusion,        Ext¹(Cₙ,Kₙ) = kηₙ.

Applying Hom(−,Cₙ₊₁) shows that the kernel of zₙ* in the displayed
test is zero: the restriction of the identity already spans the
Hom space on Kₙ. Also −θ[Kₙ]<θ[Cₙ]→0. There are finitely many
f-relative types of bounded length in K, each with negative weight,
so ℓ(Kₙ) tends to infinity.

There is an epimorphism Pₙ₊₁→Pₙ with kernel Kₙ. Since P₀∈f, all
Pₙ∈f. The extension 0→F→Pₙ→Cₙ→0 stays nonsplit: a splitting
would give a nonzero map from Cₙ into P₀. For w:F→Lₙ₊₁ put
β=w_*ξ in Ext¹(D,Lₙ₊₁) and let i:Lₙ₊₁→Cₙ₊₁ be inclusion.
The [finite pencil](2026-11-18-191104-a-fixed-brick-as-source-of-the-equal-vector-test-for-an-extension-pencil.md)
detects this class exactly when

    i_*hₙ₊₁*β = zₙ*((iw)_*hₙ*ξ) ≠ 0.

By injectivity just proved, this is equivalent to (iw)_*hₙ*ξ≠0,
or equivalently to failure of iw to extend from F to Pₙ. The
equal-vector condition at the brick Cₙ₊₁ excludes this outcome
in the model. Every w therefore extends. Its extension is unique
since Hom(Cₙ,Cₙ₊₁)=0 by t-relative simplicity and length.
Conversely every map Pₙ→Cₙ₊₁ sends F into Lₙ₊₁. Compose it
with Pₙ₊₁→Pₙ and apply the [exact restriction theorem for the
single pullback](2026-11-18-192444-the-extension-pencil-after-two-quotients-and-singular-maps-on-the-first-pullback.md#the-pullback-at-one-fixed-quotient) at hₙ₊₁.
Finally the codimension in Hom(F,Cₙ₊₁) is at most dim Hom(F,D)≤1.
In particular the dimensions in the isomorphism grow at least
proportionally to ℓ(Cₙ₊₁).

For large n, ℓ(Kₙ)>ℓ(F), so ℓ(Pₙ)<ℓ(Cₙ₊₁). The unique extension
of a nonzero w then has proper image V in Cₙ₊₁, hence V∈f.
It properly contains wF, or it would retract the nonsplit extension
Pₙ. The ordinary quotient V/wF is a nonzero torsion quotient of
Cₙ. Because the kernel of Pₙ→V embeds in Cₙ and belongs to f,
one has θ[Cₙ]≤θ[V/wF]<−θ[F], with equality on the left precisely
when Pₙ→V is an isomorphism.

## A scalar test at each new kernel

For u:F→Kₙ define μₙ(u)∈k by

    u_* hₙ*ξ = μₙ(u) ηₙ  in Ext¹(Cₙ,Kₙ).

This linear functional has kernel the restrictions of Hom(Pₙ,Kₙ).
If it vanishes identically, every map F→Kₙ extends uniquely to
Pₙ→Kₙ, using Hom(Cₙ,Kₙ)=0. If μₙ(u)≠0, rescale u to have
μₙ(u)=1. Then Cₙ₊₁ is the pullback over Cₙ of the extension
Rᵤ of D by Kₙ obtained by pushing ξ out along u. In particular

    Cₙ₊₁ ≅ Cₙ ×_D Rᵤ,       Lₙ₊₁ ≅ Lₙ ⊕ Kₙ

as extensions at that level. The second statement follows by
restricting the first to Lₙ, on which hₙ vanishes.

For any finite selection of indices with nonzero μᵢ choose
uᵢ:F→Kᵢ with μᵢ(uᵢ)=1. If n exceeds all selected indices,
Cₙ surjects onto the fibre product of the Rᵤᵢ over D.
Induct on the chain. A step at an unselected index preserves the
previous epimorphism by composition. At a selected index take
its base change along Rᵤᵢ→D. The resulting epimorphism gives
Lₙ→⨁Kᵢ epic. The fibre product is in t as an ordinary quotient
of Cₙ, and is the extension of D by ⨁Kᵢ pushed out from ξ along
the column (uᵢ). Its quotient by the image of T is consequently
the torsion module (⨁Kᵢ)/(uᵢ)F.

If i<j and μᵢ≠0, then μⱼ annihilates every map F→Kⱼ factoring
through Kᵢ. Indeed hⱼ lifts through Rᵤᵢ for every normalized
choice of uᵢ. Hence hⱼ*(uᵢ)_*ξ=0 and for any b:Kᵢ→Kⱼ we have
μⱼ(buᵢ)=0. The vectors with μᵢ≠0 span Hom(F,Kᵢ), giving the
claim for all factorizations. These alternatives isolate the maps
that still must extend. Neither supplies an actual failure of
extension at a finite term of the chain.
