# Larger Euclidean embeddings work for four sources but the proposed `I02` embedding fails

Date: 2026-08-31T23:05:54+09:00
Agent: Codex
Status: proved/agent, with one inbound claim refuted

## Provenance

This note audits the external ChatGPT response preserved at
an external ChatGPT response.
The quiver relations and every claimed fullness argument were checked
directly.  The response is correspondence, not canonical proof evidence.

## Valid conclusions

The following exact fully faithful functors are valid as written:

```text
rep kDtilde5 -> rep A4,
rep kDtilde6 -> rep A27,
rep kDtilde6^op -> rep A28,
rep kDtilde4 -> rep I01.
```

For `A4`, the identity `c0 -> d0` and the two coordinate projections force
the common morphism on `X+Y` to be `f_X+f_Y`.  The remaining arrows impose
exactly the five morphism equations of the displayed hereditary `Dtilde5`
source.  The zero relation is automatic because its first arrow enters the
`X` summand and its last arrow projects to `Y`.

For `A27`, each side of the commutative square is a coordinate inclusion
followed by its projection.  The two split pairs force the maps on `W+C` and
`W+D` to be block diagonal with the same `W` component.  The tails then give
exactly the six equations of the hereditary `Dtilde6` source.

The manuscript presentations satisfy both `A28 ~= A27` and
`A28 ~= A27^op`: the first isomorphism was checked in the earlier audit, and
the vertex map in the new inbound response checks the second.  Thus `A27` is
self-opposite up to relabelling and either transport proves the `A28` claim.

For `I01`, the arrows `2 -> 4` and `3 -> 4` are identities, so the three
copies of the central source space have the same morphism component.  All
remaining equations are exactly those of `Dtilde4`.

These four arguments are shorter than the earlier uniform `Dtilde4`
embeddings because they retain the largest hereditary Euclidean problem made
visible by the split arrows instead of restricting it to a four-star
subcategory.

## Refutation of the proposed `I02` embedding

The claimed functor

```text
rep kAtilde3 -> rep I02
```

is not full.  With the proposed notation, compatibility of a morphism

```text
M: P+Q -> P'+Q'
```

with the inclusion `i_Q` and projection `p_P` gives only

```text
M = [ f_P  0 ]
    [  h   f_Q ],
```

not the asserted diagonal matrix: the block `h:P -> Q'` is unconstrained.
Likewise, compatibility on `C+D` leaves a block `g:C -> D'`.

There is an explicit counterexample.  Take a source representation with

```text
C=D=P=Q=k,    a=b=c=d=0.
```

In its proposed `I02` image, set every component of an endomorphism to zero
except at vertices `2` and `4`, where both components are

```text
[ 0  0 ]
[ 1  0 ].
```

This commutes with `2 -> 4 = 1`, kills the image of `5 -> 2 = i_Q`, is killed
by `2 -> 7 = p_P`, and commutes with every variable arrow because those maps
are zero.  It is therefore a nonzero endomorphism of the image which cannot
come from a morphism of the four-cycle source.  Fullness fails.

The earlier `Dtilde4` and direct `k[t]` embeddings for `I02` remain valid;
only this attempted simplification to the bipartite four-cycle is refuted.

## Relation to the interrupted APR search

Before the owner stopped the APR search, QPA over the rational field verified
that two APR tilts of `A4`, first at `a0` and then at the vertex corresponding
to `b0`, produce a relation-free hereditary quiver with arm lengths
`(1,3,3)`, hence type `Etilde7`.  QPA checked the tilting modules and complete
endomorphism-algebra relations at both steps.  This is exact computational
evidence, but the direct `Dtilde5` embedding above is shorter and makes the APR
route unnecessary for `A4`.

## Canonical implications

- Replace the earlier `Dtilde4` proof for `A4` by the simpler `Dtilde5`
  embedding unless a later exposition comparison favors APR.
- Replace the earlier `Dtilde4` proof for `A27` and `A28` by the `Dtilde6`
  embedding and use only one source proof up to isomorphism or duality.
- The `I01` construction is the same simple `Dtilde4` contraction already
  available.
- Keep the previously audited `Dtilde4` embedding for `I02`; do not use the
  proposed `Atilde3` argument.
