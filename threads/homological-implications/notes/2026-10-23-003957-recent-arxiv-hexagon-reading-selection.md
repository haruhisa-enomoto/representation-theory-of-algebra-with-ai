# Recent arXiv and Hexagon papers for further research

Date: 2026-10-23T00:39:57+09:00
Agent: Codex (GPT-6)

Eight papers newly acquired on 23 October 2026 give useful starting points in
homological representation theory, dg methods, and finite representation type.
The reader is assumed to know module categories, projective resolutions and
derived categories. My first choices are Coulembier–Heng for developing new
homological methods, Hanihara for dg and approximation theory, and Tang's two
Gorenstein-symmetry reductions for work on that existing conjecture.

This is a reading selection. Bibliographic records, abstracts and selected
introductory statements were inspected; proofs were not audited. Statements
below describe what the papers report and remain unverified for canonical use.
The proposed investigations are agent suggestions, without a claim of novelty
or unresolved status. No campaign or research thread is started here.

The subsequent [statement and presentation comparison](2026-10-23-075749-october-literature-comparisons-and-citation-updates.md)
integrates these sources into the existing notes and catalogs and records
which results overlap and which have different scopes.

## Newly acquired arXiv papers

1. **Kevin Coulembier and Edmund Heng, A subcategory with remarkable homological
   properties via actions of tensor categories** —
   [arXiv:2610.17646v1](https://arxiv.org/abs/2610.17646v1), 13 October.
   Over an algebraically closed field, an action of a finite tensor category C
   on mod A gives the subcategory
   add{P ⊗ M : P projective in C, M in mod A}, where ⊗ denotes the action.
   The paper reports that this subcategory is functorially finite, generates
   and cogenerates mod A, is closed under Auslander–Reiten translation, and
   computes the little finitistic dimension using projective dimensions over A.
   **First investigation:** identify actions on concrete tensor-product algebras
   for which this subcategory has an explicit finite additive generator;
   determine what makes its projective dimensions easier to compute.
   This connects to the homological-implications thread without reviving the
   excluded subcategory Auslander–Solberg bridge.
   Source: `results.tex`, lines 325–365 and 498–525.

2. **Norihiro Hanihara, Truncation of dg categories and connective resolutions** —
   [arXiv:2610.08218v1](https://arxiv.org/abs/2610.08218v1), 6 October.
   The paper relates dg truncation to coherent functors and introduces
   connective resolutions. Its introductory theorem gives a resolution of
   global dimension at most n+2 when every object admits a right approximation
   resolution of length at most n by a fixed full subcategory.
   **First investigation:** test this hypothesis on the finite dg windows
   already studied in extended-module-categories, and compare the resulting
   localization with the existing dg mesh descriptions. The finite resolution
   hypothesis must be established separately.
   Source: `ncr.tex`, lines 148–197 and 210–225.

3. **Leonardo Alarcon, María Andrea Gatica and Marcelo Lanzilotta, Locally
   Gorenstein algebras, a generalization of Gorenstein algebras** —
   [arXiv:2610.23592v1](https://arxiv.org/abs/2610.23592v1), 16 October.
   A module is locally Gorenstein here when its positive Ext groups vanish
   against every indecomposable projective occurring in its minimal resolution.
   The paper reports finiteness bounds when all n-th syzygies have this property.
   **First investigation:** compare the condition on known triangular and
   Morita-context examples with semi-Gorenstein-projectivity; determine which
   projectives occur in their infinite resolutions. The class is not generally
   closed under direct sums, an important constraint on any subcategory approach.
   Source: `Locally_Gorenstein_algebras,_a_generalization_of_Gorenstein_algebras.tex`,
   lines 308–365 and 643–690.

4. **Christof Geiss, Carolin Hartung, Daniel Labardini-Fragoso and Jan Schröer,
   Minimal presentations of finite-dimensional representations of pseudocompact
   algebras** — [arXiv:2610.18805v1](https://arxiv.org/abs/2610.18805v1), 13 October.
   This supplies formulas for minimal projective and discrete-injective
   presentations over basic pseudocompact algebras, with applications to
   representation-theoretic g-vectors in arbitrary characteristic.
   **First investigation:** specialize the presentation formulas to completed
   quiver algebras used in the brick and g-vector work, then compare with finite
   quotients. This is selected for its module-presentation methods.
   Source: `g-vectors-V2.tex`, lines 344–408.

## Newly acquired Hexagon papers

All four works below are by **Qiyue Tang**. Their records declare mixed human
and AI text and human understanding of some parts. These declarations and
reported automated reviews are provenance, not independent verification here.

5. **Reduction of the Gorenstein symmetry conjecture to finite prime fields** —
   [hexagon:2610.00397v1](https://hexagonmath.org/2610.00397v1), 20 October.
   Reports equivalence of the conjecture over all fields with its restriction
   to finite prime fields, including a fixed-characteristic version.
   **First investigation:** compare the finite matrix certificates and
   specialization argument with the field reductions already recorded in
   gorenstein-symmetry-proof. Determine which dimensions are preserved under
   specialization and which can increase under restriction of scalars.
   This is a reduction, not a resolution of Gorenstein symmetry.
   Source: `main2.tex`, lines 50–115; Sections 2–4.

6. **A reduction of the Gorenstein symmetry conjecture to gendo-symmetric
   algebras** — [hexagon:2610.00396v1](https://hexagonmath.org/2610.00396v1),
   20 October. Uses E(A) = End over T(A) of T(A) ⊕ A, with A a right module
   through the quotient of its trivial extension T(A) = A ⋉ D(A).
   It reports dim E(A) = 5 dim A, a bound on left self-injective dimension,
   and descent of finite right self-injective dimension to A.
   **First investigation:** compare this construction with the repository's
   endomorphism-algebra methods and examine whether its bounds can be sharpened
   in the self-injective-dimension-two case.
   Source: `main.tex`, lines 50–95.

7. **Counterexamples to the weakly Gorenstein symmetry conjecture** —
   [hexagon:2610.00436v1](https://hexagonmath.org/2610.00436v1), 21 October.
   Reports a 29-dimensional example and a 145-dimensional gendo-symmetric
   example over fields containing an element of infinite multiplicative order.
   **First investigation:** compare the Jorgensen–Sega module, the eventual-Ext
   detector and the 29-dimensional triangular construction with the repository's
   existing example, translating left and right conventions explicitly.
   The gendo-symmetric extension is an additional comparison target. Matching
   dimensions alone do not establish that the constructions coincide.
   Both self-injective dimensions are reported infinite, so these are not
   counterexamples to ordinary Gorenstein symmetry.
   Source: `WGSC_counterexamples_v2.tex`, lines 43–63 and 444–604;
   [existing thread](../../weak-gorenstein-symmetry-counterexample/LEDGER.md).

8. **Hall polynomials for representation-finite algebras** —
   [hexagon:2610.00403v1](https://hexagonmath.org/2610.00403v1), 20 October.
   Reports integer Hall polynomials for all representation-finite algebras over
   finite fields. The counting identities are over conservative extensions:
   extensions under which every indecomposable remains indecomposable.
   **First investigation:** understand the defect-module counting formula and
   its dependence on the Auslander–Reiten mesh; compare standard and nonstandard
   characteristic-two examples before using the general theorem. This is close
   to the repository's finite-category and multiplicative-basis work.
   Source: `main.tex`, lines 49–73 and Section 2.

## Strong recent choices already in the collection

- **Han–He, Ideal filtrations and stabilization in alternating HRS tilting**,
  [arXiv:2610.14914v1](https://arxiv.org/abs/2610.14914v1), 10 October.
  Particularly close to the CE/KE realization work: compare its stabilization
  filtration with the obstruction to realizing a pair of compatible cuts.
- **Yan–Zhu, A Counterexample To The TF-cone Conjecture**,
  [arXiv:2610.14814v2](https://arxiv.org/abs/2610.14814v2), revised 14 October.
  A concrete tensor-product algebra separates a TF equivalence class from
  the ray of canonical summands. A useful reading exercise is to distinguish
  precisely this failure from Demonet's integral-point conjecture.
- **Bobiński–Schröer, E-symmetric algebras I**,
  [arXiv:2610.17070v1](https://arxiv.org/abs/2610.17070v1), 12 October.
  Compare its Auslander–Reiten symmetry conditions with the E-invariant methods
  in the brick work. E-symmetry and E-finiteness are different conditions.

## Local access and acquisition record

For each identifier above, the local directory is
`references/items/arxiv/<versioned-id>/` or
`references/items/hexagon/<versioned-id>/`. Every newly acquired item has
`original/paper.pdf`, an original source archive, unpacked `source/`, and
`item.json`. Hexagon items also include `original/work.json` and BibTeX.
Source filenames and line locators above are relative to that item's `source/`.

The four new arXiv IDs are `2610.08218v1`, `2610.23592v1`, `2610.17646v1`,
and `2610.18805v1`. The four new Hexagon IDs are `2610.00397v1`,
`2610.00396v1`, `2610.00436v1`, and `2610.00403v1`.
The repository fetch helpers updated the local catalogs and passed their
selected-item audits. Hexagon downloads also passed the helper's published
PDF and source hash comparisons; all declared source files were present.
The artifacts remain in the ignored reference workspace. No `data/` files
were produced.

Discovery covered the October math.RT listing and its cross-lists, topic
searches on Hexagon, and the existing catalog. This is a focused selection,
not an exhaustive survey of September–October or all arXiv categories.
Enomoto's Hexagon paper on the third Brauer–Thrall conjecture was recognized
as the owner's own work and is not counted as a new external recommendation.
No forward-citation or novelty clearance was performed; that belongs to
selection of a concrete research target.
