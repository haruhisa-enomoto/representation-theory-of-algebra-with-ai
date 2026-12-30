Date: 2026-07-16T13:26:39+09:00
Agent: claude
Type: computation
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# The knitting target is column-only; tau-witness is partial

Refining `2026-07-16-132321-claude-knitting-failure-localization.md` by
classifying every negative Schur entry on six controls (now including
inward A3 and hereditary D4, 529 Schur-failure cases in total):

1. **Column-only.**  Every negative entry lies in a violation's COLUMN
   (`[Z, T_Y] > [Z, Y]` with `Y` the violation as target); the row form
   never occurs.  The general knitting converse target therefore
   simplifies to: a violation's fake trace always overshoots the true
   Hom INTO the violation somewhere.
2. **`Z = tau Y` is a frequent but not universal witness** (9/9 on
   cyclic C3, 4/4 on `res7_k2`, 1/1 on lollipop, but 43/63 on the string
   2-cycle, 9/13 on inward A3, 232/439 on D4 — in some remaining cases
   `tau Y` lies in `E` itself, so the entry is outside the Schur
   complement and the witness must sit elsewhere in the column).
3. Violations are never projective (a projective in `Fac(add E)` splits
   into `add E`), so `tau Y` always exists.

Proof-shape consequence: the target inequality lives in the pairing
`Hom(-, Y)` against `Hom(-, T_Y)` restricted to the complement of `E` —
one-sided, dual to the trace data, with the AR translate as the leading
witness candidate and the epi `E' ->> Y` (right approximation, exact on
`E`-homs) as the structural input.  The natural formula to drive it is
the AR/Auslander defect of the approximation sequence
`0 -> N -> E' -> Y -> 0` evaluated against `Hom(-, tau Y)`-type
functors; this is the scoped analytic core for the next wave.

## Proposed ledger changes

- Refine the O14/claim-93 knitting record: target is column-only
  overshoot (six-control exhaustive scope), tau-translate witness
  partial; the AR-defect evaluation of the approximation sequence is the
  queued analytic step.
