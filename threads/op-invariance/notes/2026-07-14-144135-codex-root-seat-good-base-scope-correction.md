Date: 2026-07-14T14:41:35+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: boundary-moment current; factor-tau ladder death geometry

# Correction: a two-step root witness need not be a good three-base

## 1. Correction

Read Section 5 of
`2026-07-14-143939-codex-endpoint-colored-corner-and-local-kappa-seat.md`
with the following correction.

The sentence saying that a two-step root seat begins at a good three-base is
too strong.  A root witness

```text
r -> s -> q
```

proves rootedness, not goodness, of `{r,s,q}`.  For example, if
`tau(q)=r` and the predecessor conditions are clean, `(r,s,q)` is itself a
hook.  This is the exact spaced-pair boundary and the three-set is killed.

The safe weighted statement is:

- a direct-root witness gives the good two-base `{r,q}`;
- a two-step witness gives a rooted three-base, which must still be tested
  by the factor-ladder criterion;
- **if** that three-base is good and `a` is its unique available extension
  inside the five-set, its localized contribution is the
  `(1/2)N_(3,1)` seat; and
- otherwise its contribution lies in a different good basis, a hook-overlap
  boundary, or no three-base seat at all.

Thus the extension count forgets more than the two numerical labels written
in (5.3).  It forgets the good basis itself.  Replace (5.3)--(5.4) by the
sharper required state

```text
(five-support S, canonical/relevant good base B,
 available seat x, |B|, r_S(B),
 direct-root/two-step witness versus actual good-base status,
 S/L colors and hook-overlap provenance of the remaining vertices). (1.1)
```

This strengthens the obstruction and does not affect the localized-kappa
formula, the strict endpoint good-family theorem, the literal endpoint
corner, or the projective root-seat involution proved in the earlier note.

## Proposed ledger changes

- When recording the nonprojective root-seat gate from the 14:39 note, use
  the corrected decorated state (1.1); do not identify a two-step root
  witness with a good three-base without a factor-ladder check.
