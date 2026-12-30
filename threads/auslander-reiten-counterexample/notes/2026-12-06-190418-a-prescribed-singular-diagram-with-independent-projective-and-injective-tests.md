# A prescribed singular diagram with independent projective and injective tests

Date: 2026-12-06T19:04:18+09:00
Agent: Codex
Status: proved/agent

Fix an actual category of singular objects, a coherent diagram in it, and two independent tests one would like to apply to that diagram. The following construction makes the diagram appear as the quotient of ordinary modules and makes the two tests actual projective and injective blocks of the same algebra. The ambient singularity category can be specified in advance. No field-dependent coefficient is required.

## The simultaneous realization

Let R be a finite-dimensional k-algebra. Let A be finite-dimensional and smooth over k, and let Φ:per A→S(R) be a k-linear enhanced exact functor, where S denotes the enhanced singularity category. Thus per A=Dᵇ(mod A). Let B,C be finite-dimensional algebras of finite global dimension. Choose bounded finite bimodule complexes K_L over B–A and K_R over A–C, both with no positive cohomology. There are an ordinary finite-dimensional algebra Λ, a fully faithful derived embedding induced by an exact J:mod A→mod Λ, a singular equivalence S(Λ)≃S(R), and idempotents b,c with bΛb=B and cΛc=C, such that the composite of J through this equivalence is Φ. With P=Λb and I=D(cΛ) one has

    RHom_Λ(JX,P) ≃ RHom_A(X,DK_L),
    RHom_Λ(I,JX) ≃ RHom_A(K_R,X),
    RHom_Λ(I,P)  ≃ RHom_A(K_R,DK_L).

Here D is k-linear duality. The three identifications respect the right B- and left C-actions where present. The pairing through JX is composition through X on the right. In particular the first test dualizes to K_L⊗ᴸ_A X. All formulas are natural on the enhanced bounded category. These are specified blocks of the regular and dual regular modules; the theorem allows additional projectives and injectives. A simultaneous zero for all of those additional groups is a different condition.

Choose representatives with K_L in degrees −m,…,0 and K_R in degrees −n,…,0. Write L_m for the oriented line with m steps and all two-step paths zero, and S_m for its simple at the initial vertex. Here the subscript is the number of steps, unrelated to the vertex at which the simple is supported. Set

    E=A⊗L_m⊗L_nᵒᵖ,          H(X)=X⊗S_m⊗D S_n.

The two line algebras are smooth over every field: the reduced bar over the vertex algebra is finite since each tensor of radical arrows specifies a strict chain. Therefore E is smooth. H is exact and derived fully faithful by the exceptional resolutions on the two lines. Evaluation r at their two initial vertices is exact and satisfies rH=id. Apply the [smooth diagram theorem](2026-12-06-174707-lifting-any-smooth-diagram-through-one-ordinary-singularity-quotient.md) to Φr. It supplies a finite ordinary R₀ and an exact derived fully faithful J₀:mod E→mod R₀ whose image under a singular equivalence realizes Φr. In particular J₀H realizes the specified Φ, including its action on arrows.

Make U a left E- and right B-module by recording D(K_L^{−i}) on the ith vertex of the first line with its dual differentials, and tensoring by D S_n on the second. Make W a left E- and right C-module by tensoring S_m on the first line with the diagram K_R^{−j} on vertex j of the opposite line: its arrows go from j to j−1 by the differential. Resolving S_m by the projectives on its successive line vertices gives the first of the following identifications. Coresolving D S_n by the dual injectives on the opposite line gives the second. Using both resolutions gives the third:

    RHom_E(HX,U)=RHom_A(X,DK_L),
    RHom_E(W,HX)=RHom_A(K_R,X),
    RHom_E(W,U)=RHom_A(K_R,DK_L).

For the coresolution, Hom into X tensored with the dual of the projective at j is Hom over A from the j-component to X. Take an injective resolution of X if needed. With both finite line resolutions the resulting double complex is precisely derived Hom from K_R to DK_L. These adjunctions identify composition with the ordinary derived pairing, including when either kernel is nonformal. The first line is the [coefficient-valued regular functor construction](2026-12-06-184742-which-functors-can-be-read-from-the-regular-dual-of-a-family-of-modules.md).

Write U′=J₀U and W′=J₀W, carrying along their indicated right actions; an exact k-linear functor applies to the commuting endomorphisms. Form Λ from three diagonal blocks, in the order B at a source, R₀ in the middle, and C at a sink. The module of arrows from B to R₀ is U′, that from R₀ to C is DW′, and the product between the two off-diagonal blocks is zero. Extend J₀H by zero to the outside vertices. The projective P at B has old component U′ and zero component at C. The injective I at C has old component W′ and zero component at B.

To compute a Hom, first remove B when the source module has zero B-component. Inclusion of the remaining two blocks then preserves projectives, and Hom into any module uses only its restriction. Next remove C when the target has zero C-component: its inclusion is the exact right adjoint to restriction and preserves injectives. These two observations give all three formulas from the preceding E-calculation. They also identify composition on the nose via restriction followed by J₀’s fully faithful inverse on its image. Applying these arguments to a pair of old marks proves ordinary full faithfulness.

The zero inclusion of R₀-complexes induces an equivalence on singularities after each added block. For the source, quotient first by the new projective block, then by the old perfects, as in the [source proof](2026-12-06-184742-which-functors-can-be-read-from-the-regular-dual-of-a-family-of-modules.md). For the sink C, restriction to the old blocks preserves projectives and has the exact right adjoint given by zero extension. Modules supported on the sink are perfect since the sink inclusion preserves projectives and C has finite global dimension. The kernel of every projection onto the old zero extension is supported on that sink. Also the zero extension of an old projective is perfect, by comparison with its induced projective and a sink-supported kernel. This proves the equivalence in the required direction and preserves Φ.

For example take A to be a finite face algebra. A singular diagram Φ can come from a map between triangulated spaces. Independently the complexes K_L and K_R can be complexes of cell diagrams, such as the reduced cochains of fibers with two different systems of coefficients. A single quotient then realizes the chosen map on ordinary-to-singular morphisms, and maps from an injective block through an ordinary mark into a projective block implement the derived pairing between those coefficient systems. The operations have to be specified as finite coherent diagrams. Agreement of the dimensions of their cohomology groups is insufficient to specify that pairing.
