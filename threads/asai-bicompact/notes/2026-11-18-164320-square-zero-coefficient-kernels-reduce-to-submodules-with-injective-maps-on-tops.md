# Square-zero coefficient kernels reduce to submodules with injective maps on tops

Date: 2026-11-18T16:43:20+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Work geometrically in a split local coefficient algebra L with W=L/C cyclic, C a right ideal with C²=0, and markers 1̄,j̄ for j²=0. Suppose that c∈C and jc∈C imply c=0, as in a faithful codimension-two model. Write Δ=L/LC, j₀ for the image of j, and Λ=Δ/ann_Δ(C) for the algebra acting faithfully on the right of C. This action exists since C(LC)=0. The case C=0 is already covered by the regularly generated theorem.

**Theorem.** The given test has finite detection over every field under any of the following geometric conditions.

- The quotient Σ=Δ/(ann_Δ(C)+Δ j₀ Δ) has finite representation type or is a string algebra.
- D_k C is projective as a left Λ-module.
- There is an algebra section Δ→L taking j₀ to j.

In a failure with C²=0, the algebra extension always splits as Δ⋉(Δ⊗_k C). For a suitable section the discrepancy between j and its section lift uses only elements of the right socle of C and of rad Δ. In every arithmetic finite witness other than a simple quotient one can arrange that its nonfree old Δ-part embeds on tops into a power of D_k C. These structural assertions do not require the three sufficient conditions.

## The split algebra and the marked lift

