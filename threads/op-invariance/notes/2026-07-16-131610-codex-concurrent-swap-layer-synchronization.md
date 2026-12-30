Date: 2026-07-16T13:16:10+09:00
Agent: codex
Type: synthesis
Campaign: representation-directed-op-algebraically-closed
Strand: mesh-pivots
Related strands: tau-mesh-calculus, auslander-coordinate-defects

# Synchronization supplement: ordered violation transport after the mesh checkpoint

## Coverage

This supplement extends
`2026-07-16-131023-codex-hom-order-and-valid-mesh-reciprocity-synchronization.md`
over the concurrently committed notes

```text
2026-07-16-130731-claude-swap-avoid-law-complete-on-inward-a3.md
2026-07-16-131021-claude-avoidance-discipline-boundary-on-lollipop.md
2026-07-16-131529-claude-whole-module-transpose-negative.md
```

and the permanent fixed-control experiment

```text
experiments/op-invariance/violation_swap_pairing.py
data/op-invariance/violation_swap_pairing.json
results/op-invariance/violation_swap_pairing.md.
```

The earlier synchronization remains the proof package for claims 93--94.  The
present notes refine only the active transport route.

## Consolidated route state

1. On inward hereditary `A_3`, mutual violation swapping together with strong
   defect-support avoidance gives a complete canonical size-preserving
   bijection between `Q-S` and `S-Q`: all eleven surplus states have a unique
   partner, with no collision.
2. The exchange shape survives the lollipop: every level-forced partner is a
   reciprocal mutual violation swap.  The support-avoidance selection rule does
   not survive.  It rejects correct pairs precisely at kept defect vertices;
   weakening it reopens the `A_3` ambiguity.  Selection must retain the layer
   position or multiplicity at those kept vertices.
3. Transposing radical layers of the whole coordinate quotient does not produce
   the lollipop partner.  Iyama's invertible-pair transport must instead be
   applied to wall-avoiding layer windows of individual summands and then
   reassembled.
4. The permanent experiment records exact GF(2) fixed-control counts and defect
   depths for inward `A_3`, lollipop, the string two-cycle, and hereditary `D_4`.
   It is `verified-computationally` in that scope only.  The general
   windowed-per-summand transport remains open.

## Canonical effect

No new durable claim ID is needed.  O14/ACTIVE M2 should state that reciprocal
mutual violation is the validated exchange datum, while support avoidance,
depth thresholds, multiplicities alone, round layers, and whole-module layer
transpose are insufficient as selection data.  The next exact discriminator is
the windowed per-summand invertible-pair transport, required to reproduce both
the `A_3` ambiguity resolution and the lollipop kept-defect pairs.

## Proposed ledger changes

Use this note as the common synchronization anchor and apply the route-state
refinement above.
