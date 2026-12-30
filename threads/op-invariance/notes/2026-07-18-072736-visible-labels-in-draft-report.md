Date: 2026-07-18T07:27:36+09:00
Agent: codex
Type: synthesis

# Visible labels in the detailed draft report

Enabled the standard `showkeys` package in
`representation-directed-graded-op-detailed-proof.tex`, following the draft
switch used in the owner's TeX sources.  The regenerated PDF displays ordinary
full-size label and reference keys for line-by-line review.  Long marginal keys
are intentionally allowed to exceed the physical page boundary, as requested;
this is a review draft rather than a publication-layout version.

The source compiles successfully in two `pdflatex` passes to a 27-page PDF.
There are no undefined references or compilation errors.  The log retains the
same two local overfull-box notices already present in the manuscript.

## Proposed ledger changes

- None.  This is a presentation-only revision and changes no mathematical
  claim or evidence status.
