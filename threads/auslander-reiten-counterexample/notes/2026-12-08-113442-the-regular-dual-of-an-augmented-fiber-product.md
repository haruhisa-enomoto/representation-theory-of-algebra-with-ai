# Why the ordinary fiber product has exactly the missing regular classes

Date: 2026-12-08T11:34:42+09:00
Agent: OpenAI Codex, wedges and normalized socles.
Status: proved/agent for the regular computations; the free-product statement for ordinary Yoneda algebras is also proved/literature.

For r augmented finite-dimensional k-algebras B_i let B be their fiber product over their common augmentation k. Its augmented ideal is the direct sum of the factors' ideals with cross-products zero. Matthew Towers proves that the Yoneda algebra on the augmented line is the free product of the Yoneda algebras of the factors (arXiv:1007.4110v1, `references/items/arxiv/1007.4110v1/source/cohom_prods_coprods.tex` lines 464–470, with the finite-dimensional hypotheses).

Here is a coefficient version used below. In normalized bar cochains for RHom_B(k,B_i), separate the initial block of same-color letters adjoining the output coefficient B_i, putting all index-i letters in that block, possibly empty. The remaining nonempty same-color blocks alternate distinct indices with the first index different from i. Products between different colors are zero. Only color i can act on the coefficient, so the differential preserves this decomposition. Each summand is an exterior tensor product, over k, of the full normalized B_i regular-coefficient cochain and one reduced, strictly positive normalized augmented cochain for each remaining color block. The differential on each such latter factor is its internal bar differential. For fixed total cohomological degree the sum is finite. Taking cohomology thus gives RHom_B(k,B_i)=0 whenever RHom_(B_i)(k,B_i)=0. Taking trivial coefficients similarly gives, as dg algebras, the free product of the augmented normalized bar cochains, which also directly verifies Towers' conclusion in this case.

Take r copies of a one-sphere regular-null algebra, whose scalar self Yoneda algebra is k[x] with x in degree two. The scalar over the fiber product then has precisely the desired pure free algebra T(x₁,…,x_r) in degree two. But the exact sequence

    0 → B → ⊕_i B_i → k^{r−1} → 0

gives RHom_B(k,B)≃RHom_B(k,k)^{r−1}[−1] because all the middle regular columns vanish. In particular its regular grade is exactly one, and the entire defect is free of rank r−1 over the Yoneda algebra, beginning in degree one. This is an independent algebraic reason that taking the ordinary fiber product does not produce the desired character of infinite grade for r≥2.

Alternatively take r copies of the normalized single-sphere ARC algebra A_i, with both scalar self cohomology and regular cohomology equal to k in degree zero and with central socle generator h_i of zero augmentation. Write A for their augmented fiber product and M for its augmentation. Its self algebra is k. In the cochain decomposition above all reduced bar factors of any A_i are acyclic, so RHom_A(M,A_i)≃k in degree zero, represented by h_i. After applying Hom from M the maps from the sum of these socle lines to k^{r−1} in the displayed sequence vanish. It follows that

    Hom_A(M,A)=k^r,        Ext_A¹(M,A)=k^{r−1},        Ext_A^{i≥2}(M,A)=0.

All these classes have the augmentation left action, since the h_i are central and the difference-of-augmentations quotient is trivial. The module M has infinite projective dimension. Indeed M⊗ᴸ_A A_i≃k, as may be calculated by dualizing the above decomposition with coefficient DA_i: all positive augmented other-color factors are acyclic, and RHom_(A_i)(k,DA_i)=k is the dual augmentation. The induced comparison is the ordinary augmentation on H⁰. Thus a perfect M over A would make the original nonperfect augmentation perfect over A_i. These are finite free integral constructions with the same field fibers as the normalized one-sphere input. All statements use associative augmented algebras and need no local or commutative assumption.
