Date: 2026-07-15T15:18:14+09:00
Agent: codex
Type: correction
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: cubical-branching, fixed-face-ownership

# Correction: hereditary A5 fixed-wall branches must be read on the original shore

## Corrected claim

For the reverse-shore terminal cells of the split hereditary algebra

```text
A=k(1->2<-3->4<-5),
```

the fixed wall coordinates `6,8` are not themselves the original projective
owners of the branch maps.  The completed translation on original projectives
is

```text
nu(P_0)=9, nu(P_1)=8, nu(P_2)=7, nu(P_3)=6, nu(P_4)=5.
```

Consequently the correct owner identifications are

```text
6=nu(P_3),       8=nu(P_1).
```

Before applying a branch operator to a reverse-shore cell, its base and
direction masks must be pulled back by inverse total translation.  The branch
rows are then the radical rows of the original owners.  Here

```text
rad_A(P_3)=0,    rad_A(P_1)=0,
```

so both fixed-owner branch maps vanish because their defining sums are empty.
This still completely resolves allocation for all six maximal cells.

## What was wrong in the interim formulation

An interim draft treated the reverse-shore boundary predecessor rows

```text
Pred(6)={5,7},       Pred(8)={7,9}
```

as though they were the radical rows used by the source-to-target branch
operator.  That is a handedness error.  These reverse boundary rows correctly
certify the private-zone locks, but they do not compute the original-owner
branch maps.

In particular, the hereditary A5 witness is **not** a nonempty instance of
radical-direction absorption.  The separate general absorption lemma remains
valid: if all radical branches of a fixed original owner are cell directions,
pairing subsets along each such direction kills the alternating branch
current.  In A5 its support condition holds only vacuously for the two relevant
owners because both radical supports are empty.

## Corrected permanent certificate

The verifier

```text
experiments/op-invariance/terminal_multifixed_a5_allocation.py
```

now checks the original and reverse exact translation incidence, computes the
Nakayama map above, pulls every cell back by inverse total translation, reads
the original projective radical rows, and verifies that both branch images are
zero.  Its paired artifacts are

```text
data/op-invariance/terminal_multifixed_a5_allocation.json
results/op-invariance/terminal_multifixed_a5_allocation.md.
```

The existence and topology conclusions are unchanged: there are six genuine
two-fixed-wall maximal terminal cells, coordinate `5` supplies a global source
primitive, there are no reserved anchors, and the cubical union has
`(beta_0,beta_1)=(3,0)` with zero augmentation on every component.

## Proposed ledger changes

1. Record the hereditary A5 owners with explicit handedness as
   `6=nu(P_3)` and `8=nu(P_1)`, after inverse total translation.
2. Record that their original radical rows are empty and hence their branch
   images vanish directly; do not cite the reverse predecessor rows as branch
   rows.
3. Keep the general radical-direction absorption lemma as a separate
   `proved/agent` result, while stating that A5 uses only its empty-support
   special case.
