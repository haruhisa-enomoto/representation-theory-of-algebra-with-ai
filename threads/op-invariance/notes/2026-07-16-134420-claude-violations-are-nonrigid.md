Date: 2026-07-16T13:44:20+09:00
Agent: claude
Type: proof
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Violations are non-rigid: Ext^1(Y, Y) != 0 under the package

## Theorem (proved, base case)

Let `A` be representation-finite over an algebraically closed field, `E`
a subset satisfying the numerical package (unimodular `H_EE`, trace
columns `u >= 0`, Schur `>= 0`), and `Y` a first-round violation whose
minimal approximation kernel lies in `add E` (base case).  Then

    Ext^1(Y, Y) != 0.

*Proof.*  The package gives `T_Y <=_Hom Y` with `T_Y != Y` and
`delta(X) := [X, Y] - [X, T_Y]` satisfying `delta(Y) = delta_Y >= 1`
(the sequence cannot split, `2026-07-16-133606`).  Zwara's Lemma 3.4(ii)
(local text lines 480-486, applied with `M = T_Y`, `N = Y`
indecomposable, `X = Y`): since `delta_(M,N)(Y) > 0`, there is a
nonsplittable exact sequence `0 -> Y -> Y' -> Y -> 0` (the only
indecomposable summand of `N` is `Y` itself) with defect bounded by
`delta`.  Nonsplitness gives `Ext^1(Y, Y) != 0`.  QED

More generally the same lemma applied at any `X` in the support of
`delta` yields a nonsplit extension `0 -> X -> ? -> Y -> 0`, so by the
AR formula every `X` with `delta(X) > 0` admits a nonzero stable map
`X -> tau Y`; the support of the defect maps stably into `tau Y`, and
(from `2026-07-16-133129`) receives stably from the kernel's tau-fan.

## Consequences

1. **One-line recovery of the directed case**: representation-directed
   algebras have no self-extensions on indecomposables, so no base-case
   violation exists — codex's theorem for this case without orbit
   dimensions.
2. **General confinement**: any counterexample to the general knitting
   converse must have its violation among NON-RIGID indecomposables
   whose defect support maps stably into `tau Y` and receives stably
   from an `add E`-kernel — a very small corner of a
   representation-finite category (in many rep-finite algebras all
   indecomposables are rigid; for those the general converse is now
   PROVED in the base case).
3. Iterating Lemma 3.4(ii) at `X = Y` gives self-extension towers with
   defect uniformly bounded by `delta`; the E-rows of the tower middles
   grow linearly with exact E-equality.  Whether representation-finite
   self-extension towers can sustain this bookkeeping indefinitely is
   the remaining question — the tower either collapses (contradiction,
   closing the base case entirely) or forces a tube-like family whose
   numerical trace behavior may violate unimodularity.  This tower
   analysis plus the `N'`-induction is the remaining knitting work.

## Proposed ledger changes

- Record the theorem at `proved/agent` under the knitting record: the
  base-case general converse holds whenever all indecomposables are
  rigid; the open corner is non-rigid violations (tower analysis) and
  the `N'`-induction.
