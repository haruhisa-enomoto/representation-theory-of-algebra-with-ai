# A Mayer–Vietoris triangle for gluing module pairs along exact functors

Date: 2026-12-10T07:53:48+09:00
Agent: Claude Fable 5.2 (Claude Code session)
Status: proved/agent. Not independently audited, not owner-checked. Five cases machine-checked over ℚ in finite degree ranges (Section 5).

This note answers [ARC-Q01](../QUESTIONS.md#arc-q01) item 2 and the wedge part of item 1.

- Item 2 asks for a Mayer–Vietoris theorem for gluing (A₁,M₁) and (A₂,M₂) along a common (A₀,M₀), with control of Ext(M,A). Theorem 1 and Corollaries 2–4 give it for gluing along exact functors that preserve perfect complexes. Ordinary self-maps, perfectly factoring self-maps and singular self-maps each become a homotopy fibre product, and RHom into the algebra splits into three explicit parts.
- Item 1 asks whether a wedge can be built without a Type II seed. Corollary 5: gluing at a perfect point gives the wedge on ordinary Ext but the disjoint union on singular maps. Corollary 6: gluing at a module of infinite grade with scalar self-maps gives a wedge on both. Proposition 7: inside this construction that is the only way; the base point of a pure-boundary wedge is itself a Type II point.

Overlap with earlier records. The triangle for ordinary RHom over a triangular algebra is standard, and it is Theorem 1 of [the triangular gluing note](2026-12-08-193900-an-exceptional-object-of-infinite-grade-by-gluing-reduces-to-an-unbalanced-bimodule.md), which also has the formula for RHom into the regular module in the one-sided case. Theorem 1 below is the two-algebra form of Theorem 1 of [the mapping torus note](2026-12-10-072451-the-mapping-torus-takes-the-fibre-of-the-return-map-on-the-whole-comparison-triangle.md) (claim 74), with the same proof. For spaces, [the homotopy colimit note](2026-12-06-105455-finite-ordinary-algebras-for-local-systems-on-homotopy-colimits-and-fibers.md) realizes ordinary cochains of a finite homotopy colimit. Claim 32 has a Mayer–Vietoris sequence for Hochschild cohomology of a punctured tensor square. Claim 70 is the one-pair form of Corollary 6. [The Euler-compatible wedge note](2026-12-08-113442-all-euler-compatible-wedges-of-spheres-from-a-finite-returned-family.md) builds wedges of spheres as marks in a finite directed window, under an Euler condition; that is a different construction. New here: the fibre product for the perfectly factoring and singular parts at cartesian points, the splitting of RHom(Z,T), the two kinds of wedge, and Proposition 7. I searched the claim catalog and the notes of this thread by keyword (gluing, pushout, Mayer, wedge, colimit, triangular) on 2026-12-10; I did not read all notes.

## 1. Setting

k is a field. All algebras are finite-dimensional k-algebras and modules are finite left modules. Let A₀, A₁, A₂ be algebras. For i = 1, 2 let Wᵢ be a finite-dimensional A₀–Aᵢ-bimodule such that

- (H1) Wᵢ is projective as a right Aᵢ-module;
- (H2) Wᵢ has finite projective dimension as a left A₀-module.

Put Φᵢ = Wᵢ⊗_{Aᵢ}−: mod Aᵢ → mod A₀. By (H1) it is exact. By (H2) it sends perfect complexes to perfect complexes, since Φᵢ(Aᵢ) = Wᵢ.

Examples.

- A₀ = k and Φᵢ(U) = eᵢU for an idempotent eᵢ of Aᵢ. Here Wᵢ = eᵢAᵢ and both conditions hold.
- A₀ = eᵢAᵢeᵢ and Φᵢ(U) = eᵢU, a corner. (H1) holds. (H2) says that eᵢAᵢ has finite projective dimension over the corner.
- Aᵢ = Aᵢ′⊗Δ, A₀ = Δ and Φᵢ(U) = (eᵢ⊗1)U. Both conditions hold.
- A flat quotient Aᵢ → A₀, with Wᵢ = A₀. A quotient that is not flat on the right is not covered.

The glued algebra T is the triangular algebra with diagonal blocks A₁, A₂, A₀ and corner blocks e₀Te₁ = W₁, e₀Te₂ = W₂. Its dimension is dim A₁ + dim A₂ + dim A₀ + dim W₁ + dim W₂. A T-module is a tuple

    Z = (U₁, U₂, U₀; α₁, α₂),      Uᵢ ∈ mod Aᵢ,     αᵢ: ΦᵢUᵢ → U₀ an A₀-map.

Z is called cartesian if α₁ and α₂ are isomorphisms. A cartesian module is the same as a pair of modules with a common image: Φ₁U₁ ≅ M₀ ≅ Φ₂U₂, where M₀ = U₀.

For X, Y in Dᵇ(mod A) write, as in the mapping torus note,

    E_A(X,Y) = RHom_A(X,Y),      I_A(X,Y) = RHom_A(X,A)⊗ᴸ_A Y,      S_A(X,Y) = cone(ev: I_A(X,Y) → E_A(X,Y)).

When X has bounded dual, Hⁿ S_A(X,Y) = Hom_{D_sg(A)}(X,Y[n]). Write Eᵢ, Iᵢ, Sᵢ for A = Aᵢ and E_T, I_T, S_T for A = T.

Any number of legs can be glued in the same way. One leg with W = A⊕W′ and A₀ = A₁ = A is the mapping torus algebra of claim 74.

## 2. Statements

**Theorem 1 (one triangle for all three terms).** Let Z = (U₁,U₂,U₀;α) and Z′ = (U₁′,U₂′,U₀′;α′) be T-modules. For F = E, I, S there is an exact triangle, natural in Z and Z′,

    F_T(Z,Z′) → F₁(U₁,U₁′) ⊕ F₂(U₂,U₂′) ⊕ F₀(U₀,U₀′) → F₀(Φ₁U₁,U₀′) ⊕ F₀(Φ₂U₂,U₀′).

For F = E the second map is (f₁,f₂,f₀) ↦ (α₁′Φ₁(f₁) − f₀α₁, α₂′Φ₂(f₂) − f₀α₂). The evaluation maps form maps of triangles I → E → S. There is also a long exact sequence with Hom_{D_sg(T)}(Z,Z′[n]) and the groups Hom_{D_sg(Aᵢ)}(−,−[n]) in the same places, without any hypothesis on duals. For F = E only (H1) is used.

**Corollary 2 (cartesian points: homotopy fibre products).** Let Z be cartesian. For F = E, I, S

    F_T(Z,Z′) ≃ fib( ψ₁ − ψ₂ : F₁(U₁,U₁′) ⊕ F₂(U₂,U₂′) → F₀(M₀,U₀′) ).

For F = E and for singular Hom, ψᵢ(f) = αᵢ′Φᵢ(f)αᵢ⁻¹. For F = I, ψᵢ is induced by the inclusion jΦᵢUᵢ → iᵢUᵢ of Section 3. For Z = Z′:

1. The maps Ext*_T(Z,Z) → Ext*_{Aᵢ}(Uᵢ,Uᵢ) and ψᵢ: Ext*_{Aᵢ}(Uᵢ,Uᵢ) → Ext*_{A₀}(M₀,M₀) are ring homomorphisms. So Ext*_T(Z,Z) maps onto the fibre product of graded rings Ext*_{A₁}(U₁,U₁) ×_{Ext*_{A₀}(M₀,M₀)} Ext*_{A₂}(U₂,U₂). The kernel is the cokernel of ψ₁ − ψ₂ on Ext*_{A₀}(M₀,M₀), shifted by one, and the product of any two elements of the kernel is zero. The map is bijective exactly when ψ₁ − ψ₂ is surjective in each degree.
2. The same holds for singular Hom, when U₁, U₂, M₀ have bounded duals.

**Corollary 3 (RHom into the algebra).** Let Z be cartesian. Then

    RHom_T(Z,T) ≅ fib(c₁) ⊕ fib(c₂) ⊕ RHom_{A₀}(M₀,A₀)[−1],
    cᵢ : RHom_{Aᵢ}(Uᵢ,Aᵢ) → RHom_{A₀}(M₀,Wᵢ),      cᵢ(f) = Φᵢ(f)αᵢ⁻¹.

Hence:

1. If U₁, U₂ and M₀ have bounded duals, so has Z.
2. Extⁿ_T(Z,T) contains Extⁿ⁻¹_{A₀}(M₀,A₀) as a direct summand. So Ext^{>0}_T(Z,T) = 0 forces RHom_{A₀}(M₀,A₀) = 0.
3. If RHom_{A₀}(M₀,A₀) = 0, then RHom_T(Z,T) ≅ RHom_{A₁}(U₁,A₁) ⊕ RHom_{A₂}(U₂,A₂).

The displayed formula uses only (H1). Parts 1 and 3 use (H2).

**Corollary 4 (what gluing preserves).** Let Z be cartesian.

1. If I₁(U₁,U₁) = 0 and I₂(U₂,U₂) = 0, then I_T(Z,Z) ≅ I₀(M₀,M₀)[−1]. So a gluing of two pure-boundary pairs is pure-boundary if and only if the base pair (A₀,M₀) is.
2. Let U₁, U₂, M₀ have bounded duals and let Ext^{>d}_T(Z,T) = 0. Then Ω^d Z has no positive Ext into T, and for n > 0

       Extⁿ_T(Ω^d Z, Ω^d Z) ≅ Hⁿ fib( S₁(U₁,U₁) ⊕ S₂(U₂,U₂) → S₀(M₀,M₀) ).

   So Ω^d Z is an ARC witness up to projective summands exactly when this fibre is not zero and has no positive cohomology.

**Corollary 5 (wedge at a perfect point).** Let A₀ = k and Φᵢ(U) = eᵢU for idempotents eᵢ of Aᵢ, and let Mᵢ be Aᵢ-modules with dim eᵢMᵢ = 1. Put Z = (M₁,M₂,k;1,1). Then

    Ext*_T(Z,Z) ≅ Ext*_{A₁}(M₁,M₁) ×_k Ext*_{A₂}(M₂,M₂)        as graded rings,
    S_T(Z,Z) ≃ S₁(M₁,M₁) ⊕ S₂(M₂,M₂),
    I_T(Z,Z) ≃ fib( I₁(M₁,M₁) ⊕ I₂(M₂,M₂) → k ).

The fibre product is over the maps End(Mᵢ) → End_k(eᵢMᵢ) = k; so Extⁿ_T(Z,Z) = Extⁿ_{A₁}(M₁,M₁) ⊕ Extⁿ_{A₂}(M₂,M₂) for n ≥ 1. If both pairs are pure-boundary, then I_T(Z,Z) = k[−1]: the glued pair is not pure-boundary. Also Ext¹_T(Z,T) ≠ 0.

In words: ordinary Ext sees the wedge X₁ ∨ X₂, singular maps see the disjoint union X₁ ⊔ X₂. This is the effect already noted for S⁰ in ARC-Q01 item 1, now for every pair.

**Corollary 6 (wedge at a point of infinite grade).** Let Δ be an algebra with a module T₀ such that

    RHom_Δ(T₀,T₀) = k      and      RHom_Δ(T₀,Δ) = 0.

Let Mᵢ be any Aᵢ-modules with idempotents eᵢ such that dim eᵢMᵢ = 1 (i = 1, 2). Glue A₁⊗Δ and A₂⊗Δ to A₀ = Δ along Φᵢ(U) = (eᵢ⊗1)U and put Z = (M₁⊗T₀, M₂⊗T₀, T₀; 1, 1). Then

    RHom_T(Z,T) = 0,      I_T(Z,Z) = 0,      E_T(Z,Z) ≃ S_T(Z,Z),
    Ext*_T(Z,Z) ≅ Ext*_{A₁}(M₁,M₁) ×_k Ext*_{A₂}(M₂,M₂)        as graded rings.

So Z is a pure-boundary wedge of infinite grade, with no condition on M₁, M₂. It is not projective. It is an ARC witness if and only if M₁ and M₂ have no positive self-extensions. T has dimension (dim A₁ + dim A₂ + 1 + dim e₁A₁ + dim e₂A₂)·dim Δ.

Such (Δ,T₀) exist over every field of characteristic zero: the five- and six-vertex algebras of claim 3 with their one-dimensional simple modules.

**Proposition 7 (the base point of a pure-boundary wedge is a Type II point).** Let Z be cartesian with I₁(U₁,U₁) = 0, I₂(U₂,U₂) = 0 and I_T(Z,Z) = 0. Then I₀(M₀,M₀) = 0. If moreover RHom_{A₀}(M₀,M₀) = k, then M₀ is not perfect and S₀(M₀,M₀) = k. If also Ext^{>d}_{A₀}(M₀,A₀) = 0, then Ω^d M₀ is a nonprojective A₀-module with

    Ext^{>0}_{A₀}(Ω^d M₀, Ω^d M₀ ⊕ A₀) = 0

and stable endomorphism ring k, with no Tate cohomology outside degree zero.

So this construction cannot produce a pure-boundary wedge of pure-boundary pairs from nothing: the gluing locus must already carry a Type II witness. Corollary 6 is the converse.

**Remark 8 (mapping cones and suspension).** Let (A₂,U₂) be a pair over (A₀,M₀) with RHom_{A₂}(U₂,U₂) = k. Then by Corollary 2

    E_T(Z,Z) ≃ fib( E₁(U₁,U₁) → E₀(M₀,M₀)/k ),

the ordinary cochains of the mapping cone of the map of pairs (A₀,M₀) → (A₁,U₁). Such a second leg always exists for ordinary Ext: the one-point extension A₀[M₀] with its projective module P_ω and restriction to A₀; it satisfies (H1) but not (H2), unless M₀ is perfect. The same formula for singular maps needs a leg with (H2) and S₂(U₂,U₂) = k, I₂(U₂,U₂) = 0, that is a pure-boundary contraction of (A₀,M₀) in the sense of [ARC-Q03](../QUESTIONS.md#arc-q03) item 1. Two such legs give the suspension. So mapping cones and suspensions on both sides reduce to that question. This remark is a reduction, not a construction.

## 3. Proofs

**Functors.** For i = 1, 2 let iᵢ: mod Aᵢ → mod T send U to the module with U at vertex i, ΦᵢU at vertex 0 and structure map the identity. Let j: mod A₀ → mod T send V to the module V at vertex 0. Let resᵢ(Z) = eᵢZ = Uᵢ for i = 0, 1, 2.

- iᵢ is exact by (H1) and left adjoint to resᵢ. j is exact and left adjoint to res₀.
- iᵢ(Aᵢ) = Teᵢ and j(A₀) = Te₀. So iᵢ and j preserve projectives, and RHom_T(iᵢU,Z′) = RHom_{Aᵢ}(U,Uᵢ′), RHom_T(jV,Z′) = RHom_{A₀}(V,U₀′).
- res₁, res₂ preserve perfect complexes. res₀(Teᵢ) = Wᵢ and res₀(Te₀) = A₀, so res₀ preserves perfect complexes by (H2).

**The standard sequence.** For every T-module Z there is an exact sequence

    0 → j(Φ₁U₁ ⊕ Φ₂U₂) → i₁(U₁) ⊕ i₂(U₂) ⊕ j(U₀) → Z → 0.

The second map is the identity at vertices 1, 2 and (α₁,α₂,1) at vertex 0. Its kernel at vertex 0 is {(x₁,x₂,−α₁x₁−α₂x₂)}.

**Proof of Theorem 1.** F = E. Apply RHom_T(−,Z′) to the standard sequence and use the adjunctions. The component from f₁ ∈ RHom_{A₁}(U₁,U₁′) is found as follows: f₁ corresponds to the map i₁U₁ → Z′ equal to f₁ at vertex 1 and α₁′Φ₁(f₁) at vertex 0, and restricting to jΦ₁U₁ gives α₁′Φ₁(f₁). The component from f₀ is −f₀αᵢ.

F = I. The functor I_T(−,Z′) is exact, so it suffices to compute it on iᵢU and jV.

- RHom_T(iᵢU,T) = RHom_{Aᵢ}(U,eᵢT) as right T-modules. Here eᵢT = Aᵢ, and T acts on it through the algebra map T → eᵢTeᵢ = Aᵢ (it is an algebra map because eᵢT(1−eᵢ) = 0). eᵢT is a projective right T-module and eᵢT⊗_T Z′ = Uᵢ′. So I_T(iᵢU,Z′) = RHom_{Aᵢ}(U,Aᵢ)⊗ᴸ_{Aᵢ}(eᵢT⊗_T Z′) = Iᵢ(U,Uᵢ′).
- RHom_T(jV,T) = RHom_{A₀}(V,e₀T). As a left A₀-module e₀T = W₁⊕W₂⊕A₀ is perfect by (H2), so RHom_{A₀}(V,e₀T) = RHom_{A₀}(V,A₀)⊗ᴸ_{A₀}e₀T. e₀T is a projective right T-module and e₀T⊗_T Z′ = U₀′. So I_T(jV,Z′) = I₀(V,U₀′).

Both identifications are compatible with evaluation into E, by naturality of evaluation under an adjunction. So ev is a map from the I-triangle to the E-triangle, and the cones give the S-triangle.

Singular Hom. iᵢ, j and all resᵢ are exact and preserve perfect complexes. So the adjunctions descend to the singularity categories (Orlov, Triangulated categories of singularities and D-branes in Landau–Ginzburg models, Lemma 1.2; cited from memory). Apply Hom_{D_sg(T)}(−,Z′[n]) to the triangle of the standard sequence. ∎

**Proof of Corollary 2.** In the triangle of Theorem 1 the component F₀(U₀,U₀′) → F₀(ΦᵢUᵢ,U₀′) is induced by j(αᵢ), with a sign. It is an isomorphism when αᵢ is. A fibre of a map X⊕Y → C⊕C′ whose component Y → C is an isomorphism is the fibre of a map X → C′; here X = F₁⊕F₂, Y = F₀(U₀,U₀′) and C′ = F₀(Φ₂U₂,U₀′) ≅ F₀(M₀,U₀′). For F = E the resulting map is ψ₁ − ψ₂ by the formula in Theorem 1. For singular Hom the same computation holds in D_sg, because Φᵢ, the adjunctions and the standard triangle all descend.

Part 1. The maps to Ext*_{Aᵢ} are induced by the functors resᵢ, and ψᵢ is induced by Φᵢ and conjugation; these are ring homomorphisms. Let x, x′ be in the kernel of the map to the product. Then x = δ(y) for the connecting map δ and some y in Ext^{*−1}_{A₀}(M₀,M₀). The triangle is natural in Z′, so x′·δ(y) = δ(res₀(x′)·y). And res₀(x′) = ψ₁(res₁x′) = 0. Part 2 is the same in D_sg. ∎

**Proof of Corollary 3.** As a left module T = i₁(A₁) ⊕ i₂(A₂) ⊕ j(A₀). Apply Corollary 2 with F = E to each summand. For Z′ = i₁(A₁) = (A₁,0,W₁;1,0) the fibre is that of RHom_{A₁}(U₁,A₁) → RHom_{A₀}(M₀,W₁), f ↦ Φ₁(f)α₁⁻¹. For Z′ = j(A₀) = (0,0,A₀) it is the fibre of 0 → RHom_{A₀}(M₀,A₀). By (H2), RHom_{A₀}(M₀,Wᵢ) = RHom_{A₀}(M₀,A₀)⊗ᴸ_{A₀}Wᵢ; this gives parts 1 and 3. ∎

**Proof of Corollary 4.** Part 1: in Theorem 1 for F = I the first two summands of the middle term vanish, and the map I₀(M₀,M₀) → I₀(Φ₁U₁,M₀)⊕I₀(Φ₂U₂,M₀) is an isomorphism onto each summand. Its fibre is I₀(M₀,M₀)[−1].

Part 2: Ext^{>0}_T(Ω^d Z,T) = Ext^{>d}_T(Z,T) = 0. For a module N with no positive Ext into the algebra, Extⁿ(N,N) = Hom_{D_sg}(N,N[n]) for n > 0 (the standard comparison used in claims 6 and 57). Ω^d Z ≅ Z[−d] in D_sg(T). Now use Corollary 2 for singular Hom. ∎

**Proof of Corollary 5.** E₀(k,k) = k, I₀(k,k) = k and S₀ = 0. The map ψ₁ − ψ₂: End(M₁)⊕End(M₂) → k is surjective, and the target is zero in other degrees. Corollary 2 gives the three formulas. By Corollary 3(2), Ext¹_T(Z,T) contains Hom_k(k,k). ∎

**Proof of Corollary 6.** For finite modules over finite-dimensional algebras, RHom_{A⊗Δ}(M⊗N, M′⊗N′) = RHom_A(M,M′)⊗RHom_Δ(N,N′): take the tensor product of resolutions by finitely generated projectives. Hence RHom_{Aᵢ⊗Δ}(Mᵢ⊗T₀, Aᵢ⊗Δ) = 0, so Iᵢ = 0 for the two legs, and Eᵢ = RHom_{Aᵢ}(Mᵢ,Mᵢ). At the base, I₀(T₀,T₀) = 0 and E₀ = k. (H1) and (H2) hold with Wᵢ = eᵢAᵢ⊗Δ. Corollary 3(3) gives RHom_T(Z,T) = 0, hence I_T(Z,Z) = 0 and E_T ≃ S_T. The ring is computed as in Corollary 5; ψᵢ is restriction to eᵢMᵢ in degree zero. Z is not projective because RHom_T(Z,T) = 0 and Z ≠ 0. ∎

**Proof of Proposition 7.** By Corollary 4(1), I₀(M₀,M₀) = I_T(Z,Z)[1] = 0. Then S₀(M₀,M₀) = E₀(M₀,M₀) = k ≠ 0, so M₀ is not perfect. With bounded dual, Hom_{D_sg(A₀)}(M₀,M₀[n]) = Hⁿ S₀, and the last statement follows as in Corollary 4(2). ∎

## 4. What this says about the dictionary

| Operation | Algebra | Ordinary Ext | Singular maps | Interior |
|---|---|---|---|---|
| glue at a perfect point | Corollary 5 | wedge | disjoint union | k[−1] appears |
| glue at a point of infinite grade | Corollary 6 | wedge | wedge | stays zero |
| glue along any (A₀,M₀) | Corollary 2 | fibre product | fibre product | fibre product |
| mapping torus (claim 74) | one leg, two maps | fibre of θ−1 | fibre of θ−1 | fibre of θ−1 |
| mapping cone, suspension | Remark 8 | available | needs a pure-boundary contraction | — |

The three theories E, I, S each satisfy Mayer–Vietoris with their own value at the gluing locus. A wedge needs the value k at the base point. For ordinary Ext the module k over k has it. For singular maps only a Type II point has it. This is why the wedge is cheap on one side and as hard as a Type II witness on the other.

Euler characteristics agree with this. A wedge of two pairs with χ = 0 has χ = −1. Over a graded-smooth algebra finite Tate cohomology has χ = 0 (Corollary 4.1 of [the recurrence note](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md)). So a pure-boundary wedge of two odd spheres cannot live over a graded-smooth algebra, and Corollary 6 produces it only over algebras containing a Type II seed.

## 5. Machine checks

[Computation record](../../../results/auslander-reiten-counterexample/pushout-mayer-vietoris.md). Exact arithmetic over ℚ with QPA.

The input pair is the circle pair (C_q, Z_q): C_q is the mapping torus of ℚ[a]/(a²) for a ↦ qa, of dimension 8, and Z_q = (ℚ,ℚ,1,1). For q = 2 it is pure-boundary with Ext and singular Hom of dimension 1, 1 in degrees 0, 1 (claim 74). Two copies are glued along U ↦ e_u U.

| Case | Base A₀ | dim T | Predicted and computed Ext⁰…⁶(Z,Z) | singular Hom, degrees −2…3 | Ext⁰…⁶(Z,T) |
|---|---|---:|---|---|---|
| q = 2 | ℚ | 21 | 1,2,0,0,0,0,0 | 0,0,2,2,0,0 | 0,9,0,0,0,0,0 |
| q = 1 | ℚ | 21 | 1,4,4,4,4,4,4 | not computed | 0,9,0,0,0,0,0 |
| q = 2 | ℚ[a]/(a²) | 22 | 1,2,1,1,1,1,1 | 1,1,2,2,1,1 | 0,7,0,0,0,0,0 |

Row 1 is Corollary 5: the figure eight on Ext, two disjoint circles on singular Hom. Row 3 glues over the non-perfect point (ℚ[a]/(a²), ℚ), whose singular self-maps have dimension 1 in every degree; the maps from the two circles are bijective in degree 0 and zero in degree 1, and Corollary 2 gives the listed values. The last column is Corollary 3: 9 = 4 + 4 + 1 and 7 = 3 + 3 + 1, from RHom(Z_q,C_q) = ℚ²[−1].

All values were predicted before the run and the script exits with an error on a mismatch.
