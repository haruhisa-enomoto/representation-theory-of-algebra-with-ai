# Citation and intellectual-credit audit of the conceptual multiplicative-basis proof

Date: 2026-10-03T20:48:40+09:00
Agent: Codex (GPT-6)
Status: literature comparison and attribution recommendations; individual comparisons have the evidence qualifications below.

## Scope and conclusion

The manuscript correctly credits Bautista–Gabriel–Roiter–Salmerón (BGRS) for its principal multiplicative-basis theorem. Its intermediate constructions and calculations need substantially more attribution. In particular, the graded mesh theorem, the topology of the mesh-walk complex, the construction of the standard form, the stem product, and the ordinary integral ADE trace tables have identifiable predecessors. Self-contained proofs can remain, but their statements and introductions should identify these predecessors.

This audit covers the 17 TeX files of Multiplicative bases via deformations, including all 76 theorem, proposition, lemma, corollary, and construction occurrences inventoried below. The two introductory theorems repeat later results. The reviewed snapshot is the 79-page manuscript following commit `8e216f920`; SHA-256 of its TeX files, concatenated in filename order with filename and content each followed by a NUL byte, is `e3963e3e22c4cfc972808d5c2b51a3b6f5211fa30977810573754258f352f01a`. Definitions, unnumbered calculations, the introduction's comparison table, and the bibliography were also checked. The separate loop-free-standardness supplement is discussed only where it affects prospective novelty claims.

The intended reader knows finite-dimensional algebras, almost split sequences, and elementary deformation theory. Write J for the radical of the category of indecomposable modules, C for its associated graded category, and A₀ for C's projective corner. This grading is not generally the ordinary radical grading of the algebra. A ray is an orbit under the units of its two endpoint endomorphism rings. The ray product can vanish when the product of the generated endpoint subbimodules does not; the latter is called the span product in the manuscript.

The classifications used here are:

- **Exact predecessor:** the stated result or construction matches after an explicit specialization or change of convention. This establishes a literature relationship, not an assertion about how the manuscript's proof was discovered.
- **Related antecedent:** a construction, proof mechanism, or broader theory should be acknowledged, but the checked source does not establish the manuscript's exact assertion.
- **Elementary deduction:** a short consequence or standard formal argument; it should not be advertised as a new theorem merely because this formulation is convenient.
- **Priority unresolved:** no exact predecessor was identified in this search. This is not a novelty certificate.

## C1. Main theorems and the account of the classical proof

**Finding.** The attribution immediately preceding Theorem A to BGRS §§1.2 and 1.12 is appropriate. Theorem B and the final standardness theorem should also have local historical attribution. The present six-entry bibliography is too small for the proof's actual mathematical ancestry.

**Action.** Retain the BGRS attribution and repeat it, briefly, at `thm:final-basis`. Introduce `thm:final-standardness` as a recovery of the classical standard-form and ray-category results, with Bretscher–Gabriel and BGRS/Bongartz references. The new-proof claim must concern the route through mesh corrections, selected module lifts, and integral coefficient equations, rather than the existence or basic properties of the standard form.

The introductory comparison table currently describes the classical construction of the standard form solely as linearizing rays, opposite the present construction from a projective mesh corner. That historical contrast is incomplete: Bretscher–Gabriel §3.1, printed p.36, **defines** the standard form using the projective objects of the mesh category. The paper appeared in 1983, before BGRS's 1985 ray-category theorem. A replacement sentence should say:

> The projective-mesh construction of the standard form is classical. We give a direct reconstruction from categorical radical layers and use it to organize the subsequent mesh-deformation argument.

This is the most important correction to the introduction's historical positioning. It does not diminish the possible contribution of a different proof of realization or of the subsequent deformation construction.

## C2. Graded meshes and reconstruction

**Exact predecessor, after finite specialization.** Iyama, *τ-Categories I*, Theorem 5.2, proves preservation of the τ-category structure and strictness under associated complete grading. Theorem 9.2 identifies that grading with the mesh category of the associated τ-species. For the present representation-finite category J is nilpotent, so the completed product of radical layers equals their finite direct sum. Over the algebraically closed field and with the manuscript's square-free irreducible spaces, the species presentation becomes the scalar mesh presentation used in `prop:graded-realization`.