It suffices to consider a geometric failure. The [projective pencil and regular quotient argument](2026-11-18-163918-a-single-projective-pencil-bounds-the-uncontrolled-evaluations-in-every-marking-dimension.md#the-split-radical-and-the-regular-quotient-socle) gives jL=k j⊕jC and a Frobenius Δ whose two-sided socle is k j₀. It uses only incoming injectivity on the regular projective and absence of finite witnesses. Put P=LC. Both P²=0 and CP=0 since C is a right ideal and C²=0. The product map Δ⊗_k C→P is a bimodule surjection, with Δ acting on the first factor on the left and on C on the right. Injectivity on k j₀⊗C makes this an isomorphism of bimodules.

To obtain an algebra section identify P with Hom_k(D_k C,Δ) with the induced left and right actions. A unital vector-space section of L→Δ has multiplication defect a Hochschild 2-cocycle in this bimodule by associativity and P²=0. The complex of cochains with these coefficients identifies, by evaluation, with the Hom complex computing Ext over Δ from D_k C to Δ. Indeed the bar resolution of the left module B=D_k C has terms Δ⊗_k Δ^{⊗d}⊗_k B; the last differential term uses the left action on B, corresponding to the right action on Hom_k(B,Δ). These terms are free left modules, and inserting the identity gives the usual contracting homotopy of the underlying augmented vector-space complex. Since the left regular Δ is injective, the 2-cocycle is a coboundary. Subtracting the corresponding 1-cochain from the section gives an algebra section, which is unital since the original defect is normalized. This proves the asserted split multiplication.

With a section fixed, write j=j₀+u in Δ⊕(Δ⊗C). Put ρ=rad Δ. From jL=k j+jC one gets uρ⊆j₀⊗C since j₀ρ=0. Choose a basis consisting of 1, representatives a_i for ρ/k j₀, and j₀. Write

    u=1⊗c_* + Σ_i a_i⊗c_i + j₀⊗c_s.

The preceding containment implies c_i ρ=0. The equation j²=0 gives c_* = −c_s j₀ by its j₀-coordinate. Changing the section by the derivation a↦a v−v a with v=1⊗c_s removes both the 1 and j₀ coordinates. We may therefore take

    j=j₀+Σ_i a_i⊗c_i,                    c_i ρ=0,   a_i∈ρ.

In particular j kills ρY on every old L-module, since each c_i kills it and j₀ρ=0.

## The old modules that need to lift

Take a normalized finite witness with kernel H of its scalar attachment and D=CY⊆H. If Y/LH≠0 there is a simple old quotient witness with identity attachment. Otherwise Y=LH=ΔH. Indeed CH⊆H and right multiplication by Δ preserves C, so the P-action on ΔH also lands in ΔH. Hence H surjects onto Y/ρY. It meets ρY trivially because j kills ρY and acts injectively on H. Thus ker(j|Y)=ρY, and j is injective on the entire ordinary Δ-top of Y in the sense of the induced map Y/ρY→Y.

As in the [right socle kernel argument](2026-11-18-164015-a-right-socle-cyclic-coefficient-kernel-gives-finite-detection-at-arbitrary-loewy-length.md#splitting-off-the-coefficient-kernel-ideal), D generates an embedded regular sum Δ⊗D since j restricts to j₀ there and is injective on D. Split this and further regular summands over Δ to write

    Y=(Δ⊗D) ⊕ Δᵃ ⊕ Z,                    j₀Z=0.

The full C-action kills the first summand and is specified on X=Δᵃ⊕Z by a freely chosen linear map C⊗_Δ X→D with spanning image. Balancing is the right Δ action in the split bimodule. Dually let γ:Z→(D_k C)⊗D be the Δ-linear adjoint on Z. Its kernel is an L-submodule killed by C and j. Also jY lies in the first two summands, since the correction term in j has image in ΔD. Therefore we can quotient the old module by ker γ and the sink by its scalar image, preserving admissibility and outgoing vanishing exactly as in the [quotient witness construction](2026-11-18-164015-a-right-socle-cyclic-coefficient-kernel-gives-finite-detection-at-arbitrary-loewy-length.md#passing-to-the-top-of-the-remaining-summand). If jY=0 the simple quotient already suffices.

The resulting γ is injective even on ordinary tops. Before quotienting, if γ(z) belongs to ρ((D_k C)⊗D), every evaluation at c_i vanishes there because c_iρ=0. Then jz=0 because j₀Z=0. The equality ker j=ρY gives z∈ρZ. This proves the injectivity on tops, and in particular ker γ⊆ρZ does not affect the top when passing to its image. The resulting Z is a Σ-module since both the annihilator of C and j₀ kill it.

If D_k C is projective over the split local Λ, it is free there. The top of its sum of copies agrees with the Δ-top. For a submodule Z with injective map on tops, choose generators lifting a basis of its top. Their images in the free ambient Λ-module can be extended to a basis modulo its radical. Lifting the rest and applying Nakayama gives an actual free basis, by equality of dimensions. Thus Z is a sum of copies of Λ. If a section taking j₀ to j exists, use it from the outset with u=0. Then Z⊂ker j=ρY gives Z=ρZ and hence Z=0. In both cases the regular summands and these possible Z comprise a fixed finite list for arithmetic lifting.

## Finite and string quotients

Under the first hypothesis the finite list for a representation-finite Σ localizes and exhausts all geometric fibres by the [additive generator construction](2026-11-18-113315-asai-in-representation-dimension-three-and-for-two-finite-quotients.md). On its listed old modules Z, the tensor C⊗_Δ Z has constant rank after one localization and on all multiplicities. For a string Σ, the parameter spaces for Z and the Hom bundles from it to the fixed Σ-module D_k(C/Cj₀) follow from the [word and band Hom calculations](2026-11-18-132154-string-module-diagrams-and-triangular-bimodules-of-dimension-three.md#hom-spaces-in-families-of-strings-and-bands). This fixed module is the dual of the tensor coefficient over Σ, since C ann_Δ(C)=0 and C(Δ j₀ Δ)=Cj₀ in the Frobenius local algebra. The remaining maps out of C⊗_Δ Δᵃ are free linear parameters.

Spread the split algebra, its Frobenius socle, the chosen expression for j, the kernel and ranks defining the fixed quotients, and the [numerical certificates supplying finite closed-fibre witnesses](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion). Under the projectivity alternative spread a free basis over Λ, and under the exact-section alternative spread that section. A normalized generated closed-fibre witness reduces to the modules above. For those shapes the full C-actions form the spanning open of the Hom or tensor bundles, and the sink attachment is any map Y/D→V. Both Hom tests are open. These smooth charts give open image for the closed-fibre witness on the arithmetic base and thus give a geometric generic witness. Descent completes the assertions.

## Canonical implications

For a square-zero cyclic coefficient kernel the only variable old module outside fixed regular sums can be taken to be a submodule of a power of the dual kernel, annihilated by the marked socle and injecting on tops. A string or finite effective quotient, a free dual kernel over its action algebra, or an exact lift of the marked socle by a section suffices in all Loewy lengths.
