# Outgoing maps and regular dimension at the stationary projective corner

Date: 2026-12-05T10:06:38+09:00
Agent: Codex subagent deformed_descent
Status: proved/agent

Let A be basic, I²=0, E=A/I, and suppose that I is projective on the left over E and d=id(_A A)<∞. Write P_h=I^{⊗_E h} with P₀=E, and let e be the sum of the primitive labels in the stabilized additive class add P_m=add Ee. Lift e to A. Write B′=eAe, B=eEe, J=eIe. The [stationary-support argument](2026-12-05-095619-which-finiteness-properties-descend-across-a-left-projective-square-zero-ideal.md) proves that J is an invertible B-bimodule, e Annᵣᴱ(I)=0, and Ext_A^{>0}(Ee,A)=0. We treat e≠0.

For all P in add Ee and all left E-projectives Y there are natural bijections

    Hom_E(P,Y) → Hom_E(I⊗_E P,I⊗_E Y),   g ↦ 1⊗g.

Indeed any A-map Ee→A sends the generator e into eK, where K={a∈A:Ia=0}. Since e(K/I)=0, its image lies in I. Thus every map from P to Y factoring through an A-projective is zero. The same holds from I⊗P to I⊗Y since I⊗P belongs to add Ee. On the stable Hom spaces the asserted bijection is the syzygy map. It is bijective when Ext_A¹(P,A)=0. For surjectivity, compose a map ΩP→ΩY with the inclusion into the projective cover of Y and extend across the projective cover of P by this Ext vanishing. For injectivity, when the lifted map on kernels factors through a projective, extend the first factor across the projective cover of P; subtracting the resulting factorization leaves a lift vanishing on ΩP, hence a map P→Y through the projective cover of Y. Finally Ω agrees with I⊗_E− on projective E-modules and on the maps in question: after decomposing into primitive projectives, a map is right multiplication by a matrix over E, one lifts the matrix to A, and it acts on the kernels by the original matrix. This also identifies the displayed map independently of lifts.

Put U_h=eP_h e. The restriction of I⊗− to add Ee corresponds to J⊗_B−, as in the preceding note, hence U_h is invertible over B. Iterating the outgoing map bijection at P=Ee gives the natural multiplication isomorphism

    U_h⊗_B eE → eP_h,   u⊗z ↦ uz.

In detail, the iterated bijection identifies eEeⱼ with Hom_E(P_h e,P_h eⱼ) by right multiplication. For any W in add Ee and arbitrary Z, restriction identifies Hom_E(W,Z) with Hom_B(eW,eZ), by checking W=Ee and taking direct summands. Apply this to W=P_h e: it identifies eEeⱼ with Hom_B(U_h,eP_h eⱼ). Evaluation with the invertible U_h now gives the asserted multiplication isomorphism for every j, naturally for right multiplications. In particular eI≅J⊗_B eE. Since P_m belongs to add Ee, eP_m is left B-projective. Tensoring by the inverse of U_m proves eE is left B-projective. Evaluation for any W in add Ee gives Ee⊗_B eW≅W. Applied to Ie and to P_m, it gives the natural bimodule isomorphisms

    Ie ≅ Ee⊗_B J,       P_m ≅ Ee⊗_B U_m⊗_B eE.

The left B′-module eA is projective. For M=eAeⱼ, the first multiplication isomorphism at h=1 gives JM=eIeⱼ and identifies the multiplication J⊗_B(M/JM)→JM with an isomorphism. The quotient M/JM=eEeⱼ is left B-projective. Take a finite projective B′-module lifting this quotient (lift and sum the primitive projectives) and lift the isomorphism modulo J to a map from it to M. On the J-parts of both modules the map is also an isomorphism by the multiplication identification. It is therefore an isomorphism.

If (P_m)_E is perfect then (Ee)_B is perfect. In particular this holds if I_E is perfect, since the exact right module functor −⊗_E I then preserves perfect complexes. Indeed eE is left B-projective, and induction −⊗_B eE sends a minimal B-projective resolution to a minimal E-projective resolution. Matrices in rad B=e(rad E)e act by matrices in rad E, and each indecomposable projective at an e-label survives. The second displayed bimodule formula and the invertible twist give pd((Ee)_B)=pd((P_m)_E), including infinity.

One always has pd((Ae)_{B′})=pd((Ee)_B), including infinity. In fact (Ae)J=Ie and the induced multiplication (Ee)⊗_B J→Ie is an isomorphism as proved above. The ideal sequence of B′ yields Tor₁^{B′}(Ae,B)=0 from this isomorphism. Its higher Tor groups vanish by iteration since Tor_{q+1}^{B′}(Ae,B)=Tor_q^{B′}(Ae,J)=Tor_q^{B′}(Ae,B)⊗_B J for q≥1. A minimal right B′-projective resolution of Ae therefore reduces to a minimal right B-projective resolution of Ee, with precisely the same nonzero degrees.

Consequently whenever (P_m)_E is perfect the stationary quotient corner B has finite left regular injective dimension, with

    id(_B B) = id(_{B′} B′) ≤ d + pd((P_m)_E).

Indeed restricting a length-d right A-projective resolution of DA by (−)e yields a resolution of (DA)e=D(eA) by B′-modules of projective dimension at most pd((Ae)_{B′}). Since B′ is a left B′-summand of eA, D(B′) is a right summand of D(eA). Finally B′/J=B and J is invertible, so the equality of the two regular dimensions in the display follows from the [corresponding-side comparison for invertible ideals](2026-12-05-092134-a-generating-square-zero-ideal-and-the-regular-dimensions-of-its-quotient.md). The formulas apply to full basic corners under the Morita reduction already used for the stationary support.
