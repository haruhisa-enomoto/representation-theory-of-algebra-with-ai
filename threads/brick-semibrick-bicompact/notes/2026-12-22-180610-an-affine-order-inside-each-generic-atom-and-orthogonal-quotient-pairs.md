# An affine order inside each generic atom and orthogonal quotient pairs

Date: 2026-12-22T18:06:10+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use the [curve submodules of a generic atom](2026-12-22-180523-every-generic-atom-is-a-directed-union-of-generic-bricks-over-curves.md).
Thus B acts on F, with R=End_B F a division algebra,
K=k(y) central in R, dim_K F finite, L₀=k[y]M the
union of the Pᵢ, and Hom_B(Pᵢ,F)=R by restriction
for all i≥i₀.

## A fully faithful functor in arbitrary dimensions

Put Λ₀={a∈R : aL₀⊆L₀}. For a suitable nonzero p∈k[y]
write S=k[y,1/p], Λ=SΛ₀ and L=SL₀ inside R and F
respectively. Then Λ is a finite free S-algebra in the
sense of module rank, with generic fiber R. The left
Λ-module L is free of rank m=dim_R F, with commuting
left B-action. We have a fully faithful exact functor

    Φ : Mod-Λ → B-Mod,       X ↦ X⊗_Λ L                       (1)

on arbitrary right Λ-modules, preserving colimits and
products, carrying R to F and every finite-dimensional
module into V₀. For all i≥i₀

    X → Hom_B(Pᵢ,Φ X),       u ↦ (v ↦ u⊗v)                  (2)

is an isomorphism of k-spaces. In particular

    B → End_Λ(L) ≅ Mat_m(Λᵒᵖ)

is a ring epimorphism by the full faithfulness of restriction
after matrix Morita equivalence.

Indeed Λ₀ is finite free over k[y] by restriction into
the endomorphisms of the finite free module L₀ over k[y].
Clearing denominators puts a multiple of each element
of R in Λ₀, since all commute with y. Likewise we can
make L free over Λ by localization, using an R-basis
in L₀ and killing the k[y]-torsion cokernel. For i≥i₀

    Hom_B(Pᵢ,L₀)=Λ₀,

since carrying Pᵢ to L₀ is equivalent to carrying M there,
and then to preserving L₀ by commutation with y.

First arrange (2) for i₀ and i₀+1. The linear equations
over k[y] for B-maps from the fixed Pᵢ to L₀ have kernel
Λ₀ via restriction of multipliers. View the linear
equations for maps to L as a map of finite free left
Λ-modules by the freeness of L. Their kernel is free of
rank one and the cokernel becomes free as a left Λ-module
after further central localization. For the latter, take
a basis over R at the generic point, lift after clearing
denominators, and kill the kernel and cokernel of this
comparison, both finitely generated torsion modules over
the central principal ideal domain. The kernel now commutes
with tensoring by arbitrary right Λ-modules, since both
short exact sequences through the image split. This
proves (2) for the two initial indices. The mesh sequence
proves it for all i by induction. The kernel on two
copies of X is given by pairs (u,uy) for the map
(u,v)↦−uy+v, precisely the stated restriction formula.

Given a B-map Φ X→Φ Y the induced maps X→Y in (2)
are the same k-linear map for all i, by precomposition
with inclusions. Precomposition with multiplication by
y makes this map commute with y, hence with S. For
a∈Λ₀ and any fixed i≥i₀ we have aPᵢ⊆Pⱼ for some j,
so precomposition also makes it commute with a. It is
thus Λ-linear. These maps on Hom determine the original
map since the Pᵢ span L over S. Conversely each Λ-map
induces precisely itself in (2). This proves full
faithfulness. The remaining functor properties apart
from V₀ follow from freeness of finite rank.

A finite-dimensional right Λ-module is killed by some
polynomial f in y coprime to p. It has a finite presentation
over the finite-dimensional algebra Λ/fΛ. Its regular
module goes under Φ to L/fL=L₀/fL₀, in V₀ by (1)
of the curve submodule note. Taking cokernels in the
wide category proves the assertion.

## Two ordinary bricks over any field

For a finite-dimensional B over **any field**, the following
conditions are equivalent.

1. B is E-infinite.
2. There are two distinct members U,V′ of a monobrick and two
   embeddings a,b:U→V′ with

       V′ = aU+bU,     aU∩bU ≠ 0,     Hom_B(coker a,coker b)=0.

3. There is an infinite proper embedding chain in a
   monobrick with isomorphic successive cokernels.
4. B admits a fully faithful exact functor (1) with Λ
   a k[y,1/p]-algebra finite free of positive rank
   with division generic fiber, L free of positive finite
   left rank and commuting left B-action.

In 2 one may require both directions of Hom to vanish,
the two cokernels to lie in a common semistable category,
the two endomorphism rings to be isomorphic, and the
embeddings to intertwine their actions. In 3 one may
require the endomorphism rings and mesh sequences as
in the curve submodule note.

Use [Claim 287](2026-12-22-110545-one-generic-atom-built-from-finite-bricks-and-a-wide-subcategory.md)
for the opposite algebra to obtain a nonsimple atom.
Then the [divisor theorem](2026-12-22-180206-all-relations-among-wide-simples-as-indices-of-a-generic-brick.md) gives the needed
transcendental element, so the construction proves 3 and
4. To also get the semistability assertion in mod B one
may start with the whole heart at the rational ray, as
explained below.

For 2 choose distinct monic coprime polynomials f,g of
the same positive degree d prime to p. Take powers
of two different monic irreducibles not dividing p, to a
common degree. There are infinitely many irreducibles by
the product-plus-one argument. Take U=Pᵢ, V′=P_{i+d},
i≥i₀+d, and the maps given by f(y),g(y). The sum and
intersection were computed in the curve submodule note.
The two cokernels are Φ(Λ/fΛ) and Φ(Λ/gΛ), hence
Hom-orthogonal in both directions. The compatibility with
the endomorphism rings of U,V′ is immediate from centrality.

For the common semistable category in all of mod B
one can use the rational ray in the construction of
Claim 287. In that noetherian heart take the entire
heart for 𝒮 and its full finite-length part for 𝒮₀.
The same proof of the divisor theorem works verbatim.
The quotient has one simple type, the critical objects
are the representatives of the nonsimple atom, V is
all finite B-modules, and V₀ is the original semistable
category. The stable family there is infinite by
[Claim 23](2026-12-22-113255-families-at-the-specified-rational-weight-over-any-field.md).
This argument includes possible simple atoms outside
the smallest open.

Conversely 2 contradicts the equal-class Hom test of
[Claim 9](2026-11-22-071911-unified-proof-of-the-brick-finiteness-equivalence.md),
since the two cokernels have the same nonzero class.
Their nonvanishing follows from the distinct members of
the monobrick. Condition 3 contradicts the
[bounded-jump criterion](2026-12-22-175303-bounded-jumps-in-monobricks-and-uniform-gaps-at-infinity.md). For 4 the image
of the right regular module of the division generic fiber
is an infinite generic brick, since all its Λ-endomorphisms
are linear over the central fraction field. Apply Claim 9.

Thus no split hypothesis is needed for the two-brick
test with the additional cokernel condition. Without this
condition the [nonsplit finite-type example](2026-12-22-175558-overlapping-copies-in-a-monobrick-and-arithmetic-progressions.md)
shows that the test by intersecting copies alone can fail.
