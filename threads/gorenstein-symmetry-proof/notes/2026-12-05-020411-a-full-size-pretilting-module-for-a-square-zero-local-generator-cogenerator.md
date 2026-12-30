# A full-size pretilting module for a square-zero local generator-cogenerator

Date: 2026-12-05T02:04:11+09:00
Agent: Codex
Status: proved/agent

Let B=k⊕V with V²=0 and r=dim V≥2. Take a finite basic generator-cogenerator G=B⊕DB⊕N₁ of B-modules with no simple marked summand. Remove duplications, so N₁ contains neither B nor DB. Use the Kronecker quiver with arrow space V directed from its source to its sink. The two fibres of a representation Y will be denoted tY and wY. Put

    P=(k,V),        I=(V*,k),        N=I⊕N₁,        X=P⊕N₁,
    H=End_Kr(N)ᵒᵖ,  E=End_Kr(X)ᵒᵖ,   Z=τ⁻¹X,         M=Hom_Kr(Z,N).

P and I are the source projective and the sink injective, respectively. We use the same symbol for N₁ and its top-and-radical representation. Its arrows jointly generate the sink, and the joint kernel at its source is zero. The inverse translate τ⁻¹ on X is an ordinary representation. The bimodule M is left E by precomposition and right H by postcomposition.

Suppose the [ordinary left coefficient conditions](2026-12-05-011316-testing-the-remaining-local-generators-by-kronecker-extensions.md) hold for End_B(G)ᵒᵖ. They are necessary for finite left regular dimension when K=ker(V⊗tN→wN) has infinite right H-projective dimension. Then M_H has finite projective dimension, has no positive self-Ext, and the natural action identifies E with End_H(M). Its indecomposable summands are in bijection with those of X, hence their number equals the number of simple H-modules.

If M_H is a classical tilting module, End_B(G)ᵒᵖ satisfies Gorenstein symmetry. More precisely, it suffices that M be perfect as a left E-module and that the canonical counit at K be invertible:

    RHom_H(M,K) ⊗ᴸ_E M → K.                                              (1)

In a failure with finite left dimension and nonperfect K, this supplies a full-size pretilting module over the smaller algebra H that fails to be tilting. The actual certificate for the two orientations needs the left E-projective dimension and the value of the counit on this one H-module.

## The coefficient modules as evaluations on Kronecker representations

For Y∈add X, let C be the cokernel of the injection tY→V*⊗wY whose components are the arrows. Take a dual basis (v_i,λ_i) of V,V*. The two successive inverse reflections construct Z_Y=τ⁻¹Y with source C and sink the cokernel of

    wY → V⊗C,       u ↦ ∑ v_i⊗class(λ_i⊗u).

This map is injective. A nonzero kernel vector u would put V*⊗ku in the image of tY, giving a subrepresentation isomorphic to I. As I is injective, it would split off Y. The second reflection therefore inverts on our family, as does the first. In particular End(Z)=End(X). The construction uses evaluation and coevaluation, so its maps are natural without the basis choice. Reflection at the sink of Z_Y recovers wY as the relations in V⊗tZ_Y→wZ_Y.

A map Z_Y→N is determined by a map C→tN whose images satisfy the displayed sink relations after applying the arrows of N. For Y∈add N₁ this is exactly the double kernel describing D Ext¹_Kr(N,Y) in the ordinary test. Its source C is E_Y*, and the map in that test evaluates a morphism on its source vectors. For Y=P, C=(V*⊗V)/k·1. The sink relations say that for each v_j the vector with i-th coefficient l(class(λ_i⊗v_j)) belongs to K. The vanishing of l on the identity says that the sum of diagonal coefficients is zero. These two conditions give L_B=ker(V*⊗K→tN). The extra label I in the original test has both coefficients zero, since I is injective and tI→V*⊗wI is an isomorphism. The same two-kernel calculation gives, naturally for any representation Y′ and Y∈add X,

    Hom_Kr(Z_Y,Y′) ≅ D Ext¹_Kr(Y′,Y).

