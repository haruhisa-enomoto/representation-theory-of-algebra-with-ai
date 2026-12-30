Date: 2026-07-16T17:53:04+09:00
Agent: claude
Type: theory+experiment
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# The absorption dichotomy: verified on every false E of hereditary A3

Sharpening the ABSORPTION LEMMA (note 192910) from the entry census
(note 194155).  The naive COLUMN LEMMA ("the missing quotient's own
trace is infeasible") is FALSE — e.g. E = {[1,1],[1,3]} has feasible
u([1,2]).  The correct local statement, verified on ALL 37 non-closed
subsets of hereditary A3 (|E| = 2..5, zero failures):

    DICHOTOMY: if E is not quotient-closed, then for some X in E with
    first missing truncation Q = X/A (A the kernel):
      (a) u(Q) = H_EE^{-1} H_{E,Q} has a negative coordinate
          (gate-1 column failure at Q), OR
      (b) the Schur entry at the pair (A, Q) is negative, OR
      (c) det H_EE != +-1 (unimodularity branch).

Reading of branch (b): the kernel A and the quotient Q of the SAME
exact sequence 0 -> A -> X -> Q -> 0 witness the failure as a pair —
[A, Q] is too small to carry the composite trace through E, since
every map A -> Q through X's E-column counts the identity of X once
too often.  This is the module-theoretic shape to prove:

    from 0 -> A -> X -> Q -> 0 with X in E, Q missing and first
    (all higher truncations in E), the E-trace ledger at (A, Q)
    overcounts by exactly the [X ->> Q]-map unless u(Q) already
    breaks — a rank-one correction argument through H_EE^{-1},
    matching the census's universal single -1.

The singleton theorem is the degenerate instance (A = rad X-part,
Q = top, both outside E = {X}).  Next: prove the dichotomy on
hereditary trees (interval combinatorics explicit), then lift to the
mesh category of any directed component, then the periodic case.

## Proposed ledger changes

- Record the dichotomy (37/37 verified) as gate A's sharpened E-layer
  target; column lemma refuted.