The existing citation to Iyama §§3.3, 3.6, and 4.2 credits the complementary-monomorphism argument but omits these directly matching theorems. Add Theorems 5.2 and 9.2 immediately before `prop:graded-realization`, and identify the proof as a module-category proof of their finite specialization. Do not describe strict graded meshes themselves as a new finding.

**Related antecedent.** `prop:projective-evaluation` is a direct realization argument in the setting of Auslander correspondence. Iyama, *A relationship between homological properties and representation-theoretic realization*, Theorem 3.3, gives relevant equivalences involving Auslander algebras, module categories, and τ-categories. Cite that context, alongside Bretscher–Gabriel's standard form. The particular proof using socles, dimension vectors, and injective presentations may be presented as the proof supplied here; the checked sources do not justify assigning priority to that exact elementary formulation.

`lem:nonbasic-basis` is the usual matrix-unit enlargement along a Morita equivalence. `lem:square-free` belongs to the classical structure of representation-finite Auslander–Reiten quivers. Neither should be included in a list of new structural discoveries. The square-free assertion's exact original locator was not established in this audit; retain its proof and cite the surrounding classical Auslander–Reiten theory rather than inventing a theorem number.

## C3. Distributivity, rays, and the span product

**Exact classical structure.** The passage from finite representation type to a finite ideal lattice, and the resulting local truncated-polynomial rings and cyclic endpoint bimodules, belongs to Jans–Kupisch distributive-algebra theory. Jans, Corollary 1.3 and Theorem 2.1, supplies the ideal-lattice and representation-infinite implications. Bongartz's survey, Proposition `JansKupisch`, explicitly attributes the endpoint criterion to Kupisch, Satz 1.1.

**Exact construction.** Under the bijection between rays and their generated endpoint subbimodules, the manuscript's span product is composition in the **stem category**. Bongartz §2.3 attributes this category to Kupisch, Satz 1.2. Its associativity is consequently classical. The later local formula asserting that one middle radical insertion suffices is a separate assertion and is not credited to Kupisch by this comparison.

Recommended placement:

- At `lem:endpoint-chains`: Jans and Kupisch, with the survey as the checked source for Kupisch's statements.
- At the ray definition and `lem:ray-product-independent`: BGRS and Bongartz §2.3.
- At `lem:ray-degree`: Bretscher–Gabriel §1.1, which treats categorical grades of projective morphisms and endpoint radical layers; describe this as a closely related earlier construction, not an unqualified exact theorem match.
- At Definition `def:span-product`: explicitly identify the stem product and credit Kupisch.
- At `prop:intrinsic-span-product`: separate classical associativity from the present one-insertion and ray-invariance assertions.

The 1965 Kupisch original was not available in the inspected local collection. Accordingly this audit verifies **Bongartz's attribution**, rather than claiming an independent reading of Kupisch's proofs. A transparent citation is “Kupisch's stem category [Kupisch, Satz 1.2; see also Bongartz, §2.3].”

## C4. The covering complex, graph reduction, and scalar descent

**Exact predecessor.** The translation edges and mesh triangles defining K are the geometric realization in Bongartz–Gabriel, *Covering spaces in representation-theory*, §4.1. Their Theorem 4.2 identifies a tree-finite translation quiver's realization up to homotopy with a graph having nonperiodic translation orbits and periodic components as vertices, and a loop for each periodic component. Its corollary gives the freeness of the fundamental group for the relevant quivers. This matches `lem:mesh-walk-free`, including the graph model used in its proof. Cite §§4.1–4.3 where K is defined and where freeness is proved.

**Closely related proofs.** Bretscher–Gabriel §2.6 proves homological vanishing for directed locally representation-finite categories by deleting a source, studying its support posets, and using Mayer–Vietoris. Sections 3.1–3.2 construct a deck-invariant multiplicative basis and descend it. These are substantive antecedents of `lem:poset-weights`, `lem:source-basis-extension`, and `prop:scalar-normalization`. The manuscript replaces part of the cohomological argument with explicit object values and choices on free generators. State that relationship, rather than treating source extension and descent as historically unrelated ideas.

The split induction–restriction argument in `lem:homogeneous-projection` and `lem:representation-transfer` is the mechanism of cleaving functors. The introduction already explains this connection; add BGRS §§3.2, 3.8, or Bongartz §3.2 at the lemmas so the attribution survives standalone reading.

