# Regular simples and their first extensions detect fullness between the transjective tails

Date: 2026-11-28T07:46:16+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let k be algebraically closed and A finite-dimensional. Write K for the two-arrow Kronecker algebra, Pₙ=(kⁿ,kⁿ⁺¹) for the preprojectives, Iₘ for their vertex-interchanged duals, and Rₛ[a] for the indecomposable of regular length a at s∈P¹. Write Rₛ=Rₛ[1]. Let G be a faithful exact k-linear functor to mod A from mod K, or from the extension-closed full subcategory omitting the simple injective I₀ as a summand. The second domain is the one in [Bongartz's representation embedding theorem](https://arxiv.org/abs/1611.02017v5). Exactness refers to short exact sequences entirely in the chosen domain.

**Theorem.** The following are equivalent for this particular functor.

1. The GRₛ, for all s∈P¹, are pairwise Hom-orthogonal bricks, and every sequence 0→GRₛ→G(Rₛ[2])→GRₛ→0 is nonsplit.
2. G is fully faithful on the entire regular subcategory.
3. On some sequence of pairs (n,m) with both indices tending to infinity, Hom(Pₙ,Iₘ)→Hom(GPₙ,GIₘ) is surjective.
4. G is fully faithful on the full additive subcategory consisting of all regulars and both sufficiently late transjective tails, including the morphisms between the tails.

In fact fullness on a single pair with n≥1 and m≥2 already implies (4), with tails starting at those indices. For the whole source one may take m≥1. In a representation embedding the nonsplitting in (1) is automatic because G(Rₛ[2]) is indecomposable.

The excess dimensions in (3) are the dimensions of pieces of a finitely generated bigraded module. If they are bounded in the upper quadrant, their eventual value e is the sum of lengths of a coherent sheaf at finitely many ordered pairs of parameters. For n,m sufficiently large **all extra morphisms modulo the source Hom space are spanned by composites through jets at those pairs of regular simples**. Jets of length at most e+1 suffice. In the [length-four example](2026-11-28-074122-an-extra-map-between-every-two-transjective-tails.md) a single nonscalar endomorphism at infinity suffices at every pair of indices.

## Fullness on the regular modules

A nonzero map between images from different tubes would give a nonzero Hom between their simple images by induction on the two lengths and left exactness of Hom. For a fixed tube put E=GRₛ and Bₐ=G(Rₛ[a]). Assuming (1), dim Hom(E,Bₐ)=1 for every a≥1. In 0→E→Bₐ→Bₐ₋₁→0 the unique simple inclusion into the quotient, up to scalar, pulls back to the nonsplit sequence with middle B₂. Hence that inclusion does not lift. This proves the assertion by induction, and duality gives dim Hom(Bₐ,E)=1 by the same argument with pushouts. The two filtrations now give dim Hom(Bₐ,B_b)≤min(a,b). Faithfulness gives the reverse bound. This proves (1)⇒(2); fullness also reflects splitting and gives the converse.

For the single-pair assertion use [descent of fullness to quotients and submodules](2026-11-28-074122-an-extra-map-between-every-two-transjective-tails.md#what-fullness-on-one-ordinary-hom-space-implies). Every object X in the indicated two tails and the tubes is a quotient of a sum of Pₙ, with kernel preprojective and hence in the domain. Each embeds in a sum of Iₘ. For the restricted domain the latter inclusion can be chosen with cokernel in the domain as follows. Apply source reflection and vertex interchange S a total of m−1 times to X. Its result has no source-simple summand. Its natural embedding into copies of I₁ by the sink space has cokernel a sum of I₀. Apply the inverse reflection R a total of m−1 times. It preserves these short exact sequences since the first term has no sink-simple summand before each reflection, by the indicated tail bounds. We obtain an embedding of X into copies of Iₘ with cokernel a sum of Iₘ₋₁, which belongs to the restricted domain when m≥2. Thus the lift and descent proof uses only exact sequences preserved by G. This gives (3)⇒(4) and the single-pair assertion. The implication (4)⇒(2) is immediate.

## A bigraded module of extra maps

Write R=k[x,y] with the standard grading and R₋₁=0. Represent Pⱼ by multiplication on Rⱼ₋₁→Rⱼ and Iᵢ₊₁ by its dual version. The forward multiplications on Pⱼ and the transposed backward maps on Iᵢ₊₁ induce R-actions on the two sums below. Write D for k-duality. Over the ring S=R⊗ₖR with its two separate gradings form
```
L = (⊕ᵢ≥₀ D G Iᵢ₊₁) ⊗_A (⊕ⱼ≥₀ G Pⱼ).
Lᵢⱼ = D Hom_A(GPⱼ,GIᵢ₊₁).
```
Both graded factors are finitely generated over their respective polynomial rings. The ordinary mesh maps from two copies of one preprojective onto the next are epic, and the corresponding preinjective injections are epic after duality. Beyond the first terms all the mesh sequences in question lie in the chosen domain. Thus finitely many initial finite-dimensional terms generate each sum. The balanced tensor L is a quotient of their external tensor and is finitely generated over S.

The dual Hom comparisons give a bigraded epimorphism L→Dg with Dgᵢⱼ=Rᵢ₊ⱼ, both pairs of variables acting there by ordinary multiplication. This description of the source Hom follows by identifying intertwiners Pⱼ→Iᵢ₊₁ with functionals on binary forms of degree i+j; the two actions precompose with multiplication. Write N for the kernel. It is finitely generated and dim Nᵢⱼ is exactly the excess at Pⱼ,Iᵢ₊₁. On P¹×P¹ the associated sheaves have an exact sequence
```
0 → Ñ → L̃ → O_Δ → 0,
```
where Δ is the diagonal. On a product of standard affine charts this just means inverting the chosen coordinate from each pair and taking bidegree zero. The two remaining affine coordinates agree in Dg, giving the structure sheaf of the diagonal.

Fix a pair (t,s) and restrict to the rectangle consisting of the bth jet at t in the first variable and the ath jet at s in the second. The sections of L̃ on that rectangle have dimension dim Hom_A(GRₛ[a],GRₜ[b]). To see this in the second factor take the linear form vanishing at s. Multiplication by its ath power fits in the finite sequences
```
0 → Pⱼ₋ₐ → Pⱼ → Rₛ[a] → 0
```
for j≥a. The quotient is evaluation of binary forms on the jet, and a coordinate nonzero at s acts invertibly there upon increasing j. In the first factor use the dual sequence with Iᵢ₊₁₋ᵦ as quotient, taking i+1>b so that the simple injective is unnecessary. After applying G and then taking the indicated dual on that side, the two factors on the affine jets are GRₛ[a] and D GRₜ[b], up to trivializations by the nonvanishing coordinates. The tensor over A commutes with both restrictions, giving the assertion. On the diagonal sheaf the corresponding dimension is zero when s≠t and min(a,b) otherwise. These are exactly the ordinary source Hom dimensions.

At any closed pair, if all jet comparisons there are full, Ñ has zero stalk. Indeed each element of its stalk then maps to zero in every such jet quotient of L̃, hence lies in every power of the maximal ideal times this finite local module. Their intersection is zero. Conversely a zero stalk makes all those comparisons full by the displayed sheaf sequence. Off the diagonal its support is thus exactly the pairs with Hom(GRₛ,GRₜ)≠0, by Nakayama on L̃ at the reduced point. On the diagonal the support is precisely the points where GRₛ is not a brick or its first self-extension splits. The induction with the uniserial modules proved above applies at a single point; either failure is detected on a simple or a length-two jet.

In particular (2) implies Ñ=0, hence Nᵢⱼ=0 for i,j simultaneously sufficiently large. For the last step take a finite list of homogeneous generators. In each of the four products of standard charts, a power of the product of the two inverted coordinates kills every generator. Any monomial of sufficiently large bidegree is divisible by one of these four powers. This proves (2)⇒(3) without any assumption on preceding excess dimensions.

## A finite set of regular morphisms for bounded excess

Suppose the dimensions of Nᵢⱼ are bounded for i,j sufficiently large. The diagonal graded module ⊕ₙNₙₙ is finite over the Segre ring ⊕ₙSₙₙ. This follows generator by generator, since after matching the two degrees there are only finitely many required monomials in the excess degree of one factor. Its sheaf for the Segre embedding is Ñ by the same chart localization. Boundedness of its Hilbert function makes this sheaf zero-dimensional or zero. Write ℓₚ for its local lengths and e for their sum. The pieces Nᵢⱼ have dimension e when i,j are both sufficiently large. For example resolve the finite bigraded S-module by finite sums of bigraded shifts of S, sheafify, and twist by (i,j). All the resulting line bundles have zero higher cohomology for large i,j, and their sections are the indicated polynomial pieces. The sections of the twisted Ñ have dimension e since it has finite support. These are the usual [Hilbert polynomial and dimension-of-support facts](https://stacks.math.columbia.edu/tag/0BEL).

At a support point p with local length ℓ let m be the maximal ideal. Off the diagonal L̃ₚ=Ñₚ so m^ℓL̃ₚ=0. On the diagonal choose a lift z of the unit of O_Δ,ₚ and a local equation d for the diagonal, of order one. Then L̃ₚ is generated by z and Ñₚ, and dz∈Ñₚ. An element of m^(ℓ+1)L̃ₚ∩Ñₚ can therefore be written rz with r∈m^(ℓ+1) divisible by d. The regular local coordinates give r/d∈m^ℓ, so rz=0. Thus reduction in L̃ to the rectangle of jet orders ℓ+1 at p is injective on Ñₚ, since both defining powers belong to m^(ℓ+1). Joint restriction to these finitely many rectangles embeds the sections of Ñ in those of the restricted L̃ after any twist.

For large i,j the restriction maps from Lᵢⱼ to the rectangles are induced by evaluations Pⱼ↠Rₛ[a] and inclusions Rₜ[b]↪Iᵢ₊₁ in the two factors, with a=b=ℓₚ+1. Dualizing the injection on Nᵢⱼ proves that the entire quotient Hom(GPⱼ,GIᵢ₊₁)/G Hom(Pⱼ,Iᵢ₊₁) is spanned by the resulting composites through the finite spaces Hom(GRₛ[a],GRₜ[b]). This bounds both the number of exceptional ordered pairs by e and the necessary jet lengths by e+1. In particular it applies to the [two-extension functor in E-infinite type](2026-11-28-022408-a-kronecker-functor-full-on-both-transjective-components.md), whose excess is bounded by the reverse Hom dimension of its two defining bricks.

## An inequality in E-finite type

If A is E-finite, the excess in Hom(GPₙ,GIₘ) is at least nm on the whole source, and at least n(m−1) on the source omitting the simple injective, for n,m≥1. All GRₛ are nonzero of the same composition vector by 0→P₀→P₁→Rₛ→0. The [equal-class Hom theorem](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md) gives nonzero Hom_A(GRₛ,GRₜ) for every pair. Choose disjoint parameter lists of lengths n and m, using m−1 for the restricted domain. The first direct sum of regular simples is a quotient of Pₙ with kernel P₀ by polynomial evaluation. The second direct sum embeds in Iₘ, with cokernel I₀ or I₁ respectively. The resulting maps from the first G-image sum to the second embed in Hom(GPₙ,GIₘ). Their intersection with the source Hom space is zero by descent, since the two parameter lists are disjoint. Their number of independent blocks gives the stated bound. This strengthens the leading-coefficient estimate in this cross direction and supplies a finite sufficient test for E-infinitude. Brick-infinitude alone does not supply a functor and indices violating the bound.
