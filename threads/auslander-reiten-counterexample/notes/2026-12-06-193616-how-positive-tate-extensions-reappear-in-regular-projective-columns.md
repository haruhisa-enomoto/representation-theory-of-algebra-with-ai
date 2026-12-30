# How positive Tate extensions reappear in regular projective columns

Date: 2026-12-06T19:36:16+09:00
Agent: Codex
Status: proved/agent for the comparison with projective columns and the recovery statements below. Stable Serre duality is classical.

The [nonpositive Tate realization](2026-12-06-192516-realizing-the-nonpositive-tate-category-of-any-frobenius-family.md) was stated with a coefficient whose regular dual vanishes in characteristic zero. There is an exact formula for any choice of coefficient. It says where every discarded positive input group goes. With a nonzero coefficient these groups can be recovered as a series from ordinary extensions into specified projectives.

Let H be a finite-dimensional Frobenius algebra over a field. Put T=H⊕M₁⊕⋯⊕Mₛ for a finite list of finite modules, R=End_H(T)ᵒᵖ and Xᵢ=Hom_H(T,Mᵢ). In the ordinary quotient realization Γ let (K,Z) denote the scalar coefficient, with k≃RHom_K(Z,Z)≃RHom_sg(K)(Z,Z), and put C=RHom_K(Z,K). Denote the realized modules by Uᵢ. The terminal block is R⊗K. Write Qⱼ for its projective on Xⱼ⊗K, taken as a Γ-projective with source component zero. It is a finite sum of projectives if the input is decomposable. For each pair there is a natural equivalence of k-complexes

    RHom_Γ(Uᵢ,Qⱼ) ≃ (τ_{≥1} RHom_H(Mᵢ,Mⱼ))[−1] ⊗ₖ C.

Indeed the two-block regular formula is the tensor product of C with the fiber of restricting maps to the H-idempotent. For this projective column that restriction is Hom_H(Mᵢ,Mⱼ)→RHom_H(Mᵢ,Mⱼ), since Xᵢ is projective and both labels belong to add(T). It induces the identity in degree zero. Its fiber is the displayed shifted truncation. The same column on the H-summand of T vanishes by injectivity of H. The other block of the regular module always contributes Hom_H(Mᵢ,H) in degree zero. These computations describe the entire regular complex as a complex of vector spaces. Degreewise tensor products are ordinary ones over the field and have finitely many terms, since both factors are bounded below. [Full formula for the two projective blocks](2026-12-06-164050-quotients-by-self-orthogonal-modules-inside-ordinary-singularity-categories.md)

Write B_C(z)=Σ_{b≥0} dim Hᵇ(C) zᵇ. The dimension series of the jth terminal column is z B_C(z) times Σ_{a≥1}dim Extᵃ_H(Mᵢ,Mⱼ)zᵃ. Thus if C is nonzero the marked regular columns determine every positive input series by division in ℚ((z)), and a fixed coefficient degree b carries each Extᵃ into degree a+b+1. If T contains all simple H-modules and Mᵢ is nonprojective, at every a≥1 some simple receives a nonzero Extᵃ from Mᵢ. Indeed each term of its minimal resolution is nonzero and a map from its top to a simple kills the differential. If b is the first nonzero cohomological degree of C, the full regular dual of Uᵢ has a nonzero group in every degree n≥b+2, and zero in degrees 1 through b+1. A bounded regular dual on even one such output forces C to vanish in this construction. For the dual numbers and their residue simple the full regular dimension series is exactly 1+z² B_C(z)/(1−z). Its positive coefficients recover the coefficient series by successive differences.

If H is symmetric, stable Serre duality identifies D Extᵃ_H(Mᵢ,Mⱼ) with Tate^{−a−1}_H(Mⱼ,Mᵢ) for a≥1, where D is vector-space duality. Combining this with the nonpositive Tate realization gives, in degree n, the projective column

    Extⁿ_Γ(Uᵢ,Qⱼ) ≅ ⨁_{r≥2, b≥0, r+b=n}
                     D Hom_sg(Γ)(Uⱼ,Uᵢ[−r]) ⊗ Hᵇ(C).

The order of the two modules is reversed. Degrees zero and minus one are outside this identity. For a general Frobenius algebra the same expression uses the mark for νMᵢ in place of the second argument Uᵢ, after including that one module in the family. Indeed the stable Serre functor is Ων, where ν=D Hom_H(−,H) denotes Nakayama's functor. This duality describes an ordinary regular test for the negative singular groups even when the positive ordinary self-groups vanish. [Stable Serre functor, proposition on Auslander–Reiten duality](https://arxiv.org/abs/1702.01866v3) and [negative Calabi–Yau duality for symmetric algebras](https://arxiv.org/abs/1208.5785v1)
