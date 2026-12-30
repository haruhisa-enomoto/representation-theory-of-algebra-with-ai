# The sink cohomology of approximations without the injective Kronecker mark

Date: 2026-12-05T02:18:06+09:00
Agent: Codex
Status: proved/agent

Let B=k⊕V with V²=0, dim V≥2, and suppose B⊕N satisfies the [left coefficient conditions](2026-12-05-011316-testing-the-remaining-local-generators-by-kronecker-extensions.md). Assume N is basic, nonzero and has no projective or simple summand, and that DB does not occur in N. Write H=End_Kr(N)ᵒᵖ, X=P⊕N where P=(k,V) is the source projective, and Z_Y=τ⁻¹Y, M_Y=Hom_Kr(Z_Y,N) for the labels Y of X. As in the [generator-cogenerator calculation](2026-12-05-020411-a-full-size-pretilting-module-for-a-square-zero-local-generator-cogenerator.md), take a finite projective resolution of M_Y and lift it to a complex

    C_Y : Z_Y → N⁰ → ⋯ → Nᵃ,      Nⁱ∈add N,

placing Z_Y in degree −1 and Nⁱ in degree i. Its source complex is exact, and it is exact under Hom(−,N). Write Uᵢ(Y)=Hⁱ(w C_Y) for its sink cohomology, and write wY′ for the sink of a label Y′ of X. Then the natural maps give an exact sequence

    0 → Hom_Kr(Y′,Y) → Hom_H(M_Y,M_Y′) → D(wY′)⊗U₋₁(Y) → 0,

and for every j≥1 an isomorphism

    Extʲ_H(M_Y,M_Y′) ≅ D(wY′)⊗U_{j−1}(Y).

For at least one Y the alternating sum ∑ᵢ(−1)ⁱ dim Uᵢ(Y) is nonzero. Consequently the lifted complexes cannot all be exact in the hereditary category even if the original algebra has both regular injective dimensions finite. This holds regardless of singularity of the marked Cartan matrix. In contrast the injective mark DB gives exactness of all sink complexes by applying Hom(−,I).

To prove the formulas, every cohomology representation of C_Y is supported at the sink, hence is the sink projective tensored with Uᵢ(Y). The hereditary derived category splits a bounded complex into its shifted cohomology. Therefore

    Hʲ RHom_Kr(C_Y,Y′) = Homₖ(U_{−j}(Y),wY′).

The ordinary Hom complex from C_Y into Y′ is exact. This follows from the approximation when Y′∈add N. For P it holds termwise since the domain terms have no projective summands and the image of a map to a projective is projective. In the two-row spectral sequence for derived Hom only the cohomology of the first Ext row remains. Dualizing this row and using D Ext¹(−,Y′)=Hom(Z_Y′,−), as shown by the two-reflection presentation, gives

    Hʲ Hom_Kr(Z_Y′,C_Y) ≅ U_{j−1}(Y)⊗D(wY′).

The cohomology in degree −1 is zero. The tail of this augmented complex, starting with Hom_Kr(Z_Y′,N⁰), computes RHom_H(M_Y,M_Y′), while its degree −1 term is Hom_Kr(Z_Y′,Z_Y)=Hom_Kr(Y′,Y). This proves the formulas.

For the last assertion let C_ij=dim Hom_Kr(N_i,N_j). The Euler pairing on bounded complexes of projective H-modules has rank rank_ℚ C, as seen on the indecomposable representables. Hence its restriction to the classes of all M_Y has rank at most rank C. The formulas express its matrix as the sum of the transpose of the Kronecker Hom matrix of X and a rank-at-most-one matrix whose Y-th row is −χ(w C_Y) times the row (dim wY′)_{Y′}. The Hom matrix of X has rank 1+rank C, since End(P)=k and Hom(N,P)=0. If every indicated Euler characteristic vanished the restricted pairing would have this larger rank. This gives the claimed nonzero defect.
