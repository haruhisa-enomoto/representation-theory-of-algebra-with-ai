# Simultaneous strict stage signs after retaining all common semistables

Date: 2026-12-29T17:37:36+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Use the finite category A_S and algebra H'_S of [triple gluing](2026-12-29-173736-retaining-the-common-semistables-at-a-stage.md). In this note S is any sufficiently late genuine stage of the minimum model, C⊆S⊆F. Our Γ-modules are right modules. Use the algebra acting on the left

    Γ₀=Γ^op,      R_S=q H'_S q,        ρ_S : Γ₀ → R_S,

where q selects the Γ-component of A_S. Recall that q is full. Write t',f' for the **strict** classes at ψ(θ), and use an overline for weak classes. The main assertion is

    R_S / im ρ_S ∈ t' on the left,        D(R_S / im ρ_S) ∈ f'.    (1)

Thus both choices of assigning the common semistables to one side give both signs simultaneously. The maps need not be asserted injective in proving this. We explain below how to pass to injections keeping the ranks and signs.

## A strengthening of the right adjunction

For **every** triple P, define T_P=cone(φ_P)[−1], with ordinary cohomology V(P), W(P) in degrees zero and one. For B∈f_η, η either θ or any sufficiently near full chamber, there is an isomorphism

    Hom_Γ(P,Λ⁺(B)) ≅ Hom_{D(C)}(T_P,B).                            (2)

Here we only need naturality in B and use a choice of triangle for each P. The construction of [triple extensions](2026-12-29-173736-adjoints-and-first-extensions-with-the-common-semistables.md) still works. A map T_P[1]→B[1] gives by composition Φ(Y_P)→B[1], hence the unique corresponding map to the truncated coinduction over C'. The lift of the remaining component X_P→X⁺ exists by the triangle and is unique since Hom_C(X_P,B)=0. In reverse a square of the first two arrows yields a map of triangles, with last map unique also by Hom_C(X_P,B)=0, since any difference factors through X_P[1]. These procedures are inverse.

Put J=ker(S⊗_C−). All W(P) belong to J for S sufficiently late. Indeed they are quotients of sums of a single fixed member of t, namely Ext¹_L(DL,I), by [triple cuts](2026-12-29-173736-the-two-ordinary-modules-of-an-arrow-and-the-two-cuts.md), and each fixed member belongs to J eventually. Consequently for every inclusion

    B₀⊆B∈f,       B₀ admitting S,

the map Λ⁺(B₀)→Λ⁺(B) is a monomorphism of Γ-modules. By the quotient lemma of the stage-filtration note, B/B₀ belongs to J^⊥. Now the kernel on (2) is a quotient of

    Hom_{D(C)}(T_P[1], B/B₀) = Hom_C(W(P), B/B₀) = 0.

On the other side Λ preserves epimorphisms between any modules on which it is defined. Indeed ordinary epimorphisms induce epimorphisms on both the T-radical Ce(−) and its quotient, and an injection after applying Q=Hom_C(−,I) on those radicals.

## The left sign

Write P for the left regular Γ₀-module, and P_S for the object of A_S representing Hom(P,−) on the Γ-component. Its Γ-component is R_S, with universal map u:P→P_S given by ρ_S. We suppress the projection to the Γ-component on maps below. Thus for any Z∈A_S restriction along u identifies

    Hom_{A_S}(P_S,Z) ≅ Hom_Γ(P,Z).                                 (3)

Suppose a map a:P_S→Z in mod Γ has weakly negative target and satisfies a u=0. We can replace Z by its image, still weakly negative. Then Z∈R by quotient closure, and V(Z)∈f. The image B₀ of

    V(a):V(P_S)→V(Z)

admits S, and the surjection V(P_S)→B₀ is S-linear by the f-quotient test for a genuine stage. By adjunction it gives a map b:P_S→Λ⁺(B₀) in A_S. Composing with Λ⁺(B₀)→Λ⁺(VZ) gives a followed by Z→Λ⁺(VZ), by the right adjunction on R. The displayed monomorphism just proved shows b u=0, hence b=0 by (3). Therefore V(a)=0.

