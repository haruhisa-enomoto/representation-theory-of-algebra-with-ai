# Submodules of a hereditary evaluation and the two Ext tests

Date: 2026-11-18T12:36:46+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Use the [full coefficient stabilizer](2026-11-18-123326-the-full-coefficient-stabilizer-in-the-subspace-test.md). Thus H is the path algebra of a split hereditary quiver with two sources p,q and a common sink e. A representation L has spaces P,Q,E and its arrows give the two tensor inclusions. Their coefficient vectors span E. Write S=End_H(L) and G=L⊕S_e. We use left representations of the displayed quiver and left modules over the endomorphism algebra.

**Theorem.** The two source-generated tests over End_H(G) are precisely Ext¹_H(S_p,G) and Ext¹_H(S_q,G), with the incoming and outgoing order respectively. The outgoing ordinary test also contains the old injective cogenerator. Over every field their subspace test, including for any smaller coefficient action, has finite detection whenever L is geometrically rigid or purely transjective. More generally on each wild hereditary component it suffices that every indecomposable regular summand C of L satisfy Ext¹(C,L)=Ext¹(L,C)=0 on that component. Euclidean and Dynkin components allow arbitrary summands.

In particular a full-conjecture failure in this normal form requires a wild regular summand of the hereditary representation of the actual two tests, participating in a nonzero first extension with a summand of that representation. The test multiplicities and the dimension of E are unrestricted.

## Evaluating the two injective simples

If there are m arrows at p, the ordinary projective resolution of the simple injective S_p is

    0 → S_e⊗M* → P_p → S_p → 0,      dim M=m.

Here Hom(P_p,L)=P and Hom(S_e,L)=E. The map on Hom given by this resolution is precisely the inclusion P→E⊗M of the original test. Since there are no maps P_p→S_e, the source component Ext¹(S_p,S_e) is M. Postcomposition with Hom(S_e,L)=E on the extension group gives the canonical quotient E⊗M→(E⊗M)/P at the old block. Thus Ext¹(S_p,G) is A(M,P). The same resolution at q gives A(N,Q). The endomorphism block in the reverse direction vanishes because the arrow images span E. These are exactly the algebra and the two ordinary tests already shown to detect full Asai after adjoining the old cogenerator.

## Parametrizing invariant subspaces by hereditary modules

The following argument works for any fixed projective module P₀ over a finite acyclic path algebra H and any finite representation L, with coefficient E=Hom_H(P₀,L) under postcomposition by S. In the application P₀=S_e. Fix a multiplicity space V of dimension t. Its tensor power E⊗V identifies with Hom_H(P₀⊗V*,L). An S-submodule K of this space is the image of

    Hom_H(Lᵃ,L) → Hom_H(P₀⊗V*,L),    h ↦ hf,

where f:P₀⊗V*→Lᵃ is formed from a finite tuple of generators of K, for instance a vector-space basis. Write D for the kernel of this operator and form

    Z = Lᵃ / ⋂_(h∈D) ker h,       π:Lᵃ→Z.

Then πf=0 and Hom_H(Z,L)π=D. In particular Z is both a quotient of Lᵃ and a submodule of a finite power of L, using a basis of D to embed it. This also covers D=0, in which case Z=0.

Suppose that in each dimension these Z on geometric arithmetic fibres are covered by parameter schemes smooth over a common arithmetic base, on which Hom_H(L,Z) and Hom_H(Z,L) are vector bundles with their correct fibres. The covers may contain additional representations. On such a scheme choose a vertexwise surjective π:Lᵃ→Z inside the Hom bundle and choose f:P₀⊗V*→ker π. These latter maps are a vector bundle, by projectivity of P₀ and the constant ranks of π. In the displayed operator its nullspace contains Hom_H(Z,L)π, of known rank. Equality is the open condition that the operator have the maximal rank allowed by this containment. On that open, its image gives a subbundle K in E⊗V. These smooth parameter schemes cover all invariant K of each specified dimension on geometric fibres, by the preceding construction. For fixed t one can take a≤t dim E; no uniform bound on t is used.

Here and below spread L, P₀ and a basis of End(L) over a finite-type integral arithmetic base. Localize once to keep the Hom differentials on the fixed representations of constant rank, so the algebra and its evaluation representation commute with base change. The smooth covers above imply universal openness of the invariant-subspace schemes over this base, in all multiplicities at once: for any open in one scheme its image is the union of the open images pulled back to the covers, also after arbitrary base change.

