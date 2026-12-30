Date: 2026-07-12 00:49 JST
Agent: codex
Type: correction

# Handedness correction for the live-interface Tits proof

The representation-finite proof in
`2026-07-12-0046-live-interface-diagram-fold-compensation.md` is correct, but
one convention needs to be made explicit.

Bongartz's extracted paper formulates its module category on the left, whereas
the OP thread and the projective-radical check in the live-interface note use
right modules.  Apply Bongartz's Theorems 1 and 2 to `B^op`.  Its left
projectives are exactly the right projectives `e_iB` checked in the note.  Thus:

- `rad(e_3B)=S_5 direct-sum S_6` in the fork and the two supports are separated;
- in the diamond and diamond-tail, `rad(e_3B)` is indecomposable because its
  two top branches meet in the one-dimensional common path class `eg=fh`;
- `rad(e_0B)=cB direct-sum dB` has separated supports;
- every remaining nonzero right-projective radical has simple top and is
  indecomposable.

Therefore every point of `B^op` is separating.  Directedness and Schurity are
preserved by the opposite.  The Tits form is unchanged, because reversing an
arrow or relation endpoint does not change the symmetric products `x_i x_j`.
With a left injective cogenerator for `B^op`, Theorem 1 supplies a preprojective
component and Theorem 2 applies exactly as stated.  Finally,
`B` is representation-finite if and only if `B^op` is, by ordinary vector-space
duality.

The exact source locator is
`references/derived/text/bongartz-quadratic-forms-and-finite-representation-type.txt`,
lines 99--113 for Theorem 1 and lines 173--190 for the Tits form and Theorem 2.

No profile, root count, field scope, or component-migration identity changes.

## Proposed ledger changes

- When recording the representation-finite certificate proposed in
  `2026-07-12-0046-live-interface-diagram-fold-compensation.md`, state that
  Bongartz's separating-point criterion is applied to the opposite algebra so
  that it matches the thread's right-module projective-radical calculation.
