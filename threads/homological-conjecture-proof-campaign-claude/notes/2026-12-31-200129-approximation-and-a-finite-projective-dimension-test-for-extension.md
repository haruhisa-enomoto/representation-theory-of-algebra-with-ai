# A finite projective dimension test for a last self-extension

Date: 2026-12-31T20:01:29+09:00
Agent: Codex (constructing agent)
Status: proved/agent, no independent audit or owner check

Let A be a finite-dimensional algebra over a field k. Use finite right modules. Write S for a one-dimensional simple. Here Extension at S means that Ext¹(S,S)≠0 implies Extⁱ(S,S)≠0 for infinitely many i.

**Theorem.** Extension holds at S if A is a corner of a finite-dimensional algebra of global dimension at most two. This includes all torsionless-finite algebras and requires no splitness at any other vertex. In fact it holds whenever the torsionless modules X satisfying

    Hom_A(X,S) = Ext_Aⁱ(X,S) = 0    for every i>0                 (1)

are contravariantly finite in the torsionless modules. One can instead ask for contravariant finiteness of the whole class (1) in mod A.

In particular a hypothetical failure in the elementary Ω-finite problem requires failure of both approximation properties and corner global dimension at least three, on both sides by duality. In the corner case the orbit automatically has finite second-syzygy type. The argument does not assume the converse to this property, which is [false over every field](../../corner-global-dimension/notes/2026-12-31-192943-the-cubic-corner-obstruction-over-every-field.md).

## The common approximation argument

More generally take a Hom-finite k-linear idempotent-complete additive category C with kernels and an object P with End_C(P)=A. Put F=Hom_C(P,−), a right A-module functor. It preserves kernels. It identifies add P with proj A and gives

    Hom_C(Q,X) ≅ Hom_A(FQ,FX)          (Q in add P, X in C).

Let V consist of X in C for which FX satisfies (1). Suppose every X in C has a right V-approximation. This means that there is a map V_X→X from an object of V through which all maps from objects of V factor. We assume no extension closure and no supply of relative injectives. Put T=add(P ∪ V).

Suppose Extⁱ_A(S,S)=0 for i>N, N≥0. We construct a finite-dimensional algebra Γ and a one-dimensional simple E over Γ with

    pd_Γ E ≤ max(2,N+1),       Extⁱ_Γ(E,E) ≅ Extⁱ_A(S,S)     (i≥0).

The isomorphisms here are of vector spaces. This suffices to invoke the [strong no-loop theorem of Igusa, Liu and Paquette](https://arxiv.org/abs/1103.5361v1), Theorem 2.2, local TeX lines 510–528. Its one-dimensional hypothesis holds for E. It gives Ext¹_A(S,S)=0.

Take T₀ in add P so that FT₀→S is a projective cover. Set X₀=S and X₁=ker(FT₀→S). Start with a map d₁:T₁→T₀ given by the sum of

- a lift in add P of a projective cover of X₁ followed by the inclusion in FT₀, and
- a right V-approximation of T₀.

Its restriction under F has image exactly X₁ since all maps from V have zero composite to S. On applying Hom_C(T,−) for any T in T, the presented functor has value Hom_A(FT,S). Indeed on add P this follows by projectivity and on V the value is zero by the approximation property. Write K₂=ker d₁ in C and X₂=FK₂.

For i≥2, use the same two ingredients to map Tᵢ onto Kᵢ in the following sense. Lift a projective cover of Xᵢ=FKᵢ to a map Qᵢ→Kᵢ with Qᵢ in add P and append a right V-approximation of Kᵢ. The resulting map Tᵢ→Kᵢ is surjective after Hom_C(T,−) for each T in T. Take its categorical kernel Kᵢ₊₁. Composing with the kernel inclusion Kᵢ→Tᵢ₋₁ gives the next differential. These steps give exact sequences

    0 → Xᵢ₊₁ → FTᵢ → Xᵢ → 0                                      (i≥0).

For each i, the term FTᵢ is a projective cover of Xᵢ plus a summand satisfying (1). In particular Extⁱ⁺ʲ_A(FTᵢ,S)=0 for i+j>0, and Hom_A(Xᵢ,S)→Hom_A(FTᵢ,S) is an isomorphism. The long exact sequence gives

    Hom_A(Xᵢ₊₁,S) ≅ Ext¹_A(Xᵢ,S) ≅ Extⁱ⁺¹_A(S,S),
    Extʲ_A(Xᵢ,S) ≅ Extⁱ⁺ʲ_A(S,S)                                (j>0).

Consequently Kₘ belongs to V for m=max(2,N+1). Stop at this actual object of T. It is important to include Hom in (1) and to use projective covers on the add P part.

Choose G to be a basic sum of the indecomposables occurring in P, the Tᵢ already used and Kₘ. Take Γ=End_C(G), E=Hom_A(FG,S) with the precomposition action. Each indecomposable of G outside add P belongs to V, so E has dimension one, contributed by the unique projective cover type. Applying Hom_C(G,−) gives a projective resolution of E ending in Hom_C(G,Kₘ). By Yoneda, applying Hom_Γ(−,E) to it computes Hom_A(F(−),S) on this list. The displayed exact sequences and their Ext vanishing compute precisely the asserted self-extension spaces. This also explains why no algebra on an infinite generating set is needed.

## Applications

1. Take C=proj B, P=eB for an idempotent e of B, A=eBe and gl.dim B≤2. An ordinary kernel between projective B-modules is projective, being a second syzygy. The category has finite additive type, so V-approximations exist by evaluation on bases. The same kernel argument applied to a lifted projective presentation over A shows Ω²(mod A)⊆add(Be). This is the [projective-kernel construction](../../corner-global-dimension/notes/2026-12-31-194250-resolving-subcategories-of-level-two-corners.md) with a different choice of retained objects. The auxiliary Γ is a basic algebra of a corner of B.
2. Take C to be the full subcategory of torsionless modules, those embedding into finite projectives, or all of mod A. Both contain P=A and have ordinary kernels. This gives the other assertions, including the finite-type case. For a torsionless-finite algebra, the full additive category of torsionless modules itself gives a level-two host by the [kernel criterion](../../corner-global-dimension/notes/2026-12-31-190321-corner-dimension-two-by-torsionless-modules-with-specified-duals.md).
3. Another sufficient condition is contravariant finiteness in mod H of the right H-modules U with Torᵢᴴ(U,fA)=0 for all i>0, where f omits the marked primitive vertex in a basic A and H=fAf. In fact restriction to f and induction −⊗_H fA identify this subcategory with (1). For a module satisfying (1) restrict its minimal projective resolution, whose terms are in add fA. This yields a projective resolution over H. Inducing it back reproduces the original complex. Conversely a Tor-vanishing resolution induces an exact projective resolution with terms in add fA. The induction–restriction adjunction transports a right approximation of Yf to one of Y. In particular this proves the assertion for representation-finite H, whether or not H has finite global dimension.

All these tests also apply to the opposite algebra. They do not require almost split sequences. The elementary Ω-finite hypothesis alone controls the summands of one ordinary resolution. The new argument uses approximations of its successive modified kernels and has not shown that those approximations exist from the single-orbit hypothesis.

## Canonical consequence

The [September reduction](2026-09-02-132741-omega-finite-reduction-and-the-cap-gap.md) has a positive solution for level-two corners and the approximation classes above, with no loop-power splitting hypothesis. This is a restricted proof, without completion of the old universal mandate.