`prop:integral-ray-weights` makes the abelianized fundamental-group calculation explicit. Bretscher–Gabriel §§2.11–2.12 is relevant background. The displayed direct-sum formula follows formally once object potentials on the cover have been established; do not advertise its group-theoretic last step as a separate novel theorem.

## C5. Periodic trees and stable blocks

**Exact structural predecessor.** Riedtmann's 1980 paper, §1.5 (Struktursatz), gives the repetition-tree quotient of a connected stable translation quiver; §1.6 constructs the tree with sectional paths. Section 2, especially §2.1 Satz 2, relates mesh-path nilpotence to Dynkin type. These are the direct antecedents of `prop:periodic-tree-model`, including its sectional-path construction. The scalar coefficient normalization and the explicit product description of the realization should be distinguished from the classical tree theorem.

**Related antecedent.** Riedtmann's 1984 *On the stable blocks of Auslander-algebras* studies precisely the quotient supported on periodic vertices and the characteristic-two nonstandard possibilities in types A and D. Cite it when introducing periodic localization and residual normal forms. The present identification of derivative cokernels and the complete brick-based exclusions are not established merely by citing that paper's introduction. Their exact priority remains unresolved here.

## C6. Integral ADE traces: a direct match with Schedler

This is a substantive missing attribution, not just a background reference. Schedler's *Zeroth Hochschild homology of preprojective algebras over the integers*, arXiv:0704.3278v3, Theorem 13.1.1 (source label `dedz`), gives the ordinary positive trace groups appearing in the appendices. Its star-corner description (source label `starprop`) also supplies the presentation by arm returns.

To compare conventions, each return generator in the manuscript has path length two. Thus its word degree q is Schedler's path degree 2q. For the exceptional stars, eliminate one generator from the arm-return presentation to obtain

```text
R_m = Z⟨x,y⟩/(x^m, y^3, (x+y)^2),  m = 3,4,5.
```

Quotienting by commutators and the positive pure arm powers gives the manuscript's ordinary trace quotient. Schedler's nonzero positive groups become:

| Type | Word degrees and cyclic groups |
|---|---|
| A | none |
| D_n | Z/2 in even q with 2 ≤ q ≤ n−2 |
| E₆ | q=2: Z/2; q=3: Z/3 |
| E₇ | q=2,4,8: Z/2; q=3: Z/3 |
| E₈ | q=2,4,8,14: Z/2; q=3,9: Z/3; q=5: Z/5 |

Credit these tables as known. The manuscript's reductions and finite calculations are alternative verifications and useful explicit representatives. Add citations at `lem:star-return-reduction`, the ordinary specialization of `lem:arm-trace-reduction`, `lem:e78-traces`, and the ordinary integral tables in the characteristic-two appendix.

The comparison does **not** identify Schedler's ordinary HH₀ with the manuscript's twisted trace spaces, its periodic-sheet restrictions, or its brick exclusions. Those additional steps need their own arguments. In particular, the reflected E₆ calculation and the final modulo-four mesh cokernel are not established by the ordinary table alone.

## C7. Socle paths and recent preprojective-algebra work

The nonzero top paths in D_n and the E₇ degree-sixteen returns are instances of the Frobenius/Nakayama structure of Dynkin preprojective algebras. Etingof–Eu's ADE Hochschild paper describes that structure and top degree h−2, over the complex numbers. It is a related source, **not** sufficient evidence for the manuscript's assertion over every field. Kaplan §6.2 explicitly records the integral Frobenius statement, citing Eu's 2008 §5.3. Cite this ancestry and retain the manuscript's characteristic-independent proof unless the original integral result is checked and used directly.

Kaplan, *Multiplicative preprojective algebras of Dynkin quivers*, is also relevant to the deformation discussion: it compares additive and multiplicative preprojective algebras by explicit changes of arrows and detects bad characteristic through HH₀. Its Lemma 3.8 makes an isomorphism unitriangular. A short related-work remark is fair. Kaplan's introduction also credits Etgü–Lekili, *Koszul duality patterns in Floer theory* (2017), Theorem 13, and Lekili–Ueda, *Homological mirror symmetry for Milnor fibers of simple singularities* (2021), §5, for related filtered dg-deformation and positive-HH² arguments. Those additional attributions were checked in Kaplan's versioned source, lines 245–263; their original proofs were not independently compared here. Its algebras and main isomorphism theorem differ from the representation-finite standard-form problem; it is not a replacement citation for the present mesh-normal-form theorem. The word “multiplicative” in its title does not refer to multiplicative bases.

