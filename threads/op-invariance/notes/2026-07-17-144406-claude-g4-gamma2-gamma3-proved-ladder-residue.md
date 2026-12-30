Date: 2026-07-17T14:44:06+09:00
Agent: claude
Type: proof
Campaign: representation-directed-green-duality
Strand: killed-green-duality
Related strands: mesh-reciprocity, weak-OP

# G4: gamma2 and gamma3 proved; gamma1 reduced to the W0'' ladder case

Full referee-grade detail with machine verification of every
proof-internal quantity:
`.research-scratch/op-invariance/claude-rr-20260717/g4-deliverable.md`
(scripts `g4_lab.py`, `g4_anatomy.py`, `g4_chain.py`,
`g4_expansion.py`, `g4_round5.py`, `g4_verify_new.py` + outputs;
exhaustive over all subsets of the twelve specimens; delegated proofs
pending referee).

## 1. Two new unconditional theorems

- G4.2 (exact event expansion; verified 239,500/239,500): any automaton
  run equals its honest walk minus honest-weighted later runs started
  at kept-zeroing and mask events, with all weights positive.
- P.2' (no masks before cancellation): a canceling walk has no mask
  events before its cancellation — a missing orbit's coordinate is
  either frozen forever (contradicting cancellation) or never started
  (hence zero).

## 2. gamma3 PROVED

For non-reduced `D in F`, the internal canceling walk plus G4.2/P.2'
give `phi_(z_a)(X) = -1 - sum_e c_e phi_e(X)` with all `c_e > 0`;
`F`-membership forces the left side nonnegative via the nesting
identity, so some kept event `e` has `N_D[e,X] > 0`. The anticipated
SLIDE-EX route is bypassed entirely (it remains a verified curiosity).

## 3. gamma2 forward PROVED (F not needed)

For reduced non-leftmost `D`, any canceling unused position `u`
satisfies the same expansion; either some event row is positive at
column `x_u` or row `u` itself is at least 1 there. MASK is demoted to
an open curiosity. Internals verified 2,185/2,185 and 535/535.

## 4. gamma1 (with gamma2 backward): reduced to W0'' ladder case

By the collapse theorem G4.7, both residues follow from a single
statement W0'': for a reduced embedding with first vertex `u` and
inductively nonnegative `G` on the tail, the first row of `G` is
nonnegative. Three of its four structural cases are proved (trivial
`tau^{-1}-`free case, 2,118 instances; the forcing lemma; the one-step
case, 490 instances). The sole residue is the LADDER CASE (525
verified instances): a rightward mesh-ladder recursion whose sign
bookkeeping needs simultaneous upper bounds. New structural discovery
guiding it: the two-sided bound `0 <= phi <= honest` holds with zero
exceptions on all 36,000+ relevant rows while the upper-bound-only
comparison is false — a proof must produce both bounds jointly; an
LGV-style walk-pairing route is flagged. Failure log: C1, W2, T-MONO
false (witnesses filed); one implementation error caught and fixed
before the expansion identity verified exactly.

## 5. The remaining open set for representation-directed graded OP

    { W0'' ladder case } and { [SI] exact source pin }.

Everything else in the chain (dictionary, gamma2, gamma3, Theorem 4.7,
claim 93) is proved or refereed at its stated scope. [SI]
neighborhood: ASS ch. VIII.1 and IX.4.6 (orbit quiver; citing
Bongartz--Gabriel); the tree-orbit-diagram knitting fallback stands.

## Proposed ledger changes

At the next safe synchronization: record G4.2, P.2', gamma3, gamma2
forward as proved (delegated, pending referee) at their stated scopes;
record the W0''-ladder reduction and the two-sided-bound discovery.
The campaign is one lemma-case and one source pin from the endgame
theorem. No OP-status change yet.
