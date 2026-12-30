# The endpoint radical squares to zero in the contour quotient

Date: 2026-08-27T05:01:37+09:00
Agent: codex
Status: proved/agent

## Statement

Write products from left to right.  Let `r:x→y` be the common ray of a
target-controlled nondeep contour.  Write its two path classes with distinct
terminal arrows `α:z→y` and `β:t→y`, let `ρ:y→y` be the radical generator,
and suppose `rρ≠0`.  Put

```text
P'=P/⟨rρ⟩.                                                 (0.1)
```

If `kP'` is standard and representation-finite, then

```text
ρ²=0 in P'.                                                (0.2)
```

This is the first bounded-state reduction for the mild-contour census.  It
uses one four-arm source and no contour classification.

## 1. The four-arm source

Assume `ρ²≠0` in `P'`.  Let `K` be the path category of the acyclic four-arm
quiver

```text
                 u
                 ↓ R₋
        a --A→  c  --R₊→ d
                 ↑ B
                 b
```

where the incoming arrows are `A:a→c`, `B:b→c`, `R₋:u→c`, and the outgoing
arrow is `R₊:c→d`.  Define `F:K→P'` by

```text
F(A)=α,          F(B)=β,
F(R₋)=ρ,         F(R₊)=ρ,                                (1.1)
```

and map `c,u,d` to `y`, while `a,b` map to `z,t`.

The three nonidentity paths of length two map to

```text
αρ,              βρ,              ρ².                    (1.2)
```

They are nonzero in `P'`.  For `αρ` and `βρ`, this is the same depth
argument as in Claim 39: each lies strictly above
`rρ=qαρ=q'βρ`, so neither belongs to the ideal in `(0.1)`.  The third is
nonzero by the contradictory assumption.

## 2. The typed table

The source has only identities, its four arrows, and the three paths in
`(1.2)`.  Its Claim 38 table is therefore immediate but we record the complete
reduction.

- A forbidden product equal to `α` or `β` would be a nontrivial
  factorization of an ordinary-quiver arrow, unless it is the genuine source
  identity factorization.
- A forbidden product equal to either typed copy of `ρ` reduces, by canceling
  a common nonzero outside `ρ` when one is present, to a radical product equal
  to an identity.  Otherwise it is the genuine identity factorization of
  that typed source arrow.
- A forbidden product equal to `αρ`, `βρ`, or `ρ²` cancels the common
  outgoing context `ρ`.  It reduces respectively to a forbidden equality
  with `α`, `β`, or the incoming typed copy of `ρ`, already excluded in the
  preceding two bullets.  If the outgoing context is absent, cancellation on
  the other source arrow gives the same list.

Occurrence objects mapping to the same object `y` cause no additional case:
Claim 38 keeps the source pair fixed, and an ambient identity in a different
typed Hom-space has zero coefficient on the expected source ray.

Thus every forbidden triple has ray product different from the correctly
typed expected source ray.  Claim 38 gives a natural Hom retraction from
`kP'` onto `kK`.

## 3. Infinite type

The underlying graph of `K` is the four-arm tree.  Its vector with central
dimension `2` and four leaf dimensions `1` has Tits value zero, so Claim 12
proves `kK` representation-infinite.  Claim 4 and the Hom retraction make
`kP'` representation-infinite, contradicting the hypothesis.  Therefore
`ρ²=0` in `P'`.

## Canonical implications

- Only the first endpoint radical layer survives in the decisive contour
  quotient.
- Every later local factorization state involving `ρ` is binary.
- The first step of the classical contour trichotomy is replaced by one
  typed `D̃₄` certificate.
