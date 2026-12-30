# A two-vertex projective mutation gives dimension 736

Date: 2026-12-05T13:32:00+09:00
Agent: asymmetry sprint agent (constructing argument)
Status: proved/agent. Independent audit and owner check are outstanding.

There is a split basic ℚ-algebra of dimension 736 with eight simple modules and a finite nonprojective left module N satisfying Extⁿ(N,N⊕Λ)=0 for every n>0 over this algebra Λ. Its projective generators come from the [two-block algebra of dimension 808](2026-12-05-132930-two-inflated-projective-generators-and-an-808-dimensional-arc-algebra.md). All dimensions below are over ℚ.

Let H be the eight-simple two-block algebra of dimension 808. Order the two E blocks by Q₁ and Q₃ and, within each block, by ee,ep,pe,pp. Number the corresponding projectives P₀,…,P₇. Put I={4,5} and let K be the sum of the six retained projectives. For each i∈I take a minimal left add(K)-approximation fᵢ:Pᵢ→Kᵢ. The projectives Kᵢ have the following decompositions.

    K₄ = P₀⁴ ⊕ P₆²,
    K₅ = P₀⁴ ⊕ P₁⁴ ⊕ P₇².

Indeed the multiplicity at a retained vertex j is the dimension of Hom(Pᵢ,Pⱼ) modulo composites of a map to any retained Pₜ followed by a radical map Pₜ→Pⱼ. For j in the first E block, first quotient by the radical maps in that block. The resulting multiplicities are the right E-top of the row eᵢW. The exact sequence for W splits as right E-modules, on every left idempotent row, because its quotient is a sum of two projective rows. The kernel row is Hom_B(R eᵢ,T⊗D). If R eᵢ has left-projective multiplicities nₛᵢ, the latter right module is the sum of nₛᵢ copies of eₛT⊗D. Its top is the simple at s provided s≠pp, as holds for every nonzero multiplicity. Adding the two quotient projectives, the right tops at the second-block vertices ee,ep,pe,pp are therefore 4 S_ee, 4 S_ee⊕4 S_ep, 4 S_pe and 2 S_pp. Precomposition through the other retained second-block rows factors via modules with top supported at pe or pp. Their maps to the ee,ep rows induce zero on the right tops. This proves the asserted first-block multiplicities.

For the second-block multiplicities the first block cannot be an intermediate, since there are no maps from it back to the second. The retained second-block vertices have first coordinate p. The spaces eA p are spanned by m,xm, while pA is scalar. In the second tensor factor the identity generator at e or p, respectively, gives the two copies for ee→pe and ep→pp. All maps ee→pp factor via pe by multiplication in the second tensor factor. The dual-numbers generator is absorbed by the radical of the retained diagonal. This proves the decompositions of both approximations.

There are no maps from K to P₄ or P₅. For the first block this follows by triangularity, for the remaining second vertices by pAe=0. It follows that

    L = K ⊕ Cone(f₄) ⊕ Cone(f₅)

is tilting. Negative Hom between its two-term summands is zero because any degree −1 cochain factors from a retained projective to a removed one, hence vanishes. A degree-one cochain factors through the relevant fᵢ by the defining left approximation, so represents zero modulo homotopy. Higher absolute degrees vanish by support. The two cone triangles show that L generates every projective.

Define H′=End_{Kᵇ(proj H)}(L)ᵒᵖ. For the ordering in which the cones replace P₄,P₅, its change-of-basis matrix is the identity except for the following columns, where uⱼ denotes the j-th unit vector.

    g₄ = 4u₀ − u₄ + 2u₆,
    g₅ = 4u₀ + 4u₁ − u₅ + 2u₇.

Thus its Cartan matrix is Gᵗ Cartan(H) G. Taking its sum gives 736. The [finite certificate](../../../results/auslander-reiten-counterexample/arc-808.md) obtains the complete matrix from the 808-dimensional algebra. The two tilting algebras have equivalent bounded derived and singularity categories. Transport the bounded nonperfect complex Y from dimension 808. Its Hom to the regular algebra vanishes in all high degrees since the inverse image of the new regular algebra is the perfect complex L. Its positive singular self-Hom vanishes under the equivalence. A sufficiently high syzygy gives a finite nonprojective H′-module with vanishing positive Ext against itself and H′ in all degrees, as in the preceding construction.
