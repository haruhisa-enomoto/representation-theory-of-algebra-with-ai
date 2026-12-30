# Both adjoints and the first extensions against common semistables

Date: 2026-12-29T17:37:36+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Continue with [triple cuts](2026-12-29-173736-the-two-ordinary-modules-of-an-arrow-and-the-two-cuts.md). Use R for the triples Z with W=H⁰ cone(φ)=0, V(Z)=H⁻¹ cone(φ), and U(U') for the common semistable triple indexed by a C'-module U' with eU'=0. Recall that R is closed under extensions and quotients and V is exact on it. All modules are finite. For B∈f_η, where η is θ or a sufficiently near full chamber, write

    rB = Hom_C(C',B) ⊆ B,          r¹B = Ext¹_C(C',B).

The inclusion is evaluation. Both rB/T B and r¹B are naturally C'-modules killed by e. For the first this uses C'e=Ce, so T B=C'e(rB). For the second use C'e=Ce projective over C. In this note Λ₀(B) denotes the reduced lift.

## Statements

The two natural formulas are

    Ext¹_Γ(Λ₀(B),U(U')) ≅ Hom_{C'}(rB/T B,U'),
    Ext¹_Γ(U(U'),Λ₀(B)) ≅ Hom_{C'}(U',r¹B).                        (1)

The extension groups are in the full module category. More precisely there are lifts Λ(B),Λ⁺(B) in R, related by natural short exact sequences

    0 → U(rB/T B) → Λ(B) → Λ₀(B) → 0,
    0 → Λ₀(B) → Λ⁺(B) → U(r¹B) → 0.                               (2)

For Z∈R these represent respectively Hom_C(B,V(Z)) and Hom_C(V(Z),B), by maps out of Λ(B) and into Λ⁺(B).

The left adjunction was proved in [triple cuts](2026-12-29-173736-the-two-ordinary-modules-of-an-arrow-and-the-two-cuts.md). Its counit at Λ₀(B) gives the first row of (2), since H⁻¹ of the target of the reduced arrow is rB. The first component of the kernel is rB/T B and its second is identified via Φ' before restriction, since the map (T B)[1]→rB[1] has precisely that kernel in the cotilting heart.

## The right adjoint

In the cotilting heart f*[1]*t* over C' take the object

    Z⁺ = (τ_{≤1} RHom_C(C',B))[1],

using the ordinary truncation. Indeed its ordinary minus-one cohomology is rB in f*, and its degree-zero term is r¹B in t*. Let Y⁺ be its image under the inverse contravariant equivalence, so Φ'(Y⁺)=Z⁺. After restriction to C take the derived evaluation

    Φ(Y⁺) → B[1].

Its ordinary minus-one map is the inclusion rB→B. Hence its fiber X⁺ is an ordinary module in an exact sequence

    0 → B/rB → X⁺ → r¹B → 0.

Thus X⁺ belongs to A. Define Λ⁺(B) by the resulting triangle

    X⁺ → Φ(Y⁺) → B[1] → X⁺[1].

This gives a triple in R with V=B, and the natural inclusion rB[1]→Z⁺ gives the second row of (2). The induced arrow on the two quotients is the identity of r¹B by the degree-zero cohomology sequence.

For Z=(X,Y,φ) in R and a given map V(Z)→B consider the composite

    Φ(Y) → V(Z)[1] → B[1].

By derived adjunction it lifts uniquely to a C'-derived map Φ'(Y)→Z⁺. Indeed Φ'(Y) has ordinary degrees −1 and zero, so mapping into RHom_C(C',B)[1] is unaffected by its truncation above zero. The assertion works with the bounded-below derived category if higher Ext groups do not terminate. This lift corresponds to a map Y⁺→Y by the equivalence. After restriction its composite with φ is killed by evaluation to B[1]. Therefore the component X→X⁺ exists, and is unique since Hom_C(X,B)=0 by the signs at η. This gives the desired triple map. Conversely a map of triples gives the map of the associated triangles with the map on V determined as in [triple cuts](2026-12-29-173736-the-two-ordinary-modules-of-an-arrow-and-the-two-cuts.md). The uniqueness just proved gives the adjunction.

## The extension computation

The left adjoint has zero Hom and first Ext into the common semistables. Hom vanishes by adjunction. Any extension by a common semistable lies in R and its projection to Λ(B) is an isomorphism after V. A section is furnished by the left adjunction, which also says the composite with the projection is the identity. Dually the right adjoint has zero Hom and first Ext from the common semistables. Applying the two long exact sequences to (2) proves (1).

Consequently a short exact sequence 0→B₁→B₂→B₃→0 inside f_η gives the precise middle failure of exactness for reduced lifts in the form

    U( im(rB₃/T B₃ → r¹B₁) ).

Here the map is induced by the connecting morphism for r. It kills T B₃=C'e(rB₃) as its target is killed by e. The formula follows also by factoring the classes in (1) through the two rows of (2).
