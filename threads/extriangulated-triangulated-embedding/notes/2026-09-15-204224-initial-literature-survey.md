Date: 2026-09-15T20:42:24+09:00
Agent: Codex
Type: literature survey and initial assessment

# Realizing extriangulated categories inside triangulated categories

## Question and current answer

Given (C,E,s), does there exist a fully faithful additive F: C → T into a
triangulated category, with extension-closed essential image and a natural
isomorphism E(C,A) ≅ T(FC,FA[1]) compatible with s and distinguished triangles?
The ambient category may be arbitrary, rather than algebraic or topological.
No Hom-finiteness or field hypothesis is part of the owner's question.

The survey supports **open**, not a positive theorem or a known
counterexample. Gorsky–Nakaoka–Palu explicitly state this precise question
as unknown in the introduction of their version of record, published
2026-08-03, as well as in the 2021 preprint. Absence of a later settlement
in this search is evidence of current literature status, not proof of
universal nonexistence of a settlement.

## Source identities and version control

- **G:** Mikhail Gorsky, Hiroyuki Nakaoka, Yann Palu, *Positive and negative
  extensions in extriangulated categories*,
  [arXiv:2103.12482v1](https://arxiv.org/abs/2103.12482v1) (2021);
  [Mathematische Zeitschrift 313, article 89 (2026)](https://doi.org/10.1007/s00209-026-04051-2).
  The published HTML introduction, first paragraph, was checked separately
  for the open-question statement. The local preprint file is
  `references/items/arxiv/2103.12482v1/source/Extensions_in_extriangulated_categories-arXiv.tex`.
- **K:** Jona Klemenc, *The stable hull of an exact ∞-category*,
  [arXiv:2010.04957v2](https://arxiv.org/abs/2010.04957v2) (2022 revision).
  Local source directory: `references/items/arxiv/2010.04957v2/source/`.
- **C:** Xiaofa Chen, *Exact dg categories II: The embedding theorem*,
  [arXiv:2406.11226v1](https://arxiv.org/abs/2406.11226v1) (2024).
  Local file: `references/items/arxiv/2406.11226v1/source/Exact_dg_categories_II_Embedding_Theorem.tex`.
  The 2026 published version has different numbering; statements below
  are checked against the pinned arXiv source, not silently transferred
  to that numbering.
- **A:** Takahide Adachi, Haruhisa Enomoto, Mayu Tsukamoto, *Intervals of
  s-torsion pairs in extriangulated categories with negative first extensions*,
  [arXiv:2103.09549v1](https://arxiv.org/abs/2103.09549v1) (2021).
  Already local: `references/items/arxiv/2103.09549v1/source/arxiv-source.tex`.
- **M:** Nao Mochizuki, Yasuaki Ogawa, *An enhanced extriangulated subquotient*,
  [arXiv:2505.15534v2](https://arxiv.org/abs/2505.15534v2) (2025 revision).
  Local file: `references/items/arxiv/2505.15534v2/source/main.tex`.

Original sources were fetched with the repository helper and preserved.
The following are statement-and-scope checks, not independent proof audits
of all cited papers. TeX suffices for the checked statements; no extraction
or diagram-dependent transcription was needed.

## Positive embedding results

**K, `intro.tex`, lines 18–58:** Theorem 1 constructs the stable hull of a
small exact ∞-category. Its unit is fully faithful, preserves and reflects
exact sequences, and has extension-closed image. The homotopy category of
the stable hull is triangulated. **G, lines 3367–3371**, explicitly gives
the application to topological extriangulated categories, citing the
Nakaoka–Palu comparison, Proposition 4.28. This matches Claim 1.
The exact enhancement is an assumption. K's `size_considerations.tex`
also cautions that this construction need not preserve local smallness
for unrestricted large categories; this survey records the small version.

**C, lines 1974–2040**, Proposition-Definition labelled `algebraic`, proves
the three-way characterization in Claim 2, including equivalence of the
extriangulated structures, rather than only additive categories.
The implication from an exact dg enhancement uses connective truncation
and the embedding theorem. The quotient formulation uses an ideal generated
by identities of projective-injective objects, not an arbitrary ideal.
The exact category B need not be Frobenius and P₀ need not exhaust its
projective-injectives. Taking P₀ empty covers ordinary small exact categories.
Every triangulated category itself is also an immediate positive case of
the owner's question, by the identity realization.

Consequently the difficult residual question permits categories lacking
known enhancements. Nonexistence of an enhancement alone would not be
a counterexample: the target in the question need not admit one either.
The stable triangulated quotient of a Frobenius extriangulated category
must likewise not be mistaken for a fully faithful embedding of that category.

## Recent closure results

**M, lines 1595–1628**, the proposition labelled
`prop:bijection_between_substructures` and its following sentence, identify
closed subbifunctors with exact dg substructures and state preservation of
algebraicity. This matches Claim 3, so merely choosing fewer conflations
inside an algebraic example cannot produce a counterexample.

**M, lines 3041–3051**, the corollary labelled `cor:algebraic_subquotient`,
states: if an algebraic extriangulated category satisfies (WIC), and N is
extension-closed and closed under direct summands, then their subquotient
C_N/N remains algebraic. This is a specified relative structure followed
by localization, not a statement about every quotient of an additive
category. It further limits naive quotient-based candidate searches.

## Negative extensions and the obstruction question

**A, lines 194–245**, Definition `def:negative_ext` and Example `ex_neg`,
give the precise necessary condition in Claim 4. For each conflation
A → B → C and each W, a negative first extension bifunctor must supply
natural connecting maps making these sequences exact:

    E⁻¹(W,A) → E⁻¹(W,B) → E⁻¹(W,C) → Hom(W,A) → Hom(W,B)
    E⁻¹(C,W) → E⁻¹(B,W) → E⁻¹(A,W) → Hom(C,W) → Hom(B,W).

An ambient triangulated category supplies this bifunctor by negative
shifts. This is a necessary condition; this survey establishes no converse.
It does not assert that every extriangulated category has such a structure.

There is an important distinction between existence of some compatible
negative extension structure and agreement of particular one-sided
derived-functor constructions. **G, lines 2626–2636**, Example
`ExNonBivariant`, exhibits disagreement of E_I⁻¹ and E_II⁻¹ in a full
extension-closed subcategory of Dᵇ(mod K A₄), even with enough projective
and injective objects. Thus that disagreement cannot obstruct realization.
**G, lines 2600–2618**, and **A, lines 249–280**, also explain that negative
extensions can depend on the embedding. No universality of an arbitrary
ambient negative extension bifunctor is being assumed here.

## Search coverage and follow-up leads

The local catalog was searched first for extriangulated categories (16
matches). Public searches covered embedding, realization, counterexamples,
stable hulls, enhancements, and negative first extensions.

The repository forward-citation helper was run for G. An initial identifier
query failed with Semantic Scholar HTTP 429 and unresolved OpenAlex metadata.
A subsequent exact-title query succeeded: Semantic Scholar returned 31
records, OpenAlex 5, and deduplication gave 33. Both providers reported
complete pagination. These are discovery counts, not mathematical results;
coverage of the literature remains nonexhaustive.

The most relevant follow-up identified there was Chen's embedding theorem,
checked above. Gorsky–Nakaoka–Palu's
[hereditary sequel, arXiv:2303.07134v2](https://arxiv.org/abs/2303.07134v2),
was inspected at abstract level: it advertises sufficient conditions for
balanced negative extensions in hereditary categories, not a general
embedding theorem. This is a reading lead, not verified theorem evidence.
M was found by targeted enhancement/quotient searches and checked above.
Tattar's work on right triangulated categories and semi-equivalences is
another special-case lead, not a claim added to this catalog.

## Initial judgment

This is a substantive open realization problem. Most familiar constructions
from exact categories, dg categories, and their controlled substructures
already lie on the positive side. The obstacle to a general positive
construction is to add shifts and cones while preserving the original
morphisms and precisely the specified degree-one extensions.

My preferred first diagnostic, if further work is authorized, is existence
of a negative first extension structure with its two exactness requirements.
It is intrinsic and necessary without restricting the target to enhanced
triangulated categories. A counterexample would have to exclude every
possible such structure, and success in constructing one would still leave
the realization question open. The present evidence gives no strong basis
for predicting a universal yes or no. No serious proof construction,
counterexample search, or computation has been undertaken.

## Canonical implications

Create the owner-authorized thread, record the general question as open,
and retain the positive boundary and necessary condition in Claims 1–4.
The authorized reconnaissance is complete; a subsequent proof or
counterexample investigation awaits the owner's next direction.