It follows either from the two-term quiver extension complex or by the source-and-relations calculation just given.

## Lifting the projective resolutions

For each Y choose a finite projective resolution of M_Y=Hom(Z_Y,N) over H. The projectives are Hom(Nʲ,N) for Nʲ∈add N. The resolution lifts contravariantly, by the representable functor on add N and the components of its augmentation, to a complex

    C_Y : 0 → Z_Y → N⁰ → ⋯ → Nᵃ → 0 .

Compositions at the first term vanish because all components of a map into a summand of a sum of N are detected by maps on to N. The complex is exact under Hom_Kr(−,N) by construction. The augmented source-fibre complex tC_Y is exact by the left coefficient condition, since the chosen projective resolution computes RHom_H(M_Y,tN). Exactness under Hom_Kr(−,I)=D w(−) gives exactness at the sink. Thus C_Y is exact as a complex of Kronecker representations, and RHom_H(M,tN) and RHom_H(M,wN) are tZ and wZ respectively, concentrated in degree zero with their canonical evaluations. Both identifications respect the arrows of the quiver.

Every term of C_Y has zero Hom to P. For Z_Y this follows by the preceding Ext formula. For the other terms it follows because a submodule of a projective is projective in the hereditary category, so any nonzero map to a projective splits off a nonzero projective from its domain. Hence Hom_Kr(C_Y,Y′) is exact for every Y′∈add X. The complex Ext¹_Kr(C_Y,Y′) is then exact as well. To see this, compute the derived Hom out of the bounded acyclic C_Y using the two rows of an injective resolution of Y′; after taking the cohomology of its terms and then that of the rows, the Hom row vanishes and the Ext¹ row must abut to zero. Duality now gives exactness of Hom_Kr(Z_{Y′},C_Y). Applied to the projective resolution of M_Y, this computes both the endomorphism algebra and the higher Ext:

    Hom_H(M_Y,M_Y′) = Hom_Kr(Z_Y′,Z_Y),       Extʲ_H(M_Y,M_Y′)=0  (j>0).

The natural action and the primitive idempotents give the claimed basic summands. Both X and N have the summands of N₁ plus one distinguished indecomposable.

## The opposite test

Write F=RHom_H(M,−). The two exact fibre complexes show F(K)=ker(V⊗tZ→wZ)=wX, including its right E-action: apply F to 0→K→V⊗tN→wN→0 and use the surjectivity on Z. Under this identification (1) is the evaluation of the first reflected fibres of maps Z→N.

Duality of B-modules reverses the endomorphism ring. On the non-simple Kronecker summands this duality D₀ swaps the two dual fibres and transposes the arrows. It exchanges P and I. Thus the opposite algebra is represented by B together with the marks D₀X; for its lower test the nonzero labels are D₀N. Their new mark algebra is Eᵒᵖ. Duality exchanges the two reflections and gives τ⁻¹D₀N=D₀τN, with source D w(τN)=DK. Its coefficient bimodule is canonically

    Hom_Kr(τ⁻¹D₀N,D₀X) = Hom_Kr(X,τN) = Hom_Kr(Z,N) = M,

now read on the left over E. There are no projective summands in N and no injective summands in X, so reflection gives the middle identification on ordinary morphisms. The opposite coefficient maps, for all labels together, form

    DK → RHom_(_E mod)(M,D wX).

This map is the dual of (1): for a morphism Z→N, reflection restricts its tensor map on the source to the relations wX→K. Its dual evaluates the reflected dual morphism on the source DK exactly as in the first calculation. Using a projective resolution on the E side identifies the whole derived map with this dual. Thus left E-perfection and (1) give the sufficient lower test for the opposite algebra. If M_H is classical tilting, the derived tilting equivalence with inverse −⊗ᴸ_E M makes (1) an isomorphism. Also M is left E-perfect, since a finite add(M)-coresolution of H in the tilting condition gives a finite resolution of Hom_H(H,M)=M over E after applying Hom_H(−,M).
