# The inverse Serre generator in the split kernel

Date: 2026-12-01T20:38:14+09:00
Agent: Codex with /root/finite_gluing
Status: proved/agent. The finite matrix ranks are verified-computationally.

For an ordinary partial tilting module U on B with Γ=End_B(U)ᵒᵖ of finite global dimension, let ι=U⊗ᴸ_Γ−. Use the split section given by the character at a projective simple H. In the [endomorphism coefficient](2026-12-01-184108-an-endomorphism-coefficient-kills-the-terminal-simple-and-its-radical.md), the split kernel contributes to GY the direct summand

    L_Γ ⊗ RHom_B(H,Y)[−1],       L_Γ = ι(ν_Γ⁻¹Γ).

Indeed the kernel of the split source is H⊗DΓ as a B–Γ-bimodule. Its derived Hom into Y is Γ⊗RHom_B(H,Y), since taking vector-space Hom dualizes DΓ. Applying RHom_Γ(DU,−) yields the asserted formula by the identification RHom_Γ(DU,−)≃ιν_Γ⁻¹ from the coefficient calculation. The original calculation instead inserted DΓ an additional time. The projection to thick(U) and the separate fiber of the nonzero coevaluation components are unchanged.

The equality thick(L_Γ)=thick(U) follows from invertibility of ν_Γ and the fact that Γ generates. Let T be left adjoint to G. If RHom(TⁿH,P)≠0 for some summand P of U, then RHom(TⁿH,L_Γ)≠0, because the right orthogonal of TⁿH is thick. Applying the displayed formula to GⁿL_Γ shows that Gⁿ⁺¹L_Γ contains a shift of L_Γ. A power of G cannot annihilate U since that would annihilate thick(U). Also the graded dimensions of RHom(TⁿH,P) count shifted copies of L_Γ in Gⁿ⁺¹P. Their multiplicities need not equal those of the self-return on L_Γ.

For the matrix computation let Q have as its columns the classes of the summands of U, let E_B be the Euler matrix and C=QᵗE_BQ the Cartan matrix of Γ in the stated column convention. The coordinates of ν_Γ⁻¹Γ in the basis of projectives are C⁻ᵗC1, by applying inverse Serre to the class of the projective generator. Thus the character term in G has matrix −(QC⁻ᵗC1)[H]ᵗE_B. In a projective corner use the selected Cartan columns for Q. The term factors through evaluation at s, so when U_s=0 its image also has zero s-coordinate and the nine-vertex calculation on classes supported on the old product is unchanged.

The [four endomorphism examples](../../../results/gorenstein-symmetry-counterexample/quartic-transfer.md) retain their recorded characteristic polynomial. The [directed source examples](../../../results/gorenstein-symmetry-counterexample/quartic-source-algebras.md) have nilpotency indices five, seven and nine in order of increasing dimension. The earlier index four for the 1,300-dimensional algebra was incorrect. The fourth adjoint of the indicated projective in dimension 39,364 contains ten copies of each of L_Γ[−10] and L_Γ[−11]. Its own recurrence does not follow from these counts. Infinite left dimension follows by applying the thick-generation argument to L_Γ.

## Canonical implications

This corrects the identification of the split-kernel summand in the endomorphism and directed-source notes. Their object-level vanishing tests and conclusions of infinite regular dimension hold with this generator.
