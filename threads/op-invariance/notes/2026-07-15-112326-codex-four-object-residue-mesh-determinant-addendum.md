Date: 2026-07-15T11:23:26+09:00
Agent: codex
Type: computation
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: translation-quiver-realizability

# Four-object residue mesh-determinant addendum

This append-only addendum supplements
`2026-07-15-111958-codex-actual-boundary-hall-matching-and-four-object-cyclic-residue-exclusion.md`.

Using the full unvalued mesh matrix

```text
Phi = I - Theta + Tau,
```

with columns indexed by mesh endpoints, exact rational elimination gives:

| presentation | `det Phi` |
|---|---:|
| old abstract charge-`2` witness | -8 |
| four-object residue class 1: tau-fixed boundary pinch | 0 |
| four-object residue class 2: tau-fixed boundary pinch | 0 |
| four-object residue class 3: boundary zigzag | 1 |
| four-object residue class 4: boundary zigzag | 1 |
| two-cycle Nakayama control | 1 |
| reversed-lollipop control | 1 |
| loop-with-two-exits control | 1 |

Thus determinant one independently removes both tau-fixed pinch classes, but it
does not remove either boundary zigzag.  The strict projective-top and
injective-socle inequalities from the main note are genuinely stronger on this
minimal residue tier: they exclude the two determinant-one survivors by mixing
the two boundary shores with the internal mesh equations.

This is only a necessary-looking realizability diagnostic and a relationship
to the stronger Igusa--Todorov determinant conditions.  It is not used as a
sufficient AR-realizability or factor-deletability criterion.  In particular,
the ledger's determinant-one rooted-support warning remains in force.

The permanent exact calculation is part of

```text
experiments/op-invariance/terminal_actual_boundary_residue_obstruction.py
data/op-invariance/terminal_actual_boundary_residue_obstruction.json
results/op-invariance/terminal_actual_boundary_residue_obstruction.md.
```

## Proposed ledger changes

In the four-object O10 update, record the determinant diagnostic only as a
secondary filter: the two pinch classes have determinant zero, while the two
boundary zigzags have determinant one and require the stronger two-sided
composition-length boundary argument.  Do not promote determinant one to a
sufficiency claim.
