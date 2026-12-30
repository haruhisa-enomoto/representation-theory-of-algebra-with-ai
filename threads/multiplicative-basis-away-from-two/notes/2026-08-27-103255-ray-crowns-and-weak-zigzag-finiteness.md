# Ray crowns and weak zigzag-finiteness

Date: 2026-08-27T10:32:55+09:00
Agent: codex
Status: proved/agent

## Statement

Write products from left to right.  Let `P` be a finite ray category.

A **crown** is a cyclic bipartite occurrence

```text
z_(i-1) <-sigma_i- x_i -rho_i-> z_i,        i mod n,
```

whose displayed morphisms are nonzero and noninvertible, and in which the
two neighboring rays at every source and at every sink factor through
neither one another.  Occurrence objects may have the same images in `P`.
For `n=1`, this means two incomparable parallel occurrence arrows; for
`n>=2`, the occurrence graph is the ordinary even cycle.

A nonzero nonidentity ray is **profound** if multiplication by every
irreducible ray on either side is zero whenever defined.  A **zigzag** is a
finite or one-sided infinite alternating sequence of rays with common sources
and targets as in the crown display, satisfying the same four neighboring
nonfactorizations at every interior occurrence.  It is **low** if none of its
displayed rays is profound.

Then:

1. if `kP` is representation-finite, `P` contains no crown;
2. if `P` is mild, meaning that `k(P/I)` is representation-finite for every
   nonzero proper ray ideal `I`, then `P` contains no low crown; and
3. a finite mild ray category has no infinite low zigzag.

This is the exact chain input needed by the nondeep contour reduction and
the efficient-tackle proof.  It is entirely ray-combinatorial.  It neither
asserts nor needs the stronger direct transfer of an arbitrary crown from a
nonstandard algebra `A`.

## 1. A crown is an explicit split-Hom occurrence in `kP`

Let `K_n` be the radical-square-zero category of the displayed occurrence.
For `n>=2` its quiver is the bipartite orientation of an undirected cycle.
For `n=1` it is the two-arrow Kronecker category.  In both cases Claim 3
gives an explicit one-parameter family of pairwise nonisomorphic
indecomposable `K_n`-modules.

Map the two source arrows at `x_i` to `sigma_i,rho_i` and retain the
occurrence objects even when their images in `P` coincide.  This gives a
ray functor

```text
F:K_n -> P.                                               (1.1)
```

It is nonzero and injective on every nonzero source Hom-set.  No displayed
ray is invertible: an invertible neighbor would make the other ray factor
through it.

The division-closure condition of Claim 13 is exactly the crown condition.
Indeed `K_n` has no composable nonidentity arrows.  Thus a factorization of
one displayed image through a wrong source arrow can enter only through the
other arrow at its source or leave only through the other arrow at its
target.  These are the four neighboring factorizations excluded in the
definition.  A factorization through the same occurrence arrow corresponds
to the correct source division; a nonidentity self-sandwich is strictly
below that arrow and cannot return to it in the finite radical filtration.

Claim 13 therefore gives a coefficient Hom-bifunctor retraction

```text
kK_n <-> kP.                                              (1.2)
```

By Claim 4, or directly by the transfer part of Claim 13, the infinite
representation type of `K_n` forces `kP` to be representation-infinite.
This proves assertion 1.

Equivalently, one may define the retraction in `(1.2)` by taking the
coefficient of each displayed ray.  In a linearized ray category every
basis product is literally zero or one ray, so the four neighbor
nonfactorizations are the complete naturality table.  This is precisely the
simplification unavailable for an arbitrary nonstandard lift in `A`.

## 2. A low crown survives a profound-ray quotient

Assume that `P` is mild and contains a low crown.  Start with one crown ray
`mu`.  Because `P` is finite, repeatedly extend `mu` on either side by an
irreducible ray while the product remains nonzero.  Radical depth strictly
increases, so the process stops at a profound ray `omega`.

The starting ray was low, hence

```text
omega != mu,
```

and `omega` is not any ray of the crown: every crown ray is nonprofound by
lowness, whereas `omega` is profound.  Let `I=<omega>`.  Profundity says
that every nonidentity multiplication of `omega` is zero.  Consequently
`I` consists only of the ray `omega` and the prescribed zero morphisms.
It is a nonzero proper ray ideal.

The crown survives unchanged in `P/I`: none of its displayed rays is
`omega`.  Its neighbor incomparabilities also survive.  A nonzero
factorization between two surviving rays in the quotient is represented by
the same nonzero product in `P`; quotienting by the one-ray zero ideal can
only turn `omega` into zero and cannot create a new nonzero equality.

Mildness makes `k(P/I)` representation-finite, while Section 1 makes it
representation-infinite because it contains the surviving crown.  This
contradiction proves assertion 2.

## 3. Finite state turns an infinite low zigzag into a crown

In an alternating zigzag, record a displayed ray at every fixed parity; the
ray itself records its ordered source and target.  A finite ray category has
only finitely many such states.  An infinite low zigzag therefore has two
equal same-parity displayed rays.  Cut from the first occurrence through the
second.  All interior neighboring nonfactorizations come from the zigzag; at
the cut, the two required pairs are exactly the pairs adjacent to the first
and second copies of that same ray.  Thus the segment closes to a low crown.
If the repetition occurs after one alternating pair, this is the `n=1`
two-arrow case included above.  Section 2 excludes it.  This proves
assertion 3.

## Why the former algebra-level proof is unnecessary

The earlier Claim 42 attempted to use zero detection to project a crown
directly out of `A`.  A forbidden composite can carry a radical endpoint
factor before or after a neighboring ray.  Ordinary neighbor
incomparability does not alone show that this composite lies below the
chosen algebra representative, so that proof did not establish its claimed
Hom retraction.

The present proof never makes that inference.  Local contour diagrams are
placed in standard proper quotients `k(P/I)`, where ray coefficients are
literal.  The global tackle argument uses only low zigzags, which mildness
reduces to the same standard-quotient case by Section 2.

## Literature comparison

The distinction between crowns in a linearized ray category and low
zigzags in a mild ray category is the useful conceptual point in Bongartz,
*On mild contours in ray categories*, arXiv `1201.1434v2`, lines 220--231,
and in *On representation-finite algebras and beyond*, arXiv
`1301.4088v2`, lines 399--419 and 636--654.  The proof above supplies the
explicit split-Hom and profound-ideal argument required by this campaign;
no theorem from those sources is imported.

## Canonical implications

- Every crown in a standard representation-finite proper ray quotient is
  excluded by a coefficient retraction, with no algebra-level supplement
  calculation.
- A finite mild ray category is weakly zigzag-finite.
- Efficient-tackle selection and contour exactness must be phrased for low
  zigzags; full zigzag-finiteness is unnecessary.
