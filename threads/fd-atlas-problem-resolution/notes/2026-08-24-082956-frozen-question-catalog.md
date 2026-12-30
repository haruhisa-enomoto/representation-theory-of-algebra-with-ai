# Frozen FD Atlas question-catalog audit

Date: 2026-08-24T08:29:56+09:00
Agent: codex
Type: source extraction

## Result

The December 29, 2023 snapshot of Jan Schröer's *Atlas of
Finite-Dimensional Algebras* contains 70 catalog records under the thread's
actionable-open-item boundary:

- 64 numbered conjectures, problems, and questions in magenta boxes;
- the numbered but unboxed Question 5.18; and
- five prose records identifying precise missing determinations,
  characterizations, converses, or reconstructions.

The source-order transcription is frozen as `FDA23-001`--`FDA23-070` in
[`QUESTIONS.md`](../QUESTIONS.md). Record `FDA23-027` contains the two
successive, explicitly related missing computations in the same modular
symmetric-group paragraph: simple-module dimensions and first extensions
between the simples.

## Source identity

- Catalog ID: `book:schroer-fd-atlas-2023`
- Title-page date: December 29, 2023
- PDF length: 365 pages
- SHA-256:
  `d2d23a244ca50ac47cc527cff8b34df7f4f8a80842d04af6854b1d56094a067d`
- Original:
  `references/items/books/schroer-fd-atlas-2023/original/FD_Atlas.pdf`
- Reusable page-delimited derivative:
  `references/derived/text/schroer-fd-atlas-2023.txt`

The author-site URL is mutable, so the digest and title-page date, rather than
the URL alone, define the frozen source boundary.

## Extraction and verification

The first whole-document pass inspected PDF drawing objects. The magenta fill
color `(0.989, 0.898, 0.937)` recovered 64 mathematical boxes, in addition to
the explanatory sample on page 9. The second whole-document pass searched the
page-delimited text independently for numbered labels and open-problem cues.
It recovered Question 5.18, which is not magenta-boxed, and the five prose
records on pages 117, 175, 217, 219, and 231.

All pages containing included material were rendered and visually checked:

```text
24, 26, 38--42, 114, 117, 123, 138, 145, 151, 154, 173, 175,
204--205, 217, 219, 231, 239--251, 267, 270--271, 296,
309--311
```

The final structural audit found 70 compact-index IDs, 70 detailed-entry IDs,
70 unique IDs, and no sequence mismatch.

## Boundary decisions

Prose was admitted only when the atlas identifies a specific mathematical
object or class and a definite missing determination, characterization,
converse, or reconstruction. This admits:

- reconstruction of a 2-Calabi--Yau category from its tilted algebra;
- an intrinsic characterization of monomial algebras;
- classes for which weak non-negativity of the Tits form forces tameness;
- an intrinsic characterization of tree algebras; and
- the two related basic-data problems for modular symmetric-group algebras.

Generic invitations to understand a subject, future additions, rhetorical
questions answered immediately, historical conjectures already presented as
theorems, and statements described only as difficult were excluded. In
particular, the broad call for a deeper understanding of the tame--wild
dichotomy is a research aspiration, not a proposition or bounded
classification task.

## Source anomalies preserved

- Immediately before Conjecture 2.9, the atlas says that implication
  `(ii) => (i)` of Theorem 2.8 holds without the finite-global-dimension
  assumption. With the theorem's displayed labels, that is identical to
  Conjecture 2.9. The frozen catalog records this internal conflict rather than
  silently repairing it.
- Problem 10.7 prints “Nagasa”; the surrounding definition and cited author
  use “Nagase,” which the catalog records as a transparent spelling
  normalization.
- Conjecture 13.61 labels the arrow out of `T_3` by `f_4`. The catalog records
  the typo and uses the consecutive indexing required by the quantified
  condition on `Im(f_i)`.

## Scope limit

This audit establishes what the 2023 atlas presents as open. It does not
establish present-day mathematical status. A source-listed item remains in the
frozen catalog even if the later literature audit finds a complete solution,
counterexample, equivalent-strength reformulation, or only class-specific
progress.

## Canonical implications

- Use `QUESTIONS.md` and `FDA23-001`--`FDA23-070` as the immutable source
  coordinates for the 2023 snapshot.
- Put mutable present-day status, literature evidence, and subclass results in
  `STATUS.md` and per-record dossiers rather than rewriting source claims.