## C8. Deformation theory, relative cochains, and module obstructions

Gerstenhaber's 1964 paper supplies the standard interpretation of first-order associative deformations by HH², changes of variables by coboundaries, and the associativity obstruction calculation. Add a citation before the first Hochschild-to-mesh comparison, and acknowledge the same framework when expanding the associator of the final family. The finite arrow-correction procedure is an explicit filtered version of that general method.

Gerstenhaber–Schack, Theorem 1.2, supplies the relative-cohomology comparison over a separable vertex subalgebra. This is the appropriate citation for using vertex-relative normalized Hochschild cochains in `prop:hochschild-mesh-restriction` and the integral section.

The Ext² obstruction to lifting modules, Ext¹ control of lifts and morphisms, and the characteristic map from Hochschild classes to object obstructions are established deformation theory. Lowen's *Hochschild cohomology, the characteristic morphism and derived deformations*, introductory theorem and the section on the characteristic morphism and obstructions, gives a precise modern reference for the HH²-to-Ext² relationship. The manuscript's special positive-degree vanishings and finite iteration remain separate input; Lowen does not assert the paper's exact selected-module equivalence.

`lem:flat-mesh-perturbations` is already stated for a general bound quiver with length-two relation resolutions. Its dimension-matrix proof is more specific than the general deformation references. No exact prior formulation was identified; retain the proof and avoid an unsupported priority claim.

## C9. Bockstein and partial integral lifts

The coefficient sequence F₂ → Z/4 → F₂ and the connecting-map formula are standard homological algebra. Gerstenhaber–Schack explicitly uses Bockstein methods in algebra deformation theory. Cite that relationship at `prop:integral-bockstein`.

The substantive assertion here is **surjectivity in the specified positive degrees**, proved by the injective comparison with a mesh cokernel annihilated by two. The checked Gerstenhaber–Schack source does not prove this assertion. Likewise, it does not supply the centralizer/crown proof of the integral partial-derivation lifting theorem. The paper should distinguish the classical Bockstein mechanism from these specialized inputs.

No exact predecessor was established for the whole package comprising `thm:integral-partial-lifting`, `lem:mod-four-comparison`, and `cor:zero-supported-coverage`. That package is a plausible place to articulate the proof's specific contribution, with priority expressly unresolved until its local-configuration ancestry has been compared more closely.

## C10. Local ray geometry and binary families

The two-object endpoint actions, crowns, primitive return corners, and controlled contours lie in the classical BGRS ray-category setting. Cite BGRS's cleaving/local-configuration work and Bongartz's discussion of nondeep contours when introducing these sections. The source comparison performed here does not establish that every numerical bound or every integral coefficient reduction is already in BGRS. It would be inaccurate either to assign them all to BGRS or to declare them all new.

The associative span table is classical stem-category multiplication (C3). The fact that a sum of cocycles with all mixed insertions zero gives an associative linear family is a direct Gerstenhaber associator calculation (C8). The particular equality classes of zero pairs, their coverage of the residual HH² lines, and the verification of vanishing mixed insertions are the specialized content of `prop:indicator-cocycles` and `prop:zero-product-family`.

Bongartz §3.7 also describes the classical characteristic-two modification of ray multiplication. Add a comparison remark there. A new parameterization or a new proof of coverage must not be presented as the discovery that characteristic-two exceptions can be handled by modifying zero products.

## C11. Elementary formal steps and adequate existing generality

No dedicated historical claim is needed for matrix enlargement, injective-presentation density after full faithfulness, the minimal-length deletion-brick argument, homogeneous degree bookkeeping, or the nonresonant-weight argument. Cite the surrounding substantive theorem or framework where appropriate, and present these as deductions. The same applies to the final “vanishing associator coefficients imply associativity” step.

The parametric normal-form statement, the integral character basis, the precise local coefficient groups, and the finite-resolution flatness theorem should retain full proofs. Their exact novelty is unresolved, rather than inferred from the absence of a search hit. The companion [generality audit](2026-10-03-204840-conceptual-paper-statement-generality-audit.md) identifies useful stronger formulations; generality and originality are separate questions.

## C12. Bibliography and source locators

These are the sources actually used for the comparisons. Public links identify the work; local locators identify the inspected evidence. Paths under `references/` are local working copies, not independently endorsed evidence.