This proves finite detection for the normalized pair whenever the stated covers exist. Indeed after geometric base change a failure gives ordinary torsion and torsion-free modules of the same nonzero class by numerical disjointness. Spread these two modules together with the tests and keep their Hom vanishings on a dense arithmetic open. At every finite closed fibre the finite-field theorem forces a nonzero finite witness, since otherwise the pair there would be bicompact and functorially finite despite the equal classes. At fixed witness multiplicity and subspace dimension the two scalar-map vanishings cut out an open on the invariant-subspace scheme by maximal ranks. Its image is open on the arithmetic base and would have to contain the generic point whenever it contained a closed point. This contradicts the absence of a finite geometric generic witness. One may pass to the split basic form of the old algebra in spreading equal classes: keep a complete system of primitive matrix-block idempotents, a basis of the radical and the split matrix quotient in the arithmetic model. The normalized subspace test itself still uses the original faithful action on E. [Asai, Theorem 4.3, source label Thm_bicpt_num_dis](https://arxiv.org/abs/2604.04505v2) and [specialization argument](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion)

## The smooth parameter schemes

If L is rigid, every Z just constructed satisfies Ext¹(L,Z)=0=Ext¹(Z,L). Indeed Z is a quotient of Lᵃ and a submodule of another power; the two long exact Ext sequences use Ext²=0 by heredity. The locus of these two vanishings is open in the affine space of all quiver representations in the given dimensions. On it both Hom bundles have the ranks given by the Euler form, by the ordinary two-term complex computing hereditary Hom and Ext. This proves the geometric rigid case. The same argument works for a fixed regular summand C satisfying Ext¹(C,L)=Ext¹(L,C)=0, producing the two open vanishing conditions against C for every Z and each of its direct summands.

For the transjective summands on an infinite-type connected component, write P for the finite list of preprojective summands of L, and I for the preinjective list. Only finitely many indecomposables can map nontrivially to any given preprojective, and only finitely many can receive a nonzero map from a given preinjective. Include the exceptions for every P and its translate τP, and for every I and its translate τ⁻¹I, omitting zero translates. These finite lists of possible types work uniformly on the geometric fibres: a finite sequence of admissible reflections taking the specified preprojective to a simple projective bounds all exceptions by the indecomposables killed in the sequence and that projective itself. Use the dual sequence for preinjectives. Spread the finitely many reflection matrices and localize to preserve these types and both Hom ranks to the fixed L. [Reflection and separation proof](2026-11-18-115549-euclidean-cuts-and-wild-regular-coefficients.md#submodule-varieties-of-fixed-hereditary-representations)

Split any desired Z into a direct sum Z_exc of these exceptional types with arbitrary multiplicities and a remaining Z₀. The remaining term lies in the open subset of its affine representation space specified by

    Hom(Z₀,P)=Ext¹(P,Z₀)=0     for all listed P,
    Hom(I,Z₀)=Ext¹(Z₀,I)=0     for all listed I.

The Ext vanishings follow from the translate Hom vanishings by hereditary Auslander–Reiten duality, including the projective and injective endpoint cases. Thus against each listed P or I, one of the two Hom bundles is zero and the other has Euler-form rank. For the regular summands apply the preceding paragraph on the same open by additionally requiring the two Ext vanishings against each C. They hold for Z₀ whenever Z is among the required intermediate modules. The summand Z_exc already has both Hom bundles by the finite fixed-list calculation. Taking their direct sum gives smooth parameter spaces with the required correct Hom fibres, uniformly in the multiplicities. This proves both the purely transjective case and the stated mixed criterion.

On geometric Euclidean components the ordinary preprojective, preinjective, exceptional-tube and homogeneous-tube lists give smooth parameter schemes for arbitrary Z with both Hom ranks to the finite fixed list L. Separate each variable homogeneous parameter according to equality with the finitely many fixed parameters of L, where the tube Hom dimensions are the minima of the two lengths; on the complement the cross-tube Hom spaces are zero. Dynkin uses its finite list throughout. These are the simultaneous Hom calculations in the [tame hereditary diagram theorem](2026-11-18-120500-diagrams-of-tame-hereditary-modules-and-tensor-products.md). Products over connected components finish the covering argument. Scalar extension reflects the two witness conditions, and enlargement to the full stabilizer carries any smaller-action failure there. This proves the assertions over the initial field.
