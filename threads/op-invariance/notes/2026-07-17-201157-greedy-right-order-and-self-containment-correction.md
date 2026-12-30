Date: 2026-07-17T20:11:57+09:00
Agent: codex
Type: correction
Strand: representation-directed OP proof simplification
Campaign: complete proof-simplification campaign
Related strands: greedy supports, interval word meshes, cancellation transport

# Correction: greedy-right order and two explicit constructions

## Exact correction

The first self-contained draft
`2026-07-17-195822-representation-directed-graded-op-simplified-self-contained-proof.md`
defined greedy-right as the ordinary lexicographically last support.  This is
not the order produced by reversing the word.

The correct definition is:

```text
right_R(u)=reverse(left_(R^rev)(u^(-1))).
```

Equivalently, `right_R(u)` is the **colexicographically maximal** support of
`u`: compare the largest selected positions first, then the next largest.
Ordinary lexicographic and colexicographic maximality can differ, so the first
wording was a real error.  The `A2` table and the theorem are unchanged.
Bruhat inversion identifies `[e,w_A]` with `[e,w_A^(-1)]`, which makes the
opposite-algebra indexing exact.

## Self-containment repairs

The final referee pass also found two correct but implicit constructions in
the first draft.

1. The local word mesh is now explicitly made into a translation quiver:
   vertices are word positions, `r->q` for `r in middle(q)`, and
   `tau q=p(q)`.  Interval alternation proves `p->r iff r->q` for consecutive
   equal-label positions `p<q`, so Iyama's mesh-category theorem applies.
2. The honest and pruned cancellation walks now act on the fixed state space
   `Z^(Delta_0)`.  Their operators, event differences, and response rows
   `psi_e(x)` are defined before the product-difference identity.  This makes
   the derivation of the output term `-d_x` formal rather than implicit.

The order used for `H`, `K`, and the AR word is also explicitly the same
Hom-compatible order.  The statement that every endomorphism is invertible
was corrected to every **nonzero** endomorphism.

All repairs appear in the append-only replacement
`2026-07-17-201108-representation-directed-graded-op-corrected-simplified-self-contained-proof.md`.
Three independent referee passes found no further mathematical error.  Claim
124 remains `proved/agent`, independently reproved, with no scope change.

## Proposed ledger changes

- Cite the corrected `2026-07-17-201108-...` note, not the superseded
  `2026-07-17-195822-...` draft, as the self-contained proof.
- Define greedy-right canonically by reversal/colexicographic maximality in
  claim 123 and the owner-facing report.
- Make no theorem-status change.
