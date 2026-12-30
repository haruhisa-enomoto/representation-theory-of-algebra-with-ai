Date: 2026-07-19T08:14:51+09:00
Agent: codex
Type: synthesis

# Publication-voice and operator-example TeX revision

## Scope

The owner authorized a publication-oriented rewrite of
`representation-directed-graded-op-categorical-proof.tex`.  The mathematical
target and proof mechanism are unchanged: this is an expository revision of
claim 124, not a new proof campaign or a claim-status change.

## Revision

- Replaced the internal phrase “graded opposite symmetry” in the title,
  abstract, and introduction by the concrete problem of comparing the
  quotient-closed and submodule-closed lattices.
- Rewrote the introduction around the rank-profile conjecture, the
  representation-directed theorem, and the stronger sorting-lattice
  description.  The relation with Campanini--Fedele--Yıldırım,
  Oppermann--Reiten--Thomas, Armstrong, and Bruhat order is now stated at the
  point where it is mathematically relevant.
- Strengthened the main theorem statement to include the opposite
  sorting-lattice model, the module-labelled-word dependence, and the induced
  closure, rank, meet, join, and Hasse data.  The detailed lattice proof
  remains in the later sorting-lattice corollary.
- Replaced the full closure enumerations in Section 4 by targeted operator
  tests: a positive and a negative support for
  `k(1->2->3)/rad^2`, and a negative deleted-simple defect produced by a
  quotient of a direct sum in the larger bound-quiver example.  Later example
  sections cite these calculations and add only their sorting or Bruhat
  interpretation.
- Moved the compact quotient/submodule implications for the radical-square-zero
  example to its completed lattice calculation.  The rank polynomials of all
  three examples are now derived from their Coxeter intervals rather than
  from prior brute-force enumeration.
- Dissolved the audit-style “external inputs” section.  Standard
  Auslander--Reiten, no-multiple-arrow, Iyama, and Coxeter inputs are cited
  inline.  A short ordinary section now records exactly where finite
  dimensionality, representation-finiteness, directedness, algebraic
  closedness, and basicness enter.
- Retained `showkeys` at the owner's request, as this is still a proof-reading
  draft.

The compiled PDF decreased from 42 to 37 pages.  The reduction removes
duplicated enumerations and audit prose; the representation-directed lifting
lemma, factor-Euler argument, occurrence-coefficient argument, complete
radical-square-zero Hasse diagram, and full left/right support appendix remain.

## Verification

- Compiled twice with
  `pdflatex -interaction=nonstopmode -halt-on-error`.
- The resulting PDF has 37 pages.
- The final log has no undefined citations, undefined references, or duplicate
  labels.
- A source-level comparison found no referenced label without a definition and
  no citation key without a bibliography item.
- `git diff --check` passes.
- Visually inspected the first page, the operator examples, and the
  radical-square-zero Coxeter/Hasse pages.  The label boxes extending into the
  margins are the intentionally visible `showkeys` output.

## Proposed ledger changes

- Advance the synchronization cutoff to this note.
- Record the 37-page publication-voice rewrite and the targeted operator
  examples as the current owner-facing TeX/PDF artifacts for claim 124.
- Add this note to claim 124's evidence without changing its `proved/agent`
  status.