A map between members of R with zero V factors through a common semistable in this situation. Indeed a has been made epic, and its ordinary V-image is zero. The six-term sequence gives V(Z)⊆W(ker a), in fact equality since W(P_S)=0. As the latter belongs to t and V(Z)∈f, this forces V(Z)=0. Thus Z belongs to U. The map a itself is now a map in A_S, and a=0 by (3). This proves the first assertion of (1) by orthogonality.

## The right sign

Dually write J_S for the object corepresenting the test into DP, where DP now denotes the injective cogenerator dual to the right regular Γ₀-module. Its Γ-component is D R_S, with map v:J_S→DP dual to ρ_S. Postcomposition with v gives a bijection on maps to J_S in A_S.

Suppose a:Z→J_S in mod Γ has weakly positive source and v a=0. Replace Z by its image, still weakly positive. Thus Z belongs to R with V(Z)∈t. By the dual t-submodule test the image B₀ of V(a) is an S-submodule of V(J_S). In particular V(Z)→B₀ is an epimorphism and Λ(VZ)→Λ(B₀) is epic as just proved. The map

    Λ(B₀) → J_S

given in A_S by the inclusion on V, after precomposition with this epimorphism, agrees with Λ(VZ)→Z→J_S by adjunction. Thus its composite with v vanishes. Consequently the map from Λ(B₀) is zero by corepresentability, so V(a)=0. Since a is monic and V is left exact, V(Z)=0. Hence Z belongs to U and a itself is zero by corepresentability. This proves the other assertion of (1).

## Injective transitions after dividing by stable kernels

Use an increasing cofinal chain of sufficiently late stages S. Let

    R_∞ = colim R_S,       R̄_S = im(R_S→R_∞),       Γ̄₀ = im(Γ₀→R_∞).

The kernel of R_S→R_∞ is contained in the radical. Indeed each U-simple still acts as the same object at every later stage. For the other simples use G(S)⊆G(T) in A_S on restriction from each T⊇S, since G preserves monomorphisms. The object G(S) has every G(B₀) as a composition factor, as is seen by applying the exact functor V and using the regular S-module. Thus no simple S-type disappears. The kernel claim follows, or directly use the action of the kernel on G(S) and all U-simples.

The inclusions Γ̄₀⊆R̄_S now have (1) by quotient closure and submodule closure, and

    rank R̄_S = rank C + rank U = rank Γ₀.

For the equality on the right use the common perpendicular rank formula. All the R̄_S-simples are the old U-simples or reduced lifts of S-simples. Their Γ-classes form an integral basis. Indeed the classes of U-simples are an integral direct summand since on the second component they are obtained from a subset of the ordinary C'-simple classes by the integral cotilting equivalence and duality, and the quotient is identified with the composition lattice of C by

    [Z] ↦ [V(Z)]−[W(Z)].

This map is additive by (2) of [triple cuts](2026-12-29-173736-the-two-ordinary-modules-of-an-arrow-and-the-two-cuts.md), kills U, and is onto since it gives the classes of the S-simples on the corresponding lifts. The latter are an integral basis over C by the genuine stage theorem. The rank identity gives the assertion. In particular Γ̄₀ has the same rank as Γ₀ and the restriction maps on all these composition lattices are integral isomorphisms.

For either choice of strict or weak positive class, each R̄_S-simple restricts to a label at that choice. For the lifts this is the long-label assertion in [triple cuts](2026-12-29-173736-the-two-ordinary-modules-of-an-arrow-and-the-two-cuts.md). A U-simple is a negative label at the strict choice and a positive label at the weak choice, by semistability and simplicity in U.

References for the stage facts are the two faces theorem (2026-12-16-133602), the genuine-stage test in Claim 95, and the quotient lemma (2026-12-29-124702, Filtrations at every stage).
