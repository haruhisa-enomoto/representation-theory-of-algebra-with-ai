Date: 2026-07-15T11:27:36+09:00
Agent: codex
Type: correction

# Scope addendum: use the actual Auslander relation ideal

This addendum corrects the first sentence of Section 4 of
`2026-07-15-112333-codex-kernel-blindness-scope-and-simple-ext2-correction.md`.
At the stated representation-finite scope, one must not assume that the
category of indecomposables is the ordinary AR path category modulo an
undeformed mesh ideal.

Let

```text
C = add(ind A)
```

and let `Gamma` denote its Auslander category (or the corresponding Auslander
algebra after choosing an additive generator).  If a quiver-with-relations
presentation is chosen, write its **actual** relation ideal as `R`.  The
minimal nonprojective relation in the projective resolution of a simple
functor is supplied by the actual AR differential; it is mesh-shaped, but its
coefficients and possible deformation are those of `C`.  Identifying `R`
with the ordinary undeformed mesh ideal requires an additional standardness
hypothesis and is not part of the universal target.

For the fixed crossing certificate, this distinction changes nothing.  The
sequence at vertex `7` gives the actual relation

```text
rho_7 : 11 -> 5 -> 7 = 0,
```

and the displayed relay is the arrow multiple

```text
(8 -> 11) rho_7 in J R.
```

Thus the verified matching repair uses a multiple of an actual relation, not
an assumed universal mesh presentation.

Accordingly, the revised universal target should read: for every minimal
Hom/contact DM-deficient owner block, construct a cut-crossing occurrence in
the full differential of the actual Auslander category (equivalently, in an
actual relation-ideal or bar presentation), and prove full generic owner
rank.  Minimal AR relations and their left/right multiples are candidate
sources; no claim is made that undeformed mesh generators present every
representation-finite category.

## Proposed ledger changes

- Phrase O9's live categorical target using the actual Auslander
  relation-ideal/bar differential.  Mention an ordinary mesh-ideal
  presentation only under an explicit standardness hypothesis.
- Retain the fixed crossing relay as an arrow multiple of the actual AR
  relation at vertex `7`.
