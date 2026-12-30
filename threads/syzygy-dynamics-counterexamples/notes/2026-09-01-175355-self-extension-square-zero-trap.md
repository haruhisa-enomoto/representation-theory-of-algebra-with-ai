# The self-extension square-zero trap

Date: 2026-09-01T17:53:55+09:00
Agent: codex
Type: construction obstruction and campaign return point

## Outcome

No Extension-Conjecture counterexample was found. The proposed next step from
the preceding checkpoint—building longer target modules by iterated
self-extension along the Xi orbit—has an intrinsic square-zero trap.

The first non-split orbit extension does produce a larger indecomposable
module and companion summands can reduce its loop count. In every tested
case, however, a surviving loop still has a strict square-zero
representative, so the all-degree propagation theorem applies. The general
lemma below explains why iterating self-extensions naturally keeps producing
exactly this obstruction.

## Canonical square-zero endomorphism

Let

```text
0 -> U --i--> V --p--> U -> 0                         (1)
```

be a nonsplit self-extension over any finite-dimensional algebra. Define

```text
theta=i composed-with p: V -> V.                      (2)
```

Then `theta` is nonzero and

```text
theta^2=i*p*i*p=i*(p*i)*p=0.                          (3)
```

The nonvanishing follows because `p` is onto and `i` is one-to-one, while
`p*i=0` is exactness of (1). Thus every nonsplit self-extension comes with a
distinguished nonzero square-zero endomorphism. When `V` is indecomposable,
this noninvertible endomorphism lies in `rad End(V)`.

Let `Gamma=End(X direct-sum V)` for some companion module `X`. If the class
of `theta` survives as a loop at the `V` vertex, then the strict-square-zero
propagation theorem forces the corresponding simple to have nonzero
self-extensions in every positive degree. If `U` and `V` are indecomposable
and nonisomorphic and `U` is added as a companion, both factor maps are
radical; hence `theta` belongs to the square of the radical and ceases to be a
loop. Consequently, a construction based on (1) has only two possibilities
for this canonical direction in the intended indecomposable setting:

```text
theta remains a loop  -> all-degree marked recurrence;
theta factors through U -> theta is no longer a loop.          (4)
```

This lemma is `proved/agent` and is independent of the Xi algebra.

## Xi orbit-extension diagnostic

For the critical Xi corner over `GF(3)`, pushing out

```text
0 -> N_1 -> B -> N_0 -> 0
```

along the two radical directions of `End(N_1)` gives one split middle term
and one indecomposable nonprojective six-dimensional orbit extension `U`.
The algebra `End(B direct-sum U)` has two loops at `U`. Adding `N_1` reduces
the count to one, but the remaining loop squares to zero in the ordinary
endomorphism algebra.

The next self-extension layer has three loop directions before lower
companions are added. A projective-space diagnostic over `GF(3)` found
several indecomposable 12-dimensional middle terms. Adding `U` and `N_1`
can again reduce the loop count to one, but every surviving loop in the
tested classes has square zero. These are exploratory scratch calculations,
not promoted as a complete module-classification result. Their role is to
confirm that the general trap (4) is active in the intended construction,
not to close all longer Xi modules.

## Precise remaining construction requirement

An endomorphism-algebra counterexample cannot obtain its marked loop merely
from the canonical nilpotent of a self-extension. It needs an indecomposable
target `V` and a loop class `z` such that

```text
z has no square-zero representative modulo radical-square changes,
z^2 != 0 in End(V),
z^2 factors through the away companion summands,                  (5)
```

while later relative approximations enter an infinite orbit that does not
return to `V`. Condition (5) is the categorical form of the original
generators-and-relations requirement that a loop square vanish only after a
genuine excursion through other vertices.

The natural next route is therefore not another blind self-extension layer.
It is either:

- a target whose local endomorphism algebra is intrinsically uniserial of
  radical length at least three, with the square of its unique loop factored
  by companions; or
- a non-split/species construction in which the loop-square form has no
  square-zero line over the ground field.

Both require a new design input beyond the Xi quotient and its iterated
self-extensions.

## Canonical implications

- The Extension Conjecture remains open and remains the sole allocated
  target.
- A canonical nilpotent arising from a nonsplit self-extension can never be
  the desired loop: it either propagates in every degree or becomes
  reducible after the lower layer is added.
- Blind iteration of Xi orbit self-extensions has reached diminishing
  expected value. Any continuation should enforce (5) at the endomorphism
  algebra level or pivot to a genuinely non-split loop-square form.
