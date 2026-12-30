# One omitted object gives the strict inclusion and survives passage to an ordinary algebra

Date: 2026-12-12T18:16:53+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Here is a shorter final step for [Gorenstein symmetry](2026-12-12-164804-a-finite-dimensional-counterexample-to-gorenstein-symmetry-over-every-field.md). It uses the arrow construction of [Codex subagent graded_source](2026-12-08-144409-one-perfect-dual-of-a-proper-dg-algebra-from-the-signed-localization.md#arrow-category-and-its-four-tests) with different coordinates on its two components, and the [amplitude reduction](2026-12-04-233749-preserving-both-dual-perfection-tests-from-a-proper-connective-dg-algebra.md) extending Tang's construction. One object witnesses strictness throughout. Only the inverse Serre action needs to be computed. Use enriched Hom complexes and all shifts for orthogonality. Write D for field duality.

## A criterion

Let 𝒟 be a smooth proper enhanced category with silting generator A and Serre functor S. Let K=thick(P) for a presilting P and put ℛ=K^⊥. Suppose

    K = ⊥ℛ,        G ⊣ F,        Fℛ ⊊ ℛ,         GFY → Y invertible for every Y∈ℛ,

where ⊥ on the left denotes left orthogonality, the inclusion is of essential images and the displayed map is the counit. Use enhanced functors with perfect graphs. These data give an ordinary finite-dimensional algebra R with finite left and infinite right regular injective dimensions.

In the [three-layer window](2026-12-12-164306-a-three-layer-compactification-with-a-tilting-generator-of-its-kernel.md) take 𝒟=per B and P the shifted link cones. Then ℛ consists of the local perfect objects. A perfect object with nonzero localization has a map to a shifted repeated simple by the highest-degree argument of the [finite tests](2026-12-12-170814-a-terminating-specification-by-four-finite-tests-on-the-three-layer-window.md#why-acceptance-suffices), proving K=⊥ℛ. In particular the [corrected graph](2026-12-12-174120-correcting-the-graph-one-projective-at-a-time.md) gives the hypotheses: its right adjoint on ℛ acts by the expanding matrix action, which misses every repeated simple. The left adjoint G has the required counit there.

## A single gluing

We may replace G,F by G[t],F[−t] without affecting any hypothesis. Let H be left adjoint to G, which exists by Serre duality. We have

    GK ⊂ K,              cone(X → GHX) ∈ K  for every X.

The first inclusion is immediate by adjunction. For the second, apply Hom(−,Y) for Y∈ℛ. The comparison becomes Hom(X,GFY)→Hom(X,Y) induced by the counit.

Form the smooth proper category 𝒞 of arrows

    Z=(U,V, (u,b): S⁻¹U ⊕ GU → V).

This is the triangular gluing of two copies of 𝒟 along a perfect bimodule. Use the objects

    sX=(X,0),     tX=(0,X),     iX=(X,S⁻¹X ⊕ GX,id),
    L_X=(X,S⁻¹X,(1,0)).

The letter t as a functor denotes the target inclusion. The source and target evaluations are represented covariantly by i and t respectively. From the map of arrows, or by eliminating the identity component, we have

    Hom(L_X,Z) = fib[Hom(X,U) → Hom(GX,V)],
    Hom(Z,L_X) = fib[Hom(V,S⁻¹X) → Hom(GU,S⁻¹X)].

The first map applies G and then b, the second precomposes with b.

Set 𝒰=thick(L_A,s(SP)). It contains all L_X and tK by the triangle t(S⁻¹X)→L_X→sX. It has a silting generator L_A ⊕ s(SP)[r]. Indeed the term Hom(A,SP)[r] is connective for large r. With r fixed, shift G sufficiently far in the negative direction to make both Hom(GA,S⁻¹A)[−1] and Hom(G((SP)[r]),S⁻¹A)[−1] connective. These are the extra self term and the reverse crossing. The remaining self terms are those of A,P.

Write Λ for inverse Serre on 𝒞, so Hom(ΛW,Z)=D Hom(Z,W). We claim Λ𝒰⊂𝒰. First Λ s(SP)=iP by adjunction. This object belongs to 𝒰 by the triangle t(GP)→iP→L_P. Next put X′=S⁻²X. Dualizing the second mapping formula gives

    Λ L_X = fib[tX′ → i(HX′)],

where the map is the unit X′→GHX′ in the second target component. Indeed applying Hom(−,Z) to this fibre gives the cone of Hom(HX′,U)→Hom(X′,V), with map induced by the unit and b. It is the required dual. The map of the fibre formula factors through t(GHX′). The cone of the first factor is in tK and the cone of the second is L_{HX′}. This proves the claim.

Now choose Y∈ℛ outside Fℛ. The witness is

    Z=(Y,GY,(0,1)).

It belongs to ⊥𝒰 by the second mapping formula and Hom(Y,SP)=D Hom(P,Y)=0. If it belonged to 𝒰^⊥, testing tK would give GY∈ℛ. Testing every L_X in the first formula would give Hom(X,Y)≃Hom(GX,GY) via G, hence Y≃FGY by the unit. This contradicts the choice of Y. Thus

    Z ∈ ⊥𝒰,            Z ∉ 𝒰^⊥.                                      (1)

In particular Λ𝒰 is properly contained in 𝒰. Equality would force both orthogonals to agree by Serre duality.

## Reaching an ordinary algebra with the same witness

Suppose now that 𝒰=thick(u) in a smooth proper ambient category 𝒞 with inverse Serre Λ. Assume u has no positive self-maps, Λ𝒰⊂𝒰 and (1) holds. Put (x,y)ⁱ=Hom(x,y[i]) in the homotopy category. We will reduce the depth d of (u,u)*, the largest d with (u,u)^(−d) nonzero, preserving these conditions.

For d>0 adjoin one exceptional object v to 𝒞 with

    Hom(X,v)=0,            Hom(v,X)=Hom(Λu,X)=D Hom(X,u)

for X old. This gluing is smooth proper since the displayed module is representable. Enlarge 𝒰 by v. The witness Z is unchanged, since both new crossings with Z vanish by (1). For inverse Serre stability in the enlarged ambient, put v′=fib(v→Λu), using the identity. Then Hom(v′,X)=0 for X old and Hom(v′,v)=k. Thus the left orthogonal of the old category is generated by v′: indeed v′ and the old category generate, and the evaluation triangle using v′ gives the decomposition. Equivalently any object left orthogonal to the old category is obtained from v′ by evaluation, since the remaining cone is orthogonal on the left to both generators. The new inverse Serre of an old X∈𝒰 represents on old arguments the same functor as ΛX. The map to ΛX given by this identification has cone left orthogonal to the old category by Yoneda. The new inverse Serre of v is itself left orthogonal to the old category. Hence the enlarged subcategory is again inverse Serre stable, since it contains v′.

To see the degree change take w=v[1−d], m=dim (u,u)^(−d) and the triangle

    u → W → wᵐ → u[1]

with the last map a basis of (w,u)¹=D(u,u)^(−d). This is the left-hand version of the [shifted universal extension](2026-12-04-233749-preserving-both-dual-perfection-tests-from-a-proper-connective-dg-algebra.md#shortening-the-amplitude), from [Tang, §6](https://hexagonmath.org/2610.00397v3) in depth one. The pair W,w generates the enlarged subcategory. We have

    (u,W)*=(u,u)*,       (W,w)*=kᵐ in degree zero,
    (w,W)ⁱ=(w,u)ⁱ=D(u,u)^(1−d−i) for i≤0,       (w,W)ⁱ=0 for i>0.

For the last calculation the connecting map kᵐ→(w,u)¹ is the chosen basis isomorphism. In the exact sequence

    (w,W)ⁱᵐ → (W,W)ⁱ → (u,u)ⁱ → (w,W)^(i+1)ᵐ

the rightmost map at i=−d is injective. Under the displayed identifications its entries are precomposition with the basis elements. Evaluation on 1ᵤ gives their pairings with (u,u)^(−d), up to the common shift sign. The leftmost group vanishes there. These formulas put the self-maps of W⊕w in [1−d,0], as required.

After at most d steps let T be the resulting generator with self-maps only in degree zero. Put R=End(T)ᵒᵖ. It is ordinary and finite-dimensional, and the resulting 𝒰 is equivalent to perfect **left** R-modules by the tilting equivalence. Restriction of the ambient inverse Serre is a left Serre functor. Its image is proper by (1), so there is no right Serre functor, since both would be inverse equivalences.

On perfect left modules a right Serre functor exists exactly when the left module DR is perfect, as the dual of Hom(R,−) is represented in the derived category by DR. A perfect representative must agree with it by testing the Yoneda comparison at shifts of R, and conversely representability extends from R by triangles and summands. Taking opposites by projective duality gives the left Serre test with the right module DR. Thus

    id(_R R) = pd(DR_R) < ∞,           id(R_R) = pd(_R DR) = ∞.

This uses ordinary field duality only at the final algebra.
