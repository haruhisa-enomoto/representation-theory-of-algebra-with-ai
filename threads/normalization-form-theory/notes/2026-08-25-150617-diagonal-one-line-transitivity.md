# A diagonal one-line correction is always transitive

Date: 2026-08-25T15:06:17+09:00
Agent: codex

## Purpose

Proposition 80 excludes the case in which the terminal target repeats one of
the source objects. It is tempting to identify that omission immediately
with the characteristic-two fold. The simplest diagonal calculation shows
that this would be wrong.

For one admissible line, a lower-triangular automorphism between two copies of
the same indecomposable translates the terminal value arbitrarily. Thus a
diagonal local correction has no residual class at all. Any penny-farthing
residue must be a simultaneous constraint involving at least two action
columns and the loop-square composition law.

## Proposition 81 — Diagonal one-line transitivity

At a relative radical-trivial layer

`0→T→N→Q→0`,

let `X` be indecomposable, let `u∈Q(X)` have nonzero image in the ultimate
quotient, and choose a lift `s∈N(X)`. For every `h∈T(X)` form

`F_h=(k,(s,h),X⊕X)`.

Then all `F_h` are isomorphic. More exactly, if

`N_u={r∈rad End(X) | Q(r)u=0}`

and `τ_u(r)=N(r)s`, the lower-triangular matrix

`a_r=[[1_X,0],[r,1_X]]`

together with the identity on the one-dimensional domain gives

`F_h≅F_{h+τ_u(r)}`.                                `(81.1)`

Since `τ_u` is surjective by Proposition 75, `(81.1)` is transitive on
`T(X)`.

### Proof

The object matrix `a_r` is invertible, with inverse obtained by replacing
`r` by `−r`. Its quotient action sends `(u,0)` to itself because
`Q(r)u=0`. At the lifted level,

`N(a_r)(s,h)=(s,N(r)s+h)=(s,h+τ_u(r))`.

This is exactly the morphism equation for `(81.1)`. Surjectivity is
Proposition 75. ∎

## Consequence for the fold search

The repeated-object matrix block supplies more gauge freedom, not less, at a
single source line. Therefore the order-two residue cannot be inferred from
the mere equality of source and target objects.

A genuine folded carrier must retain a parameter only because one diagonal
translation is required to satisfy two coupled equations. After tree
elimination, the two uses must return with opposite sign, producing the map
`x↦2x`. In algebraic terms this requires a loop-square or equivalent
two-column composition law. Proposition 81 rules out all proposed fold
models which do not exhibit that simultaneous return explicitly.

## Canonical implications

- Every diagonal one-line terminal correction is completely removable.
- Repeated objects alone do not explain the characteristic-two exception.
- The minimal folded carrier must contain a coupled return, and the proof
  must derive its negative sign from composition rather than from local orbit
  geometry.
