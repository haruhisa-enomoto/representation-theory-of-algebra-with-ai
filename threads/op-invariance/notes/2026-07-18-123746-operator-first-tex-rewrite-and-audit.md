Date: 2026-07-18T12:37:46+09:00
Agent: codex
Type: synthesis

# Operator-first TeX rewrite and audit

The owner authorized a further rewrite of
`representation-directed-graded-op-categorical-proof.tex` after observing
that the previous draft displayed many matrices without first identifying the
canonical linear operations they represented.  The revised manuscript now
takes the following maps as primary:

- the Cartan map from the split Grothendieck group of `mod A` to the ordinary
  Grothendieck group of functors, and its Euler inverse;
- the mixed representable/simple map and the restriction--defect operator
  controlling quotient closure by preservation of the natural positive cones;
- the truncated ambient Euler operator, identified on reduced supports with
  the intrinsic Euler operator of the ideal factor;
- the occurrence Euler operator attached to the Auslander--Reiten word.

The old Hom, mesh, complementary-basis, and principal-block matrices have been
removed from the proof.  Their former calculations are now statements about
these canonical maps.  Only two kinds of coordinates remain: the canonical
occurrence coefficient needed in the first-nonreduced-prefix argument, and the
standard type-A rank matrix in the second working example.  The sorting proof
expresses the positive case as a Hom dimension in an actual ideal factor and
isolates the negative case in one explicit telescoping identity for the two
root-coordinate update sequences.

The rewrite preserves the two detailed working examples and their
Auslander--Reiten quivers.  It also makes the relevant representation-directed
hypotheses explicit in the operator, suffix, and first-divergence statements.
A final notation audit separated position sets from the corresponding sets of
indecomposable modules by introducing `Omega_D` and `E_D`; it also corrected a
bound-variable error in the displayed first-occurrence height calculation and
renamed the last stale matrix-era visible label.

Four read-only audits covered the categorical closure argument, the
factor/sorting argument, the end-to-end operator types and inverse orientations,
and TeX/notation consistency.  Their reported issues were incorporated.  The
final source has 141 distinct labels, all 157 references resolve, and no stale
proof-matrix symbols remain.  Two compilation passes with

```text
pdflatex -interaction=nonstopmode -halt-on-error representation-directed-graded-op-categorical-proof.tex
```

produce a 34-page PDF without undefined references or citations.  The remaining
overfull boxes are the intentionally visible draft labels and long running
title.  This is an expository reformulation of the existing proof package:
claim 124 remains `proved/agent` and has not been owner-checked.

## Proposed ledger changes

- Synchronize the ledger and claim catalog through this note.
- Record the operator-first TeX/PDF as the current owner-authorized exposition
  of claim 124, with no correctness-status change.
- Describe claim 123's remaining noncategorical step as the canonical
  occurrence-coefficient first-divergence calculation, not as a signed-path
  matrix argument.
