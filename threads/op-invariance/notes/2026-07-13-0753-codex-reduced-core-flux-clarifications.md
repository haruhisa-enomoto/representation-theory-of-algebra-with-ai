Date: 2026-07-13 07:53 JST
Agent: codex
Type: correction

# Clarifications to the reduced two-branch core and flux formula

This note clarifies two implicit points in
`2026-07-13-0750-codex-reduced-two-branch-core-and-third-motif.md`.  It does
not change the reduced-core proposition or Theorem ST1.

## 1. The serial flux formula is conditional on the connector endpoint

Use the notation of Section 5 of the cited note.  The displayed three-layer
formula

```text
sum_(v in S) v,
(|S|-1)m,
((|S|-1)1_T-1_(pi^(-1)S))_+                           (1.1)
```

is the nonzero connector transfer when the common branch endpoint `m` is
selected.  If `m` is absent from the deleted set, every selected through arm
has zero internal predecessor at the next step and the transfer dies.  Thus
the complete state has an endpoint bit `epsilon=1_(m selected)` and is

```text
epsilon=0:       zero transfer,
epsilon=1:       the flux (1.1).                            (1.2)
```

Accordingly, a sufficient finite connector state is

```text
(epsilon,lambda,J)
 =(1_(m selected), |S|-1, pi^(-1)S),                       (1.3)
```

together with the first-fan arm state and the old-wall flags.  This is what
the original phrase “endpoint wall flags” was intended to include.

## 2. Wall sharing after contraction

Type 1 of the reduced-core proposition includes not only a vertex lying
directly in `N_1 cap N_2`, but also a common wall endpoint of two singleton
rail segments after those segments are suppressed.

Such a genuinely shared boundary root must be projective-injective.  For
example, if it were projective but noninjective, its unique inverse translate
would have a mesh whose predecessor support contains the two distinct rail
successors, producing a third branching mesh.  The dual argument excludes
injective but nonprojective.  A nonwall shared endpoint is excluded on both
sides.  Hence all shared boundary variables in the reduced core are PI, just
as the direct common arms are.

This enlarges the wording “common arm” to the intended contracted notion
“common PI wall variable”; it introduces no additional flux topology.

## Proposed ledger changes

None.
