# One line realizes both a dg algebra and its successor

Date: 2026-12-12T11:35:13+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

A finite directed dg window and its returning bimodule can be turned into an ordinary ARC counterexample in **one step**. Put both differentials on the same finite line. The extra operator on the line is just the differential of a dg module. The only truncation in the bimodule construction removes explicit pairs joined by the identity.

This extends the [line for an ordinary base](2026-12-12-063439-a-line-of-square-zero-arrows-turns-a-returning-complex-into-an-ordinary-arc-algebra.md) to a dg base. In particular it avoids a separate realization of the signed window, the [recursion over its vertices](2026-12-12-105739-lifting-the-returning-adjoint-by-elementary-operations-on-the-original-window.md#an-ordinary-ambient-algebra-by-the-same-line-construction) and transport of the successor through that realization.

## Statement

Use left modules and cohomological degrees. Let B be a finite dg algebra over a field, supported in degrees 0,…,M, with B⁰ of finite global dimension. Use closed vertex idempotents. Let J be a dg bimodule built by finitely many free projective cells. More explicitly its graded bimodule is the sum of

    B eₓ ⊗ fₓ B    with generator x = eₓ x fₓ in degree −mₓ,

and dx uses earlier generators. After a common shift assume M ≤ mₓ ≤ N. One can take N = M + d where d is the width of the generator degrees. All formulas include N = 0. Write F = J ⊗ᴸ_B −.

We construct an ordinary algebra Γ of finite global dimension, an ordinary Γ-bimodule L and a fully faithful functor I from perf B into perf Γ with right adjoint R on the ambient derived categories. With U = L ⊗ᴸ_Γ − we have natural equivalences

    U I ≃ I F,                R U ≃ F R.                               (1)

They identify the map obtained by applying U to maps from IX with the map obtained by applying F to maps from X, under the adjunction I ⊣ R. The dimension formulas are

    dim Γ = Σ_{s=0}^M (2(N−s)+1) dim Bˢ,
    dim L = Σₓ (2(N−mₓ)+1) dim B eₓ · dim fₓ B.

In particular dim(Γ ⋉ L) ≤ (2N+1) dim B + (2d+1) dim J for the indicated normalization.

Any finite directed dg algebra with scalar diagonal can be put in this form. Order the vertices so eᵢ B eⱼ can be nonzero off the diagonal only for i > j. Replace the projectives B eᵢ by shifts B eᵢ[aᵢ] and take the opposite dg endomorphism algebra of their sum. An entry of degree s in eᵢ B eⱼ now has degree s+aᵢ−aⱼ. Taking increasing gaps sufficiently large makes every off-diagonal degree positive. These shifted generators give the same perfect category, with the bimodule read on the shifted generators in both variables. Every proper module over a finite directed dg algebra admits a finite cell model. At each successive vertex map in the projective tensored with a finite complex representing the value there, and take the cone. This kills the vertex without changing the previously killed ones. The same argument applies to the directed enveloping algebra, ordering the opposite coordinate in reverse. Thus both the start and the successor of a finite directed presentation can be used. The bound uses the widths **after** the vertex shifts.

## The algebra on the line

Adjoin an operator δ in degree one to the graded algebra of B with rules

    δ² = 0,                 δb = d_B b + (−1)^|b| bδ.

Write D for the resulting graded algebra. It has normal forms B ⊕ Bδ and B ⊕ δB. Indeed moving δ to the right is compatible with products by the Leibniz rule and with δ² by d_B² = 0. The two forms are related by an invertible triangular change. Put

    aᵢ Γ aⱼ = D^(i−j),           0 ≤ i,j ≤ N,

with matrix multiplication using D, where aᵢ is the sum of the vertex idempotents in layer i. Thus ordinary Γ-modules are exactly dg B-modules supported in the interval, with δ acting as their differential. Nonnegativity ensures that no action leaving the interval can return. The normal forms give the dimension formula. Γ is triangular by layers with diagonal B⁰, hence has finite global dimension by successive vertex-layer resolutions.

Let P be the complex with Γaₗ in degree −l. Its map to the preceding layer is right multiplication by (−1)^l δ for l > 0. It resolves the ordinary Γ-module given by the dg left regular module B. Indeed in each row of the matrix algebra the maps pair b with bδ, leaving the regular module at the last quotient. Give P a right dg B-action by

    x · b = (−1)^s x b,       x ∈ Γaₗ, b ∈ Bˢ,

using the entry from layer l−s to l, with value zero when l < s. The two rules for the differential operator give the dg Leibniz rule for this action. For example the coefficient of x d_B b in (d_P x)·b + (−1)^l x·(d_B b) cancels and that of x bδ is (−1)^l.

Use

    I = P ⊗ᴸ_B −,        Pᵛ = Hom_Γ(P,Γ),         R = Pᵛ ⊗ᴸ_Γ −.

On an ordinary Γ-module Z, RZ is exactly its dg B-module. In degree l it is aₗZ with differential given by δ and the original B-action. Indeed evaluation on aₗ identifies the Hom differential with δ, and the sign of the right action on P cancels the sign of transposing it. In particular Pᵛ has aₗΓ in degree l with differential left multiplication by δ. The adjunction unit B → RP becomes the identity under the displayed resolution, as can be checked on 1. This proves full faithfulness by finite cones and summands, and also on the unbounded derived category by coproducts.

## The single quotient defining L

Form the dg left B, ordinary right Γ bimodule

    Q = J ⊗_B Pᵛ.

This computes the derived tensor by the cell filtration. Divide Q by the dg B-submodule generated by all its negative degrees, and call the quotient Q₊. The submodule is stable under the ordinary right Γ-action. We claim that the projection is a quasi-isomorphism and that Q₊ is supported in degrees 0,…,N. Read Q₊ as an ordinary left Γ-module using the line. Keeping its right action gives the promised ordinary bimodule L.

Here is the basis calculation. Work in right column j. For every cell x take, as left graded B-generators of type eₓ, the elements

    x ⊗ b,       b in a basis of fₓ B^(l−j),     j ≤ l ≤ N,

where b is in row l of Pᵛ. Add x ⊗ δb in row l+1 for every such element with l < N. These are bases by the second normal form of D. Replace each added element by d_Q(x ⊗ b). Its leading coefficient is (−1)^mₓ and the other terms use earlier cells. This is a triangular basis change.

In these bases a pure generator x ⊗ b has degree l−mₓ. Every such generator of negative degree has its differential partner since mₓ ≤ N. Together with those partners they span exactly the discarded dg submodule over B. They belong to it by definition and the remaining free generators are in nonnegative degrees, as is B. The discarded part is a direct sum of contractible free pairs, including the internal differential of B. The remaining generators have degrees from 0 to N−mₓ and coefficients in degrees at most M. This proves both claims and gives the natural equivalence of dg bimodules

    Pᵛ ⊗_Γ L = Q₊ ≃ J ⊗_B Pᵛ.                                       (2)

For the dimension count, in each cell the pure generators at l = mₓ run through fₓ B once, since mₓ ≥ M. Every subsequent row has two such copies, the pure generators and the differential partners from the preceding row. This proves the formula for L.

## Why the ambient adjoint returns

Equation (2) gives RU ≃ FR. To get the other equivalence, we show that U I takes values in the image of I. This extra verification matters for the counit.

The basis calculation respects the successive cells of J. It induces a filtration of the ordinary bimodule L with the constructions for the individual cells as quotients. Indeed the discarded submodule intersects each stage in exactly the discarded pairs for that stage. It is enough to show L ⊗_Γ P belongs to the image on each quotient. The terms of P are projective on the left, so the filtered computation gives triangles.

For a single cell with idempotents e,f and degree −m the underlying dg module of L on the left is B e tensored with a line of right Γ-modules Xₗ in degrees l−m. These are the following rows, joined by left multiplication by δ.

    X_m = f a_m Γ / (f δ a_(m−1) Γ),
    Xₗ = f aₗ Γ                        for m < l ≤ N.

At m = 0 the denominator is zero. This follows directly by taking the quotient defining Q₊. The differential on B e is retained in the tensor product.

Project L ⊗_Γ P onto the row l = m in this description. This projection is left Γ-linear since the differential of X only increases l. In each ordinary left vertex the kernel is a direct sum with coefficients in the graded pieces of B e of the complexes

    f aₗ Γ ⊗_Γ P = f aₗ P,             l > m.

Their cohomology is f Bˡ in complex degree zero by the projective resolution. It vanishes since l > m ≥ M. Therefore the projection is a quasi-isomorphism. Its target is the ordinary module associated to the dg module B e tensored with the vector space complex X_m ⊗_Γ P. This belongs to the image because the first factor is I(B e). The row argument tests the ordinary complexes vertex by vertex. It does not discard the B differential in the left Γ-action.

Thus U I(B) is in the image, and the same holds on all perfect inputs by cones and summands. By the counit the composite

    I F X ≃ I R U I X → U I X

is invertible. Here the identification uses (2) and the unit on X. Under adjunction, a map IX → Z corresponds to X → RZ. Applying U and using this specific isomorphism corresponds, by the triangle identities and naturality of (2), to applying F to X → RZ. This proves the compatibility in (1). In the directed application R takes bounded finite objects to perfect ones by the vertex argument, so an isomorphism test against every perfect B-target gives the test against every bounded finite Γ-target.

## A finite-field refutation directly from a dg orbit

Assume now the directed case. Suppose E is a nonzero perfect object and Eₙ = FⁿE are pairwise orthogonal in every degree at distinct indices. Suppose E has no positive self-maps and F induces an isomorphism

    RHom_B(Eₙ,Z) → RHom_B(FEₙ,FZ)

for all n and all perfect Z. A common shift of the successor only shifts each iterate, so normalization of J is harmless. Shift E to have cell generators in [−e,0] and set

    Λ = Γ ⋉ L,           X = I E,          t = −N−e.

Use the split square-zero multiplication on Λ and inflate X from Γ. For any bounded-above finite projective resolution A of X over Λ take

    M₀ = coker(A^(t−1) → A^t).

This is an ordinary ARC witness. Indeed the orbit of X under U is I applied to the given orbit, with all the return tests by (1). The [square-zero formulas](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md) identify the singular self-maps of X with the graded self-maps of E. In the direct limit over the number of applications of U[1], every unequal pair vanishes and each equal-index transition is an isomorphism. The regular dual is RHom_Γ(X,L), since the comparison pairs all later terms of the square-zero resolution. The projective complex P ⊗_B E for X over Γ lies in [t,0], so this dual has no cohomology above −t.

For completeness, A is exact below t. The quotient in degrees ≤ t represents M₀[−t] and its discarded part in degrees > t is perfect. Against Λ the latter has no maps in degrees ≥ −t. The long exact sequence gives Extⁱ_Λ(M₀,Λ) = 0 for i > 0. Positive self-extensions now coincide with positive singular self-maps by the syzygy comparison in the [ordinary line proof](2026-12-12-063439-a-line-of-square-zero-arrows-turns-a-returning-complex-into-an-ordinary-arc-algebra.md#an-ordinary-witness). The singular image is nonzero because its identity survives. This proves the assertion.

The construction works over ℤ given finite free directed data with the cell descriptions and the stated hypotheses on all field fibres. The two normal forms and the contractible pairs are integral, including the triangular basis changes. Take the ordinary bar resolution over ℤ in the last step. It is free in each term and specializes to the field bar resolutions. The cokernel at t is free abelian because its torsion lies in Hᵗ(A) = Hᵗ(X), a subgroup of the free group Xᵗ. Here X is represented by P ⊗_B E, zero below t. This conditional integral statement requires one integral input.

In particular one can use the [original directed signed window with its finite adjunction](2026-12-12-105739-lifting-the-returning-adjoint-by-elementary-operations-on-the-original-window.md) or the [version using one commutator](2026-12-12-111932-one-commutator-compares-the-lengths-over-every-field.md). The marked self-maps are in degrees 0 and −1, and the returning counit gives the required comparison. The present construction works on that dg window itself over each finite field. No separate ordinary realization of its blocks is required. The finite lift of the successor in these applications still has uncontrolled term sizes. Thus the displayed bound is in terms of the supplied input and does not settle the small uniform presentation in ARC-Q08.