| Source | Checked locator and use |
|---|---|
| Bautista, Gabriel, Roiter, Salmerón, *Representation-finite algebras and multiplicative bases*, Invent. Math. 81 (1985), 217–285 | Existing manuscript reference; local BGRS section derivatives, §§1.2, 1.12 and cleaving framework §§3.2, 3.8. Main theorem and ray/cleaving ancestry. |
| Bongartz, *On representation-finite algebras and beyond*, EMS (2014), 65–101; [arXiv:1301.4088v2](https://arxiv.org/abs/1301.4088v2) | `references/items/arxiv/1301.4088v2/source/arxiv-source.tex`, lines 168–176 and 216–230; §§3.2–3.7. Jans/Kupisch attribution, rays, contours, and characteristic-two modifications. |
| Bretscher–Gabriel, *The standard form of a representation-finite algebra*, Bull. Soc. Math. France 111 (1983), 21–40; [original article](https://numdam.org/articles/10.24033/bsmf.1975/) | `references/derived/text/bretscher-gabriel-standard-form-full.txt`, §§1.1, 2.6, 2.11–2.12, 3.1–3.2. Printed pp.36–37 visually checked against the Benson original. |
| Bongartz–Gabriel, *Covering spaces in representation-theory*, Invent. Math. 65 (1982), 331–378; [DOI](https://doi.org/10.1007/BF01396624) | `references/derived/text/bongartz-gabriel-covering-section4.ocr.txt`, §§4.1–4.3; Theorem 4.2 on printed p.349 visually checked. |
| Iyama, *τ-Categories I: Ladders*, Algebr. Represent. Theory 8 (2005), 297–321; [DOI](https://doi.org/10.1007/s10468-005-0968-5) | `references/derived/text/iyama-tau-categories-i.txt`, Theorems 5.2 and 9.2, printed pp.309 and 318; both visually checked. |
| Iyama, *A relationship between homological properties and representation-theoretic realization*, Trans. AMS 357 (2005), 709–734; [arXiv:math/0307392v1](https://arxiv.org/abs/math/0307392v1) | `references/items/arxiv/math0307392v1/source/TAU4new.tex`, Theorem 3.3; published realization derivative, printed p.721. |
| Jans, *On the indecomposable representations of algebras*, Ann. Math. 66 (1957), 418–429; [DOI](https://doi.org/10.2307/1969899) | `references/derived/text/jans-on-the-indecomposable-representations-of-algebras.txt`, Lemma 1.2, Corollary 1.3, Theorem 2.1. |
| Kupisch, *Symmetrische Algebren mit endlich vielen unzerlegbaren Darstellungen I*, J. reine angew. Math. 219 (1965), 1–25 | Sätze 1.1–1.2, **as attributed and stated by Bongartz**; original not independently inspected. |
| Riedtmann, *Algebren, Darstellungsköcher, Überlagerungen und zurück*, Comment. Math. Helv. 55 (1980), 199–224 | `references/derived/text/riedtmann-algebren-darstellungskoecher-ueberlagerungen.ocr.txt`, §§1.5–1.6 and §2.1 Satz 2; structure and nilpotence statements visually checked in the preserved scan. |
| Riedtmann, *On the stable blocks of Auslander-algebras*, Trans. AMS 283 (1984), 485–505 | `references/derived/text/riedtmann-stable-blocks-auslander.ocr.txt`, introduction and statement of the A/D comparison. Exact derivative-cokernel equivalence not asserted. |
| Schedler, *Zeroth Hochschild homology of preprojective algebras over the integers*; [arXiv:0704.3278v3](https://arxiv.org/abs/0704.3278v3) | `references/items/arxiv/0704.3278v3/source/theorem-a2-3.tex`, lines 5703–5717 (`starprop`) and 6093–6150 (`dedz`, Theorem 13.1.1). |
| Etingof–Eu, *Hochschild and cyclic homology of preprojective algebras of ADE quivers*; [arXiv:math/0609006v2](https://arxiv.org/abs/math/0609006v2) | `references/items/arxiv/math-0609006v2/source/arxiv-source.tex`, §§2.2–2.3 and lines 331–338. Complex-field scope retained. |
| Kaplan, *Multiplicative preprojective algebras of Dynkin quivers*, J. Pure Appl. Algebra 227 (2023), article 107146; [arXiv:2104.08362v2](https://arxiv.org/abs/2104.08362v2) | `references/items/arxiv/2104.08362v2/source/arxiv-source.tex`, Lemma 3.8, HH₀ comparisons, §6.2. Its citation to Eu (2008), §5.3, is a secondary locator for the integral Frobenius theorem. |
| Gerstenhaber, *On the deformation of rings and algebras*, Ann. Math. 79 (1964), 59–103; [DOI](https://doi.org/10.2307/1970484) | `references/derived/text/gerstenhaber-deformation-rings-algebras-i.txt`, Chapter I, first twelve physical pages of original PDF; source SHA-256 `451f6be0f027c16d9ddd01dd7871fb35894dc145e0a6131b35a3a8c7f160bddb`. |
| Gerstenhaber–Schack, *Relative Hochschild cohomology, rigid algebras, and the Bockstein*, J. Pure Appl. Algebra 43 (1986), 53–74; [DOI](https://doi.org/10.1016/0022-4049(86)90004-6) | `references/derived/text/gerstenhaber-schack-relative-hochschild-cohomology.txt`, Theorem 1.2 and the Bockstein discussion. |
| Lowen, *Hochschild cohomology, the characteristic morphism and derived deformations*; [arXiv:0707.2602v1](https://arxiv.org/abs/0707.2602v1) | Source theorem `mainintro`, lines 318–320, and section beginning near line 981 on characteristic morphisms and obstructions. |
| Gustafson, *A footnote to the multiplicative basis theorem*, Proc. AMS 95 (1985), 7–8 | `references/derived/text/gustafson-footnote-multiplicative-basis.ocr.txt`, opening paragraph on printed p.7. Relevant to the field-assumption boundary in the companion audit. |

## C13. Coverage and remaining priority limits

The table below assigns every inventoried statement to a finding. “Unresolved” means its exact special formulation has no established predecessor in this audit; the cited finding still identifies surrounding antecedents. Definitions and unnumbered trace tables are addressed in C1–C10 even when absent from the inventory.

| Location | Statement label | Attribution disposition |
|---|---|---|
| `main.tex:157` | `theoremA` | C1; exact classical theorem |
| `main.tex:201` | `theoremB` | C1; exact classical theorem |
| `graded-category.tex:17` | `lem:nonbasic-basis` | C2; elementary/classical context |
| `graded-category.tex:97` | `lem:square-free` | C2; elementary/classical context |
| `graded-category.tex:200` | `lem:strict-radical-layers` | C2; exact graded theorem; related proof mechanism |
| `graded-category.tex:268` | `prop:graded-realization` | C2; exact graded theorem; related proof mechanism |
| `graded-category.tex:328` | `con:projective-algebra` | C1–C2; classical construction / realization context |
| `graded-category.tex:351` | `prop:projective-evaluation` | C1–C2; classical construction / realization context |
| `projective-rays.tex:17` | `lem:endpoint-chains` | C3; classical distributive/ray theory |
| `projective-rays.tex:103` | `cor:ray-transversal` | C3; classical distributive/ray theory |
| `projective-rays.tex:169` | `lem:ray-product-independent` | C3; classical distributive/ray theory |
| `projective-rays.tex:199` | `lem:ray-degree` | C3; related categorical grade; deduction |
| `projective-rays.tex:225` | `prop:projective-ray-product` | C3; related categorical grade; deduction |
| `scalar-normalization.tex:50` | `lem:mesh-walk-free` | C4; exact covering construction and theorem |
| `scalar-normalization.tex:145` | `lem:homogeneous-projection` | C4; classical cleaving mechanism |
| `scalar-normalization.tex:170` | `lem:lifted-projective-evaluation` | C4; related source-extension and descent theory |
| `scalar-normalization.tex:226` | `lem:poset-weights` | C4; related source-extension and descent theory |
| `scalar-normalization.tex:252` | `lem:source-basis-extension` | C4; related source-extension and descent theory |
| `scalar-normalization.tex:319` | `lem:scalar-object-values` | C4; related source-extension and descent theory |
| `scalar-normalization.tex:353` | `prop:scalar-normalization` | C4; related source-extension and descent theory |
| `scalar-normalization.tex:383` | `cor:graded-standard-form` | C1; exact classical theorem |
| `mesh-deformations.tex:54` | `prop:periodic-localization` | C5; stable-block antecedent; exact formulation unresolved |
| `mesh-deformations.tex:142` | `lem:deletion-brick` | C11; elementary deduction |
| `mesh-deformations.tex:168` | `prop:mesh-correction-spaces` | C5; stable-block antecedent; exact formulation unresolved |
| `mesh-deformations.tex:186` | `prop:filtered-normal-form` | C8; formal deformation method plus special calculation |
| `mesh-deformations.tex:209` | `cor:away-from-two-basis` | C1; exact classical theorem |
| `positive-deformations.tex:20` | `prop:residual-correction-spaces` | C5; stable-block antecedent; exact formulation unresolved |
| `positive-deformations.tex:65` | `prop:characteristic-two-normal-form` | C8; formal deformation method plus special calculation |
| `positive-deformations.tex:133` | `lem:flat-mesh-perturbations` | C8; exact flatness formulation unresolved |
| `positive-deformations.tex:195` | `cor:polynomial-mesh-flatness` | C8; exact flatness formulation unresolved |
| `positive-deformations.tex:239` | `lem:positive-ext-vanishing` | C8; special vanishing; exact priority unresolved |
| `positive-deformations.tex:319` | `prop:positive-module-lifting` | C8; classical obstruction theory; specific positive application |
| `weights-and-parameters.tex:42` | `lem:same-support-forms` | C11; explicit rescaling deduction |
| `weights-and-parameters.tex:88` | `prop:integral-ray-weights` | C4; related topology; formal abelianization |
| `weights-and-parameters.tex:176` | `lem:integer-weight-lifting` | C4/C11; related grading mechanism; exact package unresolved |
| `weights-and-parameters.tex:240` | `prop:primitive-parameter-characters` | C4/C11; related grading mechanism; exact package unresolved |
| `weights-and-parameters.tex:287` | `prop:hochschild-mesh-restriction` | C8; characteristic-map antecedent; exact comparison unresolved |
| `characteristic-two-construction.tex:39` | `prop:family-criterion` | C8/C11; formal family and weight criterion |
| `local-ray-geometry.tex:14` | `prop:dimension-induction` | C10; proof organization; priority unresolved |
| `local-ray-geometry.tex:138` | `lem:dimension-infinity` | C11; elementary deduction |
| `local-ray-geometry.tex:190` | `lem:representation-transfer` | C4; classical cleaving mechanism |
| `local-ray-geometry.tex:216` | `lem:unequal-endpoint-action` | C10; classical configuration setting; exact lemma unresolved |
| `local-ray-geometry.tex:272` | `lem:opposite-controls` | C10; classical configuration setting; exact lemma unresolved |
| `local-ray-geometry.tex:418` | `prop:intrinsic-span-product` | C3/C10; classical stem associativity; special formula unresolved |
| `local-ray-geometry.tex:456` | `cor:active-zero-pairs` | C10; classical configuration setting; exact lemma unresolved |
| `local-ray-geometry.tex:476` | `lem:whole-paths` | C10; classical configuration setting; exact lemma unresolved |
| `primitive-ray-equations.tex:86` | `lem:successor-substitutions` | C10; classical configuration setting; exact lemma unresolved |
| `primitive-ray-equations.tex:144` | `lem:primitive-cyclic-corners` | C10; classical configuration setting; exact lemma unresolved |
| `primitive-ray-equations.tex:252` | `lem:external-hom-chain` | C10; classical configuration setting; exact lemma unresolved |
| `primitive-ray-equations.tex:294` | `prop:controlled-contours` | C10; classical configuration setting; exact lemma unresolved |
| `primitive-ray-equations.tex:358` | `prop:proper-ray-products` | C10; classical configuration setting; exact lemma unresolved |
| `integral-partial-lifts.tex:33` | `thm:integral-partial-lifting` | C9/C10; exact integral package unresolved |
| `integral-partial-lifts.tex:60` | `lem:centralizer-ray-algebra` | C9/C10; exact integral package unresolved |
| `integral-partial-lifts.tex:124` | `lem:two-sided-factor-paths` | C9/C10; exact integral package unresolved |
| `integral-partial-lifts.tex:147` | `lem:one-sided-path-coefficients` | C9/C10; exact integral package unresolved |
| `integral-partial-lifts.tex:203` | `lem:crown-output-comparison` | C9/C10; exact integral package unresolved |
| `integral-deformations.tex:36` | `prop:fixed-integral-companion` | C8/C9; classical obstruction method; special integral model |
| `integral-deformations.tex:109` | `lem:mod-four-comparison` | C9; specialized comparison/coverage unresolved |
| `integral-deformations.tex:158` | `prop:integral-bockstein` | C9; classical connecting map; special surjectivity unresolved |
| `integral-deformations.tex:188` | `cor:zero-supported-coverage` | C9; specialized comparison/coverage unresolved |
| `binary-families.tex:31` | `prop:indicator-cocycles` | C3/C8/C10; classical/formal ingredients; special support geometry |
| `binary-families.tex:101` | `prop:zero-product-family` | C3/C8/C10; classical/formal ingredients; special support geometry |
| `main-theorems.tex:57` | `thm:final-basis` | C1; exact classical theorem |
| `main-theorems.tex:79` | `thm:final-standardness` | C1; exact classical theorem |
| `periodic-mesh-calculations.tex:20` | `prop:periodic-tree-model` | C5; classical tree theorem; explicit topological model |
| `periodic-mesh-calculations.tex:267` | `lem:periodic-scalar-gauges` | C5; explicit coefficient normalization; priority unresolved |
| `periodic-mesh-calculations.tex:334` | `lem:twisted-trace-surjection` | C6; ordinary trace antecedent; twisted/sheet comparison unresolved |
| `periodic-mesh-calculations.tex:376` | `lem:star-return-reduction` | C6; exact ordinary star/trace predecessor; twisted extension separate |
| `periodic-mesh-calculations.tex:400` | `lem:arm-trace-reduction` | C6; exact ordinary star/trace predecessor; twisted extension separate |
| `periodic-mesh-calculations.tex:563` | `lem:d4-four-return` | C7; Frobenius/socle antecedent; retain all-field proof |
| `periodic-mesh-calculations.tex:639` | `lem:e78-traces` | C6; known ordinary trace groups; explicit reductions retained |
| `periodic-mesh-calculations.tex:777` | `lem:e7-sixteen-return` | C7; Frobenius/socle antecedent; retain all-field proof |
| `characteristic-two-mesh-calculations.tex:132` | `lem:d-top-paths` | C7; Frobenius/socle antecedent; retain all-field proof |
| `characteristic-two-mesh-calculations.tex:330` | `lem:integral-mesh-cokernels` | C6/C9; ordinary input known; full mesh calculation distinct |
| `local-ray-restrictions.tex:79` | `lem:tree-quotient` | C11; elementary deduction |
| `local-ray-restrictions.tex:416` | `lem:nondeep-two-object-return` | C10; classical configuration setting; exact lemma unresolved |

The search began with the local catalog and followed the sources cited by Bongartz, Bretscher–Gabriel, Iyama, and the preprojective-algebra literature. Targeted public searches included combinations of “multiplicative basis”, “mesh deformation”, “Bockstein”, “integral preprojective”, “torsion HH₀”, and “Dynkin”. Recent related work led to Kaplan's comparison. No search result or absence of a result is used to certify priority.

The boundaries remain explicit: the Kupisch original and the further Etgü–Lekili/Lekili–Ueda antecedents cited through Kaplan were not independently read; an exact theorem-by-theorem comparison of the local coefficient calculations with all BGRS configurations has not been established; and no exact predecessor was identified for the assembled partial-lift/modulo-four/zero-support construction. These do not prevent the concrete attribution corrections above. They do prevent an unqualified assertion that every remaining lemma is new.

## Recommended revision order

1. Correct the historical comparison of standard-form constructions; add Iyama's matching theorems and Bongartz–Gabriel's covering theorem locally.
2. Identify the stem product and credit the ordinary trace tables to Schedler.
3. Add Riedtmann, Gerstenhaber–Schack, Gerstenhaber, and module-deformation references at the points where their constructions enter.
4. Rewrite the contribution paragraph around the specific deformation route and integral coverage argument, with unresolved priority stated conservatively.
5. Apply the useful generalizations in the companion audit while preserving credit for the broader classical results.

## Canonical implications

The proof's mathematical status is unchanged. The manuscript's bibliography and historical comparison are not yet adequate for a novelty claim about the intermediate theory. The ordinary integral ADE trace tables and the mesh-walk graph theorem must be treated as known results, and the span product as classical stem-category composition. These corrections should guide any future manuscript revision; this note does not revise the manuscript.
