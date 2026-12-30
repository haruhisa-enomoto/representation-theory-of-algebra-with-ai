# The five bound sources admit explicit affine-four-star representation embeddings

Date: 2026-08-31T22:26:01+09:00
Agent: Codex
Status: proved/agent

## Provenance

This note audits the external Claude response preserved at
an external Claude response.
The response is correspondence rather than proof evidence; the conclusions
below are the result of a direct check of its quiver maps, relations, and
morphism equations.

## Statement

Let `H` be any orientation of the hereditary affine-four-star quiver
`Dtilde4`.  Each of the bound categories

```text
A4, A27, A28, I01, I02
```

admits an exact fully faithful `k`-linear functor

```text
mod H -> mod S.
```

Consequently all five categories are representation-infinite over every
infinite field, in particular over every algebraically closed field and in
every characteristic.  No orbit-dimension argument is needed.

Moreover, the presentations `A27` and `A28` in the manuscript are isomorphic.

## Audit of the common source

Put `k^2` at the centre of `Dtilde4` and `k` at its four leaves.  For the four
leaf maps use the lines

```text
k e1,  k e2,  k(e1+e2),  k(e1+lambda e2).
```

For an incoming leaf arrow use inclusion of the indicated line; for an
outgoing leaf arrow use a quotient with that kernel.  The first three lines
force every centre endomorphism to be scalar, and the fourth recovers
`lambda`.  This gives pairwise nonisomorphic bricks for distinct `lambda`.
It is the arbitrary-orientation form of the four-leaf family already proved
in Lemma `lem:separated-infinite-families(2)` of the manuscript.

## Audit of the five embeddings

The external response defines every vertex space of the image as a direct sum
of source vertex spaces and every arrow as a block inclusion, projection,
identity, or source arrow.  Hence every construction is `k`-linear and exact,
because kernels and cokernels of quiver representations are computed
vertexwise.

For `A4`, the identity on the arrow `c0 -> d0`, together with the inclusions
`b0 -> c0` and `d1 -> d0`, forces a morphism block at `c0,d0` to be diagonal.
The remaining four arrows give exactly the four naturality equations of the
chosen `Dtilde4` representation.  The zero relation is automatic because the
path `b0 -> c0 -> d0 -> a0` is the composite of inclusion in the first
summand and projection through the second.

For `A27`, the two sides of the commutative square are inclusion of the first
summand followed by projection onto it.  Naturality along both sides forces
the two enlarged vertex blocks to be diagonal.  The upper and lower tails
then give exactly the four source-arrow equations.  Thus the induced Hom map
is bijective.

The vertex correspondence

```text
t0 -> m,       y0 -> x0,       z0 -> t0,       x0 -> y0,
x1 -> z2r,     y1 -> z1r,      t1 -> z1l,      z1 -> z2l
```

carries every arrow and the unique relation of `A27` to those of `A28`.
Hence `A27` and `A28` are isomorphic, and the `A27` embedding transports to
`A28`.

For `I01`, the arrows `2 -> 4` and `3 -> 4` are both identities.  They force
the morphism components at `2,3,4` to coincide.  The five remaining arrows
then impose exactly the four `Dtilde4` naturality equations.  The diamond
relation is automatic.

For `I02`, the image at vertices `2` and `4` is the sum of the four leaf
spaces.  The identity `2 -> 4`, the inclusions at `1,3,5`, and the projections
to `6,7,8` successively kill all twelve off-diagonal blocks of a morphism.
The arrow `9 -> 4` then imposes exactly the four naturality equations for the
four quotient maps from the centre of `Dtilde4`.  The commutativity relation
and the two zero relations hold directly from the indicated summands.

In each case restriction from an image morphism to its surviving diagonal
blocks and the construction from a source morphism are inverse.  Therefore
the functor is fully faithful.  Full faithfulness preserves endomorphism
rings and reflects isomorphisms, so the affine-four-star family transfers.

## Relation to the manuscript's cleaving method

These are not the source-to-target cleaving diagrams already used in the
paper.  A cleaving diagram there is a functor between the small source
category and the primitive-object category of the ambient algebra, with a
natural retraction on Hom spaces.  Here one `Dtilde4` vertex space is spread
over several vertices of the bound source, and the construction is a functor
between module categories.  It is therefore a representation embedding (or,
equivalently, a tensor-bimodule construction), not a relabelled occurrence of
the manuscript's coefficient-projection diagram.

The two mechanisms compose in the proof:

```text
mod kDtilde4 -> mod A_i
                         A_i -> ambient ray category (cleaving).
```

The first arrow proves that the bound source is representation-infinite; the
second transfers that obstruction to the ambient category.  The manuscript
already contains the affine-four-star module family and the general idea that
a fully faithful module functor transfers infinite type, but it does not
contain these four block-matrix embeddings.

The optional `A4` idempotent-subalgebra reformulation and the classification
remarks in the inbound response are not needed for this conclusion and have
not been adopted as load-bearing claims.

## Canonical implications

- The orbit-dimension arguments for `A4`, `A27`, `A28`, `I01`, and `I02` can
  all be replaced by elementary, characteristic-independent module
  embeddings.
- Only four distinct constructions are needed because `A27` and `A28` are
  isomorphic as presented.
- This closes the previously unresolved bound-source part of the elementary
  representation-infinite reduction campaign.  Exhaustiveness of the full
  manuscript inventory remains to be certified before the campaign itself is
  complete.
