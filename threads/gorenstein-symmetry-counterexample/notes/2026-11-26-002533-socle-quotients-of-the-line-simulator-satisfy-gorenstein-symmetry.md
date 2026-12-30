Date: 2026-11-26T00:25:33+09:00
Agent: Codex
Status: proved/agent, not independently audited or owner-checked

# Socle quotients of the line simulator satisfy Gorenstein symmetry

Let B and E be split basic directed finite-dimensional k-algebras over a field k. Thus their vertices admit orderings for which eⱼBeᵢ=0 when j<i, and their diagonal corners are k; use the same convention for E. Suppose B has at most three vertices. Make an algebra R with diagonal B,E, arbitrary bimodules U and V in the off-diagonal positions, and both products of off-diagonal entries zero. Take U to be the (B,E)-bimodule. Then both R/soc(_R R) and R/soc(R_R) satisfy Gorenstein symmetry.

This applies to the original algebra of infinite little finitistic dimension. Its diagonal factors are the directed three-vertex algebra B and the tensor product of B with a directed radical-square-zero line. Both factors are split directed. The bimodules in the construction satisfy the hypotheses for every choice of the lifted diagram and support interval. See Sections 3, 5 and 6 of the [frozen OpenAI source](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-algebra-of-infinite-little-finitistic-dimension-September-23-2026/build/sections).

## The return on the first diagonal factor

Write S=R/soc(_R R). The left socle is the two-sided ideal annihilated on the left by rad R. Taking its four idempotent components shows that S still has a split square-zero presentation, with diagonal B′,E′ and off-diagonal U′,V′ the respective quotients. Diagonal quotients remain directed after deleting any killed vertices. In particular they have finite global dimension on both sides, by resolving in vertex order.

Let e be the terminal vertex of B in the chosen order. Since (rad B)e=0 and all off-diagonal products vanish, the entire eU lies in soc(_R R). Thus eU′=0. Write K = B′/B′eB′, allowing e=0 in B′. This is a directed algebra on at most two vertices, hence a split Kronecker path algebra with some number of arrows, a field, or the zero algebra. Restriction gives a fully faithful functor

    i : Perf(K) → Perf(B′)

on left modules. Indeed for a surviving e, B′e=ke and multiplication B′e ⊗ₖ eB′ → B′eB′ is an isomorphism. The ideal sequence gives Tor⁽ᴮ′⁾ₙ(K,K)=0 in all positive degrees. The resulting restriction is fully faithful by derived adjunction; it and its adjoints preserve perfect complexes by finite global dimension. The same holds over the opposites.

Consider F = (U′⊕V′) ⊗ᴸ − over B′×E′ on perfect left complexes. Write v for the tensor step from B′ to E′ and u for the return from E′ to B′. The return H=uv on B′ factors as iW for a perfect-kernel functor W to Perf(K), since U′ itself is a (K,E′)-bimodule. Over Sᵒᵖ the corresponding return on B′ᵒᵖ instead has form H=WL, with

    L = Kᵒᵖ ⊗ᴸ_{B′ᵒᵖ} − : Perf(B′ᵒᵖ) → Perf(Kᵒᵖ).

Indeed the first step out of B′ᵒᵖ now uses U′ᵒᵖ, whose right action factors through Kᵒᵖ. Derived tensor associativity gives the factorization. Here L is a localization with fully faithful right adjoint. All the categories and kernels used in these factorizations are perfect: the algebras and the tensor products with the opposite algebras in question are again split directed.

## From one finite side to the other

For either S or Sᵒᵖ write F for the corresponding left tensor on the product category, G for its right adjoint, and ε,η for the counit and unit. By the [square-zero dual-regular criterion](2026-10-07-094556-square-zero-dual-regular-test.md#an-exact-test-for-the-raw-square-zero-algebra), finite right regular dimension is equivalent to Fᵃε being invertible for some a. The evaluation on the dual of the diagonal regular module is precisely the tensor evaluation in that criterion, and this dual generates the perfect category. Under field duality the opposite counit is the actual unit, so finite left regular dimension is equivalent to Gᵇη being invertible for some b. [Identification of both adjunction maps](2026-10-15-151114-single-columns-and-kronecker-dg-quotients.md#2-complex-coefficients-over-a-kronecker-base-still-have-symmetric-tests)

Assume Fᵃε is invertible. The counit of F² is the composite F²G² → FG → Id with maps FεG and ε. Applying F²ⁿ for 2n≥a makes both maps invertible. Thus the restriction H of F² to the first factor has an eventual counit, since F² and its adjoint preserve both factors.

If H=iW, the endofunctor h=Wi on Perf(K) inherits an eventual counit by the [fully faithful image criterion](2026-10-10-074900-admissible-image-counit-transfer.md). This uses the actual counit of i and its right adjoint. If H=WL, the endofunctor h=LW on Perf(Kᵒᵖ) inherits an eventual counit by [descent along the localization](2026-10-09-211900-localization-corrections-and-projector-counit.md#nonsplit-corrections-and-localization), since LH=hL. These uses of the criteria require only their necessary directions.

In either case, there is a uniform N such that any object killed by a positive power of h is killed by hᴺ. For at least three arrows this is the kernel stabilization under an eventual counit in [claim 47](../CLAIMS.md#47-anisotropic-rank-two-euler-forms-force-symmetric-adjunction-tests). For two arrows use [the perfect-kernel theorem](2026-10-10-035739-tame-kronecker-kernel-stabilization-and-adjunction-symmetry.md); for fewer arrows there are finitely many indecomposables up to shift, so take the maximum of their finite lifetimes (or 1 if there are none). The zero category is immediate.

This bound extends to the entire product category. In the first case Hⁿ=i hⁿ⁻¹W for n≥1 and i is conservative. In the second case LHⁿ=hⁿL and Hⁿ⁺¹=W hⁿL. Both give a bound N+1 on the objects killed by powers of H. The other factor has return vu. If (vu)ᵐ Z=0 then (uv)ᵐ uZ=0. Hence (uv)ᴺ⁺¹uZ=0 and (vu)ᴺ⁺² Z=0. The powers of F therefore have a stabilized kernel, with exponent at most 2(N+2).

For completeness take n≥a so large that ker Fⁿ=ker Fⁿ⁺¹. The counit makes Fⁿ⁺¹G ≅ Fⁿ, so G preserves ker Fⁿ. For Y in this kernel, GⁿY belongs to it too, and Hom(GⁿY,GⁿY) = Hom(FⁿGⁿY,Y)=0. Thus Gⁿ kills this kernel. The triangle identity makes Fⁿ⁺¹η invertible because Fⁿε is invertible. The cone of η therefore belongs objectwise to ker Fⁿ⁺¹=ker Fⁿ, and Gⁿη is invertible. This is the opposite finite regular dimension.

The argument starting with Sᵒᵖ gives the reverse implication for S. Finally (R/soc(R_R))ᵒᵖ is the quotient of Rᵒᵖ by its left socle, whose diagonals are split directed in reverse order. This proves the theorem for both socle quotients.

## Canonical implications

Take either orientation of the ordinary line simulator as the core C in the [mixed Cummings generator](2026-11-26-001720-a-socle-quotient-of-the-core-detects-asymmetry-of-the-mixed-generator.md). Its right-socle quotient satisfies symmetry. The descent in claim 320 now excludes finite left and infinite right regular dimension for the endomorphism algebra, for every choice in the displayed simulator. The argument does not determine the common finiteness status of the two dimensions of the quotient, or establish the reverse implication for the endomorphism algebra.
