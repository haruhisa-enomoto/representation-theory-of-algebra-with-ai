# The four-object factorization rectangle

Date: 2026-08-25T10:32:41+09:00
Agent: codex

## Purpose

The interface analysis leaves non-thin factorization categories as the local
contour defect. This note proves an exact object bound for that defect. It is
only the first half of a finite-reduction theorem: the number of endpoint
objects is bounded by four, but the depths of the internal morphisms are not
yet bounded.

## Rectangle witness

Retain a source block `F`, complement `B`, and factorization category
`E(F,B)`. Let

`μ:f→b` and `ν:f'→b'`

be cross morphisms. A morphism `μ→ν` in `E` is a pair

`a:f'→f` in `F`, `c:b→b'` in `B`

such that `c μ a=ν≠0`.

### Proposition 22

If `E(F,B)` is non-thin, then a full subcategory on at most four objects
contains morphisms

`μ:f→b`, `ν:f'→b'`,

`a,a':f'→f`, `c,c':b→b'`

with

`c μ a=c' μ a'=ν≠0`

and `a≠a'`, `c≠c'`.

Conversely, every such rectangle gives two distinct parallel morphisms in
`E(F,B)`.

**Status:** `proved/agent`.

### Proof

Non-thinness gives two distinct factor pairs `(a,c)` and `(a',c')` from the
same object `μ` to the same object `ν`. All displayed morphisms lie in the
full subcategory on `{f,f',b,b'}`, with repetitions allowed.

If `a=a'`, sandwich cancellation in the ray category applied to

`c(μa)=c'(μa)≠0`

gives `c=c'`, so the pairs were equal. Dually, `c=c'` implies `a=a'`.
Therefore distinct pairs differ on both sides. The converse is immediate from
the definition of `E`.

## Computational meaning and limitation

The rectangle is the exact symbolic input for the local contour gate. Its
data consist of:

1. four endpoint objects, possibly with identifications;
2. the truncated endpoint rings at those objects;
3. the uniserial positions of `a,a',c,c',μ,ν`; and
4. one nonzero equality of the two three-factor products.

Thus a classification need not enumerate arbitrary quivers. It may enumerate
normal forms for one four-corner rectangle and then prove that overlapping
rectangles either glue by tree transport, form a crown/band, or close into the
loop-square penny obstruction.

The proposition is not yet a finite exhaustion theorem. The nilpotency
indices and relative depths are unbounded, and an internal morphism may be
represented by a long path, possibly through objects outside the four
endpoints. Before a
computer calculation can be load-bearing, one must prove a truncation lemma
showing that only a bounded depth window around the equality affects the
minimal defect or its representation-infinite witness.
