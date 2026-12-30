# Preferred Euclidean reductions for the five difficult bound sources

Date: 2026-09-01T08:04:14+09:00
Agent: Codex
Status: proved/agent

## Purpose

Several verified proofs are now available for the representation-infiniteness
of `A4`, `A27`, `A28`, `I01`, and `I02`.  This note records which proofs should
be treated as the preferred human arguments.  It does not introduce new
mathematics; the constructions and their full-faithfulness checks are in the
linked audit notes.

## Common transfer principle

For each source `S` below there is an exact fully faithful functor

```text
rep H -> rep S
```

from a hereditary Euclidean quiver `H`.  Such a functor sends pairwise
nonisomorphic indecomposable representations to pairwise nonisomorphic
indecomposable representations.  Hence the representation-infiniteness of
`H` implies that of `S`.

The four constructions use fixed direct sums, coordinate inclusions and
projections, and one or more variable source maps.  Full faithfulness follows
by recovering every source morphism from the block equations imposed by the
fixed arrows.  Thus they are characteristic-independent module-level
representation embeddings.  They need not be called cleaving diagrams under
the manuscript's category-level definition.

## Preferred source by source arguments

### `A4`: use `Dtilde5`

Use the verified exact fully faithful functor

```text
rep kDtilde5 -> rep A4.
```

This is the shortest conceptual proof presently available.  The identity on
one direct sum and its two coordinate projections force the required block
map, while the zero relation is automatic because the relevant composite
enters one summand and leaves through the other.  The earlier `Dtilde4`
restriction is less transparent.  Two APR tilts computationally produce a
hereditary algebra of type `Etilde7`, but presenting and checking those tilts
would be longer and adds no benefit here.  APR may be mentioned only as an
alternative viewpoint.

### `A27`: use `Dtilde6`

Use the verified exact fully faithful functor

```text
rep kDtilde6 -> rep A27.
```

This proof displays the geometry already present in the commutative square:
its two split inclusion-projection pairs force the morphisms on the two direct
sums to be block diagonal with the same common component.  The remaining
arrows impose exactly the morphism equations for `Dtilde6`.  This is simpler
than restricting to a smaller `Dtilde4` source or writing a direct polynomial
family.

### `A28`: transport the `A27` proof

Use the explicit presentation isomorphism

```text
A28 ~= A27
```

and transport the preceding `Dtilde6` embedding.  There is no reason to give a
second independent representation embedding.  The additional verified
isomorphism `A28 ~= A27^op` may be omitted unless duality is useful elsewhere.

### `I01`: use `Dtilde4`

Use the verified exact fully faithful functor

```text
rep kDtilde4 -> rep I01.
```

The identity arrows identify the three copies of the central source space;
the remaining arrows then give exactly the four arms of `Dtilde4`.  This is
already the minimal and most transparent contraction of the displayed
relations.

### `I02`: use the corrected `Atilde3` construction

For a standalone proof use the corrected exact fully faithful functor

```text
rep kAtilde3 -> rep I02,
```

where `Atilde3` has its bipartite four-cycle orientation.  The two transverse
flags in the common direct sum recover its four summands by intersections;
this forces every morphism to be block diagonal, and the single variable map
then imposes precisely the four source morphism equations.  This is shorter
than the valid `Dtilde4` construction and makes the essential two-flag idea
visible.  The `Dtilde4` construction remains useful only if uniformity of all
source diagrams is preferred over the shortest individual proof.

## Recommended final organization

State once the transfer principle for exact fully faithful functors.  Then
give four constructions, in the order

```text
Dtilde5 -> A4,
Dtilde6 -> A27, followed by A28 ~= A27,
Dtilde4 -> I01,
Atilde3 -> I02.
```

For each construction the proof should have only three tasks: define the
vertex spaces and arrows, check the relations, and recover morphisms from the
block equations.  This avoids repeating direct one-parameter families and
keeps the common mechanism visible without forcing all five sources into the
same Euclidean type.

## Evidence

- The constructions for `A4`, `A27`, `A28`, and `I01`, the comparison with the
  interrupted APR calculation, and all block-morphism checks are in
  [`2026-08-31-230554-larger-euclidean-embedding-audit.md`](2026-08-31-230554-larger-euclidean-embedding-audit.md).
- The corrected `Atilde3` construction for `I02`, including the transverse-flag
  fullness proof and its relation to the earlier `Dtilde4` construction, is in
  [`2026-09-01-072935-corrected-i02-affine-cycle-embedding.md`](2026-09-01-072935-corrected-i02-affine-cycle-embedding.md).
- Direct `k[t]` embeddings remain valid but are unrollings of the same
  Euclidean representation embeddings; see
  [`2026-08-31-223823-kt-embedding-inbound-audit.md`](2026-08-31-223823-kt-embedding-inbound-audit.md).

## Canonical implications

- The preferred proof package for the five difficult bound sources is fixed by
  the four lines above.
- No APR argument is needed in the final elementary reduction package.
- `A28` should be handled by transport from `A27`, not by a duplicated proof.
- For `I02`, the corrected affine four-cycle construction supersedes the
  `Dtilde4` construction as the preferred standalone explanation.
