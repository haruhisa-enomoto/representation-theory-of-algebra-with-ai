# Dyadic acyclicity: an exact candidate route and its missing realization lemma

Date: 2026-08-25T22:45:01+09:00
Agent: codex
Status: open; correction of an overstrong draft

## What the independent theorem actually says

Nazarova--Roiter associate a dyadic set to a chain vectroid of dimension at
most two, and more generally a dyadic bunch to a *specified* chain bunch of
functors of total local dimension at most two.  Their Proposition 6.6 proves
that a finitely represented dyadic set has no cyclic zigzag: a shortest
zigzag realizes an affine-`Ã` marked-quiver problem.

The exact source is L. A. Nazarova and A. V. Roiter, *Finitely Represented
Dyadic Sets*, Ukrainian Math. J. 52 (2000), published page 1577 for
Proposition 6.6 and published pages 1578--1579 for chain bunches and their
dyadic bunches.  The companion paper *Functors and Dyadic Sets of Finite
Type*, Functional Analysis and Its Applications 34 (2000), published pages
148--150, gives the rank-two/dimension-three reduction and the explicit
finite-type criterion.

This theorem is independent of BGRS and is potentially an excellent exact
replacement for an affine-`Ã` case analysis.

## Why it does not yet clear the campaign's separated corrections

The previous draft tried to pass directly from a support-minimal dependency
circuit in the correction cocycle to a finite-type chain bunch.  Three
assertions needed for that passage were not proved.

1. Claim 3 bounds the rank of an indecomposable *action morphism*.  It does
   not say that every gauge-choice block of a filtered correction circuit has
   exactly the two functor entries required in a chain bunch.
2. Claims 8 and 16 give thin associated-graded endpoints and a one-way
   collision filtration.  They do not construct an aggregate and a
   collectively faithful bunch of chain functors whose element category is
   the retained correction subproblem.
3. A one-dimensional separated correction at a leaf need not be removable.
   It can be the nonzero orbit of an `A₂` gluing.  Claim 7 gives surjectivity
   for the diagonal translation fibre, not for every separated leaf.

Thus the claimed leaf-clearing argument began with a false general premise,
and finite type alone distinguishes only finitely many orbits; it does not
force every separated collision orbit to be zero.

## The precise realization lemma that would revive the route

The dyadic theorem becomes load-bearing only after proving the following
statement directly from the action cocycle and the path-fibre/port theory.

> Let `W` be a support-minimal closed dependency walk of nonzero collision
> labels which never reaches the zero-product boundary and uses no repeated
> source--target object.  There is a finite aggregate `ᶜ_W` and a
> collectively faithful chain bunch `P_W=(Φ₁,…,Φ_r)` of total local
> dimension at most two such that:
>
> - `Rep(P_W)` embeds fully into the separated correction matrix problem;
> - the order edges of the associated dyadic set are exactly the radical
>   comparison steps of `W`;
> - its involution pairs exactly the two occurrences of each input gauge
>   variable; and
> - `W` becomes a cyclic dyadic zigzag.

If this realization lemma is proved, claim 8 makes the embedded problem
finite type and Nazarova--Roiter Proposition 6.6 immediately excludes `W`.
Without it, invoking dyadic acyclicity merely renames the principal
normalization difficulty.

## Consequence for the active campaign

No new live claim is admitted.  The separated labelled-normal-form theorem
remains open.  The next useful attacks are either:

- prove the realization lemma above, with all functors and the full embedding
  written explicitly; or
- work directly with simple-side contours and show that a minimal failed
  sequence of presentation pivots is the closed alternating ray chain already
  excluded by claim 28.

The second route currently appears shorter because it uses the actual labels
which distinguish a removable collision from a nonzero `A₂` gluing.
